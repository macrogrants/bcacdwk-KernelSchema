"""Authored facts, checked fixed source intervals, and an incorrect historical claim."""
import json
import subprocess
from r03_b_source import LIVE, Objects
from r16_scope_max1_select import *

CUT='reference-projects/cutlass'
DG='reference-projects/DeepGEMM/third-party/cutlass'
EARLY='reference-projects/LeetCUDA/HGEMM/third-party/cutlass'
HIST='ebce3d754c46287d8008352c0a012b12f4f0651c'
HP='gpu-wiki/docs/nvidia/blackwell/kernel-opt/hands-on/programmatic-dependent-launch.md'
GDC='csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/arch/grid_dependency_control.h'
SCALE_EX='examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu'
DF=CONV+'dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu'
FF=CONV+'fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu'
FUS=CONV+'fprop/sm100_conv3d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32_with_fusion.cu'
DYN=CONV+'fprop/sm100_conv2d_fprop_implicit_gemm_s8_s8_s32_tensorop_s32.cu'
TH='thrust/thrust/iterator/detail/retag.h'
LOWER='thrust/testing/binary_search_vector.cu'
FIND='cub/benchmarks/bench/find_if/base.cu'
TROOT='libcudacxx/include/cuda/std/__floating_point/traits.h'
CC='programming/cuda-cpp/'
CP='programming/cute-cpp/'
DSL='programming/cute-dsl/'
facts=[];witnesses=[]
def add(key,state,question,claim,control,limit,where,pointers):
    facts.append((key,state,question,claim,control,limit,where))
    for repo,path,lo,hi,role in pointers:
        b=git_oid(repo,path)
        assert b and hi<=len(source(repo,b).splitlines()),(key,repo,path,lo,hi)
        origin=subprocess.check_output(['git','-C',str(POOL/repo),'remote','get-url','origin'],text=True).strip().rstrip('/').removesuffix('.git')
        witnesses.append((key,repo,locks[repo],path,b,lo,hi,role,origin+'/blob/'+locks[repo]+'/'+path+f'#L{lo}-L{hi}'))

add('conv-types','补既有段','SM90 测试中 ElementOut=float 到底写出什么？',
    '同一 FP16 NHWC 系列，fprop 传给 epilogue 的 C=half、对齐8元素，D=float、对齐4元素。dgrad 把两个槽显式写成 half、各对齐8；块内 ElementOut=float 没有消费者。两例 Acc=half、Compute=float，四个槽须分开。单纯替换 dgrad 的局部标量别名不能改变 D 类型。',
    'e8 的 64×64×64 fprop 首个用例指定 cluster 1×1×1；dgrad 首个指定 2×1×1，第二个指定 1×1×1。用相同 cluster 也可得到上述 C/D 差异。',
    '静态 fixture 被 CUTLASS_ARCH_MMA_SM90_SUPPORTED 保护；正反样本不证明这些输入在某 GPU 上跑过。完整 case 表保留按槽展开的实参。',
    CP+'selecting-a-collective.md#test-name',[(CUT,FF,58,98,'fprop 的真实 consumer、两组 alpha/beta 调用'),(CUT,DF,61,100,'dgrad 本地别名与显式 C/D 槽'),(CUT,DF,107,147,'相同 cluster 控制'),(DG,DF,61,100,'另一锁版同样的调用')])
add('conv-shape','补既有段','相同 ConvProblemShape 别名内 A/B/C 对应哪三个卷积张量？',
    'DispatchPolicy::ConvOp 与 NumSpatialDimensions 进入 ConvProblemShape；该类型把 shape/stride 同步重排。设 X 为输入激活，W 为滤波器，Y 为正向输出形状。fprop 的 A/B/C 为 X/W/Y，dgrad 为 Y/W/X，wgrad 为 Y/X/W。测试体构造 ConvUniversal 后再构造 device adapter。',
    '同样的 X=NHWC、W=KRSC、Y=NPQK，dgrad 的输出形状是 NHWC，wgrad 是 KRSC。用不同 C、K 可看出互换。',
    '这里是 shape/stride 对象和隐式 GEMM 槽，梯度数值含义由所选 op 决定。每个独立的融合、布局或实际线程块 tuple 在 case 表另有坐标。',
    CP+'layout-and-architecture-compatibility.md',[(CUT,PROBLEM,325,330,'输入对象'),(CUT,PROBLEM,358,381,'三个操作重排 shape 与 stride'),(CUT,DF,80,100,'调度策略→problem→kernel→adapter')])
