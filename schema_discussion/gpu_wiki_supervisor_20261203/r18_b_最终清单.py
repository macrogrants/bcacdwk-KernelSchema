"""Hash exactly the final Wiki and check the full rendered link graph before publishing the manifest."""
import hashlib, io, csv, os, posixpath
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote,urlsplit

import mistune
D=Path(__file__).resolve().parent;W=D.parents[1]/'gpu_wiki'
class Tags(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.href=[]
    def handle_starttag(self,tag,attributes):
        obj=dict(attributes)
        if 'id' in obj:self.ids.append(obj['id'])
        if tag=='a' and 'href' in obj:self.href.append(obj['href'])
def digest(data):return hashlib.sha256(data).hexdigest()
def read_one(p):
    raw=(W/p).read_bytes();md=mistune.create_markdown(escape=False,plugins=['table']);tags=Tags();tags.feed(md(raw.decode()));tags.close()
    return p,digest(raw),len(raw),tags.ids,tags.href
def main():
    paths=sorted(p.relative_to(W).as_posix() for p in W.rglob('*.md'))
    assert len(paths)==340
    with ProcessPoolExecutor(max_workers=3) as ex:pages={p:(hs,n,ids,links) for p,hs,n,ids,links in ex.map(read_one,paths)}
    incoming=Counter();out=defaultdict(set);internal=0;extern=0;all_ids={p:set(v[2]) for p,v in pages.items()};errors=[]
    for p,(h,n,ids,links) in pages.items():
        if len(ids)!=len(all_ids[p]):errors.append((p,'duplicate id'))
        for u in links:
            x=urlsplit(u)
            if x.scheme or x.netloc:extern+=1;continue
            dest=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(x.path))) if x.path else p
            if dest not in pages or x.fragment and unquote(x.fragment) not in all_ids[dest]:errors.append((p,u));continue
            internal+=1;out[p].add(dest);incoming[dest]+=1
    seen=set();todo=['README.md']
    while todo:
        cur=todo.pop()
        if cur not in seen:seen.add(cur);todo.extend(out[cur]-seen)
    assert not errors and seen==set(paths),(errors[:8],set(paths)-seen)
    inputs=list(csv.DictReader((D/'r17_final_path_sha256.tsv').open(),delimiter='\t'));base={r['path']:r['sha256'] for r in inputs}
    assert set(base)==set(pages)
    assert all(digest((W/p).read_bytes())==pages[p][0] for p in paths),'changed during render'
    def emit(name,header,data):
        s=io.StringIO();w=csv.writer(s,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(data);b=s.getvalue().encode();p=Path(os.environ.get('R18_VERIFY_OUT',D))/name
        if p.exists():assert p.read_bytes()==b,'existing published result differs'
        else:
            q=Path(str(p)+'.tmp');q.write_bytes(b);os.replace(q,p)
        return digest(b)
    manifest=emit('r18_final_path_sha256.tsv',['path','sha256'],[(p,pages[p][0]) for p in paths])
    changed=sum(base[p]!=pages[p][0] for p in paths)
    emit('r18_b_最终渲染.tsv',['pages','reachable','changed_from_r17','bytes','unique_ids_across_pages','internal_links','external_links','errors','manifest_sha256'],[(len(paths),len(seen),changed,sum(v[1] for v in pages.values()),sum(len(v) for v in all_ids.values()),internal,extern,0,manifest)])
    print(manifest,changed,internal,extern)
if __name__=='__main__':main()
