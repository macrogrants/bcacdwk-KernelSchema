"""Render each page, check navigation and frozen position joins against a chosen tree."""
from pathlib import Path
import argparse
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
import hashlib
from html.parser import HTMLParser
import mistune
from r17_a_edit import D,W,AID,baseline,rows,write,digest,dest,href,LINK,sourcejoin
import re
import posixpath as pp
from urllib.parse import unquote,urlsplit
class Tags(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=[];self.href=[];self.rows=0
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if t=='a' and 'href' in a:self.href.append(a['href'])
        if t=='tr':self.rows+=1

def render(item):
    n,f=item;bs=f.read_bytes();p=Tags();p.feed(mistune.create_markdown(escape=False,plugins=['table'])(bs.decode()));p.close()
    return n,digest(bs),len(bs),len(bs.splitlines()),p.ids,p.href,p.rows
def check(staged=False):
    alt=Path('/tmp/r17_a_stage');src={str(p.relative_to(W)):p for p in W.rglob('*.md')}
    if staged:src.update({str(p.relative_to(alt)):p for p in alt.rglob('*.md')})
    ids={};links={};meta=[];issues=[];graph=defaultdict(set);patch=[];external=set()
    before=baseline();old_map={r['r16']:r['r17'] for r in rows('r17_a_anchor_map.tsv.gz')}
    old_pub={r['page']:r['sha256'] for r in rows('r16_a2_final_pages.tsv')}
    # Recall only unchanged signed R16 pages in a staging run. The publication
    # path always renders all Markdown, including all other authors' changes.
    from r16_b2_publication_check import rendered as recall
    others=[];work=[]
    for p,f in src.items():
        if staged and p not in before and p.split('/')[0] not in ('microbench','hardware') and digest(f.read_bytes())==old_pub.get(p):
            n,ii,du,ll,info=recall((p,f));assert not du;others.append((n,info[-1],info[1],info[2],ii,ll,None))
        else:work.append((p,f))
    with ProcessPoolExecutor(max_workers=4) as pool:
        res=list(pool.map(render,sorted(work,key=lambda k:-k[1].stat().st_size),chunksize=1))
    for n,sha,b,lc,ii,ll,rc in others+res:
        ids[n]=set(ii);links[n]=ll
        if len(ids[n])!=len(ii):issues.append((n,'重复 ID',''))
        meta.append((n,b,lc,len(ii),len(ll),'' if rc is None else rc,sha))
        if digest(src[n].read_bytes())!=sha:issues.append((n,'发布在渲染期间变化',''))
    ref_count=0
    for n,refs in links.items():
        for u in refs:
            url=urlsplit(u)
            if url.netloc or url.scheme:
                external.add(u);continue
            k=pp.normpath(pp.join(pp.dirname(n),unquote(url.path))) if url.path else n
            a=unquote(url.fragment);target=sourcejoin(k,a);ref_count+=1
            if k in ids and (not a or a in ids[k]):graph[n].add(k);continue
            if target in old_map and old_map[target]!=target:patch.append((n,u,href(n,old_map[target]),old_map[target]))
            issues.append((n,'断开的内部链接',u))
    reach={'README.md'};q=list(reach)
    while q:
        for n in graph[q.pop()]-reach:reach.add(n);q.append(n)
    for n in set(src)-reach:issues.append((n,'首页不可达',''))
    for a,t in old_map.items():
        p,_,k=t.partition('#')
        if p not in ids or k not in ids[p]:issues.append((a,'R16 原锚未接到新实物',t))
    pre='r17_a_stage_' if staged else 'r17_a_final_'
    write(pre+'links.tsv','page issue target',sorted(issues))
    write(pre+'crosslink_updates.tsv','page old_url new_url primary',sorted(set(patch)))
    write(pre+'pages.tsv','page bytes lines rendered_ids rendered_links rendered_table_rows sha256',sorted(meta))
    write(pre+'render.tsv','pages reachable bytes rendered_ids links internal external_distinct unresolved unsatisfied_old_anchors',
        [(len(ids),len(reach),sum(int(r[1]) for r in meta),sum(len(v) for v in ids.values()),sum(len(v) for v in links.values()),ref_count,len(external),len(issues),sum(r[1].startswith('R16') for r in issues))])
    print(pre,len(ids),len(reach),len(issues),'crosslink updates',len(set(patch)))
    return issues
if __name__=='__main__':
    import sys
    issues=check('--stage' in sys.argv)
    if issues:raise SystemExit(1)
