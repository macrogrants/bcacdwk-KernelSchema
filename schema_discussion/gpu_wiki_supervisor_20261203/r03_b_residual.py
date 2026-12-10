"""Second reading of residual licensed source by concrete C++ syntax, Python AST and doc/manifest constraints.
Requires tree-sitter 0.25.2 and tree-sitter-cpp 0.23.4. No source copied to discussion."""
import ast,collections,csv,gzip,json,os,re,sys,warnings
from pathlib import Path
import r03_b_source as S
sys.path.insert(0,'/tmp/r03_b_cst_20261203')
from tree_sitter import Language,Parser
import tree_sitter_cpp
warnings.filterwarnings('ignore')
parser=Parser(Language(tree_sitter_cpp.language()))
pats=re.compile(r'cuda|cutlass|cute|cutensor|nvrtc|nvbench|cublas|mma|gemm|flash|dispatch|warp|thrust|\bcub::|tma|barrier|thread|epilogue|collective|atomic|smem|sm_?\d\d|pipeline|synchronize|test.*gemm|[Ee]xpect_|[Aa]ssert|NCCL|TENSOR',re.I)
cudaSpecific=re.compile(r'cuda::(?:device|atomic|barrier|pipeline|ptx)|cuda[A-Z]\w+|cutlass::|cute::|__shfl|__syncthreads|threadIdx|blockIdx|__shared__|\bcub::|\bnvbench::|\bcublas[A-Z]|<<<|\bNCCL\w*|\bnccl[A-Z]\w*|\b__CUDA_ARCH__')
meta=re.compile(r'(^|/)(?:\.github/|\.devcontainer/|CONTRIBUTORS|CODE_OF_CONDUCT|CONTRIBUTING|changelog|CHANGELOG|releases/|cmake/modules/GoogleTest)')
def read(path):
 with (gzip.open(path,'rt') if str(path).endswith('.gz') else open(path)) as f:yield from csv.DictReader(f,delimiter='\t')
def compact(x,limit=185):
 out=S.shortexpr(x,limit)
 if out.startswith('[complex expression'):return '原行表达式；符号 '+', '.join(dict.fromkeys(re.findall(r'[A-Za-z_]\w*::[A-Za-z_]\w*|[A-Za-z_]\w{3,}|\b\d+\b',x)))[:175]
 return out
def cpp(p,s):
 data=s.encode();root=parser.parse(data).root_node;rows=[]
 def val(n):return n.text.decode('utf8',errors='replace') if n is not None else ''
 stack=[(root,'',())]
 while stack:
  nd,sc,cond=stack.pop();typ=nd.type;n=nd.start_point.row+1;e=nd.end_point.row+1
  if typ=='function_definition':
   decl=nd.child_by_field_name('declarator')
   if decl:
    name=decl.child_by_field_name('declarator')
    if name:sc=compact(val(name),110)
  if typ=='call_expression':
   name=val(nd.child_by_field_name('function'));args=nd.child_by_field_name('arguments')
   if len(name)<210 and pats.search(name):
    txt=compact(val(args));rows.append((n,e,'C++ 调用的实参',sc,' & '.join(cond),name+' ← '+txt))
  elif typ in ('template_type','template_function'):
   name=val(nd.child_by_field_name('name'));args=nd.child_by_field_name('arguments')
   if not name and nd.named_child_count:name=val(nd.named_children[0])
   if nd.parent and nd.parent.type=='qualified_identifier':name=val(nd.parent.child_by_field_name('scope'))+'::'+name
   if args and pats.search(name) and len(name)<150:
    rows.append((n,e,'模板选取/显式参数',sc,' & '.join(cond),name+' ← '+compact(val(args))))
  elif typ in ('preproc_if','preproc_ifdef'):
   test=nd.child_by_field_name('condition') or nd.child_by_field_name('name')
   if test and pats.search(val(test)):
    defs=[val(ch.child_by_field_name('name')) for ch in nd.named_children if ch.type in ('preproc_def','preproc_function_def')]
    if defs:rows.append((n,e,'预处理分支生效的宏',sc,compact(val(test)),', '.join(defs)))
  elif typ=='if_statement':
   test=nd.child_by_field_name('condition')
   if test:
    guard=compact(val(test));yes=nd.child_by_field_name('consequence');no=nd.child_by_field_name('alternative')
    for ch in reversed(nd.named_children):
     which=cond+(guard,) if ch==yes else cond+('else '+guard,) if ch==no else cond
     stack.append((ch,sc,which))
    continue
  for ch in reversed(nd.named_children):stack.append((ch,sc,cond))
 return rows,'concrete syntax: '+('preprocessor/macros 可产生恢复节点；仅记录检出的具体调用/模板' if root.has_error else '语法树可读')
def py(p,s,masks):
 try:t=ast.parse(s)
 except (ValueError,SyntaxError,RecursionError):return [],'Python AST 未解析，按版本语法回核'
 rows=[]
 def walk(n,sc='',cond=()):
  if hasattr(n,'lineno') and any(a<=n.lineno<=b for a,b in masks):return
  if isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.AsyncFunctionDef)):sc=(sc+'.'+n.name).strip('.')
  if isinstance(n,ast.If):
   q=compact(ast.unparse(n.test))
   for x in n.body:walk(x,sc,cond+(q,))
   for x in n.orelse:walk(x,sc,cond+('else '+q,))
   return
  if isinstance(n,ast.Call):
   name=ast.unparse(n.func)
   if len(name)<140 and pats.search(name):
    args=', '.join([ast.unparse(a) for a in n.args]+[str(k.arg)+'='+ast.unparse(k.value) for k in n.keywords])
    rows.append((n.lineno,n.end_lineno,'Python 工具/测试调用',sc,' & '.join(cond),name+' ← '+compact(args)))
  if isinstance(n,ast.Assert):
   q=ast.unparse(n.test)
   if pats.search(q) or 'test' in p:rows.append((n.lineno,n.end_lineno,'Python 测试谓词',sc,' & '.join(cond),compact(q)))
  for x in ast.iter_child_nodes(n):walk(x,sc,cond)
 walk(t);return rows,'Python 的调用条件与实参'
