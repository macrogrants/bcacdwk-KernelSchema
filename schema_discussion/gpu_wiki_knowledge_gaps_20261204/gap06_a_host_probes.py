from __future__ import annotations
from pathlib import Path
import csv, ast, subprocess, types,dataclasses
D=Path.home()/'KernelSchema/schema_discussion/gpu_wiki_knowledge_gaps_20261204'
mounts={r['mount']:r for r in csv.DictReader((D/'gap01_a_mounts.tsv').open(),delimiter='\t')}
def body(m,p):
 v=mounts[m];return subprocess.check_output(['git','-C',str(Path(v['read_from']).expanduser()),'show',v['pin']+':'+p]).decode()
def get(m,p,name):
 return next(n for n in ast.parse(body(m,p)).body if getattr(n,'name','')==name)
sc={'dataclasses':dataclasses,'is_using_profiling_tools':lambda:False}
def evaluate(n,sc):
 if isinstance(n,ast.FunctionDef):n.decorator_list=[]
 exec('from __future__ import annotations\n'+ast.unparse(n),sc)
 return sc[n.name]
cls=evaluate(get('reference-projects/FlashMLA','tests/kernelkit/bench.py','BenchKinetoRawResult'),sc)
ranges={'main':[(a*1e-6,b*1e-6) for a,b in [(0,2),(4,7),(10,12),(14,17)]],'tail':[(8e-6,9e-6),(18e-6,19e-6)]}
r=cls(False,2,ranges)
print('us:',r.get_kernel_time('main')*1e6,r.get_kernel_times(['main'],return_avg_individual_run=True)[0]*1e6,r.get_e2e_time('main','tail')*1e6)
print('missing with permission',r.get_kernel_times(['other'],allow_missing=True))
for name in ['','other']:
 try:r.get_kernel_time(name)
 except ValueError as e:print('rejected',repr(name),type(e).__name__)
sc['is_using_profiling_tools']=lambda:True
print('external profiling sentinel seconds',r.get_kernel_time('main'),r.get_e2e_time('main','tail'))
def epi(m):
 p='python/CuTeDSL/cutlass/utils/blackwell_helpers.py'
 n=get(m,p,'compute_epilogue_tile_shape')
 class Layout:
  def __init__(self,m):self.m=m
  def is_m_major_c(self):return self.m
 class NumericMeta(type):pass
 class D(metaclass=NumericMeta):width=16
 class D6(metaclass=NumericMeta):width=6
 sc={'NumericMeta':NumericMeta,'Integer':int,'cute':types.SimpleNamespace(make_layout=lambda s,stride=None,**k:(s,stride),coalesce=lambda v,**k:v)}
 if 'compute_epilogue_tile_size' in ast.unparse(n):
  # Function imported by name in the fixed helper.
  v=mounts[m];root=Path(v['read_from']).expanduser();pin=v['pin']
  ps=subprocess.check_output(['git','-C',str(root),'grep','-l','def compute_epilogue_tile_size(',pin,'--','python']).decode().splitlines()
  pp=ps[0].split(':',1)[1];q=get(m,pp,'compute_epilogue_tile_size');sc['compute_epilogue_tile_size']=evaluate(q,sc);print('size function',pp,q.lineno,q.end_lineno)
 fn=evaluate(n,sc)
 for inp in [(64,128,True,D,None,{}),(64,128,True,D,D,{}),(64,128,True,D6,None,{}),(64,128,True,D,None,{'tmem_warp_shape_mn':(4,1)})]:
  cm,cn,two,d,c,k=inp
  try:print(cm,cn,two,d.width,bool(c),k,fn((cm,cn,64),two,Layout(False),d,layout_c=Layout(False) if c else None,elem_ty_c=c,**k))
  except Exception as e:print(type(e).__name__,str(e)[:180])
for m in ['reference-projects/cutex/third_party/cutlass','reference-projects/cutlass']:epi(m)
