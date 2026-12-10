# E20006 TMEM 与寄存器之间的读写及等待

32x32b 的 TMEM load 依赖链每步 wait::ld，x1/2/4/8/16/32/64/128 的实测为 38/38/39/41/45/53/69/101 cyc。另一 x128 窗含寄存器压力和旁路工作，为 545.81 cyc。x8 单 warp 写 1024 B 含 wait::st 为 15.72 cyc，burst 发射为 4.33 cyc/st。

**何时将 x128 的 101 cyc 与 545.81 cyc 分列？**

<a id="tmem-ilp-and-port"></a>

## TMEM 的中性共跑、在途数与旧端口解释

32x32b.x8 每条传 32×8×4=1024 B。四个读 warp 独占 SM、ILP4、每轮 wait::ld 的一次测量有 1134.8 B/cyc/SM。早期 MMA 共跑窗曾报 177.5 B/cyc/SM；将 1024/177.5≈5.77 cyc/x8 解释成共享物理读端口占用的模型，已被后来的中性共跑对照推翻。早期仅发 MMA 而不 commit 的模式还会停滞。

让另一个 warp 只做寄存器 FFMA，不碰 TMEM、SMEM、全局内存或屏障。在 ILP4 下 TMEM 读/写为 112.7/112.2 B/cyc/SM，ILP8 为 209.7/209.8；同一比较让另一个 warp 发 MMA、周期性 commit 且不逐组等，读为 174.0（ILP4），高于中性 112.7。独占 SM 的数值同时改变了活跃 warp 的组合，不能隔离出 MMA 争端口的代价。

四个读 warp 维持 ILP=4 时，在途量 4×4×1024=16384 B，中性读 16384/112.7≈145 cyc；原试验对 ILP 1/2/4/8 分别反解 123/123/145/156 cyc。这个估计是完成时延与在途独立工作的关系，随 xN、ILP 与共跑方式选择自己的时窗。附表仅为能直接配对的带宽填数；空格保留了对应工作条件未给出的测量。[能配对的中性读写、活跃 MMA 和推算延迟](E20006-tmem-ilp.tsv)

<a id="load-wait"></a>

## 读回、wait 与寄存器足迹

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / TMEM rd | 1800000000000.0 B/s/SM 实测 / 程序/模型引用，代码/跨架构表 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| tmem | 作者 TMEM 资源为 512 列、256 KB/SM。 tcgen05.ld 的约 6.56 TB/s 与 TC↔TMEM 的内部读写模型 16/8 TB/s 属不同路径。 M=128 与另一 layout 的 lane permutation 为模型，地址映射仍待读回。 |

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| `tmem_access_model.exclusive_sm_figures_not_usable.isolated_read_Bpcyc_per_sm.curve` | 0→89.2，1→554.9，2→1013.1，3→1613.7 | 单位 B/cyc/SM · 未确定 |
| `tmem_access_model.little_law.curve_with_mma.curve` | 0→45.4，1→88.3，2→174.0，3→272.5 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |
| `tmem_access_model.little_law.curve_with_neutral_warp.curve` | 0→33.3，1→66.6，2→112.7，3→209.7 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

条件与窗口：workload=[warp 对照, ILP 1/2/4/8]，probe=[tmem_bw_probe]

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| TMEM 访问模型 / little law / latency cyc | 约 145 cyc，ILP4 在途字节除以读带宽的推算 |
| TMEM 访问模型 / read write symmetric | True 实测 |
| TMEM 访问模型 / regime | latency_bound 实测 |

TMEM 连发 1、4、16、64 条时，整窗周期应如何换算成每条均摊？

TMEM LD 32x32b.x1 的 NB=1/4/16/64，issue 整窗为 8/11/23/71 cycles。 分别除以 NB 得 8/2.75/1.4375/1.109375 cyc/条。 该探针边际斜率约为 1 cyc/条。 按有名 cell 的 burst、另一 warp 工况引用。 工况显示精度另保留，NB=1 时两种分母数值恰同。

区分发起一个 TMEM load、等待 load、以及将结果用于后续运算。 shape、.xN、寄存器足迹都可能改变窗口。

| 结果 | 判定方法 |
| --- | --- |
| 行基址加 16 时运行报告错位，加 32/64 可用，每线程映射还依赖 lane ID。 | E_addr probe，方法类别见本行报告方法/试验名 |
| b32 的 st→ld 随机往返保持全部 32 位。 | many roundtrip probes，方法类别见本行报告方法/试验名 |
| 没有 wait::ld 时寄存器真依赖的消费指令仍等到 LDTM 产出。 | G1 random, 3 seeds (0/1024 mismatch)，随机输入/种子 |
| wait::ld 等待该执行线程此前发出的全部 ld，.sync 需要 warp 参与。 | I2/G2 spec + G-consistent，与规格/库对照 |
| 32x32b 的依赖链含 wait::ld，x1/2/4/8/16/32/64/128 为 38/38/39/41/45/53/69/101 cyc。 | L1 %clock64 dep chain，clock64 计时 · dimensions=[32x32] · 显式依赖链 |
| 以 38 cyc 延迟除约 3.6 cyc 发射间隔推估可在途约 10 条读。 | L3，方法类别见本行报告方法/试验名 |
| 依赖读含 wait 约 36.9 cyc，写含 wait 的差分值约 15.4 cyc。 | L6, 3 runs，方法类别见本行报告方法/试验名 · 显式依赖链、完成往返 |

