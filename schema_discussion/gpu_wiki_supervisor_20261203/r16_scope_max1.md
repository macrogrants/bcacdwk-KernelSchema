# R16 独立范围评审一 · 编译期类型、断言与生成用例

**接受现有四类和五栈，继续全量清洗。** R17 可按能回答的技术问题合并重复位置。每次合并都要能指出固定源码中的输入、消费者、条件和结果。确认丢掉某个差异会使读者选错类型、输入、架构、编译参数、同步位置或测量结论时，应当补正文。有用的版本差异可放在同一小节中。原件的每个位置继续入账，C++ 单位测试的每个局部类型、API 重载、测试矩阵的每个组合无需各占一个读者段落。

在本次核到的 R16 全账，805,644 个 H1 成员中有 285,649 个未判。锁版源码足以写出下文这些新答案，应从未判中提起相应写作任务。全数里模板类型选择 108,146、编译断言 24,689、C++ 实参合同 21,531、DSL 分片/同步调用 18,233、CuTe C++ 分区/搬运 10,620。旧区间的 10,029 与字段的 364 各作自己的账。这里读的是 R16 物理表的实际成员，期间作者调整了来源地址和任务分组，按物理表而非早期正文快照复核。[R16 全量余额](r16_b_balance.tsv) · [本评实核汇总](r16_scope_max1_checks.tsv)

本评给出 17 项逐问题裁决、76 处固定源引用，涉及 9 个有未判成员的父槽。11,438 个所选原成员逐个从 R3 TSV 的**物理起始行**核到相同 blob、原路径、源起止行，再接回 R16。另有 4,258 条精确 R15→R11 关系，可还原为 1,192 个不同 R11 原选题，同父槽、同 blob、同路径、同源行。只有经过其余义务检查后的具体问题才能据此调整投影。这些数字既不互加，也不代表本评已将 11,438 个成员正式结案。[逐项答案、最短用例与拟落点](r16_scope_max1_facts.tsv) · [固定来源](r16_scope_max1_fact_origins.tsv) · [逐成员判据](r16_scope_max1_members.tsv.gz) · [R11 精确回查](r16_scope_max1_R11.tsv.gz)

## CUTLASS 卷积 · 哪些标量别名对答案真的有影响

从 R16 的 4 个实际源槽复读 161 个有待判成员的测试文件位置、972 个测试体，覆盖该批 8,820 个待判原位置。把每个 `EXPECT_TRUE(TestAllConv<…>(…))` 当作根，读取实际模板实参，逆向跟踪到局部类型。闭合语法的 968 个测试保留了完整 guard、主循环 A/B/layout/alignment、accumulator、epilogue 输入输出、tile、cluster、stage、schedule、fusion 和实际驱动参数。另外 4 个测试在 e8/f3 的两种用例中恰有一对相邻且 token 完全相同的 `ProblemShape` 声明。独立复放 C++17 的局部重声明，然后只消去重复声明并重新走整个消费链，4/4 恢复完整配置。由此 972/972 个测试体都可还原为实际输入；相应 52 个物理成员仍分别区分重复声明、真正的类型与测试驱动。477 个不同的测试体 token 哈希只描述测试体文本；驱动的版本与编译条件保有单独证据。[首遍逐用例](r16_scope_max1_conv_cases.tsv.gz) · [4 个例外的两处原声明与实参](r16_scope_max1_closed_exceptions.tsv) · [成员针对性修订](r16_scope_max1_member_refinements.tsv) · [首遍判据计数](r16_scope_max1_counts.tsv)

