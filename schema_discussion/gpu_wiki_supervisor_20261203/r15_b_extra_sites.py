from r15_b_common import *
from r03_b_source import valid_license
from r15_b_assert import url,source,area,enclosing
from r15_b_calls import CUDA_RULE,CUTE_RULE,DSL_RULE
from r15_b_alias_more import describe
from collections import defaultdict
import ast
CXX={
'cudaGetLastError':'读取并清除线程的上一 CUDA 错误；异步执行错误可能在较晚的同步点出现','cudaPeekAtLastError':'读取上次错误而保留该状态','cudaGetErrorString':'将错误码格式化成文本，原错误来自返回码或同步点','C10_CUDA_KERNEL_LAUNCH_CHECK':'在 kernel 发射后核 CUDA 的 last-error 状态','getCurrentCUDAStream':'取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步','cudaMalloc':'申请指定字节的设备存储，检查返回码和生命周期','cudaMallocAsync':'在实际流上按序申请显存，跨流消费时要建立依赖','cudaFree':'释放对应分配的设备指针','cudaFreeAsync':'在传入流上把存储归还内存池','cudaEventDestroy':'销毁事件句柄，生命周期与后续查询的关系须核','cudaStreamWaitEvent':'在目标流建立对事件的依赖，主机无需等待整个设备','cudaGetDevice':'查询当前 host 线程所选 device','cudaSetDevice':'为当前 host 线程切换运行时 device 上下文','cudaDeviceGetAttribute':'按属性和目标 device 查询实例能力','cudaGetDeviceCount':'查询运行时可见设备数','cudaStreamCreate':'创建 CUDA 流供后续提交','cudaStreamDestroy':'回收已创建的流句柄','cudaGetDeviceProperties':'读取给定 ordinal 的设备属性，不能据此从编译目标反推具体部署','NCCLCHECK':'检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实','NCCLCHECKGOTO':'检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐','ncclGroupStart':'开始把 NCCL 调用归为同一个 group','ncclGroupEnd':'提交或结束已归组的 NCCL 调用','ncclCommGetAsyncError':'获得 communicator 的异步错误状态','ncclAllReduce':'跨参与 rank 对相同元素做归约，并让每 rank 收到结果','ncclAllGather':'将每个 rank 的输入按 rank 次序汇集到各接收缓冲','ncclSend':'向指定 peer 提交通信，需配对接收、数量、类型和流','ncclRecv':'从指定 peer 接收，按发送方共同约定的数据类型、数量和顺序','ncclReduceScatter':'先归约再按 rank 分发不同的数据片','make_zip_iterator':'组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围','make_discard_iterator':'构造丢弃输出的 iterator，算法可保留计数或其他副作用','raw_pointer_cast':'将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步','device_vector':'容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界','host_vector':'容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储','device_ptr':'包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝','retag':'改变 iterator 的调度标签以触发相应后端，底层存储本身不移动','execution_policy':'通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定','InclusiveSum':'按输入顺序计算含当前元素的前缀和','ExclusiveSum':'计算不含当前元素的前缀和，首项来自初值','ExclusiveScan':'用二元操作及显式初值计算排他的前缀结果','InclusiveScan':'按所选二元运算累积包含当前位置的前缀','SortKeys':'按给定 key 类型及指定 bit 区域排序','SortPairs':'按 key 排序并使 value 跟随同一置换','Reduce':'按初值和二元运算归约实际输入范围','DeviceReduce':'按实例的输入、输出和归约操作选择 device 级实现','TestAllGemm':'调用该测试驱动的 GEMM 输入组合和参考比较，静态定义与是否实际运行分开','TestSmall':'运行小问题集，用给定 alpha/beta 与参考作比较','TestAllConv2d':'以该卷积实例运行测试驱动的问题组合和参考','ASSERT_EQUAL':'用测试框架比较两个值相等','ASSERT_EQUAL_QUIET':'用测试框架比较相等；关闭部分报告不改变预期关系','ASSERT_THROWS':'要求表达式触发测试指定的异常','EXPECT_EQ':'测试要求两个操作数相等','EXPECT_TRUE':'测试要求传入谓词为真','EXPECT_FALSE':'测试要求传入谓词为假','EXPECT_NEAR':'测试用指定容差比较数值','assert':'启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert','TORCH_CHECK':'检查进入此 ATen/CUDA 路径的合同；不满足谓词抛出错误','FLASHINFER_CHECK':'在 FlashInfer 的选中路径检验调用前提，失败走错误分支','NVBENCH_BENCH_TYPES':'登记 benchmark 的编译期类型轴，枚举不证明实际运行','CUDAX_REQUIRE':'由 CUDAX 测试驱动核对该谓词','cudaLaunchKernel':'按所传 kernel、grid、block、共享字节和流发射'}
hosttype=re.compile(r'^(?:move|forward|forward_like|swap|exchange|declval|enable_if|is_same|is_same_v|remove_cv|remove_reference|decay|void_t|numeric_limits|declval|strip_const|derived_cast|static_cast|const_cast|bit_cast|addressof|move_if_noexcept|isnan|to_address|integral_constant|make_pair|make_tuple|tuple|get|less|greater|identity|negate|bit_and|bit_or|iterator_traits|distance|begin|end|cbegin|cend|max|min|is_const_v|is_trivial_v|iter_move|index_sequence|make_index_sequence|add_const|as_const|common_type|invoke|declval|reference_wrapper|not1|result_of|is_base_of|is_trivially_copyable|allocator_traits|construct_at|destroy_at|is_arithmetic)$')
def run():
 eligible={(r['repo'],r['path']):r['license'] for _,r in rows('r11_a_source_files.tsv.gz')}
 # exact source names/lines for existing real operations; preferentially attach repeated query/index hits to same claim.
 led={}
 for fname in ['r15_b_calls.tsv.gz','r15_b_spellings.tsv.gz','r15_b_assertions.tsv.gz','r15_b_additional_assertions.tsv.gz','r15_b_bindings.tsv.gz','r15_b_conditions.tsv.gz','r15_b_test_cases.tsv.gz']:
  if (D/fname).exists():
   for _,r in rows(fname):
    if r['primary']:led[r['member']]=r['primary']
 sites=defaultdict(set);members=[];tools={int(r['source_line']):r['primary'] for _,r in rows('r15_b_cccl.tsv.gz') if r['role']=='definition'};test={int(r['source_line']):r['primary'] for _,r in rows('r15_b_cccl.tsv.gz') if r['role']!='definition'}
 selected={'r03_b_target_actions.tsv.gz','r03_b_tail_evidence.tsv.gz','r03_b_final_units.tsv.gz','r03_b_behaviour.tsv.gz','r03_b_residual_facts.tsv.gz'};raw={n:dict(rows(n)) for n in selected};out={};gr=defaultdict(list)
 for _,r in rows('r15_b_members.tsv.gz'):
  idx=r['member'];k=r['kind'];p=r['path'];n=r['line']
  if n.isdigit() and idx in led:
   start=r['normalized'].split('；')[0].replace('验证/计时入口 ','').removeprefix('调用 ').strip()
   if start:sites[r['repo'],p,int(n),start].add(led[idx])
  if r['input'] not in selected or not r['primary']:continue
  z=raw[r['input']][int(r['physical'])];repo=r['repo'] or z.get('repo');p=p or z.get('source','');n=n or z.get('hit_line','');bl=r['blob'];k=k or z.get('type') or z.get('knowledge_status','');v=r['normalized'] or z.get('technical_operands','')
  if '/prs/' in p or re.search(r'injection|jailbreak|exploit|attack[-_]|scrubber',p,re.I):out[idx]=('排除：第三方 PR 或非 GPU 工程测试，不作技术主文','');continue
  if k in ('编译依赖入口','包的导出关系','文档导入的源/独立段','固定版本导入关系','工程归属','Python API 依赖') and (k!='编译依赖入口' or z.get('relationship')=='include'):
   out[idx]=('排除：此处只包含/导入/再导出/挂接一个对象，没有实例化参数或独立 GPU 合同','');continue
  if not str(n).isdigit() or not valid_license(eligible.get((repo,p),'')):out[idx]=('待核：需核正确的源行和该资产权利','');continue
  if z.get('canonical_evidence','').startswith(('r03_b_cccl_ptx.tsv.gz:','r03_b_cccl_ptx_tests.tsv.gz:')):
   tab,jj=z['canonical_evidence'].split(':');dst=(test if 'tests' in tab else tools)[int(jj)];out[idx]=('已写：实际 wrapper 在同修订对应重载/测试 guard',dst);continue
  gr[bl,p].append((idx,repo,int(n),k,v,z,r['scope']))
 del raw
 packs=defaultdict(dict)
 for (bl,p),rr in gr.items():
  repo=rr[0][1];ls=source(repo,bl)
  for idx,ri,n,k,v,z,sc in rr:
   actual=ls[n-1].strip() if len(ls)>=n else '';scope=sc.split(' / ')[0];msg='';goal='contracts';layer='cuda-cpp'
   if k in ('C++ 调用的实参','模板选取/显式参数'):
    fn,s,ary=v.partition(' ← ');name=fn.split('<')[0].split('::')[-1].split('.')[-1].split()[-1] if fn.strip() else '';d=sites.get((ri,p,n,name),set())
    if len(d)==1:out[idx]=('已写：同一原行、实际 API 和具名调用处校验',next(iter(d)));continue
    if hosttype.fullmatch(name) and not re.search(r'(?:cuda(?:Memcpy|Launch|Func)|\b(?:threadIdx|blockIdx|__shared__|warp_size|tmem|smem|mma)|(?:CUTE|CUDA)_ARCH)',actual,re.I):
     out[idx]=('排除：此抽出项只是通用 C++ 类型转换、转发、迭代器访问或比较，具体 GPU 运算不由该项规定','');continue
    if '/libcudacxx/std/' in p or p.startswith('libcudacxx/include/cuda/std/'):
     if not re.search(r'barrier|atomic|thread_scope|cudaMemcpy|cudaMalloc|warp|__shared__',actual,re.I):out[idx]=('排除：原标准库对象的通用调用/模板实例未约束设备运行','');continue
    action=CXX.get(name) or ((CUDA_RULE.get(name) or CUTE_RULE.get(name) or ('',))[0])
    if action and '原行表达式' not in ary and len(ary)<185 and '<literal>' not in ary:msg=action+'。'+('所选模板参数 ' if k.startswith('模板') else '本处实参 ')+code(ary)+'。';goal='api'
    elif name in ('_CCCL_CUDA_COMPILER','_LIBCUDACXX_HAS_NVFP16','_LIBCUDACXX_HAS_NVBF16') and ary in ('()','原行表达式'):
     out[idx]=('归并语法：仅预处理开关的标识，不提供调用时输入或板上计量；生效条件看同一文件的定义','');continue
    elif name.startswith('TEST') and k.startswith('C++'):
     out[idx]=('归并语法：宏的抽取仅重复测试声明入口；具体参数由测试体决定','');continue
   elif k in ('函数返回式','Python 的返回量'):
    ret=z.get('value',v);sc=z.get('symbol',sc)
    if ret in ('*this','this','self','None','0','1','true','false','True','False') and not re.search(r'(?:cuda|mma|smem|warp|tensor|tile|device|stream|event|cluster|backend|support|stride|stages|workspace)',sc,re.I):
     out[idx]=('排除：单独的宿主状态值或链式返回缺 GPU 对象和专门适用条件','');continue
    if re.search(r'^(?:reinterpret_cast|static_cast)<(float|double|half_t|bfloat16_t|tfloat32_t).*\(bits\)',ret):
     msg='返回 '+code(re.match(r'\w+<([\w:]+)',ret)[1])+' 视图中的既有比特，按标量位型解释；本句不执行浮点数值的重新舍入。';goal='conversion'
    elif len(ret)<140 and '<literal>' not in ret and re.search(r'scale|stride|tile|warp|rank|thread|device|workspace|cluster|stage|layout|numel|throughput|gflop|shared',sc+' '+ret,re.I):
     msg=code(sc)+' 将 '+code(ret)+' 作为返回值。'+('计算的是运算量与实测秒数之比；单位由分子的 G/FLOP 标度确定。' if 'gflop' in sc.lower() else '调用端需沿用这一返回对象的类型、作用域和单位。')
   elif 'target' in z:
    code_line=actual.split('//')[0].strip();tag=z['target']
    if k in ('保留查询/命名边界','作业入口的原标签') or (k.startswith(('注释','作者资料','声明/名称')) and not re.search(r'\b(required|support|unsupported|requires|>=|only|exclude)',actual,re.I)):
     out[idx]=('排除：仅在注释、作业检索名或文档定位中出现架构名，无精确 GPU 条件或运行','');continue
    if code_line.startswith(('#if','#elif','#define','#ifdef')) or 'NV_IF_TARGET' in code_line:
     cond=code_line.strip('\\').strip()
     if len(cond)<200:msg='编译分支提到 '+code(tag)+'：'+code(cond)+'。满足这个预处理条件才暴露相应定义，运行设备和已链接模块另核。';goal='target'
    elif k=='构建清单关系' and z['payload_or_next'].startswith('该构建登记'):
     msg='构建清单在 '+code(tag)+' 相关位置登记 '+code(z['payload_or_next'].replace('该构建登记 ',''))+'。这项是可生成/选择的构建对象；启动和输出需要另查。';goal='target'
    elif k in ('声明/名称','分发头文件归并','编译清单、示例或测试文件的登记；目标工件待编译验证') and not re.search(r'if |case |(==|<=|>=)|gencode|target_arch',actual):
     out[idx]=('排除：该处只是目标名称/声明/包含文件，没有选择谓词、独立计算或目标执行记录','');continue
   elif k in ('逐原件核过的含义','具名枚举的声明值','此 fixture 实际默认编译目标','此 EVT 的 CC 映射','版本化通信 tuner ABI'):
    v=z.get('value','').strip()
    if v and not any(w in v for w in ('工程文档导航','仅导航','仅有来源索引')):msg=code(z.get('subject',''))+'。'+v+'。';goal='target' if '目标' in k or '映射' in k else 'contracts'
   elif k in ('构建目标/依赖关系','文档导入的源/独立段','固定版本导入关系','工程归属') and not re.search(r'compute_|sm_\d|gencode|__CUDA_ARCH__',actual,re.I):
    out[idx]=('排除：构建依赖或入口装配，原行未绑定一个 GPU 形状、算法或架构功能','');continue
   elif k in ('原 API 的参数声明','API 参数声明','Python API 入口参数','API 参数声明') and not re.search(r'(?:cuda|warp|mma|shared|tile|stream|device|dtype|tensor|stage|shape|cluster|copy|smem|batch|head)',actual,re.I):
    out[idx]=('排除：普通声明未额外断言形状、内存、执行空间或参数值','');continue
   if not msg:
    out[idx]=('待核：需从该上下文确定可独立使用的实参、调用或出处','');continue
   if 'cute' in p.lower() and p.endswith('.py'):layer='cute-dsl'
   elif '/cute/' in p or p.startswith('include/cute/'):layer='cute-cpp'
   a=area(p,ri);key=(bl,p,n,scope,msg);packs[layer,a[0],goal].setdefault(key,[]).append((idx,ri))
 for (stack,arch,goal),gs in packs.items():
  parent=(KERN+'#target-evidence' if goal=='target' else CUTEOPS+'#layout' if stack=='cute-cpp' else DSLOPS+'#dispatch' if stack=='cute-dsl' else CUDA+'#types' if goal=='conversion' else CUDA+'#dispatch')
  for j,batch in enumerate(chunks(sorted(gs.items()),120),1):
   pg='programming/'+stack+'/'+arch+'-'+goal+'-source-usage'+('-'+str(j) if len(gs)>120 else '')+'.md';oo=[]
   for (bl,p,n,sc,msg),items in batch:
    sid='site-'+sh(bl+p+str(n)+msg)[:14];oo.append(region(pg,sid)+' '+(code(sc)+'。' if sc else '')+msg+' [真实调用或声明]('+url(items[0][1],p,n)+')')
    for idx,ri in items:out[idx]=('已写：按固定源码的具体关系解释作用域',pg+'#'+sid)
   page(pg,arch.upper()+' · '+{'target':'目标选择','contracts':'返回与资源条件','conversion':'位型与转换','api':'库调用的实际操作数'}[goal]+('（'+str(j)+'）' if len(gs)>120 else ''),'先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。','\n\n'.join(oo),parent);sub(parent,link(parent,pg,arch.upper()+' '+goal+' 源码用法'+('（'+str(j)+'）' if len(gs)>120 else ''))+'。')
 dump('r15_b_extra_sites.tsv.gz','member disposition primary',([i,*v] for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
