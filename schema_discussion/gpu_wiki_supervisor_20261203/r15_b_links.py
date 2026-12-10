from r15_b_validate import P
from r15_b_common import *
from urllib.parse import urlsplit,unquote
from concurrent.futures import ProcessPoolExecutor
import mistune
W=D/'r15_stage/gpu_wiki'
def render(task):
 n,path=task;s=Path(path).read_text();h=hashlib.sha256(s.encode()).hexdigest();ans=P()
 ans.feed(mistune.create_markdown(escape=False,plugins=['table'])(s))
 return n,set(ans.ids),[k for k,v in Counter(ans.ids).items() if v>1],ans.href,[n,len(s.encode()),len(s.splitlines()),len(ans.ids),len(ans.href),h]
def run():
 files={p.relative_to(W).as_posix():p for p in W.rglob('*.md')};issues=[];ids={};route={};meta=[]
 with ProcessPoolExecutor(max_workers=4) as pool:
  for n,ip,dup,href,info in pool.map(render,files.items(),chunksize=10):
   ids[n]=ip;route[n]=href
   if n.startswith(('programming/','profile/')) or n=='README.md':
    meta.append(info)
    for v in dup:issues.append([n,'duplicate id',v])
 graph=defaultdict(set)
 for n,targets in route.items():
  for l in targets:
   u=urlsplit(l)
   if u.scheme or u.netloc:continue
   src=Path(n);target=(src.parent/unquote(u.path)) if u.path else src;dest=os.path.normpath(target)
   if dest in files and (not u.fragment or unquote(u.fragment) in ids[dest]):graph[n].add(dest)
   elif n.startswith(('programming/','profile/')) or n=='README.md':issues.append([n,'missing page' if dest not in files else 'missing fragment',l])
 reached={'README.md'};stack=['README.md']
 while stack:
  for k in graph[stack.pop()]-reached:reached.add(k);stack.append(k)
 for n,_b,_l,_i,_h,_sha in meta:
  if n not in reached:issues.append([n,'unreachable from root',n])
 for r in allrows('r13_b_anchors.tsv'):
  if r['anchor'] not in ids.get(r['page'],set()):issues.append([r['page'],'missing R13 id',r['anchor']])
 dump('r15_b_publication.tsv','path bytes lines rendered_ids rendered_links sha256',sorted(meta));dump('r15_b_link_issues.tsv','page type value',sorted(set(tuple(x) for x in issues)))
 print(len(meta),'B pages;',len(issues),'issues',Counter(x[1] for x in issues))
if __name__=='__main__':run()
