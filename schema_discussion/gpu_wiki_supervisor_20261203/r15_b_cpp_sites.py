from r15_b_common import *
from r15_b_syntax import cpp,tx,enclosing
from r15_b_assert import url,source
from r15_b_r11_atoms import rule
from r15_b_calls import cpp_call
from r15_b_language import compile_fixture
from r03_b_source import valid_license
extra={'discard_iterator':'写入后丢弃元素，底层算法可继续维护计数或返回逻辑输出尾。该迭代器不替算法分配输出数组','test_device_attribute':'测试给定设备选择器的属性，对应能力由被查询的真实 device 决定','make_counting_iterator':'按初始值生成计数序列，逻辑步进即可给出后续项，无需完整输入数组','arch_traits':'按指定架构选择编译期属性，未直接查询运行中的设备','to_host_mdspan':'把相应视图转换成 host 侧的 mdspan 形式，保留访问器和 extents 的约定，底层数据迁移需独立证据','__memcpy_async_check_pre':'在进入异步内存拷贝前校验所选源、目的或对齐的前置条件','atomic_init':'为 atomic 对象设置初值；建立其他线程的可见性仍需相应同步','throw_on_error':'检查传入的错误状态，失败才沿该后端的异常/错误路径传播','constant_iterator':'为所有逻辑位置提供同一个值而不存储重复数组','Conv2dProblemSize':'将一次卷积的问题几何、布局或步长字段组合给后续 kernel，输出空间仍取决于 padding 与 dilation','TensorDescription':'构造库 manifest 中的 tensor 描述，数据表示、内存布局及对齐与运行指针的身份分别检查','Shape':'按参数次序构造维度层级，线程 tile、CTA tile 和问题形状须从调用层判断','Tensor':'依存储引擎和布局建立 tensor 表示，view 本身不证明创建了独立缓冲','eq_gemm_size':'把卷积的几何换算为等价 GEMM 大小，卷积方向由当前算子决定','get_cutlass_status':'读取/转换 CUTLASS 的操作状态，正确性、时长及硬件选择仍需相应证据','make_Coord':'按所选维数和分量的顺序创建整数坐标','TensorForEach':'在指定 tensor/extent 范围内对逻辑坐标施用函数','Layout':'构造从逻辑坐标到偏移的布局；存储跨度要结合实际 stride','ncclTypeSize':'把 NCCL 数据类型枚举转换为每元素字节，用于把元素数换算成通信载荷','ncclGin_BackendMask':'把 GPU 发起通信的后端集合编码为掩码。实际可用后端还受初始化和设备能力影响','ncclGinCall':'按选中的 GPU-initiated 通信后端发出对应操作，完成/可见性必须使用该传输的完成协议','ncclProfiler':'传递原 NCCL 操作的 profiler hook/状态。此调用本身没有给出 kernel 用时','alloc_tensor':'为本次算子申请给定形状、dtype 和放置位置的张量','CutlassFp4GemmRunner':'实例化 CUTLASS 的 FP4 GEMM runner，输入编码与 scale 布局须与该变体匹配','genericFp4GemmKernelLauncher':'选择 FP4 GEMM 的具体发射模板。实际 shape 和 scale 输入必须满足编译选项及发射谓词','genericFp4UltraGemmKernelLauncher':'在 Ultra FP4 GEMM 中绑定精确的 tile/scale 与调度特化，调用者还须检查设备与输入门禁','DISPATCH_DLPACK_DTYPE_TO_CTYPE_FP16':'从 DLPack dtype 分派允许的半精度 C++ 元素类型；运行时输入不匹配会走其他分支或拒绝','MoeGemmRunner':'为 MoE 选择分组矩阵乘路径，expert 归属和每组有效行数仍由原输入决定','CutlassMoeFCRunner':'为 MoE 的全连接阶段实例化 CUTLASS runner；矩阵与 gate/路由归并属于不同步骤','CutlassFpAIntBGemmRunner':'为浮点 A 和整数量化 B 的 GEMM 绑定计算路径，B 的打包和 scale 不能按 A 的格式解释','genericMxfp8GemmKernelLauncher':'绑定 MXFP8 GEMM 的编译变体，核 A/B 元素、scale 和 launch 形状','dispatchNVFP4xNVFP4GemmClusterShapeSm100':'依据输入的 cluster 配置选择 SM100 NVFP4×NVFP4 的 launcher','DG_HOST_ASSERT':'在设备分发前检查该 host 谓词；谓词不满足时停止本条候选','DG_CUBLASLT_CHECK':'核 cuBLASLt 返回状态，不能从检查动作推导输出正确或实际耗时','DG_NVRTC_CHECK':'检查 NVRTC 的编译/获取结果调用状态，最终还需匹配实际模块','TensorOptions':'组合 tensor 的 dtype、设备和分配选项，在后续建 tensor 时使用','get_cublaslt_layout':'构造或选择 cuBLASLt matrix layout，转置、leading dimension 与输入的存储方向必须相容','get_best_config':'根据传入的问题与体系配置选择候选。源码选择与本次 kernel 的实际执行分别记录','make_tma_sf_desc':'为 scale 张量构造 TMA 描述符，shape 和 stride 依缩放布局','make_tma_a_desc':'为 GEMM 的 A 构造 TMA 描述符，按实际元素、维度和步长解释','make_tma_b_desc':'为 GEMM 的 B 构造 TMA 描述符，转置需求取决于权重存储','make_tma_cd_desc':'为 C/D 输出或加数路径建立 TMA 描述符，其元素和步长可与 A/B 不同','MmaTensorOpPolicy':'绑定 warp 矩阵指令、几何与数据布局策略','MatrixShape':'以行和列两个维度表达矩阵形状','Tensor4DCoord':'按构造参数次序记录四维张量坐标','Tensor5DCoord':'按构造参数次序记录五维张量坐标','GemmShape':'以 M、N、K 顺序给出矩阵乘逻辑 tile','DefaultMmaComplexTensorOp':'为复数矩阵乘选择默认的 TensorOp 组成及中间表示','smem_ptr':'把给定地址标记为 shared 存储空间的指针，不能作为 global 地址直接使用','CUTLASS_ASSERT':'在该构建启用断言时检查谓词，失败时阻止相应路径继续','NIXL_ASSERT':'在所选构建中检查 NIXL 调用的前提','cuMemMap':'把物理分配映射进预留虚拟地址范围，访问权限另由相应接口设置','CHECK_TORCH_TENSOR_DTYPE':'在调用 kernel 前检查传入 tensor 的标量类型','getCurrentDeviceProperties':'读取当前 CUDA device 的实际属性，不能仅据构建 target 替代','tcgen05_before_thread_sync':'在跨线程同步前建立该形式要求的 tcgen 操作次序','tcgen05_after_thread_sync':'在跨线程同步后建立后继 tcgen 操作的相应次序','make_transform_iterator':'对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组','extents':'由静态与动态 extent 组成多维索引域的逻辑范围','TensorHash':'根据所选张量/布局生成用于校验或查缓存的哈希；哈希匹配不会自行提供运行日志','ASSERT_ALMOST_EQUAL':'按该测试辅助的容差判定相近，精确容差与 dtype 依被比较的实例','maximum':'在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象','minimum':'在所选二元比较中返回较小值','transform_if':'仅对谓词成立的输入位置执行变换','make_Coord':'按给定分量构造固定 rank 的坐标','round_down':'向下对齐到给定粒度','cast_smem_ptr_to_uint':'将 shared 指针转换为底层指令接受的共享地址表示','coalesce':'在不改变映射的条件下合并可兼容的 mode'}
hostpat=re.compile(r'^(?:ncclSocket(?:ToString|Close|ToHost|GetPort|Init|SetFd|GetFd|Progress|Listen|Connect|Accept|Recv|Send|Wait|Check|Finalize|GetAddr|GetState)|ncclIntruQueue\w*|COMPILER_ATOMIC_(?:LOAD|STORE)|[A-Za-z]*[Tt]o[Ss]tring|stderr|printf|snprintf|str[lnc]\w*|__any_cast|THRUST_FWD|THRUST_PP_\w+|CUTLASS_TRACE_HOST|CUTE_LEFT_UNARY_OP|CUTE_BINARY_OP|CUTE_UNARY_OP|std|SHELL_COLOR_\w+|GTEST_\w+|register_apis|system\.validate_dispatch|validate_dispatch|Optional|\w*host_mdspan)$')
def astcall(repo,bl,n,sym):
 tr,lines=cpp(repo,bl);line=lines[n-1];name=sym.split('::')[-1].split('.')[-1];pos=line.find(name.encode())
 if pos<0:return None,None,None
 z=tr.root_node.descendant_for_point_range((n-1,pos),(n-1,pos));template=[];a='';full=''
 while z and z.start_point.row<=n-1 and z.end_point.row>=n-1:
  if z.type in ('template_function','template_type','template_method') and not template:
   nm=z.child_by_field_name('name');xx=z.child_by_field_name('arguments')
   if nm and xx and tx(nm)==name:template=[tx(q) for q in xx.named_children]
  if z.type=='call_expression':
   f=z.child_by_field_name('function');args=z.child_by_field_name('arguments')
   if f and args and re.search(r'(?<!\w)'+re.escape(name)+r'(?:<|\b)',tx(f)):
    a=[tx(q) for q in args.named_children if q.type!='comment'];full=tx(f);break
  z=z.parent
 return template,a,full
