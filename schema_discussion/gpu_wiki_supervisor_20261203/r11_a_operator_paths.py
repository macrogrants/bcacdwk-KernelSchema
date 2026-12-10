"""按算法的真正 Model.forward、私有绑定、源码开关和参考校验分别回查。"""
from collections import defaultdict
from pathlib import Path
import ast,re
from r09_b_common import rows,dump
from r11_a_operators import fixed,K,relative
from r11_a_source import spans
def main():
 out=[];features=[];profs=defaultdict(list)
 for i,r in rows('r11_b_private.tsv'):profs[r['operator']].append(i)
 for _,o in rows('r11_a_operators.tsv'):
  p=K/o['root'];path=K/'kernel_wiki/aka-four-problems-20261019'/o['candidate_entry'] if o['batch']=='20261019' else p/'candidate/solution.py'
  tree=ast.parse(fixed(path));models=[n for n in tree.body if isinstance(n,ast.ClassDef) and n.name=='Model'];members=models[-1].body if models else tree.body;nodes=[n for n in members if isinstance(n,ast.FunctionDef) and n.name=='forward'] or [n for n in members if isinstance(n,ast.FunctionDef) and n.name=='__call__']
  if not nodes:
   nodes=[n for n in ast.walk(tree)if isinstance(n,ast.FunctionDef)and n.name in ('run','custom_kernel')]
  line=','.join(str(n.lineno) for n in nodes)
  binding=[];calls={};fallback={};qs=defaultdict(list);imports={}
  for node in tree.body:
   if isinstance(node,ast.ImportFrom):
    for x in node.names:imports[x.asname or x.name]=(node.module or '')+'.'+x.name
  for n in ast.walk(models[-1] if models else tree):
   if isinstance(n,ast.Assign):
    for lhs in n.targets:
     if isinstance(lhs,ast.Attribute) and isinstance(n.value,ast.Attribute):
      val=ast.unparse(n.value)
      if re.search(r'\bnative\.|\bext\.|\blib\.|\b_EXT\.',val):binding.append(f'{lhs.attr}→{val}@{n.lineno}')
  for f in nodes:
   for n in ast.walk(f):
    if isinstance(n,ast.Call):
     cal=ast.unparse(n.func)
     if len(cal)<90 and re.fullmatch(r'[.\w]+',cal) and cal not in ('int','float','bool','str','type','id','getattr','isinstance','ValueError','RuntimeError','len','tuple','list','range','setattr','all','any'):
      fallback.setdefault(imports.get(cal,cal),n.lineno)
     if len(cal)<80 and re.fullmatch(r'[\w.]+',cal) and re.search(r'\._[a-zA-Z]|\b(?:_ext|ext|self.native|lib|_runtime|_EXT)\.|^_(?:build|launch|stream|device|kda|fwd|R[UE]|target)|run_cake|tc_launch|_forward',cal):calls.setdefault(cal,n.lineno)
    elif isinstance(n,ast.If):
     v=ast.unparse(n.test)
     for k,reg in [('输入连续性','contiguous'),('dtype 合同','dtype'),('秩与形状','dim\\(|size\\(|shape'),('当前 device/stream','device|stream'),('输出/工作区','out|workspace|scratch'),('图捕获/重放/缓存','capture|replay|cache|hit'),('可选数据/元参数','None|isinstance'),('指针复用','data_ptr|id\\(')]:
      if re.search(reg,v,re.I):qs[k].append(n.lineno)
  arch=defaultdict(list);flags=defaultdict(list);ops=defaultdict(list);build=[];root=path.parent
  for file in sorted(root.rglob('*')):
   if not file.is_file()or file.suffix not in ('.py','.cu','.cuh','.cpp','.h','.c','.sh') or file.stat().st_size>8_000_000:continue
   data=fixed(file).decode(errors='replace');rel=str(file.relative_to(root))
   for n,l in enumerate(data.splitlines(),1):
    ln=l.strip()
    if ln.startswith(('//','# ','*')):continue
    for a in re.findall(r'\b(?:sm_|compute_)(?:\d{2,3}[af]?)\b|TORCH_CUDA_ARCH_LIST',ln,re.I):
     rr=(rel,n)
     if a not in arch:arch[a].append(rr)
    for a in re.findall(r'(?<!\w)(?:--use_fast_math|-use_fast_math|--expt-relaxed-constexpr|--expt-extended-lambda|-lineinfo|-O[0-3]|--ftz=(?:true|false)|-gencode|-arch=sm_\d+[af]?|--gpu-architecture=\w+|--maxrregcount(?:=\d+)?)\b',ln):
     if a not in flags:flags[a].append((rel,n))
    for op in re.findall(r'\b(?:tcgen05\.(?:mma|ld|st|cp|alloc|dealloc|commit|fence|wait)|mma\.sync|wgmma\.mma_async|cp\.async(?:\.bulk(?:\.tensor)?)?|mbarrier\.(?:arrive|init|try_wait)|ldmatrix|stmatrix)\b',ln):
     if op not in ops:ops[op].append((rel,n))
    if not build and re.search(r'\b(?:load_inline|nvcc|CUDAExtension|load_library|NVRTC|ptxas)\b',ln):build.append(f'{rel}:{n}')
  def fmt(d):return ' | '.join(k+'@'+v[0][0]+':'+str(v[0][1])for k,v in d.items())
  for kind,dat in [('target spelling',arch),('compile option',flags),('instruction family',ops)]:
   for key,src in dat.items():features.append([o['batch'],o['operator'],kind,key,src[0][0],src[0][1],'候选源中的存在与原位；单次实际选取需按报告或构建对证。'])
  chosen={**calls,**{k:n for k,n in fallback.items() if k not in calls}};active='；'.join(k+'@'+str(n) for k,n in list(chosen.items())[:15]);guards=' | '.join(k+'@'+spans(v)for k,v in qs.items())
  out.append([o['batch'],o['operator'],relative(path),line,' | '.join(binding),active,guards,' | '.join(build),fmt(arch),fmt(flags),fmt(ops),o['acceptance'],spans(profs[o['operator']]) if o['batch']=='20261030' else '',o['original_device_strength'],'实际调用/绑定按固定源码；程序中的其他 candidate path、指令形式与运行的符号分别核。'])
 dump('r11_a_operator_paths.tsv','batch operator source_file source_forward_line bound_callable actual_forward_calls source_guard_classes build_entrance target_spellings compile_options observed_implementation_forms original_validation R11B_profile_rows board_evidence limit',out)
 dump('r11_a_operator_builds.tsv','batch operator observed_kind observed_name source_under_candidate line scope',features)
 print('operator paths',len(out),'actual scoped build/ISA facts',len(features))
if __name__=='__main__':main()