| 材料 | 本评裁决 | 作者可直接采用的内容 |
|---|---|---|
| 308 个 `ElementOut` | 逐一检查整个测试体的有效 token，每个名字恰出现一次，其声明是无副作用的局部标量别名。可列来源角色，原测试输入与消费者义务继续保留。 | SM90 dgrad 虽声明 `ElementOut=float`，epilogue 的 C/D 实参都是 half、各 8 元素对齐。相邻 fprop 才将 float 用于 D，D 对齐 4 元素。可取相同 1×1×1 cluster 核此差别。[Dgrad L107–147](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/dgrad/sm90_conv2d_dgrad_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L107-L147) · [Fprop L58–98](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/fprop/sm90_conv2d_fprop_implicit_gemm_f16_f16_f32_tensorop_f16.cu#L58-L98) |
| 1,384 个构造别名见证 | 主文写清一次 DispatchPolicy→ProblemShape→ConvUniversal→Adapter，下游有新参数的测试依然保留。同一通用 `using` 可以有三个有意义的 op 特化。 | 输入激活 X、滤波 W、正向输出形状 Y。A/B/C 的 shape 与 stride 在 fprop 分配为 X/W/Y，dgrad 为 Y/W/X，wgrad 为 Y/X/W。可写到现有卷积布局题。[实际三分支](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/convnd_problem_shape.hpp#L358-L381) |
| 4,668 个实际进入类型表达式的成员 | 保存有序配置作见证。对每种新读者决策给一个正例和一个最小差异，源用例保留其余组合。2,408 个尚未证明等价的类型门类、测试/运行关系等继续开放。 | SM100 int8 3D fprop 的普通 scalar 例用 (α,β)=(2,1)，默认精确比较。GELU_taylor、GELU、SiLu 三例显式给 ε=0.005，比较器检查 NaN，并以绝对或相对误差中较小者与 ε 比较。runtime ε、融合类型、shape 和验证方法各能改变结果。[读者答案](r16_scope_max1_facts.tsv) |
| 同 blob 的父锁 | 同样的测试体可以登记为同一组调用见证。跨版本的运行与验证结论要再核 driver、引用分支与构建身份。 | f3fde583 与 df18f5e4 的 SM90 dgrad 测试 blob 相同。df18 的 testbed 只有 α、β、ε 参数；e8/f3 的驱动接受 preferred/fallback cluster 并传入 hardware info。e8 的 SM100 测试实际传 (2,4,1)/(2,2,1)。[源表中的 conv-version](r16_scope_max1_fact_origins.tsv) |

现有 `selecting-a-collective#legacy-testbed` 写的是 GEMM，直接指向这个锚会误写卷积的返回行为。卷积驱动的共享内存不足返回 true，can_implement 失败记录失败并返回 false，initialize 失败打印后返回 true，随后才有真正的卷积 launch、同步和验证。默认 SupportStrides 按 op 区分 dgrad。若采用 StreamKScheduler，仅 SplitK 分支另加 2、4 个 splits。建议把这一问与融合比较并入现有验证页，实际选型问题放进现有 collective/conv 入口。[既有 GEMM 说明](../../gpu_wiki/programming/cute-cpp/selecting-a-collective.md#legacy-testbed) · [卷积源码与最短控制](r16_scope_max1_facts.tsv)

## 相同的 SM90 整除断言为何需要两个版本分支

在 15 个实际路径/父槽中分别复读同相对后缀的 `sm90_gmma_builder.inl`。12 处读 scale layout pair，1 处读 schedule 静态成员，2 处没有命中这两种完整特化选择器。不能因末尾 `tile.M % ScaleGranularityM == 0` 相同就推出两版调用者的 ScaleGranularityM 取值方式相同。对两个未命中版本，判断的上界是“这两条固定规则在此文件未识别”。其他特化、其他路径和运行能力仍须独立取证。[逐固定版本与定义行](r16_scope_max1_builder_versions.tsv)

- **e8ecfad7** 从 A/B 的 scale layout 取轴，要求解指针后的布局深度为 2，两端 K 的分组相等，M/N 分组整除对应 tile。E4M3 A/B 各 16 元素对齐，128³ tile、1×2×1 cluster、scale M/N/K=128/1/128、StageCountAutoCarveout<0> 可以实例化。只把 B 的 K 改为 64，锁版原断言拒绝。保持原分组，换成显式 StageCount<3>，该 specialization 的自动 stage 计算重载又会拒绝。现有 SM100 比例与广播说明没有给出这套 SM90 输入合同。[现有页](../../gpu_wiki/programming/cute-cpp/blockwise-scale-granularity.md#broadcast) · [可复跑编译记录](r16_scope_max1_probe.tsv)
- **df18f5e4** 从 schedule 静态值读 M/N；零表示取对应 tile 全轴。对同样的 128³ tile，实编 `KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<0,1>` 得有效 M/N=128/1。e8 的这个历史 schedule 名已经是普通类型别名。建议在同一现有 scale 段分出两个版本的小例，并在 stage 题加一行实际重载限制。[旧版输入源](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1064-L1075) · [旧版 0 的解释](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_gmma_builder.inl#L1118-L1131) · [新版兼容名](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/dispatch_policy.hpp#L128-L138)

## CCCL · 普通 C++ 语义与设备约束的实物对照

H1 锁内这批文件的 CCCL 为 87686768，版本宏 3003002，即 3.3.2。同一批 H1 文件只找到这一个 CCCL 锁。另以本机 CUDA 13.1 随附的 CCCL 3.1.4 为工程对照，在 sm_103a 上对两版各执行四个编译控制。显式版本 static_assert、active/lane 方位的 PTX、相关标签可编译、无关标签与隐式 unsigned 构造被拒绝，8/8 与预期相符。3.1.4 只作 B300 目标的编译对照，不加入 H1 源计数。另表记录两个来源各四个原头的 SHA-256。[两套实取头](r16_scope_max1_cccl_versions.tsv) · [按版本分别编译](r16_scope_max1_cccl_controls.tsv)

| 来源族 | 更改读者答案的事实与可合并范围 |
|---|---|
| 52 个 CTAD 辅助 static_assert | 三个辅助函数中的 predicate 全部进入同一个 unevaluated `decltype` 的推导失败探测。差异轴为容器、迭代器、hash、pred、比较器、allocator；52 行逐个只生成同一种语义的真值见证。为这份测试辅助头登记具体范围和理由即可。保留其 `__host__ __device__` 属性，不冒称它只能在主机上使用。[三个模板及定义](r16_scope_max1_fact_origins.tsv) |
| 96 个浮点类别 static_assert | 四个入口×四种 cv×六个内部类型谓词已穷举；四种 cv 的每一列相等；NV 的具体低精度类型有各自可用性宏，CCCL 自有的是 `__cccl_fp<Fmt>` 包装。把 4 行真值与可用性留作实现来由；出现依赖这些值的 kernel 选择时，再依据其真实消费者写分支。[重建真值表](r16_scope_max1_fp_matrix.tsv) |
| warp/lane_mask | 53 项类型/异常规格中有 4 项直接约束 uint32_t 转入/转出和 value() 返回类型，应先把公开合同写进同一个 lane 小节，再归具体 trait 见证。其余 49 项保留返回类型或异常规格。另有一条只检验 `uint32_t` 自身的断言。原测试发一块 32 线程，使 21–31 退出；在剩余 0–20 同时活跃的测试时点，all_active 为 0x001fffff，lane 20 的 all_greater 为 0xffe00000。二者取交为零。固定头编出 `activemask.b32` 和读取 `%lanemask_lt` 的两条不同操作；隐式 unsigned→mask 会被拒绝。[固定定义、原测试和诊断](r16_scope_max1_fact_origins.tsv) · [编译控制](r16_scope_max1_probe.tsv) |
| 2,232 个 host_vector/device_vector 类型或调用成员 | 378 个可解析为单类型实参、局部具名向量、单个简单构造实参，能登记默认 allocator 的来源。即使是 `T x(n)`，n 的类型、长度或构造语义仍要回调用处。1,851 个保留初始化、泛型/allocator、引用等上下文，3 个构成实际 CUB FindIf 测量方法的证据。此例分配 no_init 后以两次 fill 覆盖完整输入，查询临时字节、分配后才在 state.exec 里用相应 stream 执行 FindIf。nvbench 中登记的 mismatch_point 个读元素与一次 OffsetT 输出是模型量，不作为实测流量。[逐向量成员](r16_scope_max1_vectors.tsv.gz) · [基准第 13–53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L13-L53) |
| Thrust retag | 66 个 `my_tag` 模板选取/实参的选中成员可作为局部拼写见证。真正的输入合同是两个标签中任一方向可隐式转换，包装保留原迭代位置；外层 algorithm 和结果要另判。lower_bound 的本地测试重载写 13，是已选重载的标记。相邻的 `swap_ranges` 用 `cpp::tag` 的测试须编入 OMP 后端，不应按 CUDA 默认用例收录。[实际 gate 与各自重载](r16_scope_max1_fact_origins.tsv) |

## DSL 的零参数调用与旧章真伪

在 FlashInfer 的 58 个 PDL 调用逐个用 AST 核定模块绑定、实参、所在函数和 if/循环分支。其余 45 个保存具体协议的待核责任；本评只给 8 个 norm、5 个 GQA 成员与真实代码可对照的已知入口，其中各方法仍须依本方法的 guard 和调用顺序判断。LayerNorm 的公开入口默认关闭，开启后同时设置 launch 的 use_pdl、消费依赖数据前 wait、输出拷贝后 trigger。GQA reduction 的 trigger 在最终有界 store 之前，其 wait 在发起部分输入的 cp.async 之前。两处都写“signal 同步”会漏掉用户真正需要的顺序。[函数与分支成员](r16_scope_max1_dsl_calls.tsv) · [两个对读例](r16_scope_max1_facts.tsv)

旧章 H528 保留了“Blackwell only”和 `cute.cluster_launch(..., dependency=current_kernel)` 的示意。已发布的历史入口只解释依赖等待。FlashInfer 实际支持函数要求 CUDA 设备且 compute capability 的 major≥9；LayerNorm 与 GQA 各有实际宿主 launch。原卡何时真的运行或节省多少时间留给同工况原件。建议在旧入口链接修订后的 CuTe DSL 段并提示该历史伪例。H528 的 what/when 两字段逐字落在旧第 5 行，implementation.snippet 完整匹配旧第 7–15 行代码块。因此只有一份作者说法。旧第 20、27 行的卡型断言被另一个固定实现具体反证，历史段与迁移字段可以分别签明处置。[历史区间与字段逐项证据](r16_scope_max1_history.tsv) · [已发布历史入口](../../gpu_wiki/programming/cuda-cpp/historical-techniques.md#history-3686476ddd67a0) · [实际支持函数](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L694-L700)

## 提请仲裁通过的材料门禁

1. **以差异产生的结果立题。** 作者填“谁在何条件下做什么→哪个能观察/证明的结果”，至少给一个锁版实际输入。替换一个实参、切换一个 guard 或换父锁，若输出、错误、选型、阶段/完成点、诊断推论或运行证据等级变化，则在同一题分支或单独立题；先列①，读者能在正式段读出该差别后才记“正文”。
2. **定具体等价投影。** 来源角色可以是一个测试用例中的无用别名、只投影到 trait 的断言、推导辅助、局部包装构造、完整主张的实例见证。须有机械可回放的正向包含规则、反向异常规则、源范围、代表项/事实键。对开发者暴露的分支保留输入规格、类型/位宽、索引顺序、内存空间、同步范围、阶段、架构/编译条件、错误/返回、实际消费者及版本；证明其中某维度与眼前命题无关后可省。正例、近邻反例各留一个。无关别名用完整词元和消费者图证明；CTAD 用所有布尔值的封闭 consumer 证明；正则只负责寻找候选。
3. **保留关联义务。** 一个 token 能说明其类型或拼写时，源行上可能还包含选择、分配、同步和消费者。只有它们已另有保存的成员、完整 testcase 或一条显式开放义务，才可将这一项归到②。多成员支撑的 R11 题要等它所有构成与条件核完，去向明确后再随动。代表项仍未判时可以消掉重复物理观察，代表义务要在未判清单中继续暴露。跨父槽的运行报告、启用状态、内容许可始终各自核。
4. **生成物按有限域签收。** 固定生成器或完整原实例，枚举实际所有键，展开全部决定结果的参数与条件，核生成输出和消费的一致关系。相同编译输入与前置/后置条件可共用一个例；每个能翻转结果的维度保留正反控制。公布源族总量、可证明的投影、未命中和解析失败、每个例外的负责人/动作。这里原先无法闭合的 4 个卷积测试有单独的二次判定；2 个未命中接口的 builder 和 1,851 个上下文各异的向量成员仍保留独立判读动作。
5. **两条独立验收。** 全量覆盖从 H1 每文件/目录路由及三条不同的余额回查，任何尚有可读、可消解并可能改变答案的③不能凭抽查签完。没有原始计数、性能测量、适用版本、不明权源或权限的缺口注明确切影响与允许的取得方式。读者验收从实际选型或错误出发，能在一个已发布段内找到适用条件、最短例、结果和来源，再用近邻例检验选择。每个受权限来源沿原授权接口，不借 H1 的处理方式去读取 H2 或改变 H3 的 B300 边界。

以上可沿现有 CUDA C++、CuTe C++、CuTe DSL、PTX、SASS 讨论与索引实施。编译期类型系统、Thrust/CCCL 和 test fixture 都作为这些题的实现来源；Hardware、Microbench、Programming、Profile 的既定四类和目录保持适用。一个查找速度或全局比例阈值都不足以替代上述材料证据。已核目录与例只能证明所示闭合子域。本评未改正式页、未启动 GPU 性能测量，也未给其他 27 万余 H1 位置或其他历史条目作实质裁决。

复跑在本目录用 `python -B r16_scope_max1_select.py` 重建作用域/成员、`python -B r16_scope_max1_facts.py` 核事实与旧块、`python -B r16_scope_max1_exceptions.py` 补核有限语法例外与公开类型合同、`python -B r16_scope_max1_probe.py` 用锁版头实编、`python -B r16_scope_max1_cccl_compare.py` 对照两版 CCCL、`python -B r16_scope_max1_verify.py` 重查 R3 和 R11 的原表物理行。R16 有些来源地址在修订时比 R15 完整，两者原地址不同的候选保留在差异表，本评不靠近似位置认领。[位置差异](r16_scope_max1_coordinate_differences.tsv.gz) · [核验回执](r16_scope_max1_checks.tsv)
