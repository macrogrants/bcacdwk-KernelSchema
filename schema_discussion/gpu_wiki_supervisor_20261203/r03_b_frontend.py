"""Layer a negative scope mask on mixed Python files. Keep independent profiling/benchmark observations only."""
import ast,collections,csv,gzip,os,re,warnings
from pathlib import Path
import r03_b_source as S
warnings.filterwarnings('ignore')
excluded=re.compile(r'(?:^|\.)(?:triton|gluon|tilelang|flydsl|tvm\.tir|T\.prim_func)(?:\.|$)',re.I)
alt_import=re.compile(r'^\s*(?:from|import)\s+(triton(?:\.|\s|$)|tilelang(?:\.|\s|$)|flydsl(?:\.|\s|$))',re.M)
def masks(src):
 if not alt_import.search(src):return []
 try:tree=ast.parse(src)
 except (SyntaxError,RecursionError):return []
 result=[]
 for n in ast.walk(tree):
  if not isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
  decorators=[ast.unparse(d.func if isinstance(d,ast.Call) else d) for d in n.decorator_list]
  if any(excluded.search(x) and not x.endswith('testing.perf_report') for x in decorators):
   result.append((min((d.lineno for d in n.decorator_list),default=n.lineno),n.end_lineno))
 return result
def run():
 cache={};labels={};rs=list(csv.DictReader(open(S.BASE/'r03_a_locks.tsv'),delimiter='\t'))
 with open(S.BASE/'r03_b_mixed_frontends.tsv','w') as m:
  wr=S.tsv(m,'repo|path|blob|function_lines|treatment')
  for r in rs:
   rel=r['path'];key='aka' if rel=='.' else S.safe_key(rel);tab=key+'.'+r['sha'][:12]
   fp=S.OUT/(tab+'.files.tsv.gz'); kp=S.OUT/(tab+'.facts.tsv.gz')
   with gzip.open(fp,'rt') as f:reader=csv.DictReader(f,delimiter='\t');fields=reader.fieldnames;entries=list(reader)
   repo=S.POOL/rel;ob=S.Objects(repo);local={}
   for x in entries:
    if x['disposition'] not in ('pending-technical','partial-derived') or not x['path'].endswith('.py'):continue
    oid=x['blob']
    if oid not in cache:cache[oid]=masks(ob.read(oid))
    if cache[oid]:
     local[x['path']]=cache[oid];labels[oid]=cache[oid];wr([rel,x['path'],oid,','.join(f'{a}-{b}' for a,b in cache[oid]),'非目标函数编程段排除；可定位独立计时/工具'])
   ob.close()
   if not local:continue
   counts=collections.Counter()
   tmp=Path(str(kp)+'.scope-tmp')
   with gzip.open(kp,'rt') as f,gzip.open(tmp,'wt',compresslevel=3) as o:
    reader=csv.DictReader(f,delimiter='\t');w=csv.DictWriter(o,fieldnames=reader.fieldnames,delimiter='\t',lineterminator='\n');w.writeheader()
    for x in reader:
     if x['path'] in local and x['kind'] not in ('authored table','CUDA timing','NCU metric key') and any(a<=int(x['line'])<=b for a,b in local[x['path']]):continue
     counts[x['path']]+=1;w.writerow(x)
   os.replace(tmp,kp)
   tmp=Path(str(fp)+'.scope-tmp')
   with gzip.open(tmp,'wt',compresslevel=3) as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n');w.writeheader()
    for x in entries:
     if x['path'] in local:
      x['fact_count']=counts[x['path']]
      if not counts[x['path']]:x['disposition']='pending-technical'
      x['next_or_reason']='混合文件：非目标 kernel 函数段见 r03_b_mixed_frontends.tsv；保留其余独立事实'
     w.writerow(x)
   os.replace(tmp,fp)
if __name__=='__main__':run()
