# E20003 TCGEN05 MMA 的发射、完成和供数

发起 SM 上的 clock64 与同窗 globaltimer 可同时恢复周期和频率。Moral 的 BF16、深度 256、1000 次迭代下，group 1 的 M128N256 是 129.484203 cyc/UMMA，group 2 的 M256N256 是 130.547387；双 SM 发一条更大的运算，按 SM 折算还须除以 2。

**同形状的逐发等待和末次等待如何比较，双 CTA 应按什么单位折算？**

<a id="operand-supply-by-form"></a>

## N128 的五种供数方式与注意力的第二次 MMA

B300，单 issuer，组内四条 MMA，每组仅一次 commit，不在组尾等待。在 TS 路径维持 A 的 K-major 排列；B 复用走 collector::b0。用每条 MMA 的平均 SMEM 取数字节作横轴，分别量设备周期/MMA。原对照明确的形状轴为 N=128，未逐行披露 kind、M、K。

| 形式 | SMEM B/MMA | cyc/MMA |
| --- | --- | --- |
| SS，A、B 均从 SMEM 取 | 8192 | 64.01 |
| TS，A 已在 TMEM、B 从 SMEM 取 | 4096 | 63.97 |
| ws，每条对 B collector 做 fill | 8192 | 73.98 |
| ws，B 一次 fill 后三次 use | 5120 | 66.49 |
| ws，A 在 TMEM、B 一填三用 | 1024 | 66.47 |

SS 到末行将每条的 SMEM 取数减为 1/8，耗时仍略增；每条 fill 在相同 8192 B 下还多花 9.97 cyc。另一 M64N128K16 的 bank 读数实验用自己的 256 条 MMA 和完成窗。[五形态操作数及 commit 条件](E20003-operand-supply.tsv)

以 QK→softmax→PV 为例，QK 可从 SMEM 取 Q、K，把结果留在 TMEM。softmax warp 读出并计算概率 P，再用 `tcgen05.st` 写入 TMEM，PV 便能直接以 TMEM 中的 P 作 A、以 SMEM 中的 V 作 B。在这段 PV 的依赖图上只计实际发出的指令，另一个 SMEM→TMEM copy 的 72 cyc 不进入该项。约 64 cyc/MMA 只量组内 MMA 节奏；softmax、读回、写 P 和阶段间同步另行计时。

### 用 bank 计数和周期核对两种 N128 实验

在五形态实验中，SS 与已经准备好 A 的 TS 每条 MMA 分别花 64.01 和 63.97 cyc。仅用 8192 B ÷ 126.5 B/cyc ≈ 64.76 cyc 预测 SS，无法解释取数减半后时间几乎相等。同序对照中，一填三用且 A 在 TMEM 的 66.47/64.01 = 1.0384。另一次 N=256 的原报节奏为 127.84 cyc/MMA，形状扫描报 128.16。两个相近数值之间仍有独立测窗。

另一个 M64N128K16、256 条 MMA 的实验直接数 SMEM bank 读。普通形态为 396314 次、39493 cyc，启用 B collector 的形态为 331802 次、45411 cyc。按各自分母算，bank 读少 16.28%，整窗长 14.98%。平均一次 bank 读和每条 MMA 从 SMEM 取得的字节是两个量，源记录未给出把两者一一对应的换算。

<a id="mma-issue"></a>

## 发起间隔、成组等待与完成

一次 commit/wait 包含发起和等待，连续发射并在最后等待时，可用总周期除以 MMA 条数估算热发射节奏。

| 指令与操作数 | 发起和计时边界 | 结果与定位 |
| --- | --- | --- |
| 独立微测 `tcgen05.mma`，BF16，M128N128K16，累加同一 D | 每发 commit + wait，`clock64`。 冷态第一发，NMMA=256 的热态均摊 | **733 cyc**，**334.6 cyc**。 |
| 同形状，连续 256 发 | 批量热循环，只在末尾等一次，整段周期除以 256 | **约 65.5 cyc/mma**。 作者每发按 2×128×128×16 = 524,288 FLOP。 |
| 独立微测 `.kind::f8f6f4`，单 CTA、M128N128K32 | GPU5，1,500 次。 扫 burst 长度 R=1…4，比较相邻两个整窗的周期差 | 每新增一发 **45.53、46.51、45.50 cyc**，源格所报斜率 **45.51 cyc**。 前三项是相邻两个 burst 的差，最后一项为整组拟合值。GPU3/4 上另一次同形状 fresh-write 实验在计时区内不等待，报告 45.8 cyc。 |
| Moral B300 SXM6 AC，BF16 M128N256K16（单 SM）/ M256N256K16（两 SM 一个组） | 每轮 depth=256、commit/wait，1,000 轮。 以发起 SM 计时，双 SM 组还包含 cluster 同步。 三批各 30 个样本，取每组周期/UMMA 的中位再平均 | **129.484203 / 130.547387 cyc/组内一条 UMMA**。 两项均来自 N=256、depth=256 的 `cycles_per_umma`。 |

Moral 在同一研究中还让单/双 SM work unit 铺满 148 SM，以 CUDA event 计全核 TFLOP/s。 该结果对应真实负载，且已有独立 NCU 报告可以定位到一个 kernel。 二者各有时间窗。

