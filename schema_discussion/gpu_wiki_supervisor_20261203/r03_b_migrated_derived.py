"""Resolve documented vs synthesized record fields, including section gists without verbatim five-token matches."""
import csv,collections,gzip,json,re,subprocess
import r03_b_source as S
def rows(p):return csv.DictReader(p,delimiter='\t')
by=collections.defaultdict(list)
with gzip.open(S.BASE/'r03_b_old_alignment.tsv.gz','rt') as f:
 for r in rows(f):by[r['record_id']].append(r)
source=S.Objects(S.LIVE);olds={};covered=collections.Counter()
with open(S.BASE/'r03_b_records.tsv') as f,gzip.open(S.BASE/'r03_b_migration_origins.tsv.gz','wt',compresslevel=3) as out:
 wr=S.tsv(out,'record|payload_pointer|kind|canonical_source|line_or_original_interval|migration_logic_aka_lines')
 for rec in rows(f):
  old=rec['old_path'];isdoc=rec['old_tree']!=S.ROOT;blob=rec['old_blob']
  if old not in olds:
   ls=source.read(blob).splitlines() if isdoc else []
   h=collections.defaultdict(list);code=False
   for n,line in enumerate(ls,1):
    if line.lstrip().startswith(chr(96)*3):code=not code
    if not code and line.startswith('## '):h[line[3:].strip()].append(n)
   hs=sorted(z for v in h.values() for z in v)
   ends={a:(hs[i+1]-1 if i+1<len(hs) else len(ls)) for i,a in enumerate(hs)}
   olds[old]=(h,ends,ls)
  hd,ends,lines=olds[old];a=json.loads(source.read(rec['record_blob']))
  for r in by[rec['record_id']]:
   key=r['json_pointer'];hitr=r['exact_source_line_runs'];kind='直接文本锚';loc=hitr;src=old;logic=''
   if key=='/payload/verdict':kind='迁移器分类值';src='gpu-wiki/tools/build_kernel_records.py';loc='411–426,668';logic=loc
   elif key.startswith('/payload/established_fact/condition/'):kind='迁移器生成的目标/工具链限定';src='gpu-wiki/tools/build_kernel_records.py';loc='633–651';logic=loc
   elif key.startswith('/payload/candidate_techniques/'):kind='从多个技术卡 tag 与 rank 合成';src='gpu-wiki/tools/build_kernel_records.py';loc='746–775';logic=loc
   elif key.startswith('/payload/sections/') and key.endswith('/gist'):
    idx=int(key.split('/')[3]);head=a['payload']['sections'][idx]['heading'];hints=hd.get(head,[])
    if len(hints)==1:
     loc=f'{hints[0]}-{ends[hints[0]]}';kind='原 H2 段；摘要依据由 builder 生成';logic='321–328,349–372,550–562'
   elif (not hitr) and key in ('/payload/what','/payload/when'):
    heading=a['payload'].get('technique','');hints=hd.get(heading,[])
    if len(hints)==1:loc=f'{hints[0]}-{ends[hints[0]]}';kind='同名技术段；按 builder 退回/摘要逻辑核';logic='575–627'
   if not loc and isdoc:
    value=a
    for seg in key.strip('/').split('/'):
     value=value[int(seg)] if isinstance(value,list) else value[seg]
    if isinstance(value,str):
     direct=[n for n,l in enumerate(lines,1) if value.strip() in l]
     if direct:
      loc=','.join(map(str,direct));kind='原文字面短字段；多处命中按原 section 核'
     elif value.startswith('table columns: '):
      labels=[z.strip().lower() for z in value.split(': ',1)[1].split(',')]
      matching=[i for i,l in enumerate(lines,1) if l.strip().startswith('|') and all(z in l.lower() for z in labels)]
      if matching:loc=','.join(map(str,matching));kind='表头合成；具体结论回该表各行';logic='321–328'
     elif value=='pattern: small_gemm type: conclusion' and lines[1:3]==['pattern: small_gemm','type: conclusion']:
      loc='2-3';kind='YAML 元数据被选为摘要';logic='331–346'
   if not loc:
    kind='需回原段人工核' if isdoc else '源为固定 gitlink，不是 Markdown 段'
    logic={'anti-strategy':'633–725','doc':'550–574','technique-card':'575–627','symptom-card':'731–779'}[rec['migrated_type']]
   wr([a['id'],key,kind,src,loc,logic]);covered[kind]+=1
source.close();print(covered)
