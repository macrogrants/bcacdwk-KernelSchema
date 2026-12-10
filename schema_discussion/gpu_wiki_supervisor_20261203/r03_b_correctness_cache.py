"""Normalize every CUTLASS historical cached test row as a test artifact, preserving version membership."""
import csv,gzip,collections,re
from pathlib import PurePosixPath
import r03_b_source as S
rs=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
seen=set()
with gzip.open(S.BASE/'r03_b_correctness_cache.tsv.gz','wt',compresslevel=3) as f,open(S.BASE/'r03_b_correctness_cache_versions.tsv','w') as g:
 w=S.tsv(f,'repo|source|blob|source_line|operation|problem_and_layout_key|datatype_key|input_hash_count|output_hash_present|role')
 versions=S.tsv(g,'repo|rev|path|blob|main_or_duplicate')
 for r in rs:
  rel=r['path'];rev=r['sha'];repo=S.POOL/rel;key='aka' if rel=='.' else S.safe_key(rel)
  with gzip.open(S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz'),'rt') as ar:
   subset=[x for x in csv.DictReader(ar,delimiter='\t') if re.search(r'(?:^|/)cached_results[^/]*\.txt$',x['path'],re.I) and S.valid_license(x['license'])]
  if not subset:continue
  obj=S.Objects(repo)
  for x in subset:
   p=x['path'];oid=x['blob'];versions([rel,rev,p,oid,'已并入相同字节' if oid in seen else '首次读取该版本缓存'])
   if oid in seen:continue
   seen.add(oid)
   for i,l in enumerate(obj.read(oid).splitlines(),1):
    cols=l.split()
    if not cols:continue
    if len(cols)==7 and all(c.isdigit() and int(c)<2**32 for c in cols[3:]):
     w([rel,p,oid,i,*cols[:3],3,'yes','格式对应 key (op,problem,types,A,B,C) 与 reference D；仅存测试合同及可回溯位置'])
    else:w([rel,p,oid,i,'','','','',False,'非 7 列 A/B/C+D 格式；保留位置，依据版本实现另核'])
  obj.close()