单 CTA 小 burst 用相邻两组周期的差估算新增一条 MMA 的时间。Moral 的双 CTA 实验包含 commit/wait 和 cluster 同步，发起 SM 的每组周期、每活跃 SM 的 FLOP/cycle 与全核 event 的 TFLOP/s 须分别折算。CycleScope 的 completion 另取跨 warp 单操作相对基线的增量，扣除用 U=32/64/128 估出的 pipe 部分。[MMA 完成模型与条件](../models/E20102-tensor-completion-latency-by-kind.md#field-status)

| 失败原因、输入与证据边界 |
| --- |
| sm_103a 汇编不支持此 TCGEN i8 kind，编译可接受性 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 mma | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 mma | 四种 MMA、格式和操作数来源、描述符、输出布局、同步及计时。 [NVIDIA B300, sm_103a, CUDA 13.2, nvcc V13.2.51, compute_103a]，[4, 2, 4, 1, 2, 1, 2, 4, 148 SM, 10.3, 13.2] |
| tcgen05 mma | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。 [32, 0x04210490] |
| tcgen05 mma | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。 [64] |
| tcgen05 mma | 章节、表头或代码边界，请沿本页后续来源行读取。 标题中的实验参数在数值/目标字段保留。 [2 CTA] |
| tcgen05 mma | 按 N 分每 CTA 只持一半累加列。 在原先 full-N 用满 TMEM 的配置可由 1 到 2 blocks/SM，仍受其余资源限制。 [1, 2, 2, 2, 1 block/S, 2 blocks/S, 2] |
| tcgen05 mma | 收益需满足每侧 TMEM 容量、双 CTA cluster launch 和 multicast commit（两端 mask3），WS 不支持 group2。 [0x3, 2] |
| tcgen05 mma | 共享 L2 已合并请求时 multicast 不省 DRAM，大 dense 的约 1.2 倍与每 SM 的 L2 读压力约 0.755 及协作执行相关，适用配置另核。 [007, 2, 2, 007, ~1.2, 0.755, 007] |
| tcgen05 mma | sm_103a 的 INT8 TCGEN 被 ptxas 拒，无法提供该形态的本机时延和吞吐。 [sm_103a, sm_120a] |
| tcgen05 mma | collector 四种动作的跨 MMA 差异已有 –084，单次 MMA 不能区分状态生命周期。 |
| tcgen05 mma | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

本类覆盖 tcgen05.mma 和 mma.sync 的每 kind 吞吐、延迟及 MAC/cycle。区分 issue、等待完成和 MAC/SM。供数路径独立标注。

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| cycles_per_umma 129.484203 cyc/UMMA | BF16, group 1, M128N256, depth=256, 1000 iterations，实测 33147956 cycles/17265344 ns，issuing SM 142，readback OK，%clock64 bracketed by %globaltimer, not individual dependent latency / 独立计时窗，该实验的 linear TMA 的 wait 位置仍待核 |
| cycles_per_umma 130.547387 cyc/UMMA | BF16, group 2, M256N256, depth=256, 1000 iterations，实测 33420131 cycles/17407968 ns，issuing SM 142，readback OK，%clock64 bracketed by %globaltimer, not individual dependent latency / 独立计时窗，该实验的 linear TMA 的 wait 位置仍待核 |

[E20029 tcgen05 cp · 助记符、SASS 与时间窗](E20029-tensor-memory-copy-and-shift.md#tcgen05-cp-variants)

<a id="handshake"></a>

## 提交、等待与握手

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| handshake / cluster bar / round trip cyc | 356.46 实测 |
| handshake / mbarrier / round trip cyc | 487 实测 |
| handshake / named bar / round trip cyc | 38 实测 |
| handshake / none / round trip cyc | 0 实测 |
| handshake / tcgen05 wait / round trip cyc | 2 实测 |

<a id="issuer-polling"></a>

## issuer_poll_cost 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| issuer poll cost / cyc per poll | 143 cyc 实测 | — |

<a id="accumulation"></a>

## 累加、写回及依赖关系

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| mma accumulate vs overwrite / cost difference | 0.0 cyc 实测 | — |

<a id="operand-supply"></a>

## A/B 操作数供给

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| mma operand supply / pipe limit is tensor core not smem fetch | true 实测 / pipe_limit_is_tensor_core_not_smem_fetch | 单发起者每组四 MMA 后 commit 一次但不等，改变 A 源或 B 收集器，检验 SMEM 供给是否约束节奏。 |
| 速率 / 带宽 / TMEM / latency cyc | 145 cyc 实测 | workload=[ILP 扫描] |
| 速率 / 带宽 / TMEM / regime | latency_bound 实测 | — |
| 速率 / latency / sass opclass cyc / 数列 / mem tmem | 80.0 未确定 / mem_tmem | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| estimate2 / per mma k / f16 | 16 K-elem/mma 实测，代码/跨架构表 |
| estimate2 / per mma k / fp8 | 32 K-elem/mma 实测，代码/跨架构表 |
| estimate2 / per mma k / nvf4 | 64 K-elem/mma 实测，代码/跨架构表 |
| mma latency by n / 128 | 64 cyc 实测，代码/跨架构表 |
| mma latency by n / 16 | 45 cyc 实测，代码/跨架构表 |
| mma latency by n / 256 | 128 cyc 实测，代码/跨架构表 |
| total tmem per chip kb | 37888 据规格推导 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.collector_buffer` | 作者用 fill/use/lastuse/discard 描述 .ws 路径对 B 操作数的复用，该页未确定片上物理位置和容量。 |
| `gpu.gpc.tpc.sm.tmem` | 作者 TMEM 资源为 512 列、256 KB/SM。 tcgen05.ld 的约 6.56 TB/s 与 TC↔TMEM 的内部读写模型 16/8 TB/s 属不同路径。 M=128 与另一 layout 的 lane permutation 为模型，地址映射仍待读回。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| collector buffer | 作者用 fill/use/lastuse/discard 描述 .ws 路径对 B 操作数的复用，该页未确定片上物理位置和容量。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / collector buffer / 容量 | 无单标量，缺实测 | [SASS] |
| SM / collector buffer / present | true 据规格推导 | [SASS] |
| SM / collector buffer / role | 作者把 collector 描述为缓冲 MMA 源操作数的结构。 是否提高吞吐应查 – 及带 B 复用的具体探针。 未确定 | — |
| SM / subpartition / tensor core / legacy isa on sm103 / mma sync volta warp mma / cyc per mma m16n8k16 bf16 | 11.25 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / M128 N128 | 64.0 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / M128 N16 | 45.5 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / M128 N256 | 128.0 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / M128 N64 | 48.0 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / note | 旧模型给小 N 约 45、N128 约 64、N256 约 128 个周期，并标 N128 吞吐饱和。 与 E1 的 issue 与 pipe、带 commit/wait 的真正依赖实验分别对照后引用，该字段名自身不足以确定测量窗口。 未确定 | — |
| SM / subpartition / tensor core / tcgen05 mma / mma latency cycles 实测 by N / within sm no pipeline | true 实测 | — |
| SM / subpartition / tensor core / tcgen05 mma sp / cyc per mma m128n128 k32logical | 96 实测 | [clock64] |
| SM / TMEM / capacity kb per sm | 256 实测 | — |
| SM / TMEM / memory interface bits | 1024 据规格推导 | — |
| SM / TMEM / optimal tile shape | "64x64" 据规格推导 | — |
| SM / TMEM / subpartitions | 4 据规格推导 | — |
| SM / TMEM / tcgen05 cp s2t / available | true 实测 | — |
| SM / TMEM / tcgen05 cp s2t / bandwidth gbps | 115.6 实测 | — |
| SM / TMEM / tcgen05 cp s2t / cyc per cp | 72 cyc/cp 实测 | timing=[clock64]，dimensions=[128x256, 4KB] |
| SM / TMEM / tcgen05 cp s2t / shape | "128x256b" 实测 | — |

<a id="cta-group-and-clock"></a>

## CTA group 与发起 SM 的时钟

Moral 的 BF16 形状对照中，`umma_2sm` 的一发由两个 SM 完成，发起 SM 记录循环周期 C 和墙钟纳秒 T。 若组内共有 W FLOP，发起 SM 的有效时钟为 **1000 C/T MHz**，每 SM 每周期工作量为 **W/(2C) FLOP/cycle/SM**，每 SM 的热循环吞吐为 **W/(2000 T) TFLOP/s/SM**。 单 SM 组把两个算力公式的资源分母改为 1。 CUDA event 的全 kernel 窗口另列在卡页。

取双 SM、BF16 M256N128K16、depth=16、1,000 轮。 发布包 第 344 行是 sample_index=12，C=1,760,133 cycles，T=916,720 ns，W=16,777,216,000 FLOP。 由这一行得 **1,920.033380 MHz**、9,531.788791 FLOP/cycle/group、18.301353 TFLOP/s/group。 要给这组实验下结论，作者先按 method、N、depth 在三批中各取 30 个样本的中位，再平均三个中位。 第 13 行的三项是 **1,919.988699 MHz**（发起 SM）、**4,765.894396 FLOP/cycle/SM**、**9.150463 TFLOP/s/SM**。 频率的资源分母为 1，后两项的资源分母为 2。 组均值分别由本列原样本得到，直接把两个均值相乘不能复算第三列。

每行 3×30 个样本。 C/T 一栏并排给 cycles、ns 两个统计值，cycle 和秒的吞吐栏依次给整个组／每个活跃 SM。 末尾均摊的 cycles/UMMA=循环周期÷(1,000×depth)。 全表取各列原样本中位再平均，作者发表了发起 SM 时钟、组和单 SM 的每周期工作量、单 SM 每秒吞吐，其余列为本页用原样本复算。 表中为各自窗口的显示精度。

| method | N / depth | C（cycles） / T（ns） | cycles/UMMA | 发起 SM（MHz） | FLOP/cycle（组 / SM） | TFLOP/s（组 / SM） |
| --- | --- | --- | --- | --- | --- | --- |
| umma_1sm | 64 / 4 | 444,062.0 / 231,144.0 | 111.016 | 1,921.149 | 2,361.328 / 2,361.328 | 4.536 / 4.536 |
| umma_2sm | 64 / 4 | 932,134.0 / 485,418.7 | 233.034 | 1,920.268 | 2,249.840 / 1,124.920 | 4.320 / 2.160 |
| umma_1sm | 64 / 16 | 1,127,071.0 / 586,898.7 | 70.442 | 1,920.384 | 3,721.420 / 3,721.420 | 7.147 / 7.147 |
| umma_2sm | 64 / 16 | 1,460,134.0 / 760,437.3 | 91.258 | 1,920.124 | 5,745.095 / 2,872.547 | 11.031 / 5.516 |
| umma_1sm | 64 / 64 | 3,406,048.0 / 1,773,909.3 | 53.219 | 1,920.080 | 4,925.713 / 4,925.713 | 9.458 / 9.458 |
| umma_2sm | 64 / 64 | 3,584,122.0 / 1,866,752.0 | 56.002 | 1,919.978 | 9,361.967 / 4,680.984 | 17.975 / 8.987 |
| umma_1sm | 64 / 256 | 12,622,048.0 / 6,574,090.7 | 49.305 | 1,919.969 | 5,316.797 / 5,316.797 | 10.208 / 10.208 |
| umma_2sm | 64 / 256 | 12,032,122.0 / 6,267,045.3 | 47.000 | 1,919.903 | 11,154.951 / 5,577.475 | 21.416 / 10.708 |
| umma_1sm | 128 / 4 | 601,083.0 / 312,960.0 | 150.271 | 1,920.638 | 3,488.956 / 3,488.956 | 6.701 / 6.701 |
| umma_2sm | 128 / 4 | 987,143.0 / 514,112.0 | 246.786 | 1,920.093 | 4,248.933 / 2,124.466 | 8.158 / 4.079 |
| umma_1sm | 128 / 16 | 1,261,085.0 / 656,736.0 | 78.818 | 1,920.231 | 6,651.897 / 6,651.897 | 12.773 / 12.773 |
| umma_2sm | 128 / 16 | 1,760,133.0 / 916,741.3 | 110.008 | 1,919.989 | 9,531.789 / 4,765.894 | 18.301 / 9.150 |
| umma_1sm | 128 / 64 | 4,369,048.0 / 2,275,520.0 | 68.266 | 1,920.022 | 7,680.033 / 7,680.033 | 14.746 / 14.746 |
| umma_2sm | 128 / 64 | 4,837,123.0 / 2,519,525.3 | 75.580 | 1,919.855 | 13,873.715 / 6,936.857 | 26.636 / 13.318 |
| umma_1sm | 128 / 256 | 16,657,048.0 / 8,675,896.0 | 65.067 | 1,919.923 | 8,057.714 / 8,057.714 | 15.470 / 15.470 |
| umma_2sm | 128 / 256 | 17,125,123.0 / 8,919,978.7 | 66.895 | 1,919.861 | 15,674.951 / 7,837.475 | 30.094 / 15.047 |
| umma_1sm | 256 / 4 | 749,085.0 / 390,058.7 | 187.271 | 1,920.442 | 5,599.236 / 5,599.236 | 10.753 / 10.753 |
| umma_2sm | 256 / 4 | 1,233,134.0 / 642,234.7 | 308.284 | 1,920.068 | 6,802.674 / 3,401.337 | 13.062 / 6.531 |
| umma_1sm | 256 / 16 | 2,393,936.0 / 1,246,794.7 | 149.621 | 1,920.072 | 7,008.214 / 7,008.214 | 13.456 / 13.456 |
| umma_2sm | 256 / 16 | 2,784,154.0 / 1,450,133.3 | 174.010 | 1,919.930 | 12,051.931 / 6,025.966 | 23.139 / 11.569 |
| umma_1sm | 256 / 64 | 8,571,902.0 / 4,464,736.0 | 133.936 | 1,919.912 | 7,828.935 / 7,828.935 | 15.031 / 15.031 |
| umma_2sm | 256 / 64 | 8,940,150.0 / 4,656,853.3 | 139.690 | 1,919.783 | 15,012.917 / 7,506.458 | 28.822 / 14.411 |
| umma_1sm | 256 / 256 | 33,147,956.0 / 17,265,770.7 | 129.484 | 1,919.865 | 8,098.100 / 8,098.100 | 15.547 / 15.547 |
| umma_2sm | 256 / 256 | 33,420,131.0 / 17,408,784.0 | 130.547 | 1,919.728 | 16,064.297 / 8,032.149 | 30.839 / 15.420 |

<a id="tcgen05-mma-variants"></a>

## tcgen05 mma · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.mma` | UTCHMMA | latency (cyc)=334.6 cyc [cyc] / latency (cyc~1mma)=130.5 cyc/mma [2 rows, 129.5-130.5] [cyc/mma] / note=64 cyc/tile [cyc/tile] / resource-contention=1 serialize-ratio [serialize-ratio] / 作者判读 accumulator=F32-only [verdict] |
| `tcgen05.mma.block_scale` | UTCQMMA | throughput=64.2 cyc/tile-mma [3 rows, 64.2-64.4] [cyc/tile-mma] |
| `tcgen05.mma.cta_group::1` | UTCHMMA | throughput=64.4 cyc/tile-mma [4 rows, 64.1-64.4] [cyc/tile-mma] |
| `tcgen05.mma.cta_group::2` | UTCHMMA.2CTA | 作者判读 correctness=pass [verdict] |
| `tcgen05.mma.kind::i8` | UTCIMMA | 作者判读 availability=缺实测 [verdict] |
| `tcgen05.mma.sp` | UTCHMMA | throughput=110.1 cyc/mma [cyc/mma] |
| `tcgen05.mma.ws` | UTCHMMA.WS | throughput=45411 cyc-per-256mma [cyc-per-256mma] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.mma.block_scale` · `UTCQMMA` | 实测 throughput 64.2 cyc/tile-mma [3 rows, 64.2-64.4] cyc/tile-mma | 旁证 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 旁证 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · clock64 · 重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 |
| `tcgen05.mma.cta_group::1` · `UTCHMMA` | 实测 throughput 64.4 cyc/tile-mma [4 rows, 64.1-64.4] cyc/tile-mma | 旁证 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 旁证 · random+host-ref (n_tf32, correction found on re-test) · TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同 · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 · 旁证 · clock64 · FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC · clock64 per-kind, host-ref-verified idesc first · M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma.cta_group::2` · `UTCHMMA.2CTA` | 作者判读 correctness pass | 旁证 · random+host-ref · group2 的 M256N128 随机双 CTA GEMM 输出 16384 项全部正确 · hang reproduction · 双 CTA 都消费时 commit multicast 应选两端，普通 commit 只满足 leader |
| `tcgen05.mma.kind::i8` · `UTCIMMA` | 作者判读 availability 缺实测 | 旁证 · ptxas reject across targets · CUDA13.2 的 sm_103a 与 sm_120a 拒 i8，sm_100a/110a 可生成 UTCIMMA |
| `tcgen05.mma.sp` · `UTCHMMA` | 实测 throughput 110.1 cyc/mma | 旁证 · clock64 (o7_sparse_lat) · 密集 K16 与稀疏逻辑 K32 平均 108.0/110.1 cyc/mma，另组依赖时延稀疏/密集 239/399 |
| `tcgen05.mma.ws` · `UTCHMMA.WS` | 实测 throughput 45411 cyc-per-256mma | 旁证 · ncu counter · M64N128K16、NMMA256，普通 396314 次 bank 读/39493 cyc，WS 331802/45411，减少读却更慢 |
| `tcgen05.mma` · `UTCHMMA` | 实测 latency (cyc) 334.6 cyc，实测 latency (cyc~1mma) 130.5 cyc/mma [2 rows, 129.5-130.5] cyc/mma，实测 note 64 cyc/tile，实测 resource-contention 1 serialize-ratio，作者判读 accumulator F32-only | 旁证 · clock64 dep-chain · 同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 · 旁证 · clock64 · 逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma，只在末尾等待的批量扫量另记，切勿合并 · 旁证 · clock64 cross-kind · 六种精度均约 64.1–64.4 cyc/个 M128N128 FP32 输出 tile，累加写带宽为解释假说 · 旁证 · clock64 span ratio · 两个 warp 向不同 D 发 MMA 相比单 warp 发双量，N64/N256 跨度比 1.02/1.01，表明共享每 SM 的 TC 执行资源 · 旁证 · sweep · 累加类型域为 [4,6)，所试 f16-kind 只有 F32 编码 1 可执行 · sweep · sm_103a f16-kind 的 F16 累加格式被拒，所测合法累加只有 F32 |

<a id="tcgen05-mma"></a>

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口

先选 kind、group、A 的 SS/TS 来源、累加器及稀疏形态。 单发等待测完成，多发只在最后等待可估发射节奏。

<a id="tcgen05-mma-other-windows"></a>

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口 · 另一个原行给出的窗口与结果

| 变体 | 具名字段和原值 | 计时窗口与限制 |
| --- | --- | --- |
| `tcgen05.mma.block_scale` | throughput 64.2 cyc/tile-mma | 族探针旁证：，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma.block_scale` | throughput 64.4 cyc/tile-mma | 族探针旁证：，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma.block_scale` | throughput 64.4 cyc/tile-mma | 族探针旁证：，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限，clock64，重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 |
| `tcgen05.mma.cta_group::1` | throughput 64.4 cyc/tile-mma | 族探针旁证：，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma.cta_group::1` | throughput 64.4 cyc/tile-mma | 族探针旁证：，random+host-ref (n_tf32, correction found on re-test)，TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma.cta_group::1` | throughput 64.1 cyc/tile-mma | 族探针旁证：，clock64，FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC，clock64 per-kind, host-ref-verified idesc first，M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 |
| `tcgen05.mma` | latency 334.6 cyc | 族探针旁证：，clock64 dep-chain，同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 |
| `tcgen05.mma` | latency 130.5 cyc/mma | 族探针旁证：，clock64，逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma，只在末尾等待的批量扫量另记，切勿合并 |
| `tcgen05.mma` | latency 129.5 cyc/mma | 族探针旁证：，clock64，逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma，只在末尾等待的批量扫量另记，切勿合并 |

<a id="tcgen05-mma-assembly-targets"></a>

## tcgen05 MMA 操作数与发射：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `mov.b32 r9, 270532624; tcgen05.mma.cta_group::2.kind::f16 [r1],[r2],b,r9,p;`<br>M256N128, F16 inputs K16, F32 D, idesc 0x10200010 | rc=255 · Instruction 'tcgen05.mma' not supported on .target 'sm_103'；Feature '.cta_group::2' not supported on .target 'sm_103'；Feature '.kind::f16' not supported on .target 'sm_103' | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.2CTA @0x0090；BRA.U.ANY @0x00c0 | rc=0 · PLOP3.LUT @0x0020（选段中 3 次，末 PC 0x00b0）；UMOV @0x0050（选段中 2 次，末 PC 0x0070）；UISETP.NE.U32.AND @0x0060；ELECT @0x0080；UTCHMMA.2CTA @0x0090；BRA.U.ANY @0x00c0 |

<a id="tcgen05-mma-machine-code"></a>

## tcgen05 mma · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| D 在 TMEM，A 可为 SMEM 描述符或 TMEM 地址，B 用 SMEM 描述符，谓词控制覆写/累加 | 编译可接受性、与规格/库对照，vendor lib source + ptxas accept |
| 基本形态的普通 kind 与需 block_scale 的 MX kind 均按 group1/2 区分 | 编译可接受性，ptxas accept/reject |
| 稀疏形态于 B 描述符和 idesc 之间多传 TMEM 元数据 | 编译可接受性，ptxas + runtime |
| WS 限 group1 和所列非 MX kind，必须指定 B 收集器及动作，可给零列掩码 | 编译可接受性，ptxas accept/reject |
| WS 稀疏增加元数据，同样仅 group1 | 编译可接受性，ptxas + runtime |
| CUDA13.2 的 sm_103a 与 sm_120a 拒 i8，sm_100a/110a 可生成 UTCIMMA | 编译可接受性，ptxas reject across targets |
| 块缩放允许普通/稀疏 MMA，WS 形态不接受 | 编译可接受性，ptxas reject |
| F16/BF16/TF32 用 UTCHMMA，FP8 类用 UTCQMMA，原生 FP4 用 UTCOMMA，INT8 另限目标 | SASS 静态检查，cuobjdump -sass |
| WS 和双 CTA 分别在 SASS 有 WS 与 2CTA 编码 | SASS 静态检查，cuobjdump -sass |
| 一个合法 MMA PTX 有一个核心 MMA SASS，外围守卫另算 | SASS 静态检查，cuobjdump -sass |
| 未做选举时编译器可按活动 lane 串行发 MMA，造成重复累加，正确单发用 leader 守卫 | SASS 静态检查，cuobjdump -sass · [32 lanes] |
| 裸 MMA 前后未自动加入通用 fence 或线程屏障，跨线程完成靠显式同步 | SASS 静态检查，cuobjdump -sass · 完成往返 |
| 受测 inline asm 在 O0/O3 的 MMA 机器码相同 | SASS 静态检查，cuobjdump -sass diff |
| sm_103a 上三个版本 ptxas 的 72 条 F16 MMA 代码序列相同 | SASS 静态检查，cuobjdump -sass diff across toolchain versions |
| SS/TS 由 A 操作数是 64 位描述符还是 32 位 TMEM 地址区分，不改 idesc | SASS 静态检查，SASS + source |
| 此族报告 base/WS MMA 不接受 .ashift，与 shift 族报告的融合写法有冲突，需核 PTX 拼写、版本和操作数 | 编译可接受性，ptxas reject |
| WS 的双 CTA 被 ptxas 拒 | 编译可接受性，ptxas reject |
| 按 kind 分派：F16 类/TF32/普通 FP8 有普通与 WS 的稀疏/密集版本，MX 类只普通/稀疏，sm_103a 的 i8 被拒 | 编译可接受性，ptxas accept/reject |
| 全部活动 lane 都发会导致每 lane 各发一遍、过度累加 | SASS 静态检查，SASS (see · [32 lanes] |
| WS group1、collector fill 的受测形式可在 enable_d 后再带配置立即数 0 | 编译可接受性，ptxas compile-legality |
| sm_103a 的 block16/block32 需配 block_scale，CUDA≥12.9 的相应 scale_vec 分别为 4X/2X | 编译可接受性，ptxas compile-legality |

<a id="tcgen05-mma-invalid-inputs"></a>

## tcgen05 mma · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| WS 的 group2 形式汇编失败 | 编译可接受性，ptxas reject |
| A 格式在 [7,10)，所试 BF16 对照改错会报非法 | 参数扫量，sweep |
| 格式非法可运行时报错，而 major 或形状错配也可能只表现为数值错，须与参考对照 | 参数扫量，sweep classification |
| [61,64) 选布局，须与实际 SMEM 排列一致，不匹配会错误或失败 | 参数扫量，sweep |
| 不同 M 行的模式需遵守 TensorEAtom 轴，所试 block8 的简单交替失败，其余多档通过 | 负对照、参数扫量，block-size sweep + negative BS=8 |
| 类型、尺寸下限、布局与物理缓冲错误有些显式失败、有些静默错，必须逐元素核对 | cross-section classification |

<a id="tcgen05-mma-operands-and-participants"></a>

## tcgen05 mma · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| idesc 低两位存稀疏子标识 | 参数扫量，source + sweep |
| bit2 表示使用稀疏元数据，描述符与提供的元数据必须匹配 | 随机输入/种子、host/CPU 参考、参数扫量，random+host-ref sweep |
| bit3 整数饱和在浮点路径不可用 | 参数扫量，sweep |
| 累加类型域为 [4,6)，所试 f16-kind 只有 F32 编码 1 可执行 | 参数扫量，sweep |
| 基本配置的 bit6 扰动未改变结果 | 参数扫量，sweep |
| B 格式在 [10,13)，同样须与所试输入匹配 | 参数扫量，sweep |
| bit13 控 A 取负，可从整块乘积反号辨认 | 逐元素/位对照、参数扫量、运行返回/正确性，sweep + cell verify |
| bit14 控 B 取负，两侧一同取负则恢复原乘积 | 参数扫量，sweep |
| bit15 选 A 的 K/MN major，与存储方法不符时大量元素错 | 参数扫量，sweep · [K=0] |
| bit16 选 B 的 K/MN major，错配可静默产生近似按 K 平均的结果 | 参数扫量，sweep · [K=0] |
| N 字段 [17,23) 用 N/8，须与实际输出和操作数覆盖范围一致 | 参数扫量，sweep · [N=64, N=256] |
| 普通形态的 bit23 改动未见效果，块缩放时该位另有含义 | 参数扫量，sweep |
| M 字段 [24,29) 用 M/16，低于所支持 M 或超过实际缓冲都不合法 | 参数扫量，sweep · [M=128, M=32] |
| 普通形态 bit29 改动未见效果 | 参数扫量，sweep |
| [30,32) 的 max_shift 在所试普通非卷积路径无影响 | 参数扫量，sweep |
| B major 配错所见输出形似 A 的行乘以 B 沿 K 的均值 | 逐元素/位对照、运行返回/正确性，cell verify |
| 6/23/29 三个未用位的观测限于普通 idesc，勿用于 block-scale | 参数扫量，sweep |
| 基本/稀疏/WS 共用主体字段，稀疏增加 flag/id，WS 使用 mask/max_shift | cross-variant |
| INTER 的 LBO/SBO 按 16B 编码，给定 A64×16 为 1024/128B，B16×128 为 2048/128B | 随机输入/种子、host/CPU 参考，random+host-ref · [M=64, K=16, tile = 64, N=128] |
| SMEM 起址 [0,14) 按 16B 块编码，低位偏移会被舍去 | 参数扫量，pointer-offset sweep |
| 描述符 [14,16) 在测试路径扰动后结果一致 | 参数扫量，sweep |
| [16,30) 是 LBO，所测 A/B 分别需 1024/2048B，单看 D00 会掩盖错误 | 参数扫量，sweep |
| [30,32) 的保留位在本例无可见效果 | 参数扫量，sweep |
| [32,46) 是 SBO，此 tile 使用 128B，错配首先可在后续 M/N tile 暴露 | 参数扫量，sweep |
| INTER 下 version 的四种设置结果相同，供应库约定取 1 | 参数扫量，sweep |
| [47,49) 的原文位域标注与 version 范围有重叠，保留未核，不外推编码 | 参数扫量，sweep |
| [49,52) 为 base offset，INTER 对所试 0/1/2/4 无差异 | 参数扫量，sweep |
| bit52 为 LBO 模式，在 INTER 的该组试验无可见作用 | 参数扫量，sweep |
| [53,61) 的保留位在本例无影响 | 参数扫量，sweep |
| 本组多种保留/未使用位扰动仍通过，只代表所试 INTER 实现 | 参数扫量，sweep |
| B 的只读描述符错指 A 的区域虽可运行，输出数学值错误 | 逐元素/位对照、参数扫量、运行返回/正确性，sweep + cell verify |
| BF16 INTER 将 8×8 核心按 K 块再 MN 块排列，块内 A 为 m,k、B 为 k,n，8192 项全对 | 随机输入/种子、逐元素/位对照、运行返回/正确性，random GEMM cell verify |
| 16B 起址对齐来自描述符编码将地址右移四位 | 参数扫量，B1 sweep |
| INTER/BASE32B/SW128/SW64/SW32 的 LT 分别为 0/1/2/4/6 | 参数扫量，sweep |
| BF16 三种 swizzle 均取字节地址右移七位，再取低 3/2/1 位异或到 bit4 起，BASE32B 异或到 bit5 起 | + hardware TMA dump reverse-engineer |
| M128N64K64 BF16 的 SW128 可把八元素 chunk 编号与 row 低三位异或，8192 项全对 | 逐元素/位对照、运行返回/正确性，hand-swizzle + cell verify · [M128N64K64] |
| SW64 K32 和 SW32 K16 的正确性分别 4096/4096、2048/2048 | 逐元素/位对照、运行返回/正确性，layout + cell verify |
| 窄 swizzle 的 SBO 随宽度。BF16 B 的 MN-major SW128 在所测 N=64–512、K=16–128 中，SBO=N，N>64 时 LBO=0x40，否则为 0。[描述符与 FP4 操作数布局](E20041-fp4-matrix-operand-layout-and-scale.md#operand-layout) | 与规格/库对照，vendor lib make_umma_desc dump + 跨配置比对 |
| BASE32B 仅 MN-major，在普通 f16 主 B 操作数对照 0/8192，不能用它替代通用 SW128 | 逐元素/位对照、运行返回/正确性，cell verify + control |
| LT0/2/4/6 与各自物理布局匹配时通过，3/5/7 未列为供应库可用布局 | 逐元素/位对照、运行返回/正确性，cell verify |
| swizzle 按字节和 16B chunk 定义，随元素位宽调整每块元素数 | cross-validation |
| 相同 XOR 通式可作 host 预排列，再普通 TMA 并在 MMA 解释为 SW64/SW32，全部通过 | 负对照、运行返回/正确性，negative-control + verify |
| A 用 tcgen05.cp 将 M128K16 BF16 搬入 TMEM，等 commit 后送 TS MMA，8192/8192 与 SS 吻合 | 随机输入/种子、host/CPU 参考，random+host-ref · 完成往返 |
| TMEM 供 A 时须 K-major，需要 MN-major 应由 SMEM 供 A | 参数扫量，source + sweep |
| A 与 D 共用 512 列池，应按实际占用给两者分隔列区 | 逐元素/位对照、运行返回/正确性，cell verify |
| A 的 SMEM 实际排列、描述符 major、idesc bit15 三者须一致，两种合法 major 均 8192/8192 | 逐元素/位对照、运行返回/正确性，cell verify |
| TMEM 有 128 datapath×512 列，每列每行 32bit，M64N128 FP32 累加占 128 列 | 逐元素/位对照、参数扫量、运行返回/正确性，alloc-column sweep + cell verify · [m64n128, N=128, M=64] |
| sm_103a f16-kind 的 F16 累加格式被拒，所测合法累加只有 F32 | 参数扫量，sweep |
| 输出 tile 的列需求必须显式核对分配容量，结果暂时正确不能证明足额 | 参数扫量，alloc sweep · 生命周期核验 |
| 每发 MMA 的 enable-input-d 决定覆盖还是读旧 D 累加 | 运行返回/正确性，phase verify |
| 32x32b.x8 的每 lane 八个结果寄存器顺序对应八个列 | m/n-tag structured decode |
| M64 普通输出每 warp 实用 16 行，四 warp 按 16 行步进 | 随机输入/种子，structured tag decode + random GEMM corroboration · [M=64] |
| M128 每 warp 用足 32 行，四 warp 分担 128 行 | 随机输入/种子，structured tag + random GEMM · [M=128, 32 lanes, 4 warps] |
| 普通尾声的行由 warp 与每 warp 行数定位，列由八列步进及寄存器索引定位 | 运行返回/正确性，100%-correct GEMM |
| x8/x16/x32 改连续列数，不改 lane 对 datapath 的映射 | st ramp→ld readback |
| 16 位 unpack 写配 pack 读可还原，普通写再 pack 读则把两个半字合到结果寄存器 | 逐元素/位对照，TMEM st→ld round-trip · [one lane] · 完成往返 |
| 稀疏与密集同样按 M 的基本输出布局读取 | 运行返回/正确性，I-section verify |
| WS 的 B 来自 SMEM，经 b0–b3 收集器复用，并要求显式收集器动作 | 随机输入/种子、host/CPU 参考，random+host-ref |
| WS M64 沿 N 劈成两半以占满 128 datapath，M128 用普通四 warp×32 行布局 | h_ws_lanemap m/n-tag · [M=64, 32 lanes, M=128] |
| 用普通尾声读 WS M64 时后半 N 会读错，须按 WS 的 M 相关布局还原 | 逐元素/位对照、运行返回/正确性，cell verify · [N=128→, N=64→] |
| 四个 B collector 独立，填 b0 不会令 b1 含同一块 | 负对照，f_ws mode6 negative |
| fill 读 B 并执行，use 可重用已填 B，空收集器在所试形态退回描述符 | f_ws mode3/mode4, |
| N 最大 256 的 B tile 达 8KB，单 collector 至少能放这块，四个合计约 32KB 是推断 | 未明示，原记录未给 · [N=64/128/256] |
| 已填 B 后的 use 对照表明不会再从 SMEM 读同一块 | 负对照，mode3 negative |
| 单次 MMA 难区分 fill/use/lastuse/discard 的长期效果，多次复用才体现状态 | 运行返回/正确性，single-mma verify |
| 每四个逻辑 K 元素用一 nibble 存两个升序非零索引，保留位置 0/1 的编码是 4 | 随机输入/种子、host/CPU 参考、逐元素/位对照、运行返回/正确性，random+host-ref cell verify |
| 稀疏元数据 E 在 TMEM，须与 D 分开，可由 store 或 copy 填充 | layout |
| idesc 的 sparse_id 与 E 地址低位对应，bit2 表示启用稀疏 | 运行返回/正确性，source + verify |
| 压缩 A 的 K 减半，B 仍全 K，硬件按 E 恢复所选逻辑配对 | 运行返回/正确性，verify |
| 软件压缩器须保证每四个位置选对两个，多余非零不会自动检查 | 运行返回/正确性，verify |
| WS 稀疏 group1 的实测形式带结尾配置 0，端到端 16384/16384 | 运行返回/正确性，verify |
| F16 E 的 datapath=(m%8)+8×(chunk/4)+16×(m/16)，nibble 位移=16×((m/8)%2)+4×(chunk%4)，逐位置随机 16384 全对 | 随机输入/种子 |
| 误把每组 nibble 简单放 bit4g 仅 774/16384 正确，须用真实 E 布局 | 负对照，negative-control |
| K32 E4M3+UE8M0 与 K64 E2M1 的 MX/NV 两种 scale 配置分别通过 16384、4096、4096 项 | 随机输入/种子、host/CPU 参考，random+host-ref |
| SFA/SFB 都存独立 TMEM 列，PTX 操作数紧跟 idesc | 运行返回/正确性，source + verify |
| A/B 的指数 scale 合计 3 时输出逐项为未缩放的八倍，NVF4 改用 UE4M3 | 逐元素/位对照、运行返回/正确性，cell verify |
| NV 的 block16 对应 4X，MXF4 block32 对应 2X，MXF8F6F4 block32 对应 1X | 运行返回/正确性，source + verify |
| SF 标识由地址高两位选，bit23 分 UE8M0/UE4M3，bit31 涉及 K 大小 | 参数扫量，source + sweep |
| 块缩放两操作数都须 K-major，FP4 必须按每字节两元素的 layout 打包 | 逐元素/位对照、参数扫量、运行返回/正确性，sweep + cell verify |
| FP8 的 block_scale 可与结构稀疏同时使用，逻辑 K64 的 M128N32 测例 4096 全对 | 运行返回/正确性，verify · [M128N32] |
| MXF8F6F4 每次 K32，MXF4/NVF4 每次 K64，错误 K 会给错误结果 | 运行返回/正确性，verify |
| NVF4 block16 的一行四 K 段分别用同字四个 scale 字节，4096 项对齐，统一错误 scale 仅约 35 项对 | per-K-block + uniform-ref control |
| MXF8 的 scale 按 x%32 定 datapath、x/32 定字列，取 byte0 并复制到四个子分区，16384 全对 | probe UMMA::tmem_sf_frg + per-row/N + uniform control |
| NVF4 的 (x,K块) 布局由 datapath=x%32、字列=x/32、字节=K块构成，只写一分区仅 25% 正确 | 随机输入/种子、负对照 · [M128N128K64] |
| 独立 shift.down 令每分区的行取得下一行值，行31/63/95/127 是边缘例外 | structured tag (k_shift) |
| A 放 TMEM 后先 MMA、独立下移、再累加 MMA 的卷积最小样例 16384 全对 | 随机输入/种子、host/CPU 参考，random+host-ref · [M128N128K16] |
| 独立 shift 以 commit+mbarrier 完成，wait::st 在此序列不能代替 | deadlock reproduction + fix · 完成往返 |
| 卷积复用 WS collector，max_shift 字段作用限有相应数据流的配置 | 运行返回/正确性，verify |
| 小型单次 MMA 后立即读同处的四种同步方式各 200 次都正确，不能据此省略长链所需完成通知 | 运行返回/正确性，200-run correctness · [single sm] · 完成往返 |
| 以 commit 挂 mbarrier 并 wait 的标准方法 200/200 | 运行返回/正确性，verify · 完成往返 |
| 共享缓冲重用、长流水的 WAR 风险需独立核验，单个小 MMA 未激发竞态 | 运行返回/正确性，verify |
| group2 的 M256N128 随机双 CTA GEMM 输出 16384 项全部正确 | 随机输入/种子、host/CPU 参考，random+host-ref · [M=256, M=128, N=128] |
| group2 的 idesc N 填 cluster 合计值，每 CTA 的 N64 对应 cluster N128 | 运行返回/正确性，verify · [N = 2×, N=64, N=128] |
| 双 CTA 都消费时 commit multicast 应选两端，普通 commit 只满足 leader | 运行返回/正确性，hang reproduction · [2-CTA] |
| 禁用输出 lane 的掩码 group2 需八寄存器，group1 用四个 | 与规格/库对照，A1/vendor lib |
| 正确 N-split 的双 CTA MMA 没有必然减半并行度，旧下降观测与单 CTA 持 full-N 耗尽 TMEM 的配法相关 | 未明示，原记录未给 · [2-CTA] |
| F16 测到 M64/128、N8–128 的合法尺寸，M 下界及每个缓冲实际尺寸须验证 | 参数扫量，sweep · [M=64, N=8..128] |
| f16-kind 仅 F32 累加通过，不能给它套 FP16 累加的双倍速率 | 参数扫量，sweep |
| TF32 需 K8、A/B 均 K-major，本次 16384/16384，和 BF16 K16 的配置不同 | 随机输入/种子、host/CPU 参考、运行返回/正确性，random+host-ref (n_tf32, correction found on re-test) · [K=8, K=16] |
| 每条逻辑 K 为 TF32/BF16/FP8/FP4 的 8/16/32/64，单位周期 MAC 相对 BF16 为 0.5/1/2/4 | clock64 计时，clock64 |
| 两个 warp 向不同 D 发 MMA 相比单 warp 发双量，N64/N256 跨度比 1.02/1.01，表明共享每 SM 的 TC 执行资源 | clock64 计时，clock64 span ratio · [2 warps, 1 warp, N=64, N=256] |
| MMA 并发读取独立 D 区的 ld，所测 N64/256 的减速比均 1.00 | clock64 计时，clock64 |
| MMA 与异步 bulk TMA 并行的测例减速比 1.00 | clock64 计时，clock64 |
| MMA 与 mbarrier 并行减速约 1.02–1.03 | clock64 计时，clock64 |
| 某五参数版本运行后 D 为零，须按正式操作数与判别数据确认 | moe |
| 单次选举后发一条 UTCHMMA 能运行，不能把特定 MoE 挂起归给所有 elect 路径 | 运行返回/正确性，verify |
| 同 CTA 多 warp 同发的该组合出现卡住，另有不同累加目标的独立对照 | moe |
| base/sp 按 M64/M128 布局读取，ws/ws.sp 的 M64 需拆 N，不能互换尾声 | lane decode + GEMM |
| 2:4 稀疏与把未选位置置零后的密集参考一致，16384/16384 | 逐元素/位对照、运行返回/正确性，cell verify |
| TS 表示 A 来自 TMEM，WS 另有 B collector 与特定 D 布局，两轴需分别建档 | 运行返回/正确性，verify |
| WS.SP 单条同时处理 B 重用与压缩 A，拆成两种 MMA 顺序执行会改变数学运算 | 运行返回/正确性，verify |
| 各部分用新的随机输入重新运行通过，作为复验覆盖说明 | 随机输入/种子、运行返回/正确性，multi-seed re-run |

<a id="tcgen05-mma-dependency-latency"></a>

## tcgen05 mma · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 同 D 累加且每次提交等待的暖态依赖往返约 334.6 cyc，冷首个 733 | clock64 计时，clock64 dep-chain · [NMMA=256] · 显式依赖链、完成往返、初次冷态 |
| NMMA=1/16/256 的每次平均约 539/87.6/65.5 cyc，用约 334/65 推估约五级可隐藏延迟 | clock64 计时、参数扫量，clock64 sweep |
| 冷/温依赖为 733/334 cyc，单次发起冷/持续为 539/65，约前 16 次热身 | clock64 计时，clock64 · 初次冷态 |
| 密集 K16 与稀疏逻辑 K32 平均 108.0/110.1 cyc/mma，另组依赖时延稀疏/密集 239/399 | clock64 计时，clock64 (o7_sparse_lat) · 显式依赖链 |
| 逐次提交的 NMMA64 为 BF16/TF32/两种 FP4 130.5、两种 FP8 129.5 cyc/mma，只在末尾等待的批量扫量另记，切勿合并 | clock64 计时，clock64 · [NMMA=64] · 完成往返 |
| 单次提交往返 QMMA 263–266、HMMA/OMMA 327–329 cyc，连续提交平均约 130 | clock64 计时，clock64 · 背靠背、完成往返 |

<a id="tcgen05-mma-issue-rate"></a>

## tcgen05 mma · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 256 次连续发起后只等一次，约 65.5 cyc/mma，M128N128K16 为 524288 FLOP/次 | clock64 计时，clock64 · [NMMA=256, M128N128K16] |
| 该组 BF16 的 A-SMEM 与含 cp 的 A-TMEM 测得 107/99 cyc/mma，不外推到所有 SS/TS kernel | clock64 计时，clock64 |
| FP8 K32 约 64 cyc/mma，同 tile 周期容纳两倍于 BF16 K16 的 MAC | clock64 计时，clock64 · 完成往返 |
| M64N128K16、NMMA256，普通 396314 次 bank 读/39493 cyc，WS 331802/45411，减少读却更慢 | NCU 计数器，ncu counter · [M64N128K16] |
| M128N128、热身16、三次择优，TF32/BF16/FP8/MXFP8/MXFP4/NVFP4 分别 64.4/64.4/64.1/64.2/64.4/64.4 cyc/mma，INT8 汇编受限 | clock64 计时、host/CPU 参考，clock64 per-kind, host-ref-verified idesc first · [M128N128, Klog=8, Klog=16, Klog=32, Klog=64] · 完成往返 |
| 六种精度均约 64.1–64.4 cyc/个 M128N128 FP32 输出 tile，累加写带宽为解释假说 | clock64 计时，clock64 cross-kind |
| 重用小 SMEM tile、同 D 连发的 FP4 上限为 16294 MAC/cyc，不能作端到端 GEMM 实得 | clock64 计时，clock64 · 背靠背 |
| B 只使用一次的 WS 不能摊薄 collector 填充，所测 45411 对普通 39493 cyc | clock64 计时、NCU 计数器，ncu/clock64 |

<a id="tcgen05-mma-independent-controls"></a>

## tcgen05.mma.cta_group::2 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `tcgen05.mma.cta_group::2` | 实有 group2 MMA 的独立实机实验，Moral M256N256K16 BF16 depth256 算上 commit/wait，历史 静态是另一具体 M256 F16 TS 形状。 二者时间源不通用。 |

<a id="mma-handshake-sweep"></a>

## 按每组 MMA 条数查提交开销

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| 每组 MMA 条数（1/2/4/8/16/32） | [每组提交、等待或不等待的两条曲线](E20030-tensor-core-commit-wait-and-fence.md#depth-and-group-width) | cyc/MMA，每组等待协议另列。 |

<a id="mma-handshake-rates"></a>

## mma handshake rates

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| MMA 握手 / cyc per mma no wait | cyc_per_mma 无单标量，实测 |
| MMA 握手 / cyc per mma wait each group | cyc_per_mma 无单标量，实测 |
| MMA 握手 / depth does not help | true 实测 |
| MMA 握手 / steady state no wait cyc per mma | 64.2 cyc 实测 |
| MMA 握手 / try wait instruction cyc | 31.7 cyc 实测 |
| MMA 握手 / wait for mma completion exposed cyc | 179.2 cyc 实测 |

<a id="mma-shape-ext-conditions"></a>

## mma shape ext · 测量与输入条件

按具体 MMA 形状、group、数据类型和等待点比较拟合斜率，保留小 burst 的离散差分。

共同输入：GPU=[GPU5]，reps=[nrep=1500]。

固定条件：["nrep=1500"]，实测，mma_shape_ext。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| E=E3，axis=M=128，N=128，K=32，KMUL=1，probe=mma_shape_probe | m_cyc_per_mma=67.46 cyc/mma，m_eff_K=32 effective K | — |
| E=E4，axis=op=mma，quantity=fixed_overhead_cyc，probe=issue_slot_probe | m_intercept_cyc=229.1 cyc，m_R1_cyc_per_burst=274.9 cyc/burst | — |
| E=E2，axis=M=128，N=128，K=32，probe=mma_shape_probe | m_issue_cyc=43.63 cyc，m_pipe_cyc=64.17 cyc/tile-mma，m_flop_per_mma=1048576 FLOP/mma，m_eff_pct_perSM=99.9 % | — |
| E=E4，axis=op=mma，quantity=issue_occupancy_cyc，probe=issue_slot_probe | m_slope_cyc=45.51 cyc，m_slope_points/0=45.53 cyc/新增 MMA，m_slope_points/1=46.51 cyc/新增 MMA，m_slope_points/2=45.5 cyc/新增 MMA | — |
| E=E3，axis=M=128，N=128，K=64，KMUL=2，probe=mma_shape_probe | m_cyc_per_mma=64.17 cyc/mma，m_eff_K=64 effective K | — |
| E=E1，axis=M=128，N=32，K=32，probe=mma_shape_probe | m_issue_cyc=44.0 cyc，m_pipe_cyc=44.17 cyc/tile-mma，m_flop_per_mma=262144 FLOP/mma，m_eff_pct_perSM=36.2 % | — |
| E=E1，axis=M=128，N=64，K=32，probe=mma_shape_probe | m_issue_cyc=44.0 cyc，m_pipe_cyc=51.52 cyc/tile-mma，m_flop_per_mma=524288 FLOP/mma，m_eff_pct_perSM=62.2 % | — |
| E=E2，axis=M=64，N=128，K=32，probe=mma_shape_probe | m_issue_cyc=44.0 cyc，m_pipe_cyc=64.17 cyc/tile-mma，m_flop_per_mma=524288 FLOP/mma，m_eff_pct_perSM=50.0 % | — |
| E=E1，axis=M=128，N=128，K=32，probe=mma_shape_probe | m_issue_cyc=43.63 cyc，m_pipe_cyc=64.17 cyc/tile-mma，m_flop_per_mma=1048576 FLOP/mma，m_eff_pct_perSM=99.9 % | — |
| E=E4，axis=op=mma，quantity=queue_credit_depth，probe=issue_slot_probe | m_knee_R=5 in-flight count，m_curve_cyc_per_mma/R1=274.9 cyc/mma，m_curve_cyc_per_mma/R2=160.2 cyc/mma，m_curve_cyc_per_mma/R4=103.1 cyc/mma，m_curve_cyc_per_mma/R6=102.2 cyc/mma，m_curve_cyc_per_mma/R8=92.3 cyc/mma，m_curve_cyc_per_mma/R16=76.8 cyc/mma，m_curve_cyc_per_mma/R32=70.5 cyc/mma | — |
| E=E1，axis=M=128，N=256，K=32，probe=mma_shape_probe | m_issue_cyc=119.0 cyc，m_pipe_cyc=128.16 cyc/tile-mma，m_flop_per_mma=2097152 FLOP/mma，m_eff_pct_perSM=100.0 % | — |

<a id="group-shape-and-burst"></a>

## UMMA · 按组内 SM 数、N 与发射深度查三轮结果

GPU 为 NVIDIA B300 SXM6 AC，BF16 输入。 按 1 或 2 个活跃 SM、N 和深度选同一行。 C 是 clock64 周期，T 为同窗 globaltimer 的 ns，发起时钟为 1000×C/T MHz。 组吞吐除以活跃 SM 数 G 后才可同另一组作每 SM 比较。 每轮有 30 个样本。 各量先分别取当轮中位，再平均三轮，同一次计算在作者显示列和重算列的舍入差异保留。

**实机观测，统计窗口见各列**

| 实验配置 | 物理量 | 三轮中位的平均 | 第 1 / 2 / 3 轮中位（同单位） | 作者计算与复算 |
| --- | --- | --- | --- | --- |
| 1 SM，N=64，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 444062.000000000 cycles | 444062.000000000 / 444062.000000000 / 444062.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 231144.000000000 ns | 231160.000000000 / 231136.000000000 / 231136.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 111.015500000 cycles/UMMA | 111.015500000 / 111.015500000 / 111.015500000 | 按发布原样本重算 |
| 1 SM，N=64，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1921.148726333 MHz | 1921.015749000 / 1921.215215000 / 1921.215215000 | mean_issuing_sm_clock_mhz = 1921.148726 |
| 2 SM，N=64，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 932134.000000000 cycles | 932134.000000000 / 932134.000000000 / 932134.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 485418.666666667 ns | 485408.000000000 / 485408.000000000 / 485440.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 233.033500000 cycles/UMMA | 233.033500000 / 233.033500000 / 233.033500000 | 按发布原样本重算 |
| 2 SM，N=64，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.268141667 MHz | 1920.310337000 / 1920.310337000 / 1920.183751000 | mean_issuing_sm_clock_mhz = 1920.268142 |
| 1 SM，N=64，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 1127071.000000000 cycles | 1127071.000000000 / 1127071.000000000 / 1127071.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 586898.666666667 ns | 586880.000000000 / 586904.000000000 / 586912.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 70.441937000 cycles/UMMA | 70.441937000 / 70.441937000 / 70.441937000 | 按发布原样本重算 |
| 1 SM，N=64，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.384326167 MHz | 1920.445406000 / 1920.366874500 / 1920.340698000 | mean_issuing_sm_clock_mhz = 1920.384326 |
| 2 SM，N=64，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 1460134.000000000 cycles | 1460134.000000000 / 1460134.000000000 / 1460134.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 760437.333333333 ns | 760432.000000000 / 760432.000000000 / 760448.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 91.258375000 cycles/UMMA | 91.258375000 / 91.258375000 / 91.258375000 | 按发布原样本重算 |
| 2 SM，N=64，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.124034333 MHz | 1920.137501000 / 1920.137501000 / 1920.097101000 | mean_issuing_sm_clock_mhz = 1920.124034 |
| 1 SM，N=64，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 3406048.000000000 cycles | 3406048.000000000 / 3406048.000000000 / 3406048.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 1773909.333333333 ns | 1773920.000000000 / 1773888.000000000 / 1773920.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 53.219500000 cycles/UMMA | 53.219500000 / 53.219500000 / 53.219500000 | 按发布原样本重算 |
| 1 SM，N=64，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.080094667 MHz | 1920.068549000 / 1920.103186000 / 1920.068549000 | mean_issuing_sm_clock_mhz = 1920.080095 |
| 2 SM，N=64，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 3584122.000000000 cycles | 3584122.000000000 / 3584122.000000000 / 3584122.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 1866752.000000000 ns | 1866720.000000000 / 1866752.000000000 / 1866784.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 56.001906000 cycles/UMMA | 56.001906000 / 56.001906000 / 56.001906000 | 按发布原样本重算 |
| 2 SM，N=64，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.977587333 MHz | 1920.010500000 / 1919.977587000 / 1919.944675000 | mean_issuing_sm_clock_mhz = 1919.977587 |
| 1 SM，N=64，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 12622048.000000000 cycles | 12622048.000000000 / 12622048.000000000 / 12622048.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 6574090.666666667 ns | 6574016.000000000 / 6574016.000000000 / 6574240.000000000 | 按发布原样本重算 |
| 1 SM，N=64，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 49.304875000 cycles/UMMA | 49.304875000 / 49.304875000 / 49.304875000 | 按发布原样本重算 |
| 1 SM，N=64，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.968653000 MHz | 1919.990459000 / 1919.990459000 / 1919.925041000 | mean_issuing_sm_clock_mhz = 1919.968653 |
| 2 SM，N=64，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 12032122.000000000 cycles | 12032122.000000000 / 12032122.000000000 / 12032122.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 6267045.333333333 ns | 6266872.000000000 / 6266960.000000000 / 6267304.000000000 | 按发布原样本重算 |
| 2 SM，N=64，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 47.000477000 cycles/UMMA | 47.000477000 / 47.000477000 / 47.000477000 | 按发布原样本重算 |
| 2 SM，N=64，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.903458500 MHz | 1919.956559000 / 1919.929599000 / 1919.824217500 | mean_issuing_sm_clock_mhz = 1919.903458 |
| 1 SM，N=128，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 601083.000000000 cycles | 601083.000000000 / 601083.000000000 / 601083.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 312960.000000000 ns | 312960.000000000 / 312960.000000000 / 312960.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 150.270750000 cycles/UMMA | 150.270750000 / 150.270750000 / 150.270750000 | 按发布原样本重算 |
| 1 SM，N=128，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.638420000 MHz | 1920.638420000 / 1920.638420000 / 1920.638420000 | mean_issuing_sm_clock_mhz = 1920.638420 |
| 2 SM，N=128，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 987143.000000000 cycles | 987143.000000000 / 987143.000000000 / 987143.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 514112.000000000 ns | 514112.000000000 / 514112.000000000 / 514112.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 246.785750000 cycles/UMMA | 246.785750000 / 246.785750000 / 246.785750000 | 按发布原样本重算 |
| 2 SM，N=128，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.093287000 MHz | 1920.093287000 / 1920.093287000 / 1920.093287000 | mean_issuing_sm_clock_mhz = 1920.093287 |
| 1 SM，N=128，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 1261085.000000000 cycles | 1261085.000000000 / 1261085.000000000 / 1261085.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 656736.000000000 ns | 656704.000000000 / 656736.000000000 / 656768.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 78.817813000 cycles/UMMA | 78.817813000 / 78.817813000 / 78.817813000 | 按发布原样本重算 |
| 1 SM，N=128，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.231268000 MHz | 1920.324834000 / 1920.231265000 / 1920.137705000 | mean_issuing_sm_clock_mhz = 1920.231268 |
| 2 SM，N=128，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 1760133.000000000 cycles | 1760133.000000000 / 1760133.000000000 / 1760133.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 916741.333333333 ns | 916736.000000000 / 916736.000000000 / 916752.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 110.008313000 cycles/UMMA | 110.008313000 / 110.008313000 / 110.008313000 | 按发布原样本重算 |
| 2 SM，N=128，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.988699000 MHz | 1919.999869000 / 1919.999869000 / 1919.966359000 | mean_issuing_sm_clock_mhz = 1919.988699 |
| 1 SM，N=128，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 4369048.000000000 cycles | 4369048.000000000 / 4369048.000000000 / 4369048.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 2275520.000000000 ns | 2275520.000000000 / 2275488.000000000 / 2275552.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 68.266375000 cycles/UMMA | 68.266375000 / 68.266375000 / 68.266375000 | 按发布原样本重算 |
| 1 SM，N=128，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.021797333 MHz | 1920.021797000 / 1920.048798000 / 1919.994797000 | mean_issuing_sm_clock_mhz = 1920.021797 |
| 2 SM，N=128，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 4837123.000000000 cycles | 4837123.000000000 / 4837123.000000000 / 4837123.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 2519525.333333333 ns | 2519552.000000000 / 2519472.000000000 / 2519552.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 75.580047000 cycles/UMMA | 75.580047000 / 75.580047000 / 75.580047000 | 按发布原样本重算 |
| 2 SM，N=128，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.854878000 MHz | 1919.834558000 / 1919.895518000 / 1919.834558000 | mean_issuing_sm_clock_mhz = 1919.854878 |
| 1 SM，N=128，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 16657048.000000000 cycles | 16657048.000000000 / 16657048.000000000 / 16657048.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 8675896.000000000 ns | 8675840.000000000 / 8675712.000000000 / 8676136.000000000 | 按发布原样本重算 |
| 1 SM，N=128，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 65.066594000 cycles/UMMA | 65.066594000 / 65.066594000 / 65.066594000 | 按发布原样本重算 |
| 1 SM，N=128，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.922508000 MHz | 1919.934900000 / 1919.963226000 / 1919.869398000 | mean_issuing_sm_clock_mhz = 1919.922508 |
| 2 SM，N=128，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 17125123.000000000 cycles | 17125123.000000000 / 17125123.000000000 / 17125123.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 8919978.666666666 ns | 8919936.000000000 / 8919664.000000000 / 8920336.000000000 | 按发布原样本重算 |
| 2 SM，N=128，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 66.895012000 cycles/UMMA | 66.895012000 / 66.895012000 / 66.895012000 | 按发布原样本重算 |
| 2 SM，N=128，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.861432000 MHz | 1919.870613000 / 1919.929159000 / 1919.784524000 | mean_issuing_sm_clock_mhz = 1919.861432 |
| 1 SM，N=256，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 749085.000000000 cycles | 749085.000000000 / 749085.000000000 / 749085.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 390058.666666667 ns | 390064.000000000 / 390048.000000000 / 390064.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 187.271250000 cycles/UMMA | 187.271250000 / 187.271250000 / 187.271250000 | 按发布原样本重算 |
| 1 SM，N=256，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.441883000 MHz | 1920.415624000 / 1920.494401000 / 1920.415624000 | mean_issuing_sm_clock_mhz = 1920.441883 |
| 2 SM，N=256，depth=4 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 1233134.000000000 cycles | 1233134.000000000 / 1233134.000000000 / 1233134.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=4 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 642234.666666667 ns | 642240.000000000 / 642208.000000000 / 642256.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=4 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 308.283500000 cycles/UMMA | 308.283500000 / 308.283500000 / 308.283500000 | 按发布原样本重算 |
| 2 SM，N=256，depth=4 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.067641167 MHz | 1920.051694000 / 1920.147367000 / 1920.003862500 | mean_issuing_sm_clock_mhz = 1920.067641 |
| 1 SM，N=256，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 2393936.000000000 cycles | 2393936.000000000 / 2393936.000000000 / 2393936.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 1246794.666666667 ns | 1246752.000000000 / 1246784.000000000 / 1246848.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 149.621000000 cycles/UMMA | 149.621000000 / 149.621000000 / 149.621000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1920.072379333 MHz | 1920.138087000 / 1920.088804000 / 1919.990247000 | mean_issuing_sm_clock_mhz = 1920.072379 |
| 2 SM，N=256，depth=16 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 2784154.000000000 cycles | 2784154.000000000 / 2784154.000000000 / 2784154.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=16 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 1450133.333333333 ns | 1450112.000000000 / 1450112.000000000 / 1450176.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=16 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 174.009625000 cycles/UMMA | 174.009625000 / 174.009625000 / 174.009625000 | 按发布原样本重算 |
| 2 SM，N=256，depth=16 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.929662667 MHz | 1919.957907000 / 1919.957907000 / 1919.873174000 | mean_issuing_sm_clock_mhz = 1919.929663 |
| 1 SM，N=256，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 8571902.000000000 cycles | 8571902.000000000 / 8571902.000000000 / 8571902.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 4464736.000000000 ns | 4464672.000000000 / 4464704.000000000 / 4464832.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 133.935969000 cycles/UMMA | 133.935969000 / 133.935969000 / 133.935969000 | 按发布原样本重算 |
| 1 SM，N=256，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.912398333 MHz | 1919.939919000 / 1919.926159000 / 1919.871117000 | mean_issuing_sm_clock_mhz = 1919.912398 |
| 2 SM，N=256，depth=64 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 8940150.000000000 cycles | 8940150.000000000 / 8940150.000000000 / 8940150.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=64 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 4656853.333333333 ns | 4656800.000000000 / 4656736.000000000 / 4657024.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=64 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 139.689844000 cycles/UMMA | 139.689844000 / 139.689844000 / 139.689844000 | 按发布原样本重算 |
| 2 SM，N=256，depth=64 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.783460333 MHz | 1919.805446000 / 1919.831831000 / 1919.713104000 | mean_issuing_sm_clock_mhz = 1919.783460 |
| 1 SM，N=256，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 33147956.000000000 cycles | 33147956.000000000 / 33147956.000000000 / 33147956.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 17265770.666666668 ns | 17265520.000000000 / 17265440.000000000 / 17266352.000000000 | 按发布原样本重算 |
| 1 SM，N=256，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 129.484203000 cycles/UMMA | 129.484203000 / 129.484203000 / 129.484203000 | 按发布原样本重算 |
| 1 SM，N=256，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.865418000 MHz | 1919.893290000 / 1919.902186000 / 1919.800778000 | mean_issuing_sm_clock_mhz = 1919.865418 |
| 2 SM，N=256，depth=256 | 计时窗长度（发起 SM 的 clock64） · elapsed_cycles | 33420131.000000000 cycles | 33420131.000000000 / 33420131.000000000 / 33420131.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=256 | 同窗墙钟跨度（globaltimer） · loop_elapsed_ns | 17408784.000000000 ns | 17408320.000000000 / 17408272.000000000 / 17409760.000000000 | 按发布原样本重算 |
| 2 SM，N=256，depth=256 | 整组每发一条 UMMA 的均摊周期 · cycles_per_umma | 130.547387000 cycles/UMMA | 130.547387000 / 130.547387000 / 130.547387000 | 按发布原样本重算 |
| 2 SM，N=256，depth=256 | 发起 SM 频率 · effective_sm_clock_mhz | 1919.728055333 MHz | 1919.779221000 / 1919.784513500 / 1919.620431500 | mean_issuing_sm_clock_mhz = 1919.728055 |
| 1 SM，N=64，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 2361.327923000 FLOP/cycle/group | 2361.327923000 / 2361.327923000 / 2361.327923000 | mean_flops_per_cycle = 2361.327923 |
| 1 SM，N=64，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 2361.327923000 FLOP/cycle/SM | 2361.327923000 / 2361.327923000 / 2361.327923000 | mean_flops_cycle_sm = 2361.327923 |
| 1 SM，N=64，depth=4 | 组内热循环算力 · loop_tflops | 4.536462000 TFLOP/s/group | 4.536148000 / 4.536619000 / 4.536619000 | 按发布原样本重算 |
| 1 SM，N=64，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 4.536462000 TFLOP/s/SM | 4.536148000 / 4.536619000 / 4.536619000 | mean_loop_tflops_per_sm = 4.536462 |
| 2 SM，N=64，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 2249.839615000 FLOP/cycle/group | 2249.839615000 / 2249.839615000 / 2249.839615000 | mean_flops_per_cycle = 2249.839615 |
| 2 SM，N=64，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 1124.919807500 FLOP/cycle/SM | 1124.919807500 / 1124.919807500 / 1124.919807500 | mean_flops_cycle_sm = 1124.919807 |
| 2 SM，N=64，depth=4 | 组内热循环算力 · loop_tflops | 4.320295000 TFLOP/s/group | 4.320390000 / 4.320390000 / 4.320105000 | 按发布原样本重算 |
| 2 SM，N=64，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 2.160147500 TFLOP/s/SM | 2.160195000 / 2.160195000 / 2.160052500 | mean_loop_tflops_per_sm = 2.160147 |
| 1 SM，N=64，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 3721.419502000 FLOP/cycle/group | 3721.419502000 / 3721.419502000 / 3721.419502000 | mean_flops_per_cycle = 3721.419502 |
| 1 SM，N=64，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 3721.419502000 FLOP/cycle/SM | 3721.419502000 / 3721.419502000 / 3721.419502000 | mean_flops_cycle_sm = 3721.419502 |
| 1 SM，N=64，depth=16 | 组内热循环算力 · loop_tflops | 7.146555500 TFLOP/s/group | 7.146783000 / 7.146490500 / 7.146393000 | 按发布原样本重算 |
| 1 SM，N=64，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 7.146555500 TFLOP/s/SM | 7.146783000 / 7.146490500 / 7.146393000 | mean_loop_tflops_per_sm = 7.146556 |
| 2 SM，N=64，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 5745.094628000 FLOP/cycle/group | 5745.094628000 / 5745.094628000 / 5745.094628000 | mean_flops_per_cycle = 5745.094628 |
| 2 SM，N=64，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 2872.547314000 FLOP/cycle/SM | 2872.547314000 / 2872.547314000 / 2872.547314000 | mean_flops_cycle_sm = 2872.547314 |
| 2 SM，N=64，depth=16 | 组内热循环算力 · loop_tflops | 11.031294667 TFLOP/s/group | 11.031372000 / 11.031372000 / 11.031140000 | 按发布原样本重算 |
| 2 SM，N=64，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 5.515647333 TFLOP/s/SM | 5.515686000 / 5.515686000 / 5.515570000 | mean_loop_tflops_per_sm = 5.515647 |
| 1 SM，N=64，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 4925.713319000 FLOP/cycle/group | 4925.713319000 / 4925.713319000 / 4925.713319000 | mean_flops_per_cycle = 4925.713319 |
| 1 SM，N=64，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 4925.713319000 FLOP/cycle/SM | 4925.713319000 / 4925.713319000 / 4925.713319000 | mean_flops_cycle_sm = 4925.713319 |
| 1 SM，N=64，depth=64 | 组内热循环算力 · loop_tflops | 9.457764000 TFLOP/s/group | 9.457707000 / 9.457878000 / 9.457707000 | 按发布原样本重算 |
| 1 SM，N=64，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 9.457764000 TFLOP/s/SM | 9.457707000 / 9.457878000 / 9.457707000 | mean_loop_tflops_per_sm = 9.457764 |
| 2 SM，N=64，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 9361.967031000 FLOP/cycle/group | 9361.967031000 / 9361.967031000 / 9361.967031000 | mean_flops_per_cycle = 9361.967031 |
| 2 SM，N=64，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 4680.983515500 FLOP/cycle/SM | 4680.983515500 / 4680.983515500 / 4680.983515500 | mean_flops_cycle_sm = 4680.983516 |
| 2 SM，N=64，depth=64 | 组内热循环算力 · loop_tflops | 17.974767000 TFLOP/s/group | 17.975075000 / 17.974767000 / 17.974459000 | 按发布原样本重算 |
| 2 SM，N=64，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 8.987383500 TFLOP/s/SM | 8.987537500 / 8.987383500 / 8.987229500 | mean_loop_tflops_per_sm = 8.987383 |
| 1 SM，N=64，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 5316.796767000 FLOP/cycle/group | 5316.796767000 / 5316.796767000 / 5316.796767000 | mean_flops_per_cycle = 5316.796767 |
| 1 SM，N=64，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 5316.796767000 FLOP/cycle/SM | 5316.796767000 / 5316.796767000 / 5316.796767000 | mean_flops_cycle_sm = 5316.796767 |
| 1 SM，N=64，depth=256 | 组内热循环算力 · loop_tflops | 10.208083000 TFLOP/s/group | 10.208199000 / 10.208199000 / 10.207851000 | 按发布原样本重算 |
| 1 SM，N=64，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 10.208083000 TFLOP/s/SM | 10.208199000 / 10.208199000 / 10.207851000 | mean_loop_tflops_per_sm = 10.208083 |
| 2 SM，N=64，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 11154.950723000 FLOP/cycle/group | 11154.950723000 / 11154.950723000 / 11154.950723000 | mean_flops_per_cycle = 11154.950723 |
| 2 SM，N=64，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 5577.475361500 FLOP/cycle/SM | 5577.475361500 / 5577.475361500 / 5577.475361500 | mean_flops_cycle_sm = 5577.475361 |
| 2 SM，N=64，depth=256 | 组内热循环算力 · loop_tflops | 21.416428333 TFLOP/s/group | 21.417020500 / 21.416720000 / 21.415544500 | 按发布原样本重算 |
| 2 SM，N=64，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 10.708214167 TFLOP/s/SM | 10.708510250 / 10.708360000 / 10.707772250 | mean_loop_tflops_per_sm = 10.708214 |
| 1 SM，N=128，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 3488.955768000 FLOP/cycle/group | 3488.955768000 / 3488.955768000 / 3488.955768000 | mean_flops_per_cycle = 3488.955768 |
| 1 SM，N=128，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 3488.955768000 FLOP/cycle/SM | 3488.955768000 / 3488.955768000 / 3488.955768000 | mean_flops_cycle_sm = 3488.955768 |
| 1 SM，N=128，depth=4 | 组内热循环算力 · loop_tflops | 6.701022000 TFLOP/s/group | 6.701022000 / 6.701022000 / 6.701022000 | 按发布原样本重算 |
| 1 SM，N=128，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 6.701022000 TFLOP/s/SM | 6.701022000 / 6.701022000 / 6.701022000 | mean_loop_tflops_per_sm = 6.701022 |
| 2 SM，N=128，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 4248.932525000 FLOP/cycle/group | 4248.932525000 / 4248.932525000 / 4248.932525000 | mean_flops_per_cycle = 4248.932525 |
| 2 SM，N=128，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 2124.466262500 FLOP/cycle/SM | 2124.466262500 / 2124.466262500 / 2124.466262500 | mean_flops_cycle_sm = 2124.466263 |
| 2 SM，N=128，depth=4 | 组内热循环算力 · loop_tflops | 8.158347000 TFLOP/s/group | 8.158347000 / 8.158347000 / 8.158347000 | 按发布原样本重算 |
| 2 SM，N=128，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 4.079173500 TFLOP/s/SM | 4.079173500 / 4.079173500 / 4.079173500 | mean_loop_tflops_per_sm = 4.079173 |
| 1 SM，N=128，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 6651.897374000 FLOP/cycle/group | 6651.897374000 / 6651.897374000 / 6651.897374000 | mean_flops_per_cycle = 6651.897374 |
| 1 SM，N=128，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 6651.897374000 FLOP/cycle/SM | 6651.897374000 / 6651.897374000 / 6651.897374000 | mean_flops_cycle_sm = 6651.897374 |
| 1 SM，N=128，depth=16 | 组内热循环算力 · loop_tflops | 12.773181333 TFLOP/s/group | 12.773804000 / 12.773181000 / 12.772559000 | 按发布原样本重算 |
| 1 SM，N=128，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 12.773181333 TFLOP/s/SM | 12.773804000 / 12.773181000 / 12.772559000 | mean_loop_tflops_per_sm = 12.773181 |
| 2 SM，N=128，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 9531.788791000 FLOP/cycle/group | 9531.788791000 / 9531.788791000 / 9531.788791000 | mean_flops_per_cycle = 9531.788791 |
| 2 SM，N=128，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 4765.894395500 FLOP/cycle/SM | 4765.894395500 / 4765.894395500 / 4765.894395500 | mean_flops_cycle_sm = 4765.894396 |
| 2 SM，N=128，depth=16 | 组内热循环算力 · loop_tflops | 18.300926667 TFLOP/s/group | 18.301033000 / 18.301033000 / 18.300714000 | 按发布原样本重算 |
| 2 SM，N=128，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 9.150463333 TFLOP/s/SM | 9.150516500 / 9.150516500 / 9.150357000 | mean_loop_tflops_per_sm = 9.150463 |
| 1 SM，N=128，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 7680.032813000 FLOP/cycle/group | 7680.032813000 / 7680.032813000 / 7680.032813000 | mean_flops_per_cycle = 7680.032813 |
| 1 SM，N=128，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 7680.032813000 FLOP/cycle/SM | 7680.032813000 / 7680.032813000 / 7680.032813000 | mean_flops_cycle_sm = 7680.032813 |
| 1 SM，N=128，depth=64 | 组内热循环算力 · loop_tflops | 14.745830333 TFLOP/s/group | 14.745830000 / 14.746038000 / 14.745623000 | 按发布原样本重算 |
| 1 SM，N=128，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 14.745830333 TFLOP/s/SM | 14.745830000 / 14.746038000 / 14.745623000 | mean_loop_tflops_per_sm = 14.745830 |
| 2 SM，N=128，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 13873.714603000 FLOP/cycle/group | 13873.714603000 / 13873.714603000 / 13873.714603000 | mean_flops_per_cycle = 13873.714603 |
| 2 SM，N=128，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 6936.857301500 FLOP/cycle/SM | 6936.857301500 / 6936.857301500 / 6936.857301500 | mean_flops_cycle_sm = 6936.857302 |
| 2 SM，N=128，depth=64 | 组内热循环算力 · loop_tflops | 26.635518667 TFLOP/s/group | 26.635237000 / 26.636082000 / 26.635237000 | 按发布原样本重算 |
| 2 SM，N=128，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 13.317759333 TFLOP/s/SM | 13.317618500 / 13.318041000 / 13.317618500 | mean_loop_tflops_per_sm = 13.317759 |
| 1 SM，N=128，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 8057.713948000 FLOP/cycle/group | 8057.713948000 / 8057.713948000 / 8057.713948000 | mean_flops_per_cycle = 8057.713948 |
| 1 SM，N=128，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 8057.713948000 FLOP/cycle/SM | 8057.713948000 / 8057.713948000 / 8057.713948000 | mean_flops_cycle_sm = 8057.713948 |
| 1 SM，N=128，depth=256 | 组内热循环算力 · loop_tflops | 15.470186167 TFLOP/s/group | 15.470286000 / 15.470514000 / 15.469758500 | 按发布原样本重算 |
| 1 SM，N=128，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 15.470186167 TFLOP/s/SM | 15.470286000 / 15.470514000 / 15.469758500 | mean_loop_tflops_per_sm = 15.470186 |
| 2 SM，N=128，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 15674.950539000 FLOP/cycle/group | 15674.950539000 / 15674.950539000 / 15674.950539000 | mean_flops_per_cycle = 15674.950539 |
| 2 SM，N=128，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 7837.475269500 FLOP/cycle/SM | 7837.475269500 / 7837.475269500 / 7837.475269500 | mean_flops_cycle_sm = 7837.475269 |
| 2 SM，N=128，depth=256 | 组内热循环算力 · loop_tflops | 30.093733000 TFLOP/s/group | 30.093877000 / 30.094795000 / 30.092527000 | 按发布原样本重算 |
| 2 SM，N=128，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 15.046866500 TFLOP/s/SM | 15.046938500 / 15.047397500 / 15.046263500 | mean_loop_tflops_per_sm = 15.046867 |
| 1 SM，N=256，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 5599.236402000 FLOP/cycle/group | 5599.236402000 / 5599.236402000 / 5599.236402000 | mean_flops_per_cycle = 5599.236402 |
| 1 SM，N=256，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 5599.236402000 FLOP/cycle/SM | 5599.236402000 / 5599.236402000 / 5599.236402000 | mean_flops_cycle_sm = 5599.236402 |
| 1 SM，N=256，depth=4 | 组内热循环算力 · loop_tflops | 10.753008000 TFLOP/s/group | 10.752861000 / 10.753302000 / 10.752861000 | 按发布原样本重算 |
| 1 SM，N=256，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 10.753008000 TFLOP/s/SM | 10.752861000 / 10.753302000 / 10.752861000 | mean_loop_tflops_per_sm = 10.753008 |
| 2 SM，N=256，depth=4 | 组内每周期浮点操作 · flops_per_cycle | 6802.673513000 FLOP/cycle/group | 6802.673513000 / 6802.673513000 / 6802.673513000 | mean_flops_per_cycle = 6802.673513 |
| 2 SM，N=256，depth=4 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 3401.336756500 FLOP/cycle/SM | 3401.336756500 / 3401.336756500 / 3401.336756500 | mean_flops_cycle_sm = 3401.336756 |
| 2 SM，N=256，depth=4 | 组内热循环算力 · loop_tflops | 13.061593500 TFLOP/s/group | 13.061485000 / 13.062136000 / 13.061159500 | 按发布原样本重算 |
| 2 SM，N=256，depth=4 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 6.530796750 TFLOP/s/SM | 6.530742500 / 6.531068000 / 6.530579750 | mean_loop_tflops_per_sm = 6.530797 |
| 1 SM，N=256，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 7008.214088000 FLOP/cycle/group | 7008.214088000 / 7008.214088000 / 7008.214088000 | mean_flops_per_cycle = 7008.214088 |
| 1 SM，N=256，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 7008.214088000 FLOP/cycle/SM | 7008.214088000 / 7008.214088000 / 7008.214088000 | mean_flops_cycle_sm = 7008.214088 |
| 1 SM，N=256，depth=16 | 组内热循环算力 · loop_tflops | 13.456278333 TFLOP/s/group | 13.456739000 / 13.456393000 / 13.455703000 | 按发布原样本重算 |
| 1 SM，N=256，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 13.456278333 TFLOP/s/SM | 13.456739000 / 13.456393000 / 13.455703000 | mean_loop_tflops_per_sm = 13.456278 |
| 2 SM，N=256，depth=16 | 组内每周期浮点操作 · flops_per_cycle | 12051.931035000 FLOP/cycle/group | 12051.931035000 / 12051.931035000 / 12051.931035000 | mean_flops_per_cycle = 12051.931035 |
| 2 SM，N=256，depth=16 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 6025.965517500 FLOP/cycle/SM | 6025.965517500 / 6025.965517500 / 6025.965517500 | mean_flops_cycle_sm = 6025.965517 |
| 2 SM，N=256，depth=16 | 组内热循环算力 · loop_tflops | 23.138859667 TFLOP/s/group | 23.139200000 / 23.139200000 / 23.138179000 | 按发布原样本重算 |
| 2 SM，N=256，depth=16 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 11.569429833 TFLOP/s/SM | 11.569600000 / 11.569600000 / 11.569089500 | mean_loop_tflops_per_sm = 11.569430 |
| 1 SM，N=256，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 7828.935048000 FLOP/cycle/group | 7828.935048000 / 7828.935048000 / 7828.935048000 | mean_flops_per_cycle = 7828.935048 |
| 1 SM，N=256，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 7828.935048000 FLOP/cycle/SM | 7828.935048000 / 7828.935048000 / 7828.935048000 | mean_flops_cycle_sm = 7828.935048 |
| 1 SM，N=256，depth=64 | 组内热循环算力 · loop_tflops | 15.030869333 TFLOP/s/group | 15.031085000 / 15.030977000 / 15.030546000 | 按发布原样本重算 |
| 1 SM，N=256，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 15.030869333 TFLOP/s/SM | 15.031085000 / 15.030977000 / 15.030546000 | mean_loop_tflops_per_sm = 15.030869 |
| 2 SM，N=256，depth=64 | 组内每周期浮点操作 · flops_per_cycle | 15012.916786000 FLOP/cycle/group | 15012.916786000 / 15012.916786000 / 15012.916786000 | mean_flops_per_cycle = 15012.916786 |
| 2 SM，N=256，depth=64 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 7506.458393000 FLOP/cycle/SM | 7506.458393000 / 7506.458393000 / 7506.458393000 | mean_flops_cycle_sm = 7506.458393 |
| 2 SM，N=256，depth=64 | 组内热循环算力 · loop_tflops | 28.821549333 TFLOP/s/group | 28.821879000 / 28.822276000 / 28.820493000 | 按发布原样本重算 |
| 2 SM，N=256，depth=64 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 14.410774667 TFLOP/s/SM | 14.410939500 / 14.411138000 / 14.410246500 | mean_loop_tflops_per_sm = 14.410775 |
| 1 SM，N=256，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 8098.099804000 FLOP/cycle/group | 8098.099804000 / 8098.099804000 / 8098.099804000 | mean_flops_per_cycle = 8098.099804 |
| 1 SM，N=256，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 8098.099804000 FLOP/cycle/SM | 8098.099804000 / 8098.099804000 / 8098.099804000 | mean_flops_cycle_sm = 8098.099804 |
| 1 SM，N=256，depth=256 | 组内热循环算力 · loop_tflops | 15.547262000 TFLOP/s/group | 15.547487500 / 15.547560000 / 15.546738500 | 按发布原样本重算 |
| 1 SM，N=256，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 15.547262000 TFLOP/s/SM | 15.547487500 / 15.547560000 / 15.546738500 | mean_loop_tflops_per_sm = 15.547262 |
| 2 SM，N=256，depth=256 | 组内每周期浮点操作 · flops_per_cycle | 16064.297055000 FLOP/cycle/group | 16064.297055000 / 16064.297055000 / 16064.297055000 | mean_flops_per_cycle = 16064.297055 |
| 2 SM，N=256，depth=256 | 组内每周期浮点操作 ÷ 活跃 SM 数 · flops_per_cycle | 8032.148527500 FLOP/cycle/SM | 8032.148527500 / 8032.148527500 / 8032.148527500 | mean_flops_cycle_sm = 8032.148527 |
| 2 SM，N=256，depth=256 | 组内热循环算力 · loop_tflops | 30.839081833 TFLOP/s/group | 30.839904000 / 30.839988500 / 30.837353000 | 按发布原样本重算 |
| 2 SM，N=256，depth=256 | 组内热循环算力 ÷ 活跃 SM 数 · loop_tflops | 15.419540917 TFLOP/s/SM | 15.419952000 / 15.419994250 / 15.418676500 | mean_loop_tflops_per_sm = 15.419541 |

<a id="independent-variation"></a>

## 与主测量相关的离散度和对照 · 三轮的离散度和独立比值

三个 campaign 中位的样本标准差：0.0 FLOP/cycle/SM。

**实机观测，统计窗口见各列**

| 配置 | 独立的计数或组间比值 |
| --- | --- |
| umma-1sm-64-4 | 2-SM/1-SM 整组工作速率 = 0.952786 |
| umma-2sm-64-4 | 2-SM/1-SM 整组工作速率 = 0.952786 |
| umma-1sm-64-16 | 2-SM/1-SM 整组工作速率 = 1.543791 |
| umma-2sm-64-16 | 2-SM/1-SM 整组工作速率 = 1.543791 |
| umma-1sm-64-64 | 2-SM/1-SM 整组工作速率 = 1.900632 |
| umma-2sm-64-64 | 2-SM/1-SM 整组工作速率 = 1.900632 |
| umma-1sm-64-256 | 2-SM/1-SM 整组工作速率 = 2.098059 |
| umma-2sm-64-256 | 2-SM/1-SM 整组工作速率 = 2.098059 |
| umma-1sm-128-4 | 2-SM/1-SM 整组工作速率 = 1.217824 |
| umma-2sm-128-4 | 2-SM/1-SM 整组工作速率 = 1.217824 |
| umma-1sm-128-16 | 2-SM/1-SM 整组工作速率 = 1.432943 |
| umma-2sm-128-16 | 2-SM/1-SM 整组工作速率 = 1.432943 |
| umma-1sm-128-64 | 2-SM/1-SM 整组工作速率 = 1.806466 |
| umma-2sm-128-64 | 2-SM/1-SM 整组工作速率 = 1.806466 |
| umma-1sm-128-256 | 2-SM/1-SM 整组工作速率 = 1.945335 |
| umma-2sm-128-256 | 2-SM/1-SM 整组工作速率 = 1.945335 |
| umma-1sm-256-4 | 2-SM/1-SM 整组工作速率 = 1.214929 |
| umma-2sm-256-4 | 2-SM/1-SM 整组工作速率 = 1.214929 |
| umma-1sm-256-16 | 2-SM/1-SM 整组工作速率 = 1.719686 |
| umma-2sm-256-16 | 2-SM/1-SM 整组工作速率 = 1.719686 |
| umma-1sm-256-64 | 2-SM/1-SM 整组工作速率 = 1.917619 |
| umma-2sm-256-64 | 2-SM/1-SM 整组工作速率 = 1.917619 |
| umma-1sm-256-256 | 2-SM/1-SM 整组工作速率 = 1.983712 |
| umma-2sm-256-256 | 2-SM/1-SM 整组工作速率 = 1.983712 |

## 相关实验与规格

[SMEM 到 TMEM 搬运与位移](E20029-tensor-memory-copy-and-shift.md) · [Tensor Core commit、wait 与 fence](E20030-tensor-core-commit-wait-and-fence.md) · [按 CTA group 与 SS/TS 选峰值](E20049-tensor-peak-by-cta-group-and-operand-source.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [LDGSTS、TMA 和 UMMA 的采集范围](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40005-async-copy-traffic-by-launch.md#traffic-window) · [扫描点、拟合与未给出的物理轴](../measurement/E20051-calibrated-sweep-coordinates-and-unknown-axes.md#axis-and-unit) · [FP4 MMA 操作数布局](E20041-fp4-matrix-operand-layout-and-scale.md#operand-layout)