32x32b 依赖+wait::ld，八个 x1…x128 宽度得 38/38/39/41/45/53/69/101 cyc。另一个 x128 格 545.81 cyc 含旁路工作。用来说明探针污染。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 ld | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 ld | TMEM 到寄存器的形状/列、lane 映射、打包、依赖延时及实际读带宽。 [nvcc 13.2.51, compute_103a, sm_103a]，[16b, 13.2] |
| tcgen05 ld | 仅对比了可用 ptxas 12.9/13.2，生成码相同，其他版本没有测试。 [ptxas 12.9]，[12.9/13.2] |
| tcgen05 ld | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | TMEM 宽读可拆多条。 burst 的最小每次间隔和带 wait 的寄存器依赖链分开，宽依赖值受消费寄存器影响。 |
| memory | GPU3 补测的单发 RMW、LDSM、TMA 和 TMEM 写可各与旧值对账，cp.async.bulk linear 在充分流水与不同 tile 下另见约 6.6–7.0 TB/s。 |
| memory | 宽 x64/x128 的依赖使用试验受寄存器压力污染，以逐宽度依赖链为对照。 |
| gap spec | F12 为宽 TMEM 读补依赖链，寄存器压力构成测法限制。 |
| 交叉测量 | 新增实测包括 atom 回程 532.7 cyc、ldmatrix 39.5 cyc、TMEM st 完成 15.7 cyc。 |
| 交叉测量 | 早期未覆盖列表随 F1–F12 后续结果更新，宽 TMEM 读的复杂量测仍受寄存器影响。 |

载入后是否等待并消费、每 lane 的寄存器数和 .xN 会改变结果。 用单 warp 的 burst 率估发射，用有依赖消费的时间窗估可见延迟。

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| LDTM 16x256b.x1 18.11 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [18.11, 18.11], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x16 139.2 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [139.17, 139.17], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x2 26.03 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [26.03, 26.03], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x4 42.03 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [42.03, 42.03], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 16x256b.x8 74.41 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [74.41, 74.41], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x1 11.44 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [11.44, 11.44], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x128 76.41 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [76.41, 76.41], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x16 18.25 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [18.25, 18.25], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x2 11.58 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [11.58, 11.58], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x32 26.99 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [26.99, 26.99], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x4 12.45 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [12.45, 12.45], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x64 43.73 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [43.73, 43.73], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |
| LDTM 32x32b.x8 14.38 cycles / dependent step | slope in U of tcgen05.ld + wait::ld + consume，per-card [14.38, 14.38], n=6144 per GPU uses scoreboard round trip, distinct from independent issue，shape alone does not establish pack::16b |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / TMEM / multi phase threshold tile shape | "128x128" 据规格推导 | — |
| SM / TMEM / read bw tb per s per sm | 16.0 据规格推导 | — |
| SM / TMEM / tcgen05 ld read bw tb per s per sm | 6.56 实测 | — |