add('conv-execution','补既有段','TestAllConv 返回 true，哪一段真的执行并核 D？',
    '默认 alpha=1、beta=0、epsilon=0；SupportStrides 默认为 ConvOp != kDgrad。run 先比单块可选共享内存与 SharedStorageSize，不足时直接返回 true。can_implement 失败返回 false；initialize 失败会打印并返回 true；之后才发出 conv_op、设备同步并做 reference/cache 对比。使用 StreamKScheduler 时才把 DataParallel/SplitK/StreamK 加入默认 Heuristic，且只给 SplitK 加 splits=2,4。',
    '初始有符号例把 opt-in 上限设想为比所需少 1 字节，控制流会在调用前返回 true。已真正比较 D 且 epsilon=0 时单个不同元素足以失败。',
    '共享内存与整数例是源逻辑控制；独立 GPU 报告决定执行、时长。initialize 分支中的日志自行处理，不可把 GEMMBasic 的 GoogleTest 行为套进卷积。',
    CC+'stream-event-and-validation.md',[(CUT,TESTBED,247,260,'共享内存门限'),(CUT,TESTBED,334,350,'waived 返回值'),(CUT,TESTBED,445,478,'can_implement、initialize、launch、synchronize'),(CUT,TESTBED,593,608,'比较和 GoogleTest'),(CUT,TESTBED,702,754,'默认参数及 scheduler × splits'),(DG,TESTBED,702,754,'定版驱动对照')])
add('conv-fusion','补既有段','哪些 SM100 int8 卷积融合测试允许数值误差？',
    '3D fprop 的 scalar alpha/beta 例以 (2,1) 调用，默认 epsilon=0。GELU_taylor、GELU 和 SiLu 各自有 (2,1,0.005) 的实际调用。非零 epsilon 比较用 abs=|a-r|、rel=abs/(max(|a|,|r|)+1e-5)，NaN 拒绝，min(abs,rel)>epsilon 拒绝；数值判定发生在 testbed 的 compare_reference 路径。',
    '若 reference=100、actual=100.4 且已转换为这两个可表示的比较值，abs=0.4、rel≈0.00398，epsilon=0.005 通过该数值谓词；reference=1、actual=1.01 则拒绝。此例刻意直接演示比较器，实际整数输出有自身量化刻度。',
    '区分融合类型、输入输出和比较器分母。源码的 sizeof 和 kernel 名不能给实测吞吐，也不能证明每次均走 compare_reference。',
    CC+'stream-event-and-validation.md',[(CUT,FUS,51,93,'SM100 构建卫语句、普通 alpha/beta'),(CUT,FUS,285,328,'GELU_taylor 和 epsilon'),(CUT,FUS,332,375,'GELU 与 epsilon'),(CUT,FUS,379,422,'SiLu 与 epsilon'),(CUT,TESTBED,628,657,'实际比较器')])
add('conv-version','补既有段','相同卷积测试体能否跨父锁合并动态 cluster 的结论？',
    'e8 版 TestAllConv 接收 preferred/fallback dim3 并写入 KernelHardwareInfo。df18 版同名驱动只收 alpha/beta/epsilon。df18 与 f3 的同一个 SM90 dgrad 测试源 blob 相同，而其 testbed 不同。可合并该测试体中相同输入拼写，各自驱动能力须保留。',
    'e8 SM100 int8 2D fprop 将 cluster 的 M、N 留动态，K=1；用例传 preferred=(2,4,1)、fallback=(2,2,1)。按 df18 的签名，5 个实参无法绑定；df18 此 SM100 用例文件也未出现在该锁。',
    '只对子仓固定头及单位测试驱动作陈述。动态参数的真机实际选择需独立原件。',
    CP+'selecting-a-collective.md#test-name',[(CUT,DYN,294,336,'动态类型与实际 preferred/fallback'),(CUT,TESTBED,359,365,'写入 hw_info'),(CUT,TESTBED,702,714,'五个参数'),(EARLY,TESTBED,659,669,'旧签名'),(DG,DF,61,100,'老测试 blob'),(EARLY,DF,61,100,'同 blob 而 harness 不同')])
