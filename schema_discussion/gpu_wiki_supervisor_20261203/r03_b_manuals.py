"""Normalize all pinned CUTLASS C++ manual pipe tables. Identical blobs across revisions merge."""
import collections,csv,gzip,re
import r03_b_source as S
rs=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
out=S.BASE/'r03_b_manual_cells.tsv.gz';mapping=S.BASE/'r03_b_manual_versions.tsv'
eligible=[r for r in rs if r['url'].lower().rstrip('/').removesuffix('.git').endswith('/cutlass')]
seen=set();kinds=collections.Counter()
with gzip.open(out,'wt',compresslevel=3) as f,open(mapping,'w') as mp:
 w=S.tsv(f,'blob|source_path|section|table_header_line|source_line|row_key|column|typed_value|state')
 v=S.tsv(mp,'repo|rev|path|blob|source_evidence|table_disposition')
 for r in eligible:
  repo=S.POOL/r['path'];obj=S.Objects(repo)
  contents=S.g(repo,'ls-tree','-r','-z',r['sha'],'--','media/docs/cpp','media/docs/cute')
  for entry in contents.split(b'\0'):
   if not entry:continue
   meta,p=entry.split(b'\t',1);p=p.decode();oid=meta.split()[-1].decode()
   if not p.lower().endswith(('.md','.rst')):continue
   src=obj.read(oid);lic='BSD-3-Clause；参照仓库 LICENSE.txt，具体作者另核' if ('Redistribution and use in source and binary forms' in src or 'CUTLASS' in src or 'CuTe' in src) else '根许可证；未见单篇作者署名'
   v([r['path'],r['sha'],p,oid,lic,'按相同 blob 合并' if oid in seen else '段落及表格主版本'])
   if oid in seen:continue
   seen.add(oid);heads={};header=None;in_code=False
   for i,line in enumerate(src.splitlines(),1):
    x=line.strip()
    if x.startswith((chr(96)*3,'~~~')):in_code=not in_code;continue
    if in_code:continue
    if x.startswith('#'):
     k=len(x)-len(x.lstrip('#'));heads={a:b for a,b in heads.items() if a<k};heads[k]=re.sub('<[^>]+>','',x.lstrip('# ').strip())
    if not x.startswith('|'):header=None;continue
    cells=[c.strip().replace(r'\|','|').replace(chr(96),'') for c in re.split(r'(?<!\\)\|',x.strip('|'))]
    if not header:header=cells;hline=i;continue
    if all(re.fullmatch(r'[: -]*',c) for c in cells):continue
    section=' / '.join(heads.values());key=cells[0]
    if len(cells)!=len(header):w([oid,p,section,hline,i,'','','','跨行/合表结构需回原文']);continue
    for col,val in zip(header[1:],cells[1:]):
     v0=re.sub(r'\[([^]]+)\]\([^)]+\)',r'\1',val)
     v0=re.sub(r'<br\s*/?>',' / ',v0,flags=re.I)
     if not v0:kind='表中空栏'; value=''
     elif len(v0)<=150 and (len(v0.split())<=8 or re.fullmatch(r'[\w.:, /()x×+|=<>\[\]{}%-]+',v0) and re.search(r'\d|::|_\w+',v0) and len(v0.split())<=14):
      kind='类型/单位/枚举/相对值，限原表条件';value=v0
     else:
      values=re.findall(r'(?:[A-Za-z_]\w*::[\w:]+|[\w]*_[\w]+|\b\d+(?:\.\d+)?[x×](?:\d+[x×]?)*|\b(?:TN|NT|TT|NN|FP\d+|[bu]?f\d+|MMA|TMA|[12][Ss][Mm])\b)',v0)
      kind='解释栏键与关系待核';value=', '.join(dict.fromkeys(values))
     w([oid,p,section,hline,i,key if len(key)<130 else '(行号定位)',col,value,kind]);kinds[kind]+=1
  obj.close()
print(len(eligible),len(seen),kinds)