[E20006 tcgen05 ldst · 测量与输入条件](#tcgen05-ldst-conditions)

<a id="store-issue"></a>

## 写入发射与尾端等待

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / 带宽 / TMEM / read write symmetric | True 实测 | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / TMEM wr | 1024.0 B/cyc/SM 实测 / 程序/模型引用，代码/跨架构表 |

| 参数、探针或派生请求 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| arch/issue_cost.tmem_st.default.issue_occupancy_cyc | 4.0 cyc/instr 实测 | [nrep=4000, 2-warp, R4, grid=1]，4.12 cyc 和 4.0 cyc/instr 来源于两种独立探针，后者 GPU2、nrep4000，前者 burst 以 wait::st 收尾。 |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| memory system / HBM / total bw tb per s | 6.92 TB/s 实测 |
| memory system / HBM / total capacity gb | 288 GB 实测 |
| memory system / L2 / partitions | 4 count 据规格推导 |
| memory system / L2 / total capacity mb | 126.5 MB 实测 |
| memory system / nvlink / total bw gbps per dir | 956.25 GB/s 实测 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| mma tmem write port / contends with tcgen05 st | false 实测 | — |

x8、1 warp、1024 B，一组格含 wait::st 得 15.72 cyc，burst 间隔 4.33 cyc/st。另一个 256 写最后一次等的 x8 约 4 cyc/st。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tcgen05 st | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tcgen05 st | 寄存器到 TMEM 的布局和完成，按有效字节和尾等待解释发起。 [nvcc 13.2.51, compute_103a, sm_103a]，[16b, 13.2] |
| tcgen05 st | 寄存器尾声可做任意缩放/偏置/激活，与仅决定累加的 scaleC 不等价，每八列约 55 cyc 是部件成本。 [~55 cyc, 8, ~37, ~15] |
| tcgen05 st | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 32x32b.x128 st + wait::st 75.0 cycles/step | tmem2-105 pair，slope over U=4,8,16，x128（store with wait，not store issue） |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / TMEM / tcgen05 st write bw tb per s per sm | 1.79 实测 | — |
| SM / TMEM / write bw tb per s per sm | 8.0 据规格推导 | — |

[E20006 tcgen05 st · 助记符、SASS 与时间窗](#tcgen05-st-variants) · [E20006 tcgen05 ldst · 测量与输入条件](#tcgen05-ldst-conditions)

<a id="tmem-bandwidth-and-layout"></a>

## tmem_bandwidth：按下标读曲线

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| 由旧读带宽折算的 x8 间隔 | 独占约 0.90、旧共跑约 5.77 cyc/x8 | 物理端口占用解释已被[中性共跑对照](#tmem-ilp-and-port)推翻。 |
| `tmem_bandwidth.read.warp_scaling.curve` | 0→283.7，1→562.6，2→1134.8 | 未注明单位，下标为返回顺序，物理轴未列 · 未确定 |

条件与窗口：gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，workload=[ILP=4, NREP=3000]，probe=[tmem_bw_probe]，dimensions=[32x32, 1024 B]

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| tmem bandwidth / read / coactive with mma | 早期特定共跑记录 177.5 B/cyc/SM；中性对照见上 |
| tmem bandwidth / read / isolated Bpcyc per sm | 1134.8 B/cyc/SM 实测 |
| tmem bandwidth / read / pipe occupancy cyc per x8 | 旧折算 5.77 cyc/x8；物理端口占用解释已撤回 |
| tmem bandwidth / write / Bpcyc per sm 4warp | 472.2 B/cyc/SM 实测 |
| tmem bandwidth / write / read write ratio | 2.4 x 实测 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| tmem layout / accumulator readout / layout F / perf consequence | layout F 的结果读出只用一半 datapath。 实测 | probe=[mma_shape_probe] |

<a id="tcgen05-ld-variants"></a>

## tcgen05 ld · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.ld.16x256b.x32` | 作者未给 | latency=293 cyc [cyc] |
| `tcgen05.ld.32x32b` | 作者未给 | bandwidth=1.8 TB/s/SM [TB/s/SM] |
| `tcgen05.ld.32x32b.x128` | 作者未给 | latency=101 cyc [cyc] |
| `tcgen05.ld.32x32b.x8` | 作者未给 | throughput=4.7 cyc/load [cyc/load] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.ld.16x256b.x32` | 实测 latency 293 cyc | 旁证 · 每线程同为 128 个寄存器时，32x32b.x128 为 101 cyc，16x256b.x32 为 293 cyc。 |
| `tcgen05.ld.32x32b.x128` | 实测 latency 101 cyc | 旁证 · L1 %clock64 dep chain · 32x32b 的依赖链含 wait::ld，x1/2/4/8/16/32/64/128 为 38/38/39/41/45/53/69/101 cyc。 |
| `tcgen05.ld.32x32b.x8` | 实测 throughput 4.7 cyc/load（尾端等待） | 旁证 · L2 burst · 64 次 burst 末尾一次 wait，32x32b 的 x8/16/32/64/128 为 4.7/14/22/38/80 cyc/load。 32x32b.x8 的 pack 对无 pack，吞吐为 8.2 对 4.7 cyc/load、时延为 45 对 41 cyc。 |
| `tcgen05.ld.32x32b` | 实测 bandwidth 1.8 TB/s/SM | 旁证 · L5 from M1 saturation · 4 warp 读约 888 B/cyc/SM，按该时钟约 1.80 TB/s/SM、148 SM 折算约 267 TB/s。 |

<a id="tcgen05-st-variants"></a>

## tcgen05 st · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `tcgen05.st.32x32b` | 作者未给 | latency=15 cyc [cyc] |
| `tcgen05.st.32x32b.x8` | 作者未给 | throughput=4 cyc/st [cyc/st] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `tcgen05.st.32x32b.x8` | 实测 throughput 4 cyc/st（尾端等待） | 旁证 · F2 · 256 条写末尾一次 wait，x1/x8/x32 的持续间隔约 2/4/16 cyc/st。 D2 · 128×16 BF16 A 共 4096 B，四 warp 并行各写 x8，按该持续间隔约 1024 B/cyc。 |
| `tcgen05.st.32x32b` | 实测 latency 15 cyc（显式依赖链） | 旁证 · F1 · 32x32b.x1/x8/x32 写加 wait 的依赖完成分别约 12/15/27 cyc。 |

<a id="tcgen05-ld-machine-code"></a>

## tcgen05 ld · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| TMEM 读编为 LDTM，16x32bx2 形态拆两条，其余测试形态单条。 | cuobjdump --dump-sass，SASS 静态检查 · dimensions=[16x32] |
| 16x32bx2 的两条 LDTM 分别服务前后半 warp，第二条使用半区偏移。 | SASS dump，SASS 静态检查 · dimensions=[16x32] |
| 32x32b 用基本 LDTM，16x64/128/256b 用对应 datapath 宽度修饰。 | SASS dump，SASS 静态检查 · dimensions=[32x32, 16x64, 16x128, 16x256] |
| .xN 选择宽度，pack 添加 PACK16BIT，带规约的读用 LDTM.STAT。 | SASS dump，SASS 静态检查 · dimensions=[16b] |
| 半区立即数 16 在 SASS 地址中体现为 +0x10，单位是列。 | SASS dump，SASS 静态检查 |
| 将 PTX 版本降至 8.8 后，对照 ptxas 12.9 和 13.2 的相关 LDTM 编码一致。 | P4 ptxas 12.9 vs 13.2 diff，编译可接受性 |
| 寄存器数随形状分别为 num、2num、4num，合法最大 num 因此为 128、64、32。 | ptxas compile sweep，编译可接受性、参数扫量 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] |
| 所有合法形状/num 均可带 pack::16b，结果寄存器数维持不变。 | ptxas packsweep，编译可接受性、参数扫量 · dimensions=[16b] |
| PTX 8.8 的 ld.red 限 32x32b 或 16x32bx2，且 num 至少为 x2。 | ptxas sweep + spec，编译可接受性、参数扫量、与规格/库对照 · dimensions=[32x32, 16x32, 16x64, 128b, 256b] |

<a id="tcgen05-ld-operands-and-participants"></a>

## tcgen05 ld · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| -O0 和 -O3 的 LDTM 形态及条数一致。 | compile sweep A7，编译可接受性、参数扫量 |
| 32x32b 中线程 L 的第 b 个寄存器来自行 L、列 base+b。 | cell-encoding fingerprint decode + random reverify (../ )，随机输入/种子、运行返回/正确性 · dimensions=[32x32] |
| 16x64b 行为 (L>>2)+8*(L&1)，列为 base+2b+((L>>1)&1)。 | fingerprint decode + random reverify，随机输入/种子、运行返回/正确性 · dimensions=[16x64, 2b] |
| 16x128b 的寄存器 2b+h 取行 (L>>2)+8h、列 base+4b+(L&3)。 | fingerprint decode + random reverify，随机输入/种子、运行返回/正确性 · dimensions=[16x128, 2b, 4b] |
| 16x256b 的寄存器 4b+2h+e 取行 (L>>2)+8h、列 base+8b+2*(L&3)+e。 | fingerprint decode + random reverify，随机输入/种子、运行返回/正确性 · dimensions=[16x256, 4b, 8b] |
| 16x32bx2 取行 L&15、列 base+off*(L>>4)+b。 | fingerprint decode + random reverify，随机输入/种子、运行返回/正确性 · dimensions=[16x32] |
| 形状里的 16 指 TMEM 行数，执行 .sync 的 warp 仍有 32 个线程。 | map decode，方法类别见本行报告方法/试验名 · [shape = 16, 2 threads] |
| 半区立即数的单位为列，1/4/64 偏移分别取对应列。 | random reverify，随机输入/种子、运行返回/正确性 · dimensions=[16x32] |
| 每个 num 块占 W=shape_bits/32 个连续列，先排块，再排半区与列对。 | random reverify .x2/.x4 per shape，随机输入/种子、运行返回/正确性 · workload=[block ordering, block b, block by] |
| pack::16b 将两相邻列的低半字并入一个寄存器，覆盖列数加倍。 | D_pack tagged-halves probe，方法类别见本行报告方法/试验名 · dimensions=[16b] |
| 偶数列低 16 位放结果低半，奇数列低 16 位放结果高半。 | D_pack probe，方法类别见本行报告方法/试验名 |
| ld.red 对每个 lane 自身的 num 列取极值，同时返回原读向量。 | H_red random data + host FP model，随机输入/种子、host/CPU 参考 |
| 规约输出寄存器的预置值不影响结果。 | H_red REDIN=1，方法类别见本行报告方法/试验名 |
| 受测 u32/s32/f32 极值正确，f32 的 abs 在归约前应用，NaN 修饰控制传播。 | H_red random, 2 seeds，随机输入/种子 |
| 带 red 的 xN 要求目的访问列按 num 对齐，普通 ld 未见同样约束。 | runtime L-extra，方法类别见本行报告方法/试验名 |
| 16x32bx2.red 的两半各自在自己的列区间内归约。 | random, 3 seeds (H_red x2red)，随机输入/种子 · dimensions=[16x32] |
| taddr 为 32 位，高 16 位表示 lane 基址、低 16 位表示列。 | E_addr probe + spec，与规格/库对照 |
| warp w 默认访问 32w 至 32w+31 行，各 warp 可以传同一 alloc 基址。 | probe + spec §9.7.17.8.1，与规格/库对照 · workload=[Warp w, warp chunk, warp ID, warps pass] |
| 逐 lane 提供不同列时观测到全 warp 取 lane 0 的列，无运行错误。 | E5/E6 probe，方法类别见本行报告方法/试验名 |
| 分配内未写列读到零，越分配界可静默读到其他内容。 | E3/N1 probe，方法类别见本行报告方法/试验名 |
| 多次读之间省略逐条 wait，受测列循环与一次 x32 均正确。 | G6 random，随机输入/种子 |
| 同线程 ld→st 无 wait 的 3 个种子均读到旧值，PTX 顺序保证仍需独立判断。 | G4，方法类别见本行报告方法/试验名 |
| 同线程 st→ld 无 wait 的 3 个种子均看到新值，这只是该测试的观测。 | J3，方法类别见本行报告方法/试验名 |
| 读出的值选择 MMA A 描述符，省略 wait::ld 的三个种子仍有 2048/2048 个结果正确。 | G3，方法类别见本行报告方法/试验名 |
| 小 K=16 的 MMA→ld 对照中有无 after_thread_sync 均读对，时序样本不足以推广。 | J1, 5 runs each，方法类别见本行报告方法/试验名 · [K=16] |
| 没有先行操作时 wait::ld 和 wait::st 都可返回。 | I3，方法类别见本行报告方法/试验名 |
| 读和写分开追踪，wait::ld 与 wait::st 不能互换。 | I1 spec §9.7.17.6.2.1，与规格/库对照 · 完成往返 |
| commit 追踪 MMA/cp/shift，ld/st 的完成分别由 wait::ld/st 处理。 | G5 spec，与规格/库对照 · 完成往返 |
| 首批约 16–32 条较慢，正式矩阵使用预热后结果。 | L4，方法类别见本行报告方法/试验名 · 初次冷态 |
| clock64 与 CUDA event 对照得到约 2.03 GHz。 | 未明示，原记录未给 · timing=[clock64, cudaEvent]，dimensions=[2.03 GHz] |
| 只分配 32 列却读取列 200，可静默返回零或其他数据。 | N1，方法类别见本行报告方法/试验名 |
| 未调用 alloc 且以 taddr=0 发 ld 的这次测试读到零。 | N4，方法类别见本行报告方法/试验名 |
| 对已 dealloc 区域再发 ld 的测试超时。 | N5，方法类别见本行报告方法/试验名 |
| 只有半个 warp 走到 .aligned 的 ld，测试挂起。 | N9，方法类别见本行报告方法/试验名 · [32 lanes] |
| 另半 warp 已退出时该样本返回错误的列数据，未出现前一种挂起。 | N10, 3 runs，方法类别见本行报告方法/试验名 · dimensions=[32x32] |
| 本次 M=64 Layout F 的 D 用 32x32b 读回，前 16 个线程有效、后 16 个为零。规范允许 0/16 两种对齐，例 m=37 可落在物理 TMEM lane 69 或 85。[两种布局的地址演算](../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#layout-f)。 | M=64 MMA 行标记实验，用 .32x32b 读回 D（原方法标签 `F8- mma m-tag probe`；该行未给输入 dtype）。 |
| ld 的 .cta_group::1 修饰在汇编时报错，只能直接读本 CTA 的 TMEM。 | O1 syntax + architectural，方法类别见本行报告方法/试验名 |
| 每 SM 共 512 列 TMEM，同驻留 CTA 以各自的 alloc 分配。 | M2 architectural，方法类别见本行报告方法/试验名 · [SM: 512] |

<a id="tcgen05-ld-invalid-inputs"></a>

## tcgen05 ld · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 每线程结果向量最多 128 个寄存器，256 个的组合汇编失败。 | ptxas sweep，编译可接受性、参数扫量 · dimensions=[16x128, 16x256] |
| 形状与 num 不属于允许矩阵时 ptxas 拒绝。 | N2/A，方法类别见本行报告方法/试验名 |

<a id="tcgen05-ld-issue-rate"></a>

## tcgen05 ld · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 另一 warp 并发执行 400 条 ld 时，本 warp 的 wait::ld 仍为约 7 cyc。 | I4, 3 runs，方法类别见本行报告方法/试验名 |
| 每线程同为 128 个寄存器时，32x32b.x128 为 101 cyc，16x256b.x32 为 293 cyc。 | L1，方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x256] |
| 64 次 burst 末尾一次 wait，32x32b 的 x8/16/32/64/128 为 4.7/14/22/38/80 cyc/load。 | L2 burst，方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x256] · 尾端等待 |
| 32x32b.x8 的 pack 对无 pack，吞吐为 8.2 对 4.7 cyc/load、时延为 45 对 41 cyc。 | L7，方法类别见本行报告方法/试验名 · dimensions=[16b, 32x32] |
| 32x32b.x8 的读内归约对普通读增加约 0.2 cyc。 | L8，方法类别见本行报告方法/试验名 · dimensions=[32x32] |
| 1/2/4 warp 各做 256 条 32x32b.x8 时每 warp 均约 1180 cyc。 | M1，方法类别见本行报告方法/试验名 · [4 warps, 32-lane]，workload=[warps each, warp reads]，dimensions=[32x32] |
| 与 MMA 并行时 TMEM 读 2.07 cyc/load，空闲及整数自旋对照为 4.54。 | M3，方法类别见本行报告方法/试验名 |
| 与 cp 并行时读仍约 4.54 cyc/load，cp 的工作窗口覆盖读 burst。 | M4，方法类别见本行报告方法/试验名 · 尾端等待 |
| 4 warp 读约 888 B/cyc/SM，按该时钟约 1.80 TB/s/SM、148 SM 折算约 267 TB/s。 | L5 from M1 saturation，方法类别见本行报告方法/试验名 · [4-warp]，workload=[warp saturation]，dimensions=[888 B] |

<a id="tcgen05-st"></a>

## tcgen05 st：按拼法选择计量窗口

先看 TMEM 的写入形态及何处 wait::st，单次提交、背靠背发射和可见完成分别选窗。

<a id="tcgen05-st-machine-code"></a>

## tcgen05 st · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| TMEM 写对应 STTM，受测基本编码为 0x79ed。 | cuobjdump，SASS 静态检查 |
| 同族 的 STTM 助记符由另一 finding 重述。 | SASS，SASS 静态检查 |
| wait::st 编为 FENCE.VIEW.ASYNC.T，单独 st 后编译器没有隐式 wait。 | A6 SASS，SASS 静态检查 |
| 写的半字展开用 unpack::16b，生成 EXPAND16BIT，pack::16b 在写上被拒。 | A3 ptxas + spec §9.7.17.8.4，编译可接受性、与规格/库对照 · dimensions=[16b] |
| 32x32b 用基础 STTM，16x64/128/256b 对应各 datapath 宽度，xN 另给寄存器组数。 | A4 SASS，SASS 静态检查 · dimensions=[32x32, 16x64, 16x128, 16x256] |
| 16x32bx2 拆前后半 warp 两次 STTM，第二次地址有半区列偏移。 | A5 SASS，SASS 静态检查 · dimensions=[16x32] |
| 16x32bx2 的写按 taddr、半区立即数、源寄存器顺序排列。 | A2 ptxas，编译可接受性 · dimensions=[16x32] |
| 写和读共享形状×num 上限，每线程最多 128 个寄存器。 | A1 ptxas sweep，编译可接受性、参数扫量 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] |
| st 使用 .b32、.sync.aligned，不接受 red 或 cta_group，展开用 unpack::16b。 | A7 ptxas，编译可接受性 · dimensions=[16b] |

<a id="tcgen05-st-operands-and-participants"></a>

## tcgen05 st · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 形状要求与寄存器数量不等时汇编报错。 | A8/G1，方法类别见本行报告方法/试验名 |
| 对同形状，写入单元按与 ld 相同的线程、寄存器到行列公式定位，见读族 –。 | B1 fingerprint decode via known `.32x32b` ld map + matched random roundtrip，随机输入/种子 · dimensions=[32x32, 16x64, 2b, 16x128, 4b, 16x256, 8b, 16x32] |
| 37 个合法普通组合用两个随机种子写回再读，全数通过。 | B1a，方法类别见本行报告方法/试验名 · dimensions=[32x32] |
| unpack::16b 将源高低半字分别写入相邻两列的低半字，各列高半清零。 | B2，方法类别见本行报告方法/试验名 · dimensions=[16b] |
| 写 unpack 后用读 pack 回收，在两种形状和三个种子上位级相同。 | B2，方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x128] |
| 16x32bx2 避免两半覆盖需要 off≥num，unpack 时需 off≥2num。 | B1b random sweep，随机输入/种子、参数扫量 · dimensions=[16x32] |
| 故意用等寄存器数的其他形状读回出现 96–254 个错误，配对形状全部正确。 | B1c，方法类别见本行报告方法/试验名 |
| 每 lane 的寄存器数按形状为 num、2num 或 4num，上限 128。 | B5/A，方法类别见本行报告方法/试验名 · dimensions=[32x32, 16x64, 16x32, 16x128, 16x256] |
| STTM 异步返回，完工由 wait::st 追踪。 | C1，方法类别见本行报告方法/试验名 · 完成往返 |
| 同线程写后直接读，3 个种子有无 wait 均看到新值，范围限本次观测。 | C3，方法类别见本行报告方法/试验名 |
| 同线程读后覆盖，无 wait::ld 仍读得旧值、末读新值，协议仍以规定的 wait 为准。 | C5，方法类别见本行报告方法/试验名 |
| 将 A 用 32x32b 写 TMEM，3 个种子的 MMA 结果均 8192/8192 且最大误差零。 | D1，方法类别见本行报告方法/试验名 · dimensions=[32x32] |
| K-major BF16 A 的列 c 以一对半字容纳 A[m,2c] 与 A[m,2c+1]。 | D1，方法类别见本行报告方法/试验名 · dimensions=[32x32] |
| 128 列的单次分配内，A 占 [0,8)，D 位于列 64，两者正确共存。 | D3，方法类别见本行报告方法/试验名 |
| MMA 后读回、做 scale+bias、写回、wait::st、再累加 MMA，3 个种子全对。 | E1，方法类别见本行报告方法/试验名 |
| 同区域按顺序多次 st，再 wait::st 后观察到最后一次写入。 | E3/C5 WAR，方法类别见本行报告方法/试验名 |
| 分配 32 列但写列 200、500 可静默完成。 | G2，方法类别见本行报告方法/试验名 |
| 没有 alloc 且以 taddr=0 写入时未报告错误。 | G2，方法类别见本行报告方法/试验名 |
| 用 16x64b 写后改按 32x32b，仅 1/64 正确，同形状读回为 64/64。 | G3 random，随机输入/种子 · dimensions=[16x64, 32x32] |
| 写后无 wait 即交 MMA 读取属竞态，小样本通过未建立顺序保证。 | G4/E caveat，方法类别见本行报告方法/试验名 |
| 释放 TMEM 后再写的用例超时。 | G5，方法类别见本行报告方法/试验名 |
| 只有 16/32 lane 执行 .sync.aligned 写入的用例挂起。 | G6，方法类别见本行报告方法/试验名 · [32 lanes] |

<a id="tcgen05-st-dependency-latency"></a>

## tcgen05 st · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| ptxas 12.9/13.0/13.2 的 STTM 与等待编码一致，13.2 的 O0/O3 对照亦一致。 | A9，方法类别见本行报告方法/试验名 · toolkit=[ptxas 12.9] |
| 没有先行写的 warp 等待约 11 cyc，另一 warp 连发 400 条写时相同。 | C2，方法类别见本行报告方法/试验名 · workload=[warp that, warp idle] |
| 32x32b.x1/x8/x32 写加 wait 的依赖完成分别约 12/15/27 cyc。 | F1，方法类别见本行报告方法/试验名 · dimensions=[32x32] · 显式依赖链、完成往返 |

<a id="tcgen05-st-issue-rate"></a>

## tcgen05 st · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 128×16 BF16 A 共 4096 B，四 warp 并行各写 x8，按该持续间隔约 1024 B/cyc。 | D2，方法类别见本行报告方法/试验名 · [4 warps]，workload=[warps each]，dimensions=[128×16, 4096 B, 32x32, 1024 B] · 完成往返 |
| 256 条写末尾一次 wait，x1/x8/x32 的持续间隔约 2/4/16 cyc/st。 | F2，方法类别见本行报告方法/试验名 · 尾端等待 |
| 写的时延及发射开销随总寄存器数和数据量而变。 | F5，方法类别见本行报告方法/试验名 |
| 256 次 x8 写基线 4.04 cyc/st，同时读 400 次时为 4.18，整数自旋对照 4.04。 | F3，方法类别见本行报告方法/试验名 · dimensions=[32x32] · 尾端等待 |
| 与 64 或 256 个 MMA 并行时均约 4.05 cyc/st，基线 4.04。 | F4，方法类别见本行报告方法/试验名 |

<a id="tcgen05-st-invalid-inputs"></a>

## tcgen05 st · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 写列 1000、5000 越出物理 TMEM，会在执行时报非法访问。 | G2，方法类别见本行报告方法/试验名 |

<a id="tcgen05-ldst-conditions"></a>

## tcgen05 ldst · 测量与输入条件

共同输入：shape=32x32b，格式=b32，稀疏性=dense。

固定条件：工况未给具体计时边界，burst 取 m4_conflict/cyc_per_op_burst，真正依赖链取 m5_latency_cyc。 宽读另核寄存器消费。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| tcgen05.ld.32x32b.x32 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=32，regs_per_lane=32，bytes_per_op=4096，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 4096；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.74；Bcyc_singlewarp=1494.9 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x64 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，同源码操作拆成多条 · 活动 warp=1，lanes=32，xN=64，regs_per_lane=64，bytes_per_op=8192，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 8192；conflict/cyc_per_op_burst (cyc/op (burst)) = 8.04；Bcyc_singlewarp=1018.9 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x8 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测 · 活动 warp=2，lanes=32，xN=8，bytes_per_op=1024，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0 | — |
| tcgen05.ld.32x32b.x2 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=2，regs_per_lane=2，bytes_per_op=256，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 256；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0；Bcyc_singlewarp=128.0 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x8 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测 · 活动 warp=1，lanes=32，xN=8，bytes_per_op=1024，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0 | — |
| tcgen05.ld.32x32b.x128 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，同源码操作拆成多条 · 活动 warp=1，lanes=32，xN=128，regs_per_lane=128，bytes_per_op=16384，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 16384；conflict/cyc_per_op_burst (cyc/op (burst)) = 16.03；Bcyc_singlewarp=1022.1 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x128 · ["LDTM.x128"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，measured-qualitative，混入旁路工作 · 寄存器压力，比较 shape、.xN、生产者、独立 LD 间隔、ld+wait+consume 或 st+wait 组合窗，不能因 .xN 相同而合成同次测量。 · 活动 warp=1，lanes=32，xN=128，regs_per_lane=128，bytes_per_op=16384，访问模式=TMEM col-sequential(dep-chain)，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 16384；返回延迟=545.81 cyc | — |
| tcgen05.ld.32x32b.x4 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=4，regs_per_lane=4，bytes_per_op=512，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 512；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0；Bcyc_singlewarp=256.0 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x1 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=1，regs_per_lane=1，bytes_per_op=128，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 128；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0；Bcyc_singlewarp=64.0 B/cyc (1 warp) | — |
| tcgen05.st.32x32b.x8(STTM) · ["STTM.","UTCATOMSWS.FIND"] · reg→TMEM / TMEM / store / default，实测，完成窗口 · warp=1，xN=8，bytes_per_op=1024，访问模式=TMEM col-write，对齐=natural，执行单元=tcgen05 engine | 事务大小 (B) = 1024；返回延迟=15.72 cyc，conflict/latency_incl_waitst_cyc=15.72 cyc，conflict/burst_throughput_cyc_per_st=4.33 cyc/st | — |
| tcgen05.ld.32x32b.x8 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测 · 活动 warp=4，lanes=32，xN=8，bytes_per_op=1024，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0 | — |
| tcgen05.ld.32x32b.x16 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=16，regs_per_lane=16，bytes_per_op=2048，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 2048；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.25；Bcyc_singlewarp=910.2 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.x64 · ["LDTM.x64"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，measured-qualitative，混入旁路工作 · 寄存器压力，比较 shape、.xN、生产者、独立 LD 间隔、ld+wait+consume 或 st+wait 组合窗，不能因 .xN 相同而合成同次测量。 · 活动 warp=1，lanes=32，xN=64，regs_per_lane=64，bytes_per_op=8192，访问模式=TMEM col-sequential(dep-chain)，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 8192；返回延迟=146.07 cyc | — |
| tcgen05.ld.32x32b.x8 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测 · 活动 warp=8，lanes=32，xN=8，bytes_per_op=1024，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | conflict/cyc_per_op_burst (cyc/op (burst)) = 2.68 | — |
| tcgen05.ld.32x32b.x8 · ["LDTM.","LDTM"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 · 活动 warp=1，lanes=32，xN=8，regs_per_lane=8，bytes_per_op=1024，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 事务大小 (B) = 1024；conflict/cyc_per_op_burst (cyc/op (burst)) = 2.0；Bcyc_singlewarp=512.0 B/cyc (1 warp) | — |
| tcgen05.ld.32x32b.xN · ["LDTM","LDTM.x8","LDTM.x32"] · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，measured-qualitative，依赖链 · 混入旁路工作，比较 shape、.xN、生产者、独立 LD 间隔、ld+wait+consume 或 st+wait 组合窗，不能因 .xN 相同而合成同次测量。 · 活动 warp=1，lanes=32，xN=[1, 8, 32]，bytes_per_op=[128, 1024, 4096]，访问模式=TMEM col-sequential (dep-chain via loaded d0)，对齐=TMEM 32b cell，执行单元=tcgen05/TMEM | 返回延迟/dep_use_incl_waitld/x1=28.28 cyc，返回延迟/dep_use_incl_waitld/x8=36.78 cyc，返回延迟/dep_use_incl_waitld/x32=80.78 cyc | — |

<a id="tcgen05-ldst-missing-fields"></a>

## tcgen05 ldst · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| tcgen05.ld.32x32b.x32、tcgen05.ld.32x32b.x64、tcgen05.ld.32x32b.x2、tcgen05.ld.32x32b.x128、tcgen05.ld.32x32b.x4、tcgen05.ld.32x32b.x1、tcgen05.ld.32x32b.x16、tcgen05.ld.32x32b.x8 | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct 为 null | 8 |
| tcgen05.ld.32x32b.x8 | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct、txn_bytes 为 null | 4 |
| tcgen05.ld.32x32b.x128、tcgen05.ld.32x32b.x64 | bw_gbps、conflict、occupancy_pct、sector_util_pct 为 null | 2 |
| tcgen05.st.32x32b.x8(STTM) | bw_gbps、occupancy_pct、sector_util_pct 为 null | 1 |
| tcgen05.ld.32x32b.xN | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 1 |

<a id="load-issue"></a>

## 加载发射与尾端等待

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 32x32b.x64 independent load interval 32.0 cycles/op | tmem2-104 pair，U=1,2，per author stable on both GPUs x128 could fit only U=1 in this throughput probe |
| 16x256b.x16 independent load interval 128.0 cycles/op | tmem2-104 pair，U=1,2,4，interval across two GPUs independent from ld;wait;consume slope |

## 相关实验与规格

[SMEM 到 TMEM 搬运与位移](E20029-tensor-memory-copy-and-shift.md) · [Tensor Core commit、wait 与 fence](E20030-tensor-core-commit-wait-and-fence.md) · [TMEM 分配与数据服务模型](../models/E20109-tensor-memory-allocation-copy-and-service.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [扫描点、拟合与未给出的物理轴](../measurement/E20051-calibrated-sweep-coordinates-and-unknown-axes.md#axis-and-unit) · [调度器放置与混合负载](../scheduling/E20015-warp-placement-and-contended-scheduler-issue.md#issue-cost-sweep) · [异步资源占用与探针干扰](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#async-occupancy-missing-fields) · [缓存驻留、驱逐与分区](../memory/E20018-cache-persistence-eviction-and-partitions.md#cache-and-memory-conditions) · [用 PTX 操作数核对 ld、st 和 cp 的方向](../../../../programming/ptx/E80007-tensor-memory-allocation-and-completion.md#tmem)
