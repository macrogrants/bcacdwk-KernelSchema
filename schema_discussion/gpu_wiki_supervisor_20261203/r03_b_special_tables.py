"""Recompute explicitly typed, fixed-revision tables. Every author row is visited."""
import ast
import csv
import hashlib
import pathlib
import re
import subprocess
from decimal import Decimal
from fractions import Fraction
DIR=pathlib.Path(__file__).resolve().parent
R=pathlib.Path.home()/'atrex-kernel-agent'
AK='e09aea9a1c888171d188559398e9d9ebe5b9eadf'
FI='0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf'
CU='6cacc37fd420e72c859c1dec6c870a13dc2a0e9a'
def get(repo,rev,path):
 return subprocess.check_output(['git','-C',str(repo),'show',rev+':'+path],text=True)
def tsv(name,fields,rows):
 with (DIR/name).open('w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(fields.split('|'));w.writerows(rows)
# A backend listed for a compute capability is a feature claim scoped to this benchmark routine.
src=get(R/'reference-projects/flashinfer',FI,'benchmarks/README.md'); rows=[]; hdr=None
for n,l in enumerate(src.splitlines(),1):
 c=[x.strip().replace('**','') for x in l.strip('|').split('|')]
 if c[0]=='Routine' and '10.3' in c:hdr=c;continue
 if hdr and not l.startswith('|'):break
 if not hdr or c[0].startswith('-'):continue
 assert len(c)==len(hdr),(n,c)
 for arch,cell in zip(hdr[1:],c[1:]):
  rows.append([n,c[0],arch,','.join(x.strip() for x in cell.split(',') if x.strip()),'作者列可选 backend' if cell else '作者表栏为空；未据此判芯片硬件不支持'])
tsv('r03_b_flashinfer_dispatch.tsv','benchmarks_README_line|routine|cc|backends|disposition',rows)
# All six cuLA authored benchmark Markdown tables in this lock. Retain numeric values, never reproduce narrative.
rep=R/'reference-projects/cuLA'; pages=subprocess.check_output(['git','-C',str(rep),'ls-tree','--name-only',CU],text=True).splitlines()
rows=[]
for page in [p for p in pages if p.startswith('BENCHMARK') and p.endswith('.md')]:
 src=get(rep,CU,page); group={};header=None
 for n,l in enumerate(src.splitlines(),1):
  if l.startswith('#'):
   k=len(l)-len(l.lstrip('#'));group={i:v for i,v in group.items() if i<k};group[k]=l.lstrip('# ').strip()
  if not l.strip().startswith('|'):header=None;continue
  cells=[x.strip().replace('**','').strip('`') for x in l.strip().strip('|').split('|')]
  if not header:header=cells;continue
  if re.fullmatch(r'[\s|:\-]+',l):continue
  if len(header)!=len(cells):raise ValueError((page,n))
  numeric=lambda c:bool(re.fullmatch(r'[~≈+-]?[\d,]+(?:[.]\d+)?\s*(?:[x×%]|ms|us)?',c.strip(),re.I))
  sizes=[];measures=[]
  for h,x in zip(header,cells):
   if numeric(x) and re.search('ms|μs|us|speedup|×|GB/s|TFLOP|ratio|diff|error|relerr|MAE|GFLOP',h,re.I):measures.append((h,x))
   else:sizes.append((h,x))
  # Configuration labels are structured identifiers/dimensions; long prose remains in the original source.
  cfg=', '.join(h+'='+x for h,x in sizes if len(x)<110)
  if not measures:continue
  rows.append([page,n,' / '.join(v for k,v in sorted(group.items()) if k>1),cfg,' | '.join(h+'='+x for h,x in measures),'作者表格；原 GPU/CUDA/PyTorch、对照实现、时间窗口查各文件开头及每节；仅源表可见行'])
tsv('r03_b_cula_author_rows.tsv','source|row|operator_and_regime|config|measures_with_original_column_labels|boundary',rows)
# Every emitted rule, all enclosing predicates and input metric aliases, including branches where missing counts narrow guarantees.
path='src/aka/execution/profiling/nvidia/ncu_classification.py'
s=get(R,AK,path)
tree=ast.parse(s)
f=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='classify')
met={};defs={};rules=[]
for x in ast.walk(f):
 if isinstance(x,ast.Assign) and len(x.targets)==1 and isinstance(x.targets[0],ast.Name):
  key=x.targets[0].id;v=x.value
  if isinstance(v,ast.Call) and isinstance(v.func,ast.Name) and v.func.id=='_get' and isinstance(v.args[1],ast.Constant):
   met[key]=(v.args[1].value,ast.unparse(v.args[2]) if len(v.args)>2 else 'None')
  else:defs[key]=ast.unparse(v)
def walk(node,conditions=()):
 if isinstance(node,ast.If):
  expr=ast.unparse(node.test)
  for child in node.body:walk(child,conditions+(expr,))
  for child in node.orelse:walk(child,conditions+('else('+expr+')',))
  return
 if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and ast.unparse(node.func)=='findings.append':
  data=node.args[0].elts;pid=data[0].value;confidence=data[2].value
  cond=' AND '.join(conditions)
  names=set(re.findall(r'\b[A-Za-z_]\w*\b',cond));inputs='; '.join(k+'='+m+' [缺值 '+d+']' for k,(m,d) in met.items() if k in names)
  dependencies='; '.join(k+'='+v for k,v in defs.items() if k in names and k not in met)
  rules.append([pid,node.lineno,node.end_lineno,confidence,cond,inputs,dependencies,'工具启发式；实机核验同一 launch 的原计数和单位'])
 for child in ast.iter_child_nodes(node):walk(child,conditions)
walk(f)
tsv('r03_b_ncu_rules.tsv','rule|start|end|tool_confidence|actual_condition|source_metrics_and_missing_defaults|derived_vars|evidence_kind',rules)
print(len(rules))
