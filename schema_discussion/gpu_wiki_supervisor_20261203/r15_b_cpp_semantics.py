from r15_b_common import *
from r15_b_syntax import cpp,tx,enclosing
from r15_b_assert import source,url
from r15_b_cpp_sites import astcall,extra,hostpat
from r15_b_r11_atoms import rule
from r15_b_language import compile_fixture
from r03_b_source import valid_license
import ast,functools
known={'TensorDescription':'描述元素算术类型、布局、元素对齐和 extent/stride 范围。若用固定 CUTLASS e8ecfad7 的无参构造，element/layout 是 kInvalid、alignment=1、两个 log 范围都为 24；这种描述仍须补齐才能选择具体 kernel','exclusive_scan_by_key':'相邻相同 key 构成一段，每段以初始值开始，写出当前位置之前的累积结果','inclusive_scan_by_key':'相邻同 key 的每段独立作前缀扫描，包含当前元素','scan_by_key':'相邻相等 key 按段执行前缀扫描，选择 inclusive/exclusive 分支决定首个输出','unique_by_key':'压缩相邻相等 key，并按同一位置处理配对 value','unique_by_key_copy':'将相邻重复 key 压缩到独立目标范围，输出位置与 values 对齐','reduce_by_key':'对相邻同 key 的 values 做分段归约并写结果','stable_partition':'按谓词拆分两侧并保持各自输入次序','partition_copy':'按谓词把两个子集分别写入两个输出目的地','tabulate':'按输出范围中的逻辑序号调用函数，写入该位置结果','find_if':'找到第一个谓词为真的输入迭代器','make_reverse_iterator':'以原 iterator 作为 base 反向遍历，解引用位置与 base 相差一项','GemmCoord':'按 M、N、K 保存 GEMM 坐标','Conv3dProblemSize':'将输入/滤波器 NDHWC 等三维卷积几何、padding 与 stride 组成一个问题描述','Tensor4DPermute0213RowMajor':'在行主存储下将逻辑 mode 1 和 2 交换，索引需按 0、2、1、3 的置换计算','Tensor4DPermute0213ColumnMajor':'在列主存储下交换中间两个逻辑 mode，底层 stride 仍按该构造参数解释','TensorViewPlanarComplex':'以实部/虚部平面及其布局对复数 tensor 建 view，两平面的位置和步长必须匹配','LayoutMap':'把给定布局标签映到库的运行时枚举或对应表示，需与原模板参数匹配','Stride':'按给定 mode 指定步长；0 stride 会使该逻辑轴的多个位置共享同一存储','stream':'从执行策略或资源对象选出实际 CUDA 流，跨流依赖仍须显式维护','DoubleBuffer':'保持两套 storage 和当前 selector，处理后按实际的当前指针取结果','CUDAX_CHECK':'测试要求传入谓词成立','NV_DISPATCH_TARGET':'根据编译目标选择 host/device/架构能力分支，此处是静态选择条件','_LIBCUDACXX_COMPILER_OR_MEMORY_BARRIER':'按目标/编译器实现对编译器或内存顺序作限制；它的效果取决于当前平台分支','pointer':'iterator 的指针包装携带元素和系统策略；host/TBB 与 CUDA 后端分别解释','launch':'以传入的 stream/config、几何和 kernel 发射。在所选函数体找到具体 launch 机制后，再从目标报告确认运行','arch_traits':'把具名架构标签映射到该版的编译期能力集合，设备上的实际配置另查','atomic_init':'给原子对象设置初值，其他线程何时可观察到它由后续同步协议决定','float_exmy_base':'用 exponent/mantissa 的编码策略定义低精度浮点表示，具体数值及特殊值取实际特化','integer_subbyte':'在不足一字节的元素宽度上定义整数表示；装载单个类型与多个元素的 packed 布局需分开','uniform_int_distribution':'按指定整数区间生成测试输入，随机样本不构成设备结果','constant_iterator':'逻辑迭代器在各位置返回固定值，避免为重复输入另建数组','counting_iterator':'逻辑序列由初值和下标产生，不必事先存满整个区间','discard_iterator':'接受并丢弃写入的值；可以用来只保留算法计数/尾指针','input_iterator':'在算法中提供单遍输入；实际 device 可访问性取决于底层指针与策略'}
def fname(q):
 n=q.child_by_field_name('declarator')
 while n is not None and n.type in ('function_declarator','pointer_declarator','reference_declarator','parenthesized_declarator','attributed_declarator'):
  n=n.child_by_field_name('declarator')or(n.named_children[0]if n.named_children else None)
 return tx(n) if n and len(tx(n))<150 else ''
