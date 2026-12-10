# E60003　tile、thread 切片与 copy atom

local_tile 用 CTA 坐标切子张量；TiledCopy 再把 tile 的源/目的按 thread 与 value 的映射分区。partition_S 与 partition_D 只是选择当前参与者看见的视图。只有实际 copy 的 atom 才产生 load/store，还必须满足地址空间、自然对齐、每条指令要求的线程集合及尾块谓词。

适用条件为 CuTe C++，固定 CTA/lane 布局，合法地址、对齐、predicate、copy atom 参与集合。

<a id="contract"></a>

## 输入和验证

把每个源元素填成其逻辑坐标，沿一个 warp 的 thread_id 列出源与目的的全部物理偏移。两个分片即使 size 相等也可能错置行列；以独一无二的坐标值检查经过 copy 后的目的，能比全常数更早发现问题。

查看打印时可从线性 tid、片内元素数和显示行宽还原采样点。[片内索引 0、8 与 128 B 显示行](E60002-tensor-layout-span-and-stride.md#legacy-capacity-and-print)

<a id="cpp-mma-fragment"></a>

## 创建 fragment 和建立现有数据的视图有何区别

按线程的 MMA 分区选 A、B、C 的片段或建立匹配的存储。构造 fragment 后，操作数仍要由实际 load/copy 填入；累加器的初值也要单独建立。

<a id="detail-3"></a>

需要 FP32 累加时先取 C 分区及其累加类型，再置零并逐 K tile 累加；重建未初始化的 fragment 会破坏已得结果。

<a id="detail-4"></a>

同一 C++ 表达式在不同算法中的 mode 语义可能不同，因此下面各节均限定在具体 SM90 collective、warp iterator 或 `cooperative_copy` 下按 producer/consumer 两个视图核对。

<a id="matching-mnk"></a>

## 在 Hopper 的分区断言中，哪两轴必须等长

SS 主循环的 warpgroup MMA 分区将 A 写为 `(MMA, MMA_M, MMA_K, PIPE)`，B 写为 `(MMA, MMA_N, MMA_K, PIPE)`：累加器的 M 对 A 的第 1 轴，N 对 B 的第 1 轴，两侧第 2 轴同为规约维 K。A/B 逻辑元素总数相等并不保证逐轴匹配——例如把 A 的 M 分片减半同时把 K 翻倍，元素总数不变，但累加器 M 与 B 侧 K 两项断言都会失败。RS 路径另需把 A 从 shared 重切为寄存器输入，并核对 source/destination 对应的 `CPY_M` 与 `CPY_K`。

<a id="pipe"></a>

## 两个张量的 PIPE 一样大就能安全重用 stage 吗

不能单凭 shape 相等判定。A/B 分片第 3 轴（`PIPE`）必须等长，因为 consumer 用同一个 `read_stage` 读取两侧数据，且 policy 的 stage 数须与未分区 shared view 一致；但能否安全复用槽位，仍取决于 producer 写入前是否等到了空槽、consumer 读取前是否等到了当前 phase 的满屏障并在用完后 release。改变流水深度还会同步改变索引模数、shared 占用与驻留。[SM90 array SS 特化的 stage 检查](../cuda-cpp/E50017-cutlass-kernel-registration-and-targets.md#sm90-ss-pipe)

<a id="iterator"></a>

## 为什么把 C 当作 multiplicand 或把 OpDelta 改成 2 会失败

warp 级 `MmaTensorOpMultiplicandTileIterator` 中，`kOperand` 只面向乘数 A/B，C 的累加布局须改用 accumulator 访问器。以 32-lane、64 位 congruous 特化为例，K 分区与 LDSM 基本 tile 决定连续/跨步维必须整分，且源码要求 `kOpDelta == 1`（单位为 MMA operation 间隔）。要切换输入 tile 应通过原 iterator 支持的 tile offset，不能改 `OpDelta=2` 应付坐标偏差。

<a id="cooperative-copy"></a>

## 合作搬运能顺便做类型转换吗

不能。该版 `cooperative_copy` 要求源与目的 `value_type` 完全相同，且两个 engine 分别位于 global 或 shared。即使同为 16 位，`half` 与 `BF16` 也不是同一类型，强转指针不会做数值转换；函数随后仅依据两端布局与线程数决定共同向量宽度。需要转换数值类型时，应显式插入转换步骤再安排分片。

<a id="rank-and-space"></a>

## 对二维/三维 GEMM，可以只比较 tensor 的逻辑总大小吗

不能。CuTe 二维寄存器 GEMM 约定 A 为 `(M,K)`、B 为 `(N,K)`、C/D 为 `(M,N)`：例如 `A=(2,3)`、`B=(4,3)`、`C/D=(2,4)` 合法，而把同样 12 个元素的 B 写成 `(3,4)` 会同时破坏 N、K 对应。引入前置 MMA value mode 后形状变为 `A=(V,M,K)`、`B=(V,N,K)`、`C/D=(V,M,N)`，此时 K 在 mode 2，不能沿用二维的 mode 1。此外，头文件对 rmem 与不同存储组合提供独立重载，嵌套 rank-2 shape 的外部 mode 数也不同于元素总数，因此逻辑形状正确不能替代存储空间核对。

<a id="in-flight"></a>

## 异步 MMA 可以积压到所有缓冲都未释放吗

不能。部分 Hopper TMA/GMMA 主循环允许在若干 MMA 尚未完成时提前归还安全 stage，但源码要求 `0 ≤ K_PIPE_MMAS < K_PIPE_MAX`——允许 0 组在飞，不允许积压数等于环形槽总数（例如 `K_PIPE_MAX=3` 时接受 0/1/2、拒绝 3）。具体何时能交回槽位须按 release 对应的 MMA group 与阶段顺序核对，不可将该上限误作总迭代次数。

<a id="operator-tags"></a>

## SM89 FP8 的操作标签在何处被拒绝

该版 SM89 FP8 MMA 头的具名特化要求 `Operator_` 恰为 `OpMultiplyAdd` 或 `OpMultiplyAddFastAccum`；即使元素数量与类型不变，传入自定义标签也会在此谓词处编译失败。存在 `FastAccum` 特化并不保证误差不变或必然更快，精度与耗时须在固定输入下实测核对。

<a id="fallback"></a>

## 为什么错误信息落在一个看似永远为假的模板中

当泛型 `CollectiveBuilder` 未匹配到专用特化而落入 primary 模板时，依赖模板参数的 `false` 断言会被触发，用于暴露不支持的参数组合（不能将该编译期断言解读为具体卡型硬件限制）。排查时依次核对 `ArchTag`、`OpClass`、元素/scale、布局/对齐、MMA tile 与 schedule，定位最先不匹配的一项；注意 conv builder 在 A 类型前多占一位 `conv::Operator`，不能按 GEMM 模板位置套读。

<a id="detail-13"></a>

## A、B、C 做 local_tile 时如何保留归约 mode

例中 A(M,K)、B(N,K)、C(M,N)，在 CTA 的 (M,N,K) tile 中以 Step 投影各自轴，令 _ 保留 K 的 tile 序号；local_tile 组合分块和切片。静态 shared 缓冲按 cosize_v<Layout> 个元素申请，带 padding 时要比逻辑 size 多。K 的一次迭代与物理 stage 缓冲不是同一计数。

<a id="detail-14"></a>

## 复制的线程布局为什么可以和计算不同

用 tA 对 GMEM A 和 SMEM A 作一致拷贝分片；用 tC 按 M 及 N 分别对 sA、sB 投影，C 用两轴，寄存器 accumulator 按其输出视图建。TiledMMA 的 get_slice(threadIdx.x) 改由 atom 的 A/B/C 布局支配。主循环按 k_tile 取对应输入；跨线程 shared 交接需匹配同步。

<a id="detail-15"></a>

## Split-K 与 sliced-K 哪个需要跨 CTA 合并

Split-K 将同一输出的 K 域交给不同 CTA，结果需 workspace/reduction 或实际采取的串行规约；sliced-K 在同一 CTA 用多个 warp，再块内归并。rasterization 改输出 tile 的遍历以影响 L2 复用。epilogue 把 accumulator 的布局变成合并写回，可能经 shared 交换并执行 scale、ReLU 等，不能对尚未归并的 split 重复做非线性激活。例 M=N=128、K=4096，16 份各归约 K=256，需要合并 16 个 128×128 的部分和。

<a id="detail-16"></a>

## Hopper cooperative、ping-pong 与 multimodal GEMM 如何区分

producer 等空槽后提交 TMA，consumer 等满槽、执行 MMA，在安全点归还。cooperative 的消费者可沿 M 分同一输出，ping-pong 让两组交替处理不同输出，把一组 epilogue 与另一组计算重叠。GETT 把 M 或 N 等映为嵌套 shape/stride 与 multimodal tiler，只有原算法按 mode 泛化且访问对齐满足时才可沿用 kernel。

<a id="cpp-partition-view"></a>

## 对同一个 CTA 怎样得到 A/B/C 各自的工作视图

先用 `tile_to_shape` 将 atom 布局铺到目标 shape，再用 `local_tile` 按 tiler 与 tile 坐标切出子域，随后按 copy 或 MMA 各自的 TV layout 做线程分片，并在原问题域内校验边界。

<a id="detail-18"></a>
<a id="detail-19"></a>

例如按 128 元素分块处理长度 129 时，tile 1 的线程分片仍占满整块，但仅逻辑位置 128 有效。核对视图时始终按“布局 → tile 坐标 → 线程/值映射 → 实际执行操作”四步排查，更改局部 view 变量名不会改变上述合同。

<a id="divide"></a>

## local_tile 与按线程 partition 的输入坐标有何区别

将 `M×N` 张量按 `TM×TN` 分块时，tile 坐标 `(bm,bn)` 与 tile 内坐标 `(u,v)` 合成原逻辑坐标 `(bm·TM+u, bn·TN+v)`。`logical_divide` 在各 mode 内拆分出 tile 内/外两层；`zipped_divide` 把所有内 mode 与外 mode 分别打包，便于直接对接 thread mapping 与 CTA scheduler；`flat_divide`/`tiled_divide` 则对应不同的 mode 展开与分组方式（不可只比元素总数）。`local_tile` 按 tile 坐标与 `Step` 投影选出当前 tile，可保留通配维遍历 K；不满的末块仍沿用整块形状，读/写前须按原逻辑边界做谓词。

<a id="detail-21"></a>

例如 `M=5`、`TM=4` 时，第 2 个 M tile 的 `u=0` 对应原第 4 行，`u=1` 对应第 5 行（已越界）；将 tile 数向上取整只覆盖调度，不能让越界访问合法。[7 个 FP32 的对齐向量与 3 个尾项](../cuda-cpp/E50013-aligned-vector-io-and-tails.md#contract)

<a id="roles"></a>

## 同一个 tensor 怎样按 copy 或 MMA 分给各 lane

`TiledCopy` 线程切片对源用 `partition_S`、对目的用 `partition_D`（两侧 value mode 须与同一 atom 相容）；`TiledMMA` 用 `partition_A/B/C` 匹配乘数与累加器（通常 A 为 `M×K`、B 为 `N×K`、C 为 `M×N`）；`local_partition` 按 tile 线程映射与当前线程坐标选 view。它们只建立视图分工，不触发计算或搬运；局部变量名本身无约束力，须以实际调用的 partition 为准。[KDA 中名为 A_tiled_copy 的 B 分片](../cute-dsl/E70002-layout-transforms-and-storage.md#kda-retiling)

<a id="predicate"></a>

## 边缘谓词应该比较线性线程号还是逻辑坐标

必须比较逻辑坐标。用 `make_identity_tensor` 为每个元素携带原始逻辑坐标，并按与输出相同的线程/值布局做 `partition_D`，将所得坐标与原问题边界比较后再传给 `copy_if` 或 `pred`。当视图带 padding、swizzle 或重排时，单靠 lane id 或线性线程号无法判定地址是否越界；具体 atom 的谓词 profile 还须去掉其单次消费的 V 分量。[Hadamard 目的分区中屏蔽末列](../cute-dsl/E70003-async-copy-and-pipeline-completion.md#predicated-tail)

常用原语备注：

<a id="detail-24"></a>
- **`local_tile`**：按 `tiler`、坐标及可选 `Step` 选中子 tile，参与者与完成协议由后续实际消费路径决定。

<a id="detail-25"></a>
- **`make_layout`**：传 `shape` + 显式 `stride` 直接确定映射，仅传 `shape` 则按该重载生成紧致步序；传入多个 `Layout` 时构成层级 layout，须先按实参类型核对重载。

<a id="predicates"></a>

## 具名实现的准入与分支

在 [按操作名查准入与选择条件](E60003-predicates.tsv) 中先匹配 operation，再在该实现分支代入 condition。“满足时拒绝”列出触发异常的表达式；“入口要求”需为真；“真 / 假的类型”的 outcome 依次给两种选择。implementation 有值时给出声明该选择的实现。空单元格表示此表只给出了接口或字段和局部条件。同名函数的外层分支条件仍需同时满足，这些记录描述静态接口。

<a id="type-selections"></a>

## Stripmined copy 的每线程迭代数

给定连续/跨距维、线程数和每次访问元素数，计算每线程要访问几个向量。 [查看完整定义与用例（CUTLASS e8ecfad7）](E60003-type-selections.tsv)

## 相关条目

[CuTe 逻辑坐标与地址跨度](E60002-tensor-layout-span-and-stride.md) · [CuTe 流水资源的生产、提交与等待](E60008-pipeline-storage-and-wait.md)
