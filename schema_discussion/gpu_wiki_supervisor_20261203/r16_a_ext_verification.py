import base64,csv,gzip,hashlib,json,re,urllib.request
from pathlib import Path
from urllib.parse import urlsplit
from r16_a_measurements import out,rows
from r03_b_source import POOL,g
def run():
    found=[]
    for r in rows('r16_a_origin_checks.tsv.gz'):
        if '未含' not in r['check']:continue
        u=r['url'];a=urlsplit(u);o,n,_,sha,*parts=a.path.strip('/').split('/');p='/'.join(parts)
        raw='https://raw.githubusercontent.com/'+o+'/'+n+'/'+sha+'/'+p
        local=POOL/'reference-projects'/n
        try:
            if not local.exists():raise FileNotFoundError(local)
            b=g(local,'show',sha+':'+p)
            method='锁定 Git 对象'
        except Exception:
            try:
                with urllib.request.urlopen(raw,timeout=10) as f:b=f.read()
                method='固定 GitHub 原文'
            except Exception as e:
                try:
                    api='https://api.github.com/repos/'+o+'/'+n+'/contents/'+p+'?ref='+sha
                    req=urllib.request.Request(api,headers={'User-Agent':'GPU-reference-recheck','Accept-Encoding':'identity'})
                    with urllib.request.urlopen(req,timeout=12) as response: b=base64.b64decode(json.load(response)['content'])
                    method='固定 GitHub 内容接口'
                except Exception as err:found.append((u,'本次未复验',str(err),'',''));continue
        rg=re.fullmatch(r'L(\d+)-L(\d+)',a.fragment);ls=b.decode().splitlines();assert rg and len(ls)>=int(rg[2])
        window='\n'.join(ls[int(rg[1])-1:int(rg[2])])
        found.append((u,method,hashlib.sha256(b).hexdigest(),rg[0],hashlib.sha256(window.encode()).hexdigest()))
    out('r16_a_origin_witnesses.tsv','url method file_sha_or_error lines text_sha256',found);print([(r[1],r[3]) for r in found])
if __name__=='__main__':run()