@functools.lru_cache(maxsize=32)
def defs(repo,bl):
 tr,ls=cpp(repo,bl);res=defaultdict(list);stack=[tr.root_node]
 while stack:
  n=stack.pop()
  if n.type=='function_definition':
   nm=fname(n);fd=n.child_by_field_name('declarator');body=n.child_by_field_name('body')
   if not nm or fd is None or body is None:continue
   while fd is not None and fd.type!='function_declarator':fd=fd.child_by_field_name('declarator')
   if fd is None:continue
   pr=fd.child_by_field_name('parameters');names=[]
   if pr:
    for p in pr.named_children:
     decl=p.child_by_field_name('declarator')
     if decl:
      while decl is not None and decl.type in ('pointer_declarator','reference_declarator','array_declarator'):decl=decl.child_by_field_name('declarator')
      if decl is not None:names.append(tx(decl))
   res[nm.split('::')[-1]].append((names,body.start_point.row+1,body.end_point.row+1,tx(body)[:950]))
   continue
  stack.extend(n.named_children)
 return res
def rawargs(ls,n,name):
 src=' '.join(l.split('//')[0].strip() for l in ls[n-1:n+45]);m=re.search(r'(?<!\w)'+re.escape(name)+r'\s*<',src)
 if not m:return []
 start=m.end();lev=1;beg=start;ary=[]
 for idx in range(start,len(src)):
  if src[idx]=='<':lev+=1
  elif src[idx]=='>':
   lev-=1
   if not lev:ary.append(src[beg:idx].strip());break
  elif src[idx]==',' and lev==1:ary.append(src[beg:idx].strip());beg=idx+1
 return ary