add('scale-layout-pair','补既有段','SM90 Hopper 软件 FP8 blockwise 怎样取两端的 scale 粒度？',
    'e8 的 cooperative/ptr-array、pingpong/ptr-array 指定分支还要满足 A 不走 RMEM。A/B 布局各用一个普通矩阵 layout 和一个 scale layout；两端 scale layout 解指针后 depth=2，K 组长相同；M/N 组长分别整除 tile 的 M/N，另有 FP8 与 TMA 对齐等要求。',
    '在 e8 锁版头，以 E4M3、row-A/column-B、各16元素对齐、tile=128³、cluster=(1,2,1)、A/B 的 K 组长皆128，得 M=128、N=1、K=128。只换 B 的 K=64，nvcc 在 K 相等断言拒绝。',
    'SM90 软件缩放的特化局部合同。诊断中的整除条件须连到粒度来源，作用域、架构与对齐条件保留。',
    CP+'blockwise-scale-granularity.md#broadcast',[(CUT,BUILDER,1064,1108,'选择器、nested layout 和 K 约束'),(CUT,BUILDER,1110,1123,'FP8'),(CUT,BUILDER,1149,1156,'M/N 整除、阶段计算'),(CUT,SCALE_EX,122,159,'完整示例 67 的 layout pair 与 schedule')])
add('scale-schedule-static','同一问题保留旧版分支','df18 的 M 粒度为零是什么意思？',
    'df18 Hopper 软件 block scaling 从 schedule 的 ScaleGranularityM/N 和 ScalePromotionInterval 取值，M 或 N 为零时分别用整个 tile.M 或 tile.N。e8 中旧 schedule 名是非模板类型别名，scale 布局成为实参。',
    'df18 的 KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<0,1>、tile 128³ 真编译得 M=128、N=1。直接按字面把 M=0 放进模型会得到错误的除数。',
    '同为 SM90、同名取模表达式、同尺寸样例，输入的语义来源有所变化。逐父锁清单保留有实际 gate 的成员；两种识别模式未命中另留活口。',
    CP+'blockwise-scale-granularity.md#broadcast',[(EARLY,'include/cutlass/gemm/dispatch_policy.hpp',119,135,'模板默认含义'),(EARLY,BUILDER,1064,1075,'schedule 成员来源'),(EARLY,BUILDER,1118,1131,'0 解成 tile 轴'),(EARLY,SCALE_EX,122,151,'该版例 67'),(CUT,'include/cutlass/gemm/dispatch_policy.hpp',128,138,'新头旧名是 alias')])
add('scale-stage','补既有段','两端 scale 已对齐，还能直接指定 3 个 stage 吗？',
    'e8 的此 SM90 blockwise builder 调 compute_stage_count_with_blockwise_scale，其可见签名接 StageCountAutoCarveout<b>，每 stage 的 A/B payload 和本 tile 两端 scale 占用均入预算，再计 128 B 向上对齐与 pipeline 存储。',
    '其余参数完全相同，StageCountAutoCarveout<0> 可实例化，改 StageCount<3> 就在 stage helper 的实参匹配处编译失败。0 是 carveout bytes，此处不是 stage 数。',
    '适用所引特化；其他 GEMM builder 的固定 stage 通道由各自实现决定。',
    CP+'selecting-a-collective.md#stages',[(CUT,BUILDER,87,106,'stage helper 实参类型与字节公式'),(CUT,BUILDER,1149,1156,'实际调用')])
add('lane-active','补既有段','21 个活跃 lane 时，lane mask 哪些位能用于当前参与者？',
    'CCCL lane_mask::all() 固定32位置一，all_active() 读当前 __activemask()，all_less/all_greater 读相对 lane ID 的特殊寄存器，能包含不活动位。对特定时点取交可限于实际活跃且满足方位的 lane；mask 的 uint32_t 转入转出都需显式。',
    '在原测试规定的 1×32、lane 21–31 已退出、剩余 0–20 同时活跃的时点，all_active=0x001fffff；lane 20 的 all_greater=0xffe00000，两者交为零。另用 nvcc 编出 activemask.b32 与 %lanemask_lt。给 Mask 直接赋 7u 被拒绝，Mask{7u} 才符合构造约束。',
    '活跃集合取自指令执行瞬间。任意分歧代码不能仅从源分支条件推导参与协议；静态 PTX 无动态采样。',
    CC+'launch-and-data-movement.md',[(CCCL,LANE_H,24,64,'CUDA 编译路径、显式转换'),(CCCL,LANE_H,66,113,'常量/活跃/相对集合'),(CCCL,LANE_H,128,149,'相对大于'),(CCCL,LANE,18,38,'21 lanes 与构造测试'),(CCCL,LANE,194,216,'固定和活跃 mask 原断言'),(CCCL,LANE,234,248,'greater 系列'),(CCCL,LANE,269,285,'launch 与提前返回')])
