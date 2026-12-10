"""Resolve human-authored Chinese operator checklists/timing displays against the exact LeetCUDA parent lock."""
import collections,csv,gzip,posixpath,re
from pathlib import PurePosixPath
import r03_b_source as S
repo=S.POOL/'reference-projects/LeetCUDA';rev='a7d8838dd18acc923a55d5584c1a3d69b3e8888a'
ent={p.decode():m.split()[-1].decode() for it in S.g(repo,'ls-tree','-r','-z',rev).split(b'\0') if it for m,p in [it.split(b'\t',1)]}
obj=S.Objects(repo);cache={}
with open(S.BASE/'r03_b_leetcuda.tsv','w') as f:
 w=S.tsv(f,'readme|doc_blob|source_line|kind|technical_identifier|source_matches_and_lines|evidence_boundary')
 for p,oid in ent.items():
  if not PurePosixPath(p).name.lower().startswith('readme') or not p.endswith('.md'):continue
  top=posixpath.dirname(p);ls=obj.read(oid).splitlines()
  for i,l in enumerate(ls,1):
   x=l.strip();m=re.match(r'^[-*]\s*\[([xX ])\]\s*(.*)',x)
   if m:
    ids=re.findall(r'(?<![\w/])([A-Za-z_]\w*(?:\.\w+)*)(?![\w/])',m[2]);ids=[a for a in dict.fromkeys(ids) if '_' in a or re.search(r'[0-9]',a)]
    if not ids:continue
    if re.search(r'(?:triton|tilelang|ppu)',top,re.I):continue
    for a in ids:
     found=[]
     for src,blob in ent.items():
      if not top or not src.startswith(top+'/') or not src.endswith(('.cu','.h','.cuh','.py','.cpp')):continue
      if blob not in cache:cache[blob]=obj.read(blob).splitlines()
      hit=[j for j,line in enumerate(cache[blob],1) if re.search(r'(?<!\w)'+re.escape(a)+r'(?!\w)',line)]
      if hit:found.append(src+':'+','.join(map(str,hit)))
     w([p,oid,i,'作者已勾选的实现' if m[1].strip() else '未勾选的计划',a,' | '.join(found),'源码匹配为同名出现点；签名/数组对齐及真正 launch 另查对应行'])
   elif re.search(r'(?:time\s*[:=]\s*|\blatency\s*[:=])[-+ ]*[.\d]+\s*(?:ms|us|ns)',x,re.I):
    label=x.split(':',1)[0].strip()
    w([p,oid,i,'作者显示的整核时间行',label if re.fullmatch(r'[\w ./-]+',label) else '(见原行)','','设备/构建须从原节核实，原值定位；不作 B300 NCU'])
obj.close()
