"""逐件处置剩余 889 个文档与 848 个组件的原文结构和明确合同。"""
from collections import defaultdict,Counter
from pathlib import Path
import re,ast,json,warnings
from r09_b_common import D,rows,dump
from r03_b_source import Objects,POOL
from r11_a_source import spans
warnings.filterwarnings('ignore')
def main():
 man={r['blob']:i for i,r in rows('r11_a_cutlass_manual.tsv')}; objects={};out=[];facts=[];kids=defaultdict(list)
 for n in ['r03_b_residual_facts.tsv.gz','r03_b_behaviour.tsv.gz','r03_b_final_units.tsv.gz','r03_b_tail_evidence.tsv.gz','r03_b_contracts.tsv.gz']:
  for i,r in rows(n):
   blob=r.get('blob');cu=kids[blob]
   if not cu or cu[-1][0]!=n:cu.append((n,[]))
   cu[-1][1].append(i)
 for i,r in rows('r11_a_remaining_sources.tsv.gz'):
  if not r['result'].startswith(('叙述','保留具体')):continue
  oid,repo,p=r['blob'],r['repo'],r['path'];c=repo.split('/')[-1];fl=Path(p);sfx=fl.suffix.lower()
  if repo not in objects:objects[repo]=Objects(POOL/repo)
  src=objects[repo].read(oid); lines=src.splitlines();first=len(facts)+2;ret='';q='';to='R13B 组件与 API 读法';notes=[]
  def add(n,kind,s,v):
   if len(s)>130:s=s[:130]
   facts.append([i,repo,p,oid,n,kind,s,v]);notes.append(kind)
  if oid in man:ret='定版 CuTe/CUTLASS 接口主行';q='r11_a_cutlass_manual.tsv:'+str(man[oid])
  elif '.github/' in p or fl.name in {'AGENTS.md','CLAUDE.md','SKILL.md','CONTRIBUTORS.md','CONTRIBUTING.md','CODE_OF_CONDUCT.md'} or 'EULA' in fl.name or 'ATTRIBUTION' in p or 'CITATION' in p:ret='工程协作、许可或来源说明';to='R12B 仅原条款/归属'
  elif 'cached_results_' in p:ret='缓存键及 D 指纹已有逐测试主项';q='r03_b_correctness_cache.tsv.gz'
  elif c=='cuLA' and 'BENCHMARK' in p:ret='原卡/原窗口作者表已有逐行主项';q='r03_b_cula_author_rows.tsv'
  elif c=='cccl' and '/ptx/instructions/' in p and 'generated/' in p:ret='CCCL 指令文档归重载合同';q='r11_a_cccl.tsv'
  elif 'clang' in p and 'format' in p:ret='工程格式工具'
  if sfx=='.json':
   try:o=json.loads(src)
   except ValueError:o={}
   if isinstance(o,dict):
    for field in ('op_type','name','axes','inputs','outputs','constraints','dtype','layout','op','description'):
     v=o.get(field)
     if isinstance(v,dict):
      for k,x in v.items():
       if not isinstance(x,dict):continue
       z=[str(x.get(j,''))[:60] for j in ('dtype','shape','type') if x.get(j) is not None]
       if z:add(1,'结构化 API 参数',field+'/'+str(k),'声明的 dtype/形状/类型 '+' | '.join(z))
    q=q or '顶层字段 '+', '.join(list(o)[:12]);ret=ret or ('测试/trace 输入输出 schema' if '/trace/' in p else '配置或工具 payload 的 schema')
  elif sfx=='.py':
   try:tree=ast.parse(src)
   except (ValueError,SyntaxError):tree=ast.Module(body=[],type_ignores=[])
   for f in ast.walk(tree):
    if not isinstance(f,ast.FunctionDef):continue
    dec=[ast.unparse(x).split('(')[0] for x in f.decorator_list]
    if any('triton.jit' in z or 'gluon.jit' in z for z in dec):ret=ret or '其他 Python DSL 计算函数';continue
    qargs=','.join(a.arg for a in f.args.args)
    calls=[];rc=[]
    for x in ast.walk(f):
     if isinstance(x,ast.Call) and isinstance(x.func,(ast.Name,ast.Attribute)):
      sy=ast.unparse(x.func)
      if re.fullmatch(r'[\w.]+',sy) and re.search(r'gemm|attn|cuda|quantiz|gemv|cutlass|compile|forward|run_|kernel|tma|scheduler|mma|layout|tile|epilogue|logical|stream|dispatch',sy,re.I) and len(sy)<100:calls.append(sy)
     if isinstance(x,ast.Return) and isinstance(x.value,(ast.Name,ast.Tuple)) and not isinstance(x.value,ast.Tuple) or isinstance(x,ast.Return) and isinstance(x.value,ast.Tuple) and all(isinstance(y,ast.Name)for y in x.value.elts):rc.append(ast.unparse(x.value)[:105])
    if calls:add(f.lineno,'实际调用的入口',f.name+'('+qargs+')','转调 '+', '.join(dict.fromkeys(calls))[:245])
    elif rc:add(f.lineno,'返回对象合同',f.name+'('+qargs+')','该函数显式返回 '+', '.join(dict.fromkeys(rc))[:185])
   q=q or ', '.join(f'{p.name}@{p.lineno}' for p in tree.body if isinstance(p,(ast.FunctionDef,ast.ClassDef)))[:220];ret=ret or ('宿主/生成/参考函数的返回或调用' if len(facts)>=first-1 else '包初始化、Python 编排或测试入口')
  else:
   for n,l in enumerate(lines,1):
    l=l.strip()
    if len(l)>1500:continue
    for m in re.finditer(r'\b(?:using\s+(\w+)\s*=\s*(?:typename\s+)?([\w:]+)|enum\s+(?:class\s+)?(\w+)|(?:#define|constexpr\s+(?:int|bool))\s+(\w+)\s*(?:=\s*)?(true|false|[0-9]{1,8})\b)',l):
     if l.startswith(('*','//')):continue
     a,b,e,k,v=m.groups()
     if a and b:add(n,'类型声明',a,'绑定 '+b+'（剩余模板参数见原行）')
     elif k:add(n,'常数声明',k,'原文件定义值 '+v)
     elif e:add(n,'枚举接口',e,'在本版声明；成员与使用方按原定义核')
    if l.startswith('.. '):
     m=re.match(r'\.\.\s+(?:(py|cpp|c):)?(autofunction|automodule|autoclass|function|include|toctree|doxygenfunction|literalinclude|currentmodule)::\s*([\w:./_-]*)',l)
     if m and m[3]:add(n,'文档接口/导入',m[3],m[2]+' 指向此名或文件；含义回该实体定义。')
    if sfx in {'.md','.rst'}:
     for m in re.finditer(r'(?i)\b(?:multiple of|divisible by|aligned to|at least|up to|requires? CUDA(?: toolkit)?|compute capability|CUDA (?:toolkit )?version)\s+([0-9]+(?:\.[0-9]+)?(?:\s*(?:bytes?|bits?|KiB|KB|threads?|warps?))?)\b',l):
      subject=re.findall(r'`([\w:.+-]{1,65})`',l);qsubject=', '.join(subject[:4]) or '该文字段的主语'
      add(n,'原章局部阈值',qsubject,m.group(0)+'；检查主语及否定条件再用于调用，文档阈值不直接推成设备上限。')
   if not ret:
    if fl.name=='CMakeLists.txt':ret='构建子目录、库或测试 registration'
    elif '/test' in p and fl.suffix in ('.h','.hpp','.txt'):ret='测试配置/声明，具体执行另查'
    elif sfx in ('.md','.rst'):
     if any('文档接口' in x for x in notes) or '.. toctree::' in src:ret='API 导入、文档导航归原实体'
     elif 'benchmark' in p.lower() or 'profil' in p.lower():ret='原作者实测/使用说明，核原标签与窗口'
     elif any(z in p.lower() for z in ['#','migration','design','plan','release','changelog']):ret='版本变化、接口设计、规划；原版范围内自述'
     elif c=='.':ret='AKA 工程/接口章；算子实证由实际合同/采集支撑'
     elif c=='modern-gpu-programming-for-mlsys' or 'tirx' in p:ret='TIRx 或其他前端文档'
     else:ret='项目文档原章；用可回原陈述，独立权威需另据'
    else:ret='定版声明、构建/工具或兼容层，如有调用则归该函数'
    q=q or ', '.join(str(n) for n,l in enumerate(lines,1) if re.match(r'^#{1,3}\s|^\s*\.\.\s|^\s*#include',l))[:140]
  paths=joinpts=' | '.join(f'{name}:{spans(ns)}'for name,ns in kids[oid]);cnt=len(facts)-first+2
  # Prior behavior extraction can carry useful typed relations for this file even when the final syntactic slice has no new independent item.
  out.append([i,repo,p,oid,ret,q,paths,f'{first}-{len(facts)+1}' if cnt else '',cnt,to])
 for o in objects.values():o.close()
 dump('r11_a_last_sources.tsv.gz','tail_row repo path blob treatment source_token_or_primary previous_typed_input_ranges extra_fact_rows extra_count owner',out)
 dump('r11_a_last_facts.tsv.gz','tail_row repo path blob line kind subject scoped_fact',facts)
 print(len(out),len(facts))
if __name__=='__main__':main()