add('lane-api','② 逐谓词限角色','同一个带 lane_mask 路径的所有 static_assert 都描述活跃 lane 吗？',
    '53 条投影到返回类型、noexcept 或可转换性。其中第 34、45、57、58 行见证公开的 uint32_t 转换及值类型合同，先落同一正文；其余 49 条作为 API 形式见证。另有一条在说明 lane_mask 的注释下真正检查 is_nothrow_constructible_v<uint32_t>，并无 lane_mask 实参。运行时取哪一位要看返回实现、实际启动与条件。',
    '该源第 33 行即使保留也无法给出 lane_mask{7u} 的活跃状态或默认值；核构造用定义 39–46 行及本页实编控制。',
    '保留具体 trait、类型、真假和例外坐标，勿给每条 noexcept 开独立条目。',
    CC+'launch-and-data-movement.md',[(CCCL,LANE,21,46,'固定 trait 输入'),(CCCL,LANE,67,86,'同一方法的类型断言与值断言'),(CCCL,LANE_H,38,46,'显式构造')])
add('ctad','② 封闭的通用推导辅助','Container、迭代器和 allocator 的 52 条失败断言是否形成一个 GPU 约束？',
    '该头先用 unevaluated decltype(Instantiated(declval<CtrArgs>()...)) 测 CTAD，退回省略号重载得 true。三个辅助函数逐组合 bad iterator、allocator、hash/pred 或 comparator；52 个具体断言的唯一 consumer 是这个布尔型失败探针。',
    'SequenceContainer 的迭代器对+BadAlloc；UnorderedContainer 的 InitList+size_t+BadHash。每个实例查原测试头，独立 host/device 属性不会把这个类型检查变成一次 GPU 分配或设备测量。',
    '只准入此固定头的 52 个 SFINAEs_away<Container,...> 断言。实现 launch/stream、GPU 存储/原子作用域的其他 CCCL 断言仍逐族判。',
    '来源登记，原测试辅助头',[(CCCL,CTAD,24,37,'失败判定的唯一定义'),(CCCL,CTAD,44,76,'sequence'),(CCCL,CTAD,87,142,'associative'),(CCCL,CTAD,159,301,'unordered')])
add('fp-class','② 内部测试真值表，保留格式分支约束','96 个编译断言为多少种互异的类型分类？',
    '四个测试函数，四种 cv 拼法，每个各断言六个 internal predicates。std、NV、compiler、CCCL internal 四行各有一个对应类别为真；后三类的 ext_fp 为真，四行的 fp 均为真。底层 cv 委托和固定类别定义解释同一行的四组重复。NV FP4/FP6/FP8 等实例受各自 _CCCL_HAS_* 宏约束。',
    '可用宏成立时 __nv_fp4_e2m1 在 NV 扩展类；以 __fp_format::__fp4_nv_e2m1 为格式参数的 cuda::std::__cccl_fp<Fmt> 在 CCCL 的内部类。const 仅保留各自分类。此处的分类不证明 FP4 乘加指令可运行。',
    '仅以分类测试与内部 trait 为来源登记。外部 kernel/调用若靠此条件走不同实现，再给具名消费者写实际分支。',
    '来源登记，四行真值表及源引用',[(CCCL,FP,20,49,'std 行'),(CCCL,FP,52,81,'NVIDIA 行'),(CCCL,FP,84,113,'编译器行'),(CCCL,FP,116,147,'CCCL 行'),(CCCL,FP,150,198,'实际送入的格式与宏'),(CCCL,TROOT,32,107,'定义与 NV 宏'),(CCCL,TROOT,109,127,'编译器分类'),(CCCL,TROOT,128,153,'CCCL 格式包装与六类组合')])