def docs(p,s):
 lines=s.splitlines();rows=[];heading=''
 for i,l in enumerate(lines):
  x=l.strip()
  if x.startswith('#'):heading=S.safe_key(x)[:95]
  if re.search(r'\b(?:ncu|nsys|nvcc|cuobjdump|nvdisasm|ptxas|compute-sanitizer|cuda-gdb)\b',x) and re.search(r'\s-[A-Za-z-]',x):
   tools=re.findall(r'\b(?:ncu|nsys|nvcc|cuobjdump|nvdisasm|ptxas|compute-sanitizer|cuda-gdb)\b',x)
   flags=re.findall(r'(?<!\w)(--?[A-Za-z][A-Za-z0-9_-]*)(?=[\s=]|$)',x)
   rows.append((i+1,i+1,'文档工具命令的参数',heading,'只含实际出现的选项名；输入/输出及值回该示例',', '.join(tools)+' ← '+', '.join(flags)))
  if re.search(r'requires?|supported|unsupported|only|minimum|at least|at most|must|compatible|atleast|reject',x,re.I):
   t=re.findall(r'(?:SM_?\d+[af]?|(?:CUDA|PTX|NVCC|Compute Capability|CUDNN|GCC|CMake|PyTorch|Hopper|Ampere|Blackwell|NVIDIA)\s*[-≥<>:=]*\s*\d+(?:\.\d+)*|\b(?:fp|int|bf|tf)\d+\b|\b\d+\s*(?:bytes|bits|CTAs|warps|threads)\b)',x,re.I)
   if t:rows.append((i+1,i+1,'版本/类型/数量的条件原句',heading,'自然语言正反方向与修饰范围回原句',', '.join(t)))
 return rows,'逐段技术语句/标志筛查；叙事原理仍须复核'
def main():
 mask={r['blob']:[tuple(map(int,z.split('-'))) for z in r['function_lines'].split(',')] for r in read(S.BASE/'r03_b_mixed_frontends.tsv')}
 seen={};batches=collections.defaultdict(list)
 for r in read(S.BASE/'r03_b_remaining.tsv.gz'):
  if r['combined_disposition'] in ('尚无结构化答复的技术候选','CUDA 标准库通用 API；GPU 专项事实待核'): batches[r['repo']].append(r)
 with gzip.open(S.BASE/'r03_b_residual_facts.tsv.gz','wt',compresslevel=3) as f,gzip.open(S.BASE/'r03_b_residual_review.tsv.gz','wt',compresslevel=3) as v:
  w=S.tsv(f,'repo|path|blob|line|end|kind|scope|conditions|value');put=S.tsv(v,'repo|path|blob|state|rows|canonical|reason')
  for rel,records in batches.items():
   objects=S.Objects(S.POOL/rel)
   for r in records:
    p=r['path'];oid=r['blob'];suf=Path(p).suffix.lower();key=(oid,suf,bool(S.OTHER.search('/'+rel.rsplit('/',1)[-1]+'/'+p)));first=seen.get(key)
    if first:put([rel,p,oid,first[1],first[2],first[0],'内容相同的锁树再现；保留父路径/修订']);continue
    src=objects.read(oid);q=p.lower();result=[];why=''
    if meta.search(p):state='工程维护/通用版本表';why='按具体工程路径；专属 GPU 版本说法仍见 target_mentions';
    elif re.search(r'(?:^|/)(?:openai-triton|triton-kernels|triton_kernels|tilelang|gluon|flydsl|ppu)(?:/|$)',q) or key[2]:state='非目标前端；留独立报告入口';why='原前端路线不列为 Programming 事实'
    elif suf in S.CXX or suf in ('.s','.hip'):
     result,why=cpp(p,src)
     if result:state='已取具体调用、实例或宏'
     elif re.search(r'(?m)^\s*#\s*include\s*[<"]',src) and not re.search(r'(?m)^\s*(?:[\w:<>]+\s+)?(?:class|struct|enum|return|if|using|template)\b',src):
      state='聚合头/单元入口，导航归原实现';why='含 include，未见独立类型、分支、函数结果；按源文件复核'
     elif not cudaSpecific.search(src) and re.search(r'libcudacxx/(?:test/libcudacxx/std|include/cuda/std/)',q):
      state='通用 C++ 语义，专项可用性仍待核';why='该文件内未见 CUDA 专用调用、warp/CTA 指令或设备地址空间'
     else:state='实现语义待复核'
    elif suf=='.py':result,why=py(p,src,mask.get(oid,[]));state='已取工具/测试实参' if result else 'Python 实现语义待复核'
    elif suf in ('.md','.rst','.sh','.txt','.cmake'):result,why=docs(p,src);state='已取命令/版本原句索引' if result else '文意或构建依赖待复核'
    elif suf=='.json':state='配置/数据待核';why='结构化数据的解释需要其生成器/消费 schema，按文件继续'
    else:state='剩余格式待核';why=suf
    main=rel+' / '+p;seen[key]=(main,state,len(result));put([rel,p,oid,state,len(result),main,why])
    for item in result:w([rel,p,oid,*item])
   objects.close()
if __name__=='__main__':main()
