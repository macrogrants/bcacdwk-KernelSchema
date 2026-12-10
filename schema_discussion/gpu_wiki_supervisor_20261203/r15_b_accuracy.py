from r15_b_common import *
from r15_b_assert import source
from r15_b_cpp_sites import astcall
from r15_b_calls import cpp_call
from collections import defaultdict
import ast
def run():
 # A row in the archived index may only identify a lexical occurrence. Recover actual operands before treating it as a dispatch/shape.
 docs={};changed={};evidence={};which=defaultdict(list);out={}
 for p in (W/'programming').rglob('*-additional-operands*.md'):
  n=p.relative_to(W).as_posix();ls=p.read_text().splitlines()
  for j,l in enumerate(ls):
   if l.startswith('<a id="') and '本处没有已恢复的显式数据实参' in l:which[n+'#'+l.split('"')[1]]=[j,[]]
  if any(a.startswith(n+'#') for a in which):docs[n]=ls
 donors={}
 for _,r in rows('r15_b_residual.tsv.gz'):
  if r['primary'] in which:donors[r['member']]=r['primary']
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];p=r['path'];repo=r['repo'];op=r['op'];n=r['line'];bl=r['blob']
  if r['primary'] and n.isdigit() and (re.search(r'/host_mdspan/|/cuda/type_list\.pass\.cpp$|/support/literal\.h$',p) and r['kind'] in ('compile assertion','类型关联','编译期类型绑定','C++ 调用的实参','模板选取/显式参数','测试/运行检验片段','test declaration')):
   l=source(repo,bl)[int(n)-1]
   if not re.search(r'atomic|thread_scope|__shared__|cudaMalloc|cudaMemcpy|warp_size|global_memory_selector|shared_memory_selector',l,re.I):
    out[i]=('排除：固定原行检验 host_mdspan、字符测试或通用 type-list；无独立 GPU 存储、执行或数值合同','')
  if i not in donors:continue
  dst=donors[i];ls=source(repo,bl);ln=int(n);v=r['normalized'];k=r['kind'];sym=op if k in ('C++ 调用的实参','模板选取/显式参数') else v.split('；')[0].split(' ← ')[0].removeprefix('验证/计时入口 ');nm=sym.rsplit('::',1)[-1].split('.')[-1];result=None
  if p.endswith('.py'):
   if bl not in evidence:
    try:
     tree=ast.parse('\n'.join(ls));rr=defaultdict(list)
     for nd in ast.walk(tree):
      if isinstance(nd,ast.Call):rr[nd.lineno].append(nd)
     evidence[bl]=rr
    except SyntaxError:evidence[bl]={}
   cs=evidence[bl].get(ln,[]);nd=next((nd for nd in cs if ast.unparse(nd.func)==sym),None);nd=nd or next((nd for nd in cs if ast.unparse(nd.func).split('.')[-1]==nm),None)
   if nd:result=[ast.unparse(z)for z in nd.args]+[str(z.arg)+'='+ast.unparse(z.value) for z in nd.keywords]
  elif nm and re.match(r'^[A-Za-z_]\w*$',nm):
   temp,ar,fn=astcall(repo,bl,ln,nm)
   if fn:result=(temp or [])+(ar or [])
   elif temp:result=temp
   else:
    obj=cpp_call(ls,ln,nm)
    if obj:result=([obj[1]] if obj[1] else [])+obj[0]
  if nm in ('size','shape','rank') and (re.search(r'\.size\s*\(\s*\)|->size\s*\(\s*\)|\bstd::size\s*\(',ls[ln-1]) or '/cccl' in repo and not re.search(r'cute::|\bcute\.',ls[ln-1])):
   result='host'
  which[dst][1].append((i,result))
 for dst,(line,rs) in which.items():
  pg,sid=dst.split('#');ls=docs[pg]
  good=[arr for _,arr in rs if arr is not None and arr!='host'];host=all(arr=='host' for _,arr in rs)
  if not good:
   ls[line]=''
   for i,arr in rs:out[i]=('排除：实际这里是普通对象的 size/shape 或 host 容器成员，CuTe 的布局合同不适用' if host else '待核：当前位置没有恢复完整实参，已撤去先前生成的结论','')
   continue
  spell=list(dict.fromkeys(', '.join(code(q) for q in args) if args else '零个显式数据实参' for args in good))
  clean='原调用的实参/显式模板为 '+'；'.join(spell)+'。' if any(spell) else ''
  ls[line]=ls[line].replace('本处没有已恢复的显式数据实参。',clean)
 for pg,ls in docs.items():put(pg,'\n'.join(ls))
 # Remove strictly host-only single-row claims, preserving rows that also have an eligible independent source.
 routes={r['member']:r['concrete_primary'] for _,r in rows('r15_b_reconciliation.tsv.gz')if r['concrete_primary']}
 by=defaultdict(list)
 for i,dst in routes.items():by[dst].append(i)
 erase=defaultdict(set)
 for dst,keys in by.items():
  if all(k in out and not out[k][1] for k in keys):
   p,f=dst.split('#'); 
   if (W/p).exists() and p not in {r['page']for r in allrows('r13_b_anchors.tsv')}:erase[p].add(f)
 for p,ids in erase.items():
  lines=(W/p).read_text().splitlines();lines=[l for l in lines if not (l.startswith('<a id="') and l.split('"')[1] in ids)];put(p,'\n'.join(lines))
 dump('r15_b_quality_dispositions.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
 print('noargument rows',len(which),'physical dispositions',len(out))
if __name__=='__main__':run()