add('thrust-retag','补既有段；相同实参回引','retag 了迭代器，是否发生数据搬运？测试中的 13 从何而来？',
    '固定 Thrust 通过两个 system tag 任一方向可隐式转换的 enable_if，再包装原迭代器或原指针。指向的位置和数据保持原样，改变 tag 用于后续 overload 选择。测试里 lower_bound(my_tag,...) 明写 *output=13，用此 sentinel 验证选中测试重载。',
    'device_ptr<int> 配与 device_execution_policy<Region> 关联的 tag 可编译，换成无关类型 Other 会被拒绝。单个 int 的容器加自定义 tag 被改成13并不能当标准 lower_bound 的查找结果。swap_ranges 的 cpp::tag 是另一个只在 OMP 后端编入的案例。',
    '固定 CCCL/CUDA C++，无需加第六栈。逐重载是否存在、实际调用是否搬运与算法语义分别保留。',
    CC+'launch-and-data-movement.md',[(CCCL,TH,21,32,'双向任一可转换+包装'),(CCCL,TH,48,87,'受约束的 overload 和行为'),(CCCL,'thrust/testing/unittest/special_types.h',164,171,'测试标签实际基类'),(CCCL,LOWER,84,102,'重载写13'),(CCCL,'thrust/testing/swap_ranges.cu',81,98,'OMP 专用例外')])
add('vector-default','单成员只识别容器种类，消费上下文仍需审核','Thrust 的默认容器类型能独立说明哪些事？',
    '本版 host_vector<T> 默认 std::allocator<T>，device_vector<T> 默认 thrust::device_allocator<T>。只有给出一个模板实参、完整原句、同一锁版时能把该类型拼写作为上述两条规则的见证。',
    'device_vector<int> x(1) 以一个元素构造；device_vector<T> x(n, thrust::no_init) 还改变初始化方式，容器间构造和带 allocator 的声明也要按重载读。',
    '泛型 T 的实际类型、计数、构造所用重载、随后哪一算法、真实设备和性能另有证据。逐向量菜单只作审查输入。',
    CC+'launch-and-data-movement.md',[(CCCL,'thrust/thrust/host_vector.h',34,52,'host 默认与类型'),(CCCL,'thrust/thrust/device_vector.h',34,53,'device 默认与类型'),(CCCL,'thrust/thrust/device_vector.h',93,108,'no_init 约束与实现')])
add('vector-findif','补既有段','CUB FindIf 的 no_init 会不会让计时窗口读入未写好的数据？',
    '此基准先建未初始化 device_vector，再用两次 fill 按 mismatch_point 覆盖输入左右半段，给结果分配一个输出位置。空临时指针第一次调用查询字节，随后分配所需空间；state.exec 只包住带 launch.get_stream() 的第二次 FindIf。',
    '8 个元素、若 mismatch_point=6 且 val 非零，则前6个填0，后2个填val。源码向 nvbench 登记的读取量为 mismatch_point 个 T，输出量为一个 OffsetT；实际 DRAM 字节须由同次报告解释。',
    '保留原基准支持的模板类型/轴；合成 8 元素用于说明取值。no_init 构造要求 trivially default-constructible。',
    CC+'stream-event-and-validation.md',[(CCCL,FIND,13,30,'初始化与登记的量'),(CCCL,FIND,32,53,'存储查询/分配/计时窗'),(CCCL,'thrust/thrust/device_vector.h',93,105,'no_init 契约')])
add('dsl-norm','补既有段','FlashInfer LayerNorm 的 PDL 开关实际控制哪三个点？',
    'layernorm_cute 默认 enable_pdl=False，把布尔进编译缓存和 kernel 参数；JIT launch 以 use_pdl=enable_pdl。启用时本 CTA 在依赖数据操作前 wait，写回输出后 launch_dependents；关闭时两个条件都跳过。FlashInfer 的 device_support_pdl 只对 CUDA 且 cc.major≥9 返回真。',
    '同一 LayerNorm 输入比较 enable_pdl=False/True，只有为真才通过源条件到达两指令。SM90、SM100 都可能满足支持函数的返回条件，真实 launch 仍看实际入口配置。',
    '区分库的支持查询、具体 launch 属性与真实执行，所引文件可直接归纳。旧 H528 的单卡声明及占位调用须保留原版本和冲突。',
    DSL+'copy-and-completion.md',[(FLASH,LAYERNORM,101,137,'launch 同变量与 wait'),(FLASH,LAYERNORM,245,256,'先写回后触发'),(FLASH,LAYERNORM,315,336,'公开入口默认与编译键'),(FLASH,'flashinfer/utils.py',694,700,'cc.major 门限'),(FLASH,GDC,54,75,'源仓内公开头区分 trigger 和 wait')])
