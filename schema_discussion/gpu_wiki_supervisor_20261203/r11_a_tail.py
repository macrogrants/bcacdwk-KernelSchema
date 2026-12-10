"""重读未被窄 API 扫描命中的源件，补函数级执行条件、分发和原子操作。"""
import re,ast,warnings
from pathlib import Path
from collections import Counter,defaultdict
from r09_b_common import D,rows,dump
from r03_b_source import Objects,POOL,CXX,valid_license
from r11_a_source import spans,ARCH,scan
warnings.filterwarnings('ignore',category=SyntaxWarning)
def join(xs):return ' | '.join(dict.fromkeys(xs))
def ident(x):return re.sub(r'[^\w:.<>_ -]','',x)[:110]
def extract(src,path):
 p=Path(path);ops=[];reads=[];lines=src.splitlines();N=len(lines)
 if p.suffix=='.py':
  try:tree=ast.parse(src)
  except (SyntaxError,ValueError):return ops,'历史语法/生成器；需对应解释器'
  for fn in ast.walk(tree):
   if not isinstance(fn,(ast.FunctionDef,ast.AsyncFunctionDef)):continue
   root=fn.name;args=','.join(a.arg for a in fn.args.posonlyargs+fn.args.args if a.arg not in ('self','cls'))
   for node in ast.walk(fn):
    if isinstance(node,ast.If):
     body=node.body[0]
     if isinstance(body,(ast.Raise,ast.Return)) and len(ast.unparse(node.test))<=115:
      cond=ast.unparse(node.test)
      if re.search(r'(?:arch|device|[Ss][Mm]|dtype|ndim|shape|stride|align|scale|group|tile|divisib|[Cc]apab|layout|mask|head_dim|num_warp|stage)',cond,re.I):
       if isinstance(body,ast.Raise):action='拒绝或抛错'
       elif isinstance(body.value,ast.Constant):action='返回 '+repr(body.value.value) if isinstance(body.value.value,(bool,int,type(None))) else '返回预设值'
       else:action='转到局部返回分支'
       if '"' in cond or "'" in cond:cond=re.sub(r'(["\'])([^"\']+)\1',lambda m:repr(m[2]) if re.fullmatch(r'(cuda|cpu|sm_\d+[af]?|float\d+|bfloat16|auto|cutlass|cudnn|cublas|trtllm)',m[2]) else '<literal>',cond)
       ops.append((node.lineno,root,'运行前提',cond,action+'；源函数参数 '+args[:90]))
    if isinstance(node,ast.Call):
     callee=ast.unparse(node.func)
     if not re.fullmatch(r'[\w.]+',callee) or not re.search(r'cutlass|cute\.|torch\.cuda|nvrtc|triton\.testing|_gemm|quantize|dequant|attention|set_device|synchronize|tma|load_inline|assert_close|barrier|stream|pytest\.mark',callee,re.I):continue
     if callee.startswith(('triton.','tl.')):continue
     keys=','.join(k.arg for k in node.keywords if k.arg)
     ops.append((node.lineno,root,'实参合同',callee,'传入 '+str(len(node.args))+' 个位置项；具名参数 '+(keys or '无')+'。展开参数运行时按原调用求值。'))
  return ops,('宿主包装、数据/测试或生成器；Python 函数 '+join([j.name for j in tree.body if isinstance(j,(ast.FunctionDef,ast.ClassDef))][:8]) if not ops else '作用域内实际条件/调用')
 if p.suffix.lower() in CXX:
  cuda=re.compile(r'\b((?:cuda|cublas|cuDNN|cudnn|cuTensor|nvrtc|nvJitLink|nccl|cublasLt|nvshmem)[A-Z]\w+|(?:cub|thrust|cutlass|cute|cooperative_groups|cuda)::(?:[\w:]+)|__(?:ldg|shfl\w*|[A-Z]\w*|atomic\w*|ldcs|stcs|fmaf_rn)|atomic\w+)\s*(?:<[^;()\n]{0,100}>)?\(')
  types=re.compile(r'^\s*(?:using\s+(\w+)\s*=\s*|typedef\s+)([\w:]+)\s*(?:<|;)')
  targs=re.compile(r'#\s*(if(?:n?def)?)\s+([^/]+)')
  for n,ln in enumerate(lines,1):
   ln=ln.strip()
   if ln.startswith(('//','*','/*')):continue
   for m in cuda.finditer(ln):
    if ln[:m.start()].count('"')%2:continue
    f=m[1]
    if len(f)>90:continue
    expr=ln[m.end():];words=re.findall(r'\b(?:cuda(?:Memcpy\w+|DevAttr\w+|FuncAttribute\w+|Stream\w+)|CUBLAS\w+|nccl(?:Sum|Max|Min|Prod|Float\w+|Int\w+)|[Ss]m\d+[af]?|true|false)\b',expr)
    ops.append((n,'文件声明作用域','具名 API',f,'原调用的枚举/布尔实参 '+join(words) if words else '该代码使用具名 API；源行给受影响的缓冲、队列、通信对象或类型。'))
   m=types.match(ln)
   if m and m[1] and re.search(r'(?:cutlass|cute|thrust|cub|cuda|half|Tensor|Callback|Builder|Gemm)',m[2],re.I):ops.append((n,'声明','类型关联',m[1],'本版以 '+m[2]+' 作为别名目标或其模板。'))
   m=targs.match(ln)
   if m and re.search(r'__CUDA_ARCH__|CUDART_VERSION|SM[0-9]{2,3}|CUDACC_VER|NCCL_VERSION',m[2]) and len(m[2])<120:ops.append((n,'预处理','条件编译',re.sub(r'\s+',' ',m[2]).strip(),'该 '+m[1]+' 的实际边界；只在给出的预处理条件分支中使用后续定义。'))
  incl=[re.search(r'^\s*#\s*include\s*[<"]([^>"]+)',x)for x in lines];incl=[m[1] for m in incl if m]
  return ops,('头/封装依赖 '+join(incl[:8]) if incl else '无已确认 GPU 调用；其他声明/测试需依具体符号复核')
 for n,l in enumerate(lines,1):
  ln=l.strip()
  b=re.match(r'(?i)^(cutlass_test_unit_add_executable|cutlass_example_add_executable|add_(?:executable|library|subdirectory)|target_(?:compile_definitions|link_libraries)|find_package)\s*\(\s*([\w:.+-]+)',ln)
  if b:ops.append((n,'配置','构建作用',b[2],'具体 CMake 动作 '+b[1]+'，实现与目标列表从该参数的调用体核。'));continue
  if re.search(r'(?:^|\s)(?:nvcc|ptxas|ncu|nsys|cuobjdump|nvdisasm)\s',ln):
   names=re.findall(r'(?:nvcc|ptxas|ncu|nsys|cuobjdump|nvdisasm)|(?:--?[\w-]+)|(?:sm_\d+[af]?)',ln)
   if len(names)>1:ops.append((n,'文档/脚本','工具选项',names[0],join(names[1:16])+'；是本版文档/脚本选用的参数。'))
  if ln.startswith(('#','//','*')) or len(ln)>1500:continue
  flags=re.findall(r'(?:^|\s)(--[\w-]+)|\b((?:sm_|compute_)\d+[af]?)\b',ln)
  flags=[a or b for a,b in flags]
  if flags and re.search(r'only|support|require|default|enable|disable',ln,re.I):ops.append((n,'文档/构建','目标/选项',join(flags[:12]),'启用、要求或默认值的准确方向按原段语法判断；仅供定版查读。'))
 return ops,('原手册/文档，主题 '+join([s.lstrip('# ')[:75] for s in lines if s.startswith('# ')][:2])if p.suffix in ('.md','.rst') else '配置、构建、附属数据或源导航')