def run():
 pending={r['member'] for _,r in rows('r15_b_reconciliation.tsv.gz') if r['state']=='需继续判读'};gr=defaultdict(list);out={};docs=defaultdict(dict)
 for _,r in rows('r15_b_members.tsv.gz'):
  if r['member'] in pending and r['kind'] in ('C++ 调用的实参','模板选取/显式参数') and r['line'].isdigit():
   gr[r['blob'],r['path']].append((r['member'],r['repo'],int(r['line']),r['kind'],r['op'],r['normalized']))
 for (bl,p),rr in gr.items():
  repo=rr[0][1];ls=source(repo,bl)
  for i,ri,n,k,op,v in rr:
   name=op.split('.')[-1].split('::')[-1];ln=ls[n-1];m='';scope=''
   if '/prs/' in p or re.search(r'(^|/)(tbb|omp|cpp)/',p) and 'thrust/' in p and not re.search(r'cuda|device_system_tag|device_pointer',ln,re.I):
    out[i]=('排除：仅对应通用 host/TBB/OMP 系统或未准入来源的实现，没有独立 CUDA 条件','');continue
   if name.startswith(('_CCCL_BEGIN_NAMESPACE','_CCCL_END_NAMESPACE','__THRUST_HOST_SYSTEM_ALGORITH','__THRUST_DEVICE_SYSTEM_ALGORITH','THRUST_NAMESPACE_','CUTE_HOST_DEVICE','THRUST_PROCLAIM','_LIBCUDACXX_BEGIN_NAMESPACE')) or re.match(r'\s*#\s*include',ln) and k=='模板选取/显式参数':
    out[i]=('归并语法：原位只展开 namespace、include 或系统头路径，不是可独立执行的模板实例','');continue
   if name in ('__any_cast','__virtcall','strdup','throw_on_error','make_unique','make_shared','private_constructor_tag','move_only','get_allocator','printf','filesystem','to_string') and not re.search(r'__global__|thread_scope|cudaLaunch|kernel|device_ptr',ln,re.I):
    out[i]=('排除：通用对象/异常/字符/虚调用或宿主生命周期辅助，未另外决定 GPU 数据和执行条件','');continue
   if name.startswith('__atomic_') and '_unsupported_before_SM_' in name:
    cut=name.rsplit('_',1)[-1];m='本头把 '+code(name.split('_unsupported_before')[0])+' 的不支持分支导向具名链接诊断，阈值为 SM'+cut+'。定义这一诊断仅说明该目标选择规则；当前编译是否触发要看实例。'
   if not m and ('ncclSocket' in name or 'IntruQueue' in name or re.search(r'^(?:NCCL_)?(?:INFO|WARN|TRACE|DEBUG|PLOG|CUDART_VERSION)$',name)):
    out[i]=('排除：原调用仅格式化/管理宿主网络 socket、侵入队列或日志；本行未规定 GPU/网络设备数据传输的语义或测量参数','');continue
   if k=='模板选取/显式参数':
    ar=rawargs(ls,n,name);tp=ar;real=[];fn=name if ar else ''
   else:
    tp,real,fn=astcall(ri,bl,n,name) if re.fullmatch(r'[A-Za-z_]\w*',name) else ([],None,None)
    if not fn:
     q=cpp_call(ls,n,name)
     if q:real=q[0];tp=[q[1]]if q[1]else [];fn=name
   if not m and name=='reinterpret_cast':
    val=v.partition(' ← ')[0];target=val[val.find('<')+1:val.rfind('>')]
    if target and k.startswith('C++') and v.partition(' ← ')[2].startswith('('):m='将 '+code(v.partition(' ← ')[2])+' 的位型/地址重解释为 '+code(target)+'；该转换本身不搬运、不分配，底层空间与对齐由原对象保证。'
   if not m and (semantic:=known.get(name) or extra.get(name) or rule(name)):
    if fn or k=='模板选取/显式参数' and '<>' in ln:
     if real and any(len(x)>260 for x in real):continue
     if tp and any(len(x)>260 for x in tp):continue
     m=semantic+'。'+('模板选择 '+', '.join(code(x)for x in tp if x)+'。' if tp and any(tp) else '采用默认模板实参。' if k=='模板选取/显式参数' else '')+('调用数据 '+', '.join(code(x)for x in real)+'。' if real else '此重载不传运行数据实参。' if real==[] else '')
   if not m and fn and ('<' not in name and re.fullmatch(r'\w+',name)):
    defns=defs(ri,bl).get(name,[]);poss=[z for z in defns if real is not None and len(z[0])==len(real)]
    if len(poss)==1:
     names,lo,hi,body=poss[0];calls=[x for x in re.findall(r'\b(?:cuda\w+|__syncthreads|__syncwarp|nccl\w+|atomicAdd)\b',body) if rule(x) or extra.get(x)]
     if calls and len(body)<850 and all(len(str(a))<95 for a in real):
      m='本文件的定义将 '+', '.join(code(a)+'='+code(b)for a,b in zip(names,real))+' 送入 '+', '.join(code(x)for x in dict.fromkeys(calls))+'。'+(rule(calls[0]) or extra[calls[0]])+'。定义在第 '+str(lo)+'–'+str(hi)+' 行。'
   if not m:continue
   scope,_=enclosing(ri,bl,n);scope=scope if len(scope)<110 else '';lib=ri.split('/')[-1];stack='cute-cpp' if p.startswith('include/cute/') else 'cuda-cpp';key=(name,scope,m,bl,p,n);docs[stack,lib].setdefault(key,[]).append((i,ri))
 for (stack,lib),gg in docs.items():
  par=CUTEOPS+'#layout' if stack=='cute-cpp' else KERN+'#libraries'
  for j,batch in enumerate(chunks(sorted(gg.items()),100),1):
   pg='programming/'+stack+'/'+(slug(lib)or'aka')+'-source-call-arguments'+('-'+str(j)if len(gg)>100 else '')+'.md';o=[]
   for (name,sc,m,bl,p,n),ii in batch:
    sid='call-'+sh(bl+p+str(n)+m)[:14];o.append(region(pg,sid)+' **'+code(name)+'**'+('（'+code(sc)+'）'if sc else '')+'。'+m+' [原调用]('+url(ii[0][1],p,n)+')')
    for i,ri in ii:out[i]=('已写：原模板或调用及其作用域/具体输入',pg+'#'+sid)
   page(pg,lib+' · 实际模板与实现参数'+('（'+str(j)+'）'if len(gg)>100 else ''),'用操作数和函数作用域辨认具体实例。相同调用名可有不同参数、设备选择与完成协议。','\n\n'.join(o),par);sub(par,link(par,pg,real_title(pg))+'。')
 dump('r15_b_cpp_semantics.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