add('dsl-attention','同 topic 必须保留相反的调用时序','相同两条 DSL 调用，是否每个源都先写最终输出再触发？',
    'GQA 的 reduction_kernel 在作好视图后先做 CTA fence、griddepcontrol_wait，再发起输入的 cp.async；在最终输出 store 之前就发出 launch_dependents。launch_reduction 把 enable_pdl 传给用来提交 kernel 的 use_pdl 属性，此 reduction_kernel 中两个设备调用本身没有 LayerNorm 式的布尔 if。',
    '查同一函数中的 1927–1934 与 1961–1964 行。触发下游已具备发射资格与消费者可安全使用完整的数据，是两个有先后的问题。把 layernorm 的“先 store 后 trigger”套到此函数会给出反向顺序。',
    '只对这条 reduction 路径说时序；其他 decode warps 中的 if 和方法均留在 DSL 成员表。未以源码推断重叠程度。',
    DSL+'copy-and-completion.md',[(FLASH,GQA,1819,1876,'launch_reduction 的属性与 reduction_kernel'),(FLASH,GQA,1916,1948,'视图、wait 和 cp.async'),(FLASH,GQA,1950,1964,'最终 signal 在 guarded store 前')])
dump('facts.tsv','fact disposition reader_question fixed_source_answer minimal_pair_or_example evidence_limit existing_page_or_source_role',facts)
dump('fact_origins.tsv','fact repo fixed_commit path blob first last evidence_role url',witnesses)

old_rows=[r for r in rows('r16_b_old_dispositions.tsv.gz') if r['path']==HP]
o=Objects(LIVE)
h=next(r for r in rows('r13_b_history.tsv.gz') if r['id']=='H528')
s=o.read(HIST+':'+HP);ls=s.splitlines()
hist=[]
roles={12622:'原作者标注来源；保留②',12623:'原章把设备端直接发射作为示意；不能由作者说明证明真实入口',12624:'历史伪调用，逐个回真实入口，并给读者正例和待核界限',12625:'段头，无独立命题',12626:'未给同工况主机或 GPU 时间；原文的消除开销只作作者说法',12627:'未给短 kernel 的同卡比较；保留定性判断的证据等级',12628:'Blackwell-only 与固定来源的 CUDA cc.major>=9 冲突；写可验证门限',12629:'CLC 转介，需独立定位相关页，不计 PDL 事实',12630:'Hopper 无此功能的陈述与固定实现/支持门限冲突',12631:'Triton 引用只是旧出链，原编程栈范围照旧'}
for z in old_rows:
    lo,hi=int(z['start']),int(z['end'])
    line_sig=digest('\n'.join(ls[lo-1:hi]))[:16]
    assert line_sig==z['digest']
    hist.append(('old '+z['r13_line'],HIST,HP,lo,hi,line_sig,z['status'],roles[int(z['r13_line'])],'dsl-norm|dsl-attention'))
j=json.loads(o.read(h['migrated_blob']))
for z in rows('r16_b_payload_dispositions.tsv.gz'):
    if z['history_id']!='H528':continue
    v=j['payload'][z['original_field']]
    sh=digest(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':')))
    if z['field_sha256']!=sh:
        assert isinstance(v,str) and digest(v)==z['field_sha256']
    if isinstance(v,dict):
        snippet=v['snippet'].strip()
        assert snippet in s
        off=s.index(snippet); lo=s.count('\n',0,off)+1; hi=lo+snippet.count('\n')
        w='原 JSON 的 implementation.snippet 逐字回到旧 fenced block；是同一伪例的迁移见证。旧段的冲突必须保留。'
    else:
        lo=hi=next(i for i,t in enumerate(ls,1) if t==v);w='what 和 when 均为原章同一来源标记'
    hist.append(('H528/'+z['original_field'],h['migrated_blob'],HP,lo,hi,z['field_sha256'],z['status'],w,'dsl-norm|dsl-attention'))
dump('history.tsv','axis_item historical_revision_or_record_blob original_path start end digest original_disposition verified_role fact',hist)
o.close()
for obj in pools.values():obj.close()