def run():
 pend={r['member']for _,r in rows('r15_b_reconciliation.tsv.gz')if r['state']=='需继续判读'};lic={(r['repo'],r['path']):r['license']for _,r in rows('r11_a_source_files.tsv.gz')};files=defaultdict(list);out={};shelf=defaultdict(dict)
 for _,r in rows('r15_b_members.tsv.gz'):
  i=r['member'];repo=r['repo'];p=r['path'];n=r['line'];k=r['kind'];v=r['normalized']
  if i not in pend or k not in ('C++ 调用的实参','模板选取/显式参数') or not n.isdigit() or not valid_license(lic.get((repo,p),'')):continue
  files[r['blob'],p].append((i,repo,int(n),k,r['op'],v))
 for (bl,p),rs in files.items():
  repo=rs[0][1];ls=source(repo,bl)
  for i,ri,n,k,op,v in rs:
   actual=ls[n-1].strip();nm=op.split('.')[-1].split('::')[-1];abi=extra.get(nm) or rule(nm)
   if re.search('/prs/|injection|jailbreak|exploit',p,re.I) or hostpat.fullmatch(op) or hostpat.fullmatch(nm):
    out[i]=('排除：原处为宿主 socket/链表/日志/异常或通用模板与测试脚手，此抽取项无单独 GPU 合同','');continue
   if nm in ('_CCCL_ASSERT','ASSERT_EQUAL','EXPECT_DEATH','ASSERT_ALMOST_EQUAL','DG_HOST_ASSERT','NCCLCHECK','CHECK_CUDA','NVBENCH_BENCH_TYPES','CUDACHECK','NCCL_PARAM','CUTE_INVALID_CONTROL_PATH'):
    abi=abi or ('要求该路径以预期失败退出，并比较测试设定的失败形式' if nm=='EXPECT_DEATH' else '该宏在当前配置下检查传入条件/状态，错误处理仍按本版定义')
   if not abi and nm in ('make_gemm_interleaved_layouts','make_gemm_real_canonical_layouts','make_block_scaled_gemm'):abi='为参考 GEMM 的 manifest 注册这个类型与布局组合，登记不等于实际设备发射'
   if not abi:continue
   temp,ar,fn=astcall(ri,bl,n,nm)
   if temp is None:continue
   if k.startswith('模板') and not temp:
    s=compile_fixture(ls,n,nm)
    if s and len(s)<160:temp=[s]
   if not ar and not temp:
    old=cpp_call(ls,n,nm)
    if old is not None:ar,tt=old;temp=[tt] if tt else temp
   if not temp and not ar and not fn:continue
   if any(len(s)>190 for s in (*(ar or []),*(temp or []))):continue
   if k.startswith('模板') and not temp:continue
   aa='；'.join(filter(None,[('模板选择 '+', '.join(code(s)for s in temp)) if temp else '',('实参 '+', '.join(code(s)for s in ar)) if ar and k.startswith('C++') else '']))
   if not aa and not (fn and ar==[]):continue
   scope,_=enclosing(ri,bl,n);scope=scope if len(scope)<125 else ''
   msg=abi+'。'+(aa+'。' if aa else '无显式数据实参。');library=ri.split('/')[-1].lower();stack='cute-cpp' if p.startswith('include/cute/') else 'cuda-cpp';key=(nm,scope,msg,bl,p,n);shelf[stack,library].setdefault(key,[]).append((i,ri))
 for (stack,lib),group in shelf.items():
  par=CUTEOPS+'#atom' if stack=='cute-cpp' else KERN+'#libraries'
  for j,batch in enumerate(chunks(sorted(group.items()),105),1):
   pg='programming/'+stack+'/'+(slug(lib) or 'aka')+'-api-call-contracts'+('-'+str(j) if len(group)>105 else '')+'.md';o=[]
   for (name,sc,msg,bl,p,n),items in batch:
    sid='api-'+sh(name+sc+bl+p+str(n)+msg)[:13];o.append(region(pg,sid)+' **'+code(name)+'**'+('（'+code(sc)+'）' if sc else '')+'。'+msg+' [实际使用处]('+url(items[0][1],p,n)+')')
    for i,ri in items:out[i]=('已写：该库具体调用的模板/实际操作数与作用',pg+'#'+sid)
   page(pg,lib+' · 按真实参数检查库调用'+('（'+str(j)+'）'if len(group)>105 else ''),'在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。','\n\n'.join(o),par);sub(par,link(par,pg,real_title(pg))+'。')
 dump('r15_b_cpp_sites.tsv.gz','member disposition primary',([i,*v]for i,v in sorted(out.items(),key=lambda z:int(z[0]))))
if __name__=='__main__':run()
