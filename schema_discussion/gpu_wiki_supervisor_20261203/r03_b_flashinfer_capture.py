"""Join fixed first-party benchmark stdout/CSV with distinct handling for missing/failed cases; no measurement values exported."""
import collections,csv,io,re,shlex
from decimal import Decimal,InvalidOperation
from pathlib import Path
import r03_b_source as S
rel='reference-projects/flashinfer'
rev='0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf'
base='benchmarks/samples/sample_testlist_output.'
rc=list(csv.reader(io.StringIO(S.g(S.POOL/rel,'show',rev+':'+base+'csv').decode())))
h,*data=rc
for label in ('routine','backend','median_time','std_time','tflops','tb_per_sec','case_tag'):assert h.count(label)==1
lines=S.g(S.POOL/rel,'show',rev+':'+base+'txt').decode().splitlines()
out=[];cases=[];ctx=None
for n,l in enumerate(lines,1):
 if l.startswith('[INFO] Running '):
  ctx=dict(start=n,version='',gpu='',tag='',perf=0,errors=[],warnings=[],argv_line='');cases.append(ctx)
 if not ctx:continue
 if l.startswith('[INFO] FlashInfer version:'):ctx['version']=l.split(': ',1)[1]
 if 'gpu_name = ' in l:ctx['gpu']=l.split('gpu_name = ',1)[1].strip().strip("'")
 if l.startswith('[INFO] To reproduce'):
  args=shlex.split(l);ctx['argv_line']=n
  if '--case_tag' in args:ctx['tag']=args[args.index('--case_tag')+1]
 if l.startswith('[ERROR]'):ctx['errors'].append(n)
 if l.startswith('[WARNING]'):ctx['warnings'].append(n)
 if l.startswith('[PERF]'):
  m=re.search(r'^\[PERF\]\s+(\S+?)\s*::\s*median time ([\d.eE+-]+) ms; std ([\d.eE+-]+) ms; achieved tflops ([\d.eE+-]+) TFLOPs/sec; achieved tb_per_sec ([\d.eE+-]+) TB/sec',l)
  out.append((n,ctx,m));ctx['perf']+=1
assert len(out)==len(data)
with open(S.BASE/'r03_b_flashinfer_b200_join.tsv','w') as file:
 put=S.tsv(file,'csv_logical_row|stdout_perf_line|run_header_line|argv_line|gpu|benchmark_version|routine|backend|name_agreement|display_resolution_check|field_units|status')
 for i,((n,c,m),row) in enumerate(zip(out,data),2):
  assert len(row)==len(h)
  value=lambda k:row[h.index(k)]
  tag_ok=c['tag']==value('case_tag') or (not c['tag'] and value('case_tag') in ('','None'))
  same='无可解析 PERF 结构'
  if m:
   same='backend 和 tag 匹配' if m[1]==value('backend') and tag_ok else ('显示名为 CSV backend 的前缀，tag 对应' if value('backend').startswith(m[1]) and tag_ok else '需回源核名')
  cmp=[]
  if m:
   for k,a in zip(('median_time','std_time','tflops','tb_per_sec'),m.groups()[1:]):
    try:
     dec=Decimal(a);half=Decimal('0.5')*Decimal(10)**dec.as_tuple().exponent
     cmp.append(abs(Decimal(value(k))-dec)<=half)
    except InvalidOperation:cmp.append(False)
  put([i,n,c['start'],c['argv_line'],c['gpu'],c['version'],value('routine'),value('backend'),same,str(sum(cmp))+'/'+str(len(cmp)),'ms,ms,TFLOPs/sec,TB/sec','作者 benchmark；对比位置与单位，原值回采样文件；无 NCU counter'])
with open(S.BASE/'r03_b_flashinfer_b200_runs.tsv','w') as file:
 put=S.tsv(file,'run_header_line|argv_line|gpu|benchmark_version|perf_rows|error_lines|warning_lines|disposition')
 for c in cases:put([c['start'],c['argv_line'],c['gpu'],c['version'],c['perf'],','.join(map(str,c['errors'])),','.join(map(str,c['warnings'])),'有打印计时的 backend 依逐行表' if c['perf'] else '未输出 PERF，回错误或跳过原因'])
print(len(cases),len(out),len(data))
