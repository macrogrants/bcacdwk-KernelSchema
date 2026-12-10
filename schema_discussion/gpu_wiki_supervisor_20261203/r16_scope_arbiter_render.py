from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from posixpath import dirname,join,normpath
from urllib.parse import urlsplit,unquote
import hashlib
import mistune
from r16_scope_arbiter import WIKI,rows,write

class Links(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.href=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and 'href' in a:self.href.append(a['href'])

def render(path):
    text=(WIKI/path).read_bytes()
    parser=Links()
    parser.feed(mistune.create_markdown(escape=False,plugins=['table'])(text.decode()))
    parser.close()
    assert len(parser.ids)==len(set(parser.ids)),path
    return path,hashlib.sha256(text).hexdigest(),set(parser.ids),parser.href

if __name__=='__main__':
    pages={r['path']:r for r in rows('r16_b2_publication.tsv')}
    pending=sorted(pages,key=lambda p:-int(pages[p]['bytes']))
    ids={};out={};graph=defaultdict(set);n=0;internal=0
    with ProcessPoolExecutor(max_workers=4) as pool:
        for p,h,pp,urls in pool.map(render,pending,chunksize=1):
            assert h==pages[p]['sha256'] and len(pp)==int(pages[p]['rendered_ids']) and len(urls)==int(pages[p]['rendered_links'])
            ids[p]=pp;out[p]=urls;n+=len(urls)
    for p,urls in out.items():
        for url in urls:
            u=urlsplit(url)
            if u.netloc or u.scheme:continue
            dest=normpath(join(dirname(p),unquote(u.path))) if u.path else p
            assert dest in ids and (not u.fragment or unquote(u.fragment) in ids[dest]),(p,url)
            internal+=1
            graph[p].add(dest)
    visit={'README.md'};stack=list(visit)
    while stack:
        for k in graph[stack.pop()]-visit:visit.add(k);stack.append(k)
    assert visit==pages.keys()
    print('rendered',len(pages),'root_reachable',len(visit),'ID',sum(map(len,ids.values())),'links',n,'internal',internal,flush=True)
    write('final_render.tsv','pages root_reachable rendered_ids all_links internal_link_occurrences broken_internal duplicate_anchor',[(len(pages),len(visit),sum(map(len,ids.values())),n,internal,0,0)])
