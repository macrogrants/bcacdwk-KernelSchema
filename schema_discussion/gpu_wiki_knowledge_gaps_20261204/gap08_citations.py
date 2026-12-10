"""Check public citation targets. Results record a network observation, separate from offline navigation."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlsplit, unquote
from urllib.request import Request, urlopen
import base64, csv, hashlib, json, re, sys
sys.path.insert(0,'/tmp/gpu-wiki-r06-cmarkgfm')
from cmarkgfm import github_flavored_markdown_to_html
from cmarkgfm.cmark import Options
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.hrefs=[]; self.ids=set()
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        for key in ('id','name'):
            if key in d:self.ids.add(d[key])
        if tag=='a' and 'href' in d:self.hrefs.append(d['href'])
def load(url):
    req=Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; GPU Wiki citation check)'})
    with urlopen(req,timeout=25) as f:
        return f.geturl(),f.status,f.read()
def verify(base):
    try:
        host=urlsplit(base).hostname
        if host=='github.com' and '/blob/' in base:
            path=urlsplit(base).path.lstrip('/')
            repo,_,tail=path.partition('/blob/')
            rev,_,loc=tail.partition('/')
            api='https://api.github.com/repos/'+repo+'/contents/'+loc+'?ref='+rev
            error=None
            for _ in range(3):
                try:
                    final,code,j=load(api)
                    obj=json.loads(j)
                    if obj.get('encoding') != 'base64':
                        _,_,b=load(obj['git_url']);obj=json.loads(b)
                    data=base64.b64decode(obj['content'])
                    break
                except Exception as exc:error=exc
            else:raise error
            res=[]
            for frag in sorted(cites[base]):
                if frag:
                    if not re.fullmatch(r'L\d+(-L\d+)?',frag):
                        res.append((base,frag,code,final,'fragment unseen',hashlib.sha256(data).hexdigest()));continue
                    nums=[int(v) for v in re.findall(r'\d+',frag)]
                    assert max(nums)<=len(data.splitlines()),f'{frag} exceeds {len(data.splitlines())} lines'
                evidence='fixed GitHub file via contents API'+(f', line range / {len(data.splitlines())} lines' if frag else '')
                res.append((base,frag,code,final,evidence,hashlib.sha256(data).hexdigest()))
            return res
        final,code,data=load(base)
        parsed=Links()
        if not data.startswith(b'%PDF-'):parsed.feed(data.decode('utf-8',errors='replace'))
        results=[]
        for frag in sorted(cites[base]):
            if not frag: evidence='document opens'
            elif frag in parsed.ids: evidence='HTML anchor'
            elif data.startswith(b'%PDF-') and re.fullmatch(r'page=\d+',frag):
                import subprocess
                out=subprocess.run(['pdfinfo','-'],input=data,stdout=subprocess.PIPE,check=True).stdout.decode()
                pages=int(re.search(r'^Pages:\s+(\d+)',out,re.M)[1]);page=int(frag.split('=')[1])
                assert 1<=page<=pages
                evidence=f'PDF page {page} / {pages}'
            else:evidence='fragment unseen'
            results.append((base,frag,code,final,evidence,hashlib.sha256(data).hexdigest()))
        return results
    except Exception as exc:
        return [(base,k,'', '',str(exc),'') for k in sorted(cites[base])]
tree=Path(sys.argv[1]); dest=Path(sys.argv[2]);cites={}
for p in tree.rglob('*.md'):
    dom=Links();dom.feed(github_flavored_markdown_to_html(p.read_text(),options=Options.CMARK_OPT_UNSAFE))
    for u in dom.hrefs:
        if not u.startswith(('https:','http:')):continue
        base,frag=urldefrag(u);cites.setdefault(base,set()).add(unquote(frag))
with ThreadPoolExecutor(8) as ex: chunks=list(ex.map(verify,sorted(cites)))
rows=[row for chunk in chunks for row in chunk]
with dest.open('w',newline='') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['public_url','fragment','status','resolved','observation','response_sha256']);w.writerows(rows)
for r in rows:
    if r[2]!=200 or r[4]=='fragment unseen': print(*r[:5],sep='\t')
print(len(rows),'public references;',len(cites),'documents')
