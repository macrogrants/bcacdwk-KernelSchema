# CuTe C++

[编程目录](../README.md) › [cute-cpp](README.md)

查 C++ 侧 CUTLASS/CuTe 模板的布局、指令原子、流水与测试约定（Python JIT 接口另见 [cute-dsl](../cute-dsl/README.md)）。按问题所在层次选下表四组条目；同号 `*-predicates.tsv` 按操作名查编译/运行准入与类型分支，`*-type-selections.tsv` 按完整 atom 或特化名查参数与布局定义。

[地址、scale 与操作数布局](#layout) · [MMA、GMMA、TMEM 与稀疏元数据](#atoms) · [流水、collective 与 epilogue](#collectives) · [卷积、GEMM 测试与 FMHA](#kernels)

<a id="layout"></a>

## 地址、scale 与操作数布局

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E60001 例 89 的 SFA/SFB 需要多少字节，哪些 K 共用一个地址？](E60001-blockscaled-scale-layout.md) | SM103 硬件 blockscaled（CUTLASS e8ecfad7，K-major，VS16、M128/N256/K64/L1），UE4M3 容量 512/1,024 B。[K=80 的 scale padding、跨 K 原子与 batch stride](E60001-blockscaled-scale-layout.md#scale-padding)。 |
| [E60002 shape=(2,3)、stride=(1,4) 的 view 要留多大空间？](E60002-tensor-layout-span-and-stride.md) | 6 个坐标访问偏移 0、1、4、5、8、9，区分 `size=6` 与 `cosize=10`、广播和空洞。[legacy RowMajor 的容量与 fragment 打印](E60002-tensor-layout-span-and-stride.md#legacy-capacity-and-print)。 |
| [E60002 表 · 布局条件分支](E60002-predicates.tsv) | 12 行。查 `GatedOutputStride`、`ValLayoutMNK` 等布局条件分支与返回类型。 |
| [E60002 表 · 矩阵主序与 GMMA 描述符如何解释坐标](E60002-type-selections.tsv) | 3 行。按二维主序元素地址与 GMMA 线程共享映射检索。 |
| [E60003 从 CTA 切到 thread slice 后，哪一步才触发 load/store？](E60003-thread-partition-and-copy-atoms.md) | 给定 CTA/lane 映射，依次核 `local_tile`、`partition_S/D`、copy atom、对齐与 predicate。 |
| [E60003 表 · copy 分区条件](E60003-predicates.tsv) | 12 行。按 `GmemTiledCopyA` 的 `ClusterShape` 条件查普通 TMA load 或 multicast。 |
| [E60003 表 · Stripmined copy 的每线程迭代数](E60003-type-selections.tsv) | 3 行。给定连续/跨距维、线程数和每次访问元素数，算每线程访问向量数。 |
| [E60007 blockwise GEMM 的 scale 粒度、主序和转置怎样配合？](E60007-blockwise-scale-granularity.md) | 软件 blockwise scale（与 E60001 硬件 blockscaled 分开）：`Gm/Gn/Gk=(64,1,128)`，按 `floor(m/Gm)`、`floor(n/Gn)`、`floor(k/Gk)` 核对 A/B 两侧下标。 |
| [E60007 表 · scale 粒度条件](E60007-predicates.tsv) | 8 行。按 `SwapAB` 或 `ScaleMsPerTile` 查 `InternalStrideA`、`NumSplitsM_Scale` 分支。 |
| [E60010 同一 TensorOp tile 如何排列 A、B 的 shared 地址？](E60010-shared-memory-tensor-swizzles.md) | 按 GMEM 主序、操作数、元素位宽和架构，核对 Congruous、Crosswise、Swizzle 及 producer 映射。 |
| [E60010 表 · shared layout 分支](E60010-predicates.tsv) | 49 行。按 `GmemLayoutAtomOaccum`、`SmemLayoutB` 查随 tile 宽度与主序切换的布局。 |
| [E60010 表 · SM80 的 double A/B 主序怎样决定 shared layout](E60010-type-selections.tsv) | 8 行。同为 TensorOp 的 FP64 kernel，按 A/B 主序匹配完整 `DefaultMmaCore` 特化读 shared 布局。 |
| [E60019 组合或逻辑除法后，一个坐标仍指向哪个地址？](E60019-layout-composition-and-logical-division.md) | 用 `O(I(x))`、`logical_divide`、`tile_to_shape` 核对带洞、广播与不同 stride 的静态 layout。 |
| [E60020 同一 M/K/L 在 A 或 B 上是哪个 stride、每线程几项？](E60020-mma-operand-layout-and-access-width.md) | 以 `M=3, K=5, L=2` 的 `(5,1,15)` 与 `(1,3,15)` 对照连续轴，再查 `SrcLayout`/`DstLayout`。 |
| [E60020 表 · 操作数与 stride 分支](E60020-predicates.tsv) | 8 行。按卷积维数或 `GmemLayoutA` 指针类型查 `LayoutA`、`StrideA`。 |
| [E60020 表 · 怎样从具名 atom 或 builder 读出 A/B 的布局](E60020-type-selections.tsv) | 166 行。按完整 SM80 atom 查 `Shape_MNK`、`ThrID` 与 A/B/C 布局；另列 SM100 1/2 CTA、SM103 ULTRA 及 Hopper 例 67/68 的 mainloop 模板位置。 |

<a id="atoms"></a>

## MMA、GMMA、TMEM 与稀疏元数据

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E60004 一个 warp MMA 的每个 lane 各持有几个 A/B/C/D 寄存器？](E60004-warp-mma-register-fragments.md) | 按 SM70/75/80/89/120 atom 的 shape、dtype 和主序查 `ARegisters` 等数组的槽位数。 |
| [E60004 表 · 具名 MMA 的操作数槽位](E60004-type-selections.tsv) | 36 行。逐行对应 atom 的 A/B/C/D 寄存器声明；`uint64_t` 为 1 个操作数槽，折算 32 位寄存器字计 2 个。 |
| [E60005 SM90a 的 SS、RS 怎样选源、major 和累加片段？](E60005-hopper-gmma-operands.md) | M64 的 128 线程下，SS 读两个 shared 描述符，RS 的 A 用每 lane 4 个 `uint32_t`；按有序类型对查 selector。 |
| [E60005 表 · GMMA 分支](E60005-predicates.tsv) | 76 行。由 `AtomLayoutMNK` 的 schedule 或 `Layout_SW32_Atom` 的主序定位候选类型及实现。 |
| [E60005 表 · SM90 GMMA 的两类 A 操作数映射](E60005-type-selections.tsv) | 5 行。SS 共享描述符在 128 线程上广播，RS 的 A 分片在寄存器中按 lane 与每线程元素索引展开。 |
| [E60006 Blackwell MMA 改用 TS、SS 或双 CTA 后接受哪些 M/N/K？](E60006-blackwell-mma-shapes-and-source.md) | SM100 单 CTA F16/BF16 的 M128/N24 可用 SS，TS 要求 N 为 16 的倍数；分 atom 与 collective 核对。 |
| [E60006 表 · Blackwell MMA 分支](E60006-predicates.tsv) | 26 行。按 `ArrayElementA`、`TmaInternalElementB` 查运行时 dtype 或 TF32 转换条件。 |
| [E60006 表 · Blackwell 的 scale atom 取哪个 M、N 和 VS](E60006-type-selections.tsv) | 50 行。按完整 `MMA_Traits` 名区分 SM100/SM103 与 1/2 CTA；`MMA_ScaleFactor` 是内部 scale 类型，SM103 外层仍为 ULTRA。 |
| [E60009 一次 TMEM load/store 的每 lane 数据要几个寄存器？](E60009-tmem-transfer-register-width.md) | SM100/103 固定 shape 与 repeat `R`：`16dp×256b` 占 `4R` 个 32 位字。[32dp×32b x8 普通与 pack 各跨多少列](E60009-tmem-transfer-register-width.md#x8-plain-packed)。 |
| [E60009 表 · TMEM 的 STORE 从哪个 LOAD 取得参考布局](E60009-type-selections.tsv) | 74 行。按 STORE 或 LOAD 全名检索寄存器侧与 TMEM 侧的 `(thread,bit)` 位布局；`_16b` 变体另按 `ValID` 解释打包。 |
| [E60014 稀疏 MMA 的 packed metadata 如何还原 TMEM 地址与 id2？](E60014-sparse-mma-metadata-and-stride.md) | SM100 `sparse_args` 的 `uint32_t` 最低位编码 `id2`；SM120 的 `tA`/`tE` 另按寄存器数组核对。 |
| [E60014 表 · 稀疏 MMA 分支](E60014-predicates.tsv) | 32 行。按 `TensorAAlignmentM` 的主序与窄类型条件查对齐表达式。 |
| [E60014 表 · 稀疏 MMA 如何解释元数据和 scale](E60014-type-selections.tsv) | 64 行。A 与 E 分属稀疏值与索引元数据；按完整 sparse atom 查 `ValTypeA`、`ValTypeE`、`FrgTypeE` 与 scale 类型，1/2 CTA 各自独立。 |

<a id="collectives"></a>

## 流水、collective 与 epilogue

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E60008 TMA、cp.async 或 warpgroup 何时可复用 shared stage？](E60008-pipeline-storage-and-wait.md) | SM80/90/100 按 producer/consumer、stage、phase 与完成协议分查。[SM103 例 89 的 4/7、6/7 级与手工指定的编译反例](E60008-pipeline-storage-and-wait.md#stages)。 |
| [E60008 表 · 流水完成方式](E60008-predicates.tsv) | 7 行。按 `USE_TMA_LOAD_KV` 或 `kStages` 查 `MainloopPipeline` 与 MMA pipeline 类型。 |
| [E60008 表 · 例 77 的 Q/K/V 各占多少流水级](E60008-type-selections.tsv) | 8 行。按 mainloop 类匹配普通前向、MLA 与生成 kernel，再代入元素字节数或 tile 的 N 算级数。 |
| [E60008 表 · SM103 的 AB、SF 级数和期望事务字节](E60008-sm103-stage-budgets.tsv) | 例 89 的 1SM/2SM 两种 tile，分列每 CTA 字节、余量、barrier 事务字节与最终 stage 数。 |
| [E60011 epilogue 如何由累加类型、旧 C 和输出 D 决定存储宽度？](E60011-epilogue-vector-width-and-types.md) | `LinearCombination` 的 `α·acc+β·C` 在 compute 类型求值；对照 `ElementOutput` 与 `kElementsPerAccess`。 |
| [E60011 表 · epilogue 类型分支](E60011-predicates.tsv) | 27 行。按 `LayoutSFD` 或 `Element` 条件找 scale factor 布局与输出类型。 |
| [E60011 表 · OutputTileOptimalThreadMap 的 shape、count 与访问参数](E60011-type-selections.tsv) | 9 行。依次列 `Shape_`、`Count_`、线程数、每线程每次访问元素数与元素位数。 |
| [E60012 给定 tile 和对齐，CollectiveBuilder 会选哪个 mainloop？](E60012-collective-mainloop-selection.md) | 按 `ArchTag`、`OperatorClass`、M/N/K tile、cluster、stage 预算与 epilogue schedule 定位。 |
| [E60012 表 · mainloop 与 schedule 分支](E60012-predicates.tsv) | 31 行。查 `Use_TMA_Q` 切换的 barrier，或 FP8 输入触发 ping-pong schedule 的条件。 |
| [E60012 表 · DefaultGemmConfiguration 的三级 tile](E60012-type-selections.tsv) | 29 行。按算子类、架构与 A/B/C/累加元素匹配特化；SM80 `int32` 累加需继续区分符号与位宽。 |
| [E60013 布局无法整除或 PIPE 数不同时，哪层 static_assert 先失败？](E60013-compile-time-layout-predicates.md) | 用 A/B `PIPE=3/2`、`policy=2` 的实例核对 layout、shape 与输入类型的首个失败谓词。 |
| [E60017 Kernel::Arguments 或 DispatchPolicy 最终关联哪个特化？](E60017-cutlass-traits-and-specializations.md) | 从 target、kernel 与 operand traits 向下展开 `UnderlyingProblemShape` 及实际关联类型。 |
| [E60017 表 · 如何按记录头解码 CUTLASS 同步日志](E60017-type-selections.tsv) | 6 行。启用 `CUTLASS_ENABLE_SYNCLOG` 后，按 header 识别事件，length 按 `uint32_t` 字计；`warpgroup_wait` 比 `arrive` 多 1 字。 |
| [E60021 epilogue builder 哪一分支写 Aux，哪一分支写激活后的 D？](E60021-epilogue-builder-and-fusion.md) | 按 aux/bias 广播与回调顺序区分输出。[SM90：EpilogueScheduleAuto、row-major 与报错 C/D Should meet TMA alignment requirement](E60021-epilogue-builder-and-fusion.md#sm90-epilogue-schedule)。 |
| [E60021 表 · epilogue 融合分支](E60021-predicates.tsv) | 11 行。按 `FuseQuantization` 或 1SM/2SM schedule 条件查 `CollectiveEpilogue`。 |

<a id="kernels"></a>

## 卷积、GEMM 测试与 FMHA

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E60015 隐式 GEMM 卷积的 fprop、dgrad、wgrad 如何还原输入坐标？](E60015-convolution-iterator-contracts.md) | 给定 N/P/Q/K、padding、stride、dilation 与 layout，按卷积方向核对边界与归约。 |
| [E60016 GEMM 的 warp、threadblock、device testbed 各校验哪些输出？](E60016-gemm-test-shapes-and-fixtures.md) | 按 tile、初值、split-K、epilogue 与 reference 界定检查范围。[SM103 grouped 的三组 M/N/K 及 host 形状](E60016-gemm-test-shapes-and-fixtures.md#grouped-inputs) · [2SM 每 CTA tile 与 void-C 的三类 beta 负例](E60016-gemm-test-shapes-and-fixtures.md#grouped-void-c)。 |
| [E60018 Blackwell FMHA 的 context、generation 与 backward 接受什么头维？](E60018-blackwell-fmha-forward-and-backward.md) | CUTLASS 例 77：4.1.0 的 `fmha_gen` 单列 `head_dim=128`，context M256/N128 与 generation M128 分查。[Hopper dense 两个 warpgroup 的 TMA 发起者](E60018-blackwell-fmha-forward-and-backward.md#flashmla-dense-consumers)。 |
| [E60018 表 · FMHA scheduler 与变长形状](E60018-predicates.tsv) | 9 行。按 `kKernelType` 或 `kIsMla` 查 `Kernel`、`ProblemShapeVarlen` 的条件类型。 |
| [E60018 表 · 例 77 的 warp 分工如何计数](E60018-type-selections.tsv) | 8 行。按 forward generation schedule 或 backward kernel 查各角色 warp 数与总数，并换算 barrier 线程计数。 |
