"""Identify NCU binaries and raw structured exports, without saving data or metric values."""
import collections,concurrent.futures,csv,gzip,io,json,re,subprocess
from pathlib import Path
import r03_b_source as S
rs=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
re_report=re.compile(r'\b(?:gpu__time_duration\.sum|sm__throughput\.avg|dram__bytes_read\.sum|device__attribute_display_name|Metric Name|Kernel Name|Nsight Compute)\b',re.I)
def examine(row):
 rep=S.POOL/row['path'];rev=row['sha'];key='aka' if row['path']=='.' else S.safe_key(row['path'])
 p=S.OUT/(key+'.'+rev[:12]+'.files.tsv.gz');ans=[]
 if not p.exists():return ans
 with gzip.open(p,'rt') as f:by={a['path']:a for a in csv.DictReader(f,delimiter='\t')}
 hits=subprocess.run(['git','-C',str(rep),'grep','--threads=1','-IilEz',r'gpu__time_duration\.sum|sm__throughput\.avg|dram__bytes_read\.sum|device__attribute_display_name|Metric Name|Kernel Name|Nsight Compute',rev,'--','*.csv','*.tsv','*.json','*.jsonl','*.log','*.txt','*.out'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
 if hits.returncode not in (0,1):raise RuntimeError(row['path'])
 found={p.decode().split(':',1)[1] for p in hits.stdout.split(b'\0') if p};found.update(p for p in by if p.endswith(('.ncu-rep','.qdrep','.nsys-rep','.nvprof')))
 obj=S.Objects(rep)
 for path in sorted(found):
  a=by[path]
  if path.endswith(('.ncu-rep','.qdrep','.nsys-rep','.nvprof')):
   kind='binary report';match='原件内 session、launch、指标及单位须读对应工具';h=''
  else:
   s=obj.read(a['blob']);lines=s.splitlines();n=[i for i,l in enumerate(lines,1) if re_report.search(l)]
   if path.endswith(('.csv','.tsv')):
    records=csv.reader(io.StringIO(s),delimiter='\t' if path.endswith('.tsv') else ',');headers=[i for i,r in enumerate(records,1) if 'Kernel Name' in r and 'ID' in r]
    if headers:kind='NCU CSV header';match='有 Kernel Name/ID 表头；原报告是否合法为同一采集及单位行继续核';h=','.join(map(str,headers))
    else:kind='structured reference';match='出现检索词；无 NCU 原 CSV 的 ID 与 Kernel Name 两列表头';h=','.join(map(str,n))
   elif path.endswith('.json') and 'kernel_wiki/records/' in path:kind='migrated record/index';match='迁移后作者解释、示例或经验中的词，回原始会话核';h=','.join(map(str,n))
   else:kind='text / JSON reference';match='命中字段或工具名；原始 launch/单位、collector 是否能逐项确证需回源';h=','.join(map(str,n))
  ans.append([row['path'],rev,path,a['blob'],kind,h,match,'仅定位；数值和环境不予转存'])
 obj.close();return ans
with gzip.open(S.BASE/'r03_b_reports.tsv.gz','wt',compresslevel=3) as f:
 put=S.tsv(f,'repo|rev|path|blob|kind|lines_or_record_ordinals|decision|transfer')
 with concurrent.futures.ThreadPoolExecutor(4) as pool:
  for rows in pool.map(examine,rs):
   for r in rows:put(r)
