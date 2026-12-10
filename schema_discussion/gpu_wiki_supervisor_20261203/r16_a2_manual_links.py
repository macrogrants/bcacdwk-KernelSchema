"""Reuse same-version prior public receipts and open additional manual/article anchors of the rendered Wiki."""
from r16_a2_core import *
from urllib.parse import urlsplit,urldefrag,unquote
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
class Anchors(HTMLParser):
    def __init__(self):super().__init__();self.ids=set()
    def handle_starttag(self,tag,attrs):
        self.ids.update(v for k,v in attrs if k in ('id','name') and v is not None)
def run():
    original={r['resource']+('#'+r['fragment'] if r['fragment'] else ''):r for r in rows('r16_a_external_works.tsv')}
    reqs={r['url'] for r in rows('r16_a2_final_origins.tsv.gz') if r['verification'].startswith('外部手册')};groups=defaultdict(list);out=[]
    for u in reqs:
        if u in original:
            r=original[u];out.append((u,r['method'],r['http_status'],r['resolution'],r['hash_if_read'],'r16_a_external_works.tsv'))
        else:groups[urldefrag(u).url].append(u)
    def read(item):
        u,variants=item
        try:
            req=Request(u,headers={'User-Agent':'GPU-Wiki-Reference-Check/1.0','Accept-Encoding':'identity'})
            with urlopen(req,timeout=12) as f:
                status=f.status;ctype=f.headers.get('Content-Type','');buf=f.read(16000000) if 'html' in ctype else f.read(100000)
            if 'html' in ctype:
                ids=Anchors();ids.feed(buf.decode(errors='replace'));rows0=[]
                for v in variants:
                    frag=unquote(urlsplit(v).fragment);state='HTML 片段和入口均已读取' if frag and frag in ids.ids else 'HTML 入口已读取' if not frag else 'HTML 入口可读，片段须另核';rows0.append((v,'GET',status,state,digest(buf),'固定来源入口'))
                return rows0
            return [(v,'GET',status,'二进制/非 HTML 入口已读取，内容不作 HTML 锚声明',digest(buf),'固定来源入口') for v in variants]
        except Exception as exc:return [(v,'GET',getattr(exc,'code',''),'本次端点未返回所求内容；'+str(exc),'','固定来源入口') for v in variants]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for xs in pool.map(read,groups.items()):out.extend(xs)
    assert len(reqs)==len(out)
    save('r16_a2_manual_link_checks.tsv','url method http_status qualified_result returned_content_sha256 evidence',sorted(out));print(len(reqs),len(groups),Counter(r[3].split('；')[0] for r in out))
if __name__=='__main__':run()