def process():
 objects={};data=[];sources=[];ct=Counter()
 for i,r in rows('r11_a_source_files.tsv.gz'):
  s=r['R11_disposition']
  if not s.startswith(('通用声明','宿主、','叙述/')):continue
  repo,path,oid=r['repo'],r['path'],r['blob']
  if repo not in objects:objects[repo]=Objects(POOL/repo)
  src=objects[repo].read(oid)
  assert len(src.splitlines())==int(r['physical_lines_checked'])
  extra,note=extract(src,path);extra=list(dict.fromkeys(extra));first=len(data)+2
  for n,subject,k,sym,meaning in extra:data.append([i,repo,path,oid,n,subject,k,sym,meaning,r['license']])
  if extra:state='具名配置、调用或条件';linked=f'{first}-{len(data)+1}'
  else:
   linked='';suf=Path(path).suffix.lower()
   if path.startswith(('libcudacxx/include/cuda/std/','libcudacxx/test/std/','libcudacxx/test/libcudacxx/std/')):state='标准库兼容/一致性 API，不另作 GPU 算子结论'
   elif suf in ('.py','.sh','.cmake') and (repo=='.' or re.search(r'generator|setup|build|tests?|cmake|util|tools|scripts?',path,re.I)):state='工程/宿主、测试或生成器；不产生独立执行证据'
   elif '头/封装依赖' in note:state='包含依赖/类型封装；具体语义归定义或 R3 单元'
   elif suf in ('.md','.rst'):state='叙述重读；原技术章看库手册/源项目问题；未独立核定的主张归 R12B'
   else:state='保留具体组件入口；不确定的 GPU 专项含义由 R12B/R13B 查 R3 原关系'
  ct[state]+=1;sources.append([i,repo,path,oid,state,note,linked,len(extra)])
 for ob in objects.values():ob.close()
 dump('r11_a_remaining_sources.tsv.gz','file_row repo path blob result source_scope extra_fact_table_rows extra_facts',sources)
 dump('r11_a_remaining_facts.tsv.gz','file_row repo path blob original_line actor kind operand usable_statement license',data)
 print('tail',len(sources),len(data),ct)
if __name__=='__main__':process()
