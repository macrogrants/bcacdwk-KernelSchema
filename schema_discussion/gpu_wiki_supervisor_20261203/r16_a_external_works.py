"""Test final external document and fragment locators, retaining HTTP status without mirroring content."""
from r16_a_measurements import *
from r15_a_check import MarkdownIt,Page
from urllib.parse import urlsplit,unquote
from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
class Ids(HTMLParser):
    def __init__(self):super().__init__();self.ids=set()
    def handle_starttag(self,t,attrs):
        d=dict(attrs)
        for k in ('id','name'):
            if k in d:self.ids.add(d[k])
def main():
    parser=MarkdownIt('commonmark',{'html':True}).enable('table')
    works=defaultdict(set)
    for top in ('hardware','microbench'):
        for p in (W/top).rglob('*.md'):
            a=Page();a.feed(parser.render(p.read_text()))
            for uri in a.links:
                x=urlsplit(uri)
                if x.scheme!='https' or x.netloc=='github.com':continue
                works[uri.split('#')[0]].add(x.fragment)
    def test(k):
        ispdf=k.endswith(('.pdf','.tar.xz'));method='HEAD' if ispdf else 'GET'
        req=Request(k,headers={'User-Agent':'GPU-Wiki-frozen-source-check','Accept-Encoding':'identity'},method=method)
        vals=list(sorted(works[k]))
        try:
            with urlopen(req,timeout=12) as resp:
                sts=resp.status
                if ispdf:return [(k,f,method,sts,'出版物定位；页号由原取证复核' if k.endswith('.pdf') else '工具发行包 URL','') for f in vals]
                content=resp.read();html=Ids();html.feed(content.decode('utf8',errors='replace'))
            return [(k,f,method,sts,'HTML 目标存在' if (not f or unquote(f) in html.ids) else '网站未返回此片段 id',hashlib.sha256(content).hexdigest()) for f in vals]
        except Exception as e:
            return [(k,f,method,getattr(e,'code',''),'现场不可达；'+str(e),'') for f in vals]
    with ThreadPoolExecutor(max_workers=8) as pool:checks=[r for z in pool.map(test,works) for r in z]
    out('r16_a_external_works.tsv','resource fragment method http_status resolution hash_if_read',checks)
    print('canonical works',len(works),'targets',len(checks),Counter(r[4].split('；')[0] for r in checks))
if __name__=='__main__':main()
