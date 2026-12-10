# E20023 cluster 本地、远端 shared 与多播

同一 GPU、同一 cluster 的 32-bit 指针链访问本 CTA shared 为 38.01 cyc/load，访问另一 CTA 的 shared 为 201.01 cyc/load。8 CTA 的 multicast 可把一份 8192 B 源载荷送往 8 个目标；源端读流量、目标总写入和通知完成使用各自分母。

**同一链访问本地和 peer shared 各多久，向八个目标复制如何计数？**

<a id="local-and-remote"></a>

## 同一 GPU 上跨 CTA 的 DSMEM 依赖读

cluster_dim=2，单环 32-bit 指针追逐，每次 load 的结果给下一地址。读本 CTA shared 是 **38.01 cyc/load**，用 `ld.shared::cluster.b32` 读取同 cluster 另一驻留 CTA 的 shared 是 **201.01 cyc/load**。这对测格只区分本地与 peer，未按两个 SM 的物理距离分档，无法给出延迟随距离的曲线。[cluster shared 的原访问条件与流式读对照](E20023-cluster-shared-memory-and-multicast.md#dsmem-conditions)

另一种 peer 位于 GPU4↔GPU6 的 **global DRAM**。一 CTA × 128 线程，TMA 每次传 64 KiB 到本 CTA 的 SMEM，在途 1 个、200 tiles。本卡 DRAM 源为 138.71 GB/s、472.5 ns/call，对端 GPU DRAM 经 NVLink 为 30.24 GB/s、2167.5 ns/call。本地格的驻留标签与 `tmalocal, peer=0` 冲突，端点以实际模式及数据路径核定。[跨 GPU 的 TMA 两个源端，以及 CE 同时双向拷贝的独立窗口](E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-conditions)

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / DSMEM | B/s 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| dsmem bulk gb s | 42.0 GB/s 实测 / 程序/模型引用，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / cluster cga / cluster sync barrier cyc | 380 实测 | — |
| GPU / cluster cga / cluster sync vs block barrier x | 5 实测 | — |
| GPU / cluster cga / dsmem network / peer read bw bytes per cycle | 11 实测 | — |
| GPU / cluster cga / dsmem network / peer read latency cycles | 223 实测 | — |
| GPU / cluster cga / dsmem network / peer write bulk bandwidth gbps | 42 实测 | — |
| GPU / cluster cga / dsmem network / peer write bulk issue latency cycles | 48 实测 | — |
| GPU / cluster cga / dsmem network / scope | 在同一 cluster 内，mapa 可用本地共享存储指针和 peer rank 形成目标 CTA 地址。 这里的 cluster 边界限于一个 GPC。 未确定 | — |
| GPU / cluster cga / role | CGA 由 cluster launch 的多个 CTA 构成，可跨 SM、共享 DSMEM 寻址并执行 cluster.sync。 卡上物理组件数不能据 CGA 数计算。 未确定 | — |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.cluster_cga` | 同一 cluster 的 CTA 共同驻留后启动，可用 DSMEM、cluster.sync 和 rank。 可移植 cluster 上限 8 CTA，独立微测 此机的非可移植配置到 16。 用目标配置的 occupancy 检查准入。 |
| `gpu.cluster_cga.dsmem_network` | mapa 将本 CTA 的共享地址映射到同 cluster 的目标 rank。 文中 30–50 cycle 的来源是 Hopper，B300 该路径单独计时。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.cluster_cga` | 包含 gpu.cluster_cga.dsmem_network。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| cluster cga | 同一 cluster 的 CTA 共同驻留后启动，可用 DSMEM、cluster.sync 和 rank。 可移植 cluster 上限 8 CTA，独立微测 此机的非可移植配置到 16。 用目标配置的 occupancy 检查准入。 |
| dsmem network | mapa 将本 CTA 的共享地址映射到同 cluster 的目标 rank。 文中 30–50 cycle 的来源是 Hopper，B300 该路径单独计时。 |
| cluster cga | — |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| memory | Cluster peer 依赖链约 201 cyc，v4 流式 peer 约 18.4 B/cyc。 不同源宽度及本地路径各保留。 |
| memory | cluster 传输含 peer 写的 B/cyc 和多目标分发的有效带宽。总线字节取同次运行的 DRAM 计数。 |
| gap spec | F5 分开测 cluster peer 直写与 TMA multicast。 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| cluster dsmem | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| cluster dsmem | 核对 CTA 组坐标、分布式共享地址、到达等待、远端读写与资源协同。 [CUDA 13.2, ptxas 13.2, compute_103a, sm_103a]，[2, 2, 13.2, 13.2] |
| cluster dsmem | 未做多生产/消费者弱序试验，cluster2/4/8 的资源匹配开销曲线也缺。 [2/4/8] |
| cluster dsmem | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / shared / async bulk dsmem / available | true 实测 | [2 CTA] |
| SM / shared / async bulk dsmem / bandwidth gbps | 42 实测 | — |
| SM / shared / async bulk dsmem / issue latency cycles | 48 实测 | — |
| SM / tma engine / multicast / available | true 实测 | [2 CTA] |
| SM / tma engine / multicast / delivers to all masked ctas | true 实测 | — |
| SM / tma engine / multicast mask semantics / is silent wrong | false 实测 | — |
| SM / tma engine / multicast mask semantics / partial mask uncovered cta receives | false 实测 | — |

[E20023 cluster dsmem · 助记符、SASS 与时间窗](#cluster-dsmem-variants) · [E20023 dsmem · 测量与输入条件](#dsmem-conditions) · [E20023 cluster bulk · 测量与输入条件](#cluster-bulk-conditions)

<a id="multicast"></a>

## 源载荷、目标数与多播完成

多播 mask 依 cluster_ctarank 选择目的。 各 CTA 在自己的 mbarrier 等待到达与 tx-count 归零。 group2 还要按规范选择 parity。 CycleScope 此 probe 的 completion_own 观测 rank0，自身与其他 CTA 的 ack 分别记录。 Moral 单播校准中 useful/TMA 为 17,226,006,528 B，DRAM 读为 17,226,103,296 B。 缺相同输入/地址/目的 mask 的同次 DRAM 计数和最慢 peer 分布。 cluster store 的目的和 barrier 又有同 CTA 条件。

4 KiB unicast service 68.93 cyc/op，completion 422.65 cyc（experimental），multicast 67.02 cyc/op（experimental）、419.83 cyc rank0。 Moral useful/TMA 17226006528 B，DRAM read 17226103296 B linear 4 KiB unicast vs multicast dc2/4，单一已知 useful 传输校准。 rank0 ts/te/tw，本地 barrier completion_own，校准另一次单 launch。 最慢 peer/hbm 节省缺同 run 双路径证据，与厂商/研究者的测法各留自身位置

<a id="cluster-dsmem"></a>

## cluster 间读写：按拼法选择计量窗口

先确认发起 CTA 与目标 CTA 是否在同一 cluster、对端是否仍驻留，发起、传输和参与者等待是三个不同的窗。

<a id="cluster-dsmem-variants"></a>

## cluster dsmem · 助记符、SASS 与时间窗

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `atom.shared::cluster.add.u32` | 作者判读 correctness pass | 旁证 · random verify · 两 CTA、512 线程的远端 u32 原子加和无返回归约都与参考精确一致 |
| `barrier.cluster.arrive+wait` | 实测 latency 356.46 cyc/barrier | 旁证 · clock64 · 双 CTA 全线程、5000 次的 arrive+wait 平均 356.46 cyc/barrier |
| `barrier.cluster.wait` | 作者判读 semantics acquire-only | 旁证 · compile (ptxas) + SASS · arrive 可用 relaxed/release，wait 必为 acquire，relaxed 被拒 · run · 仍驻留却不 arrive 的 CTA 会阻塞同组，已退出的 CTA 在本观察被移出 |
| `ld.shared::cluster` | 实测 latency 199 cyc/load（依赖结果的回读），实测 bandwidth 10.6 B/cyc | 旁证 · clock64 pointer-chase latency · blockDim1、clock64 依赖指针追逐，本地/对端为 29.00/198.96 cyc/load · 旁证 · clock64 throughput · 128 线程/CTA 的流水访问，对端/局部为 48.08/7.64 cyc/load、10.6/67.1 B/cyc |
| `mapa.shared::cluster` | 实测 latency 13 cyc/op | 旁证 · SASS + bit-probe · 本机映射低 24 位为共享偏移，高字节为 rank · clock64 throughput · mapa 加地址重算的依赖链为 13.001 cyc/op，不能当独立 PRMT 发射率 |

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `atom.shared::cluster.add.u32` | 作者未给 | 作者判读 correctness=pass [verdict] |
| `barrier.cluster.arrive+wait` | 作者未给 | latency=356.46 cyc/barrier [cyc/barrier] |
| `barrier.cluster.wait` | 作者未给 | 作者判读 semantics=acquire-only [verdict] |
| `ld.shared::cluster` | 作者未给 | latency=199 cyc/load [cyc/load] / bandwidth=10.6 B/cyc [B/cyc] |
| `mapa.shared::cluster` | 作者未给 | latency=13 cyc/op [cyc/op] |

<a id="cluster-dsmem-assembly-targets"></a>

## cluster 间读写：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `atom.shared::cluster.add.u32 r0, [r1], r2;`<br>exact form | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 | rc=0 · VOTEU.ANY @0x0020；FLO.U32 @0x0040；UPOPC @0x0060；IMAD @0x0070（选段中 2 次，末 PC 0x0120）；ISETP.EQ.U32.AND @0x0080；ATOM.E.ADD.STRONG.GPU @0x00b0；LOP3.LUT @0x00e0；POPC @0x0100；SHFL.IDX @0x0110 |
| `barrier.cluster.wait.acquire;`<br>exact form | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 | rc=0 · 0020: UISETP.EQ.U32.AND UP0, UPT, UR4, 0x1, UPT &#124; 0040: UCGABAR_WAIT &#124; 0050: CCTL.IVALL &#124; 0070: BAR.SYNC.DEFER_BLOCKING 0x0 |

<a id="cluster-dsmem-operands-and-participants"></a>

## cluster dsmem · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 设备 CC10.3、148 SM、支持 cluster，每 SM 报 233472 B 共享内存 | 设备属性，cudaGetDeviceProperties · [SM = 228] |
| 可在 host 的扩展 launch 设置 clusterDim，或用 kernel 的 __cluster_dims__ 标注 | 编译可接受性、运行返回/正确性，compile+run |
| 一维 rank 为 blockIdx.x mod C，cluster 序号为整除 C | 编译可接受性、运行返回/正确性，compile+run verify |
| 可移植的已试规模为 1、2、4、8 | 运行返回/正确性，run |
| 启动 16 CTA 的非移植 cluster 需显式允许该属性 | 运行返回/正确性，run |
| 本机潜在 cluster 规模查询返回 8 | 运行返回/正确性，run |
| 二维 cluster 的 CTA 按 x 快、y 慢线性化 | 运行返回/正确性，run verify |
| 此配置 cluster2 的最大同时活动组为 592，即 8 CTA/SM | 运行返回/正确性，run · [8 CTA] |
| cluster2 只需 rank 的最低位，cluster8 使用三位 | bit-probe |
| 映射回自身等于本地地址，目标 rank 覆盖原来的高字节 | 运行返回/正确性，verify |
| mapa 只计算地址，对不存在 rank 的实际读写才报告错误 | 运行返回/正确性，run |
| 四 CTA 对同一源和目标 rank 得到相同地址映射 | 运行返回/正确性，run · [4 CTAs] |
| 三个 cluster 的随机跨 CTA 交换在 arrive+wait 后全部读到已发布内容 | 随机输入/种子、运行返回/正确性，random cross-CTA verify · [256 threads] |
| 仍驻留却不 arrive 的 CTA 会阻塞同组，已退出的 CTA 在本观察被移出 | 运行返回/正确性，run |
| 两百万轮的单生产单消费试验，正确数据后写标志时未见反序，可移植发布仍按内存模型同步 | 负对照，negative-control litmus |
| 1D4 和 2D2×2 均验证局部坐标、rank、组大小及全 grid 的 cluster 维度 | 运行返回/正确性，verify |
| 二维 rank=y×dim.x+x，rank0 充当 leader | 运行返回/正确性，verify |
| 单次 multicast、mask=3 的 2D TMA 填充两个 CTA，省略 multicast 时 follower 有 256 项错 | 随机输入/种子、负对照、运行返回/正确性，negative-control random verify |
| K512 触发流水回收，缺 multicast commit 时 follower 等不到，K 太小会掩盖这个错误 | 负对照，negative-control · [K=512] |
| follower 通过 mapa 定位 leader 的 mbarrier 并远端 arrive，leader 随后读到正确负载 | 随机输入/种子、运行返回/正确性，random verify |
| group2 GEMM 由 leader 发 MMA 与 multicast commit，4096 输出全对，描述符尺寸按 cluster | 随机输入/种子、逐元素/位对照、运行返回/正确性，random cell verify · [2-CTA] |
| 去掉尾声前的 cluster 同步，follower 提前读取时仅 1908/4096 正确 | 负对照，negative-control · [2-SM] |
| 随机 BF16、K64/128/512 的双 CTA 输出均 4096/4096，全 cluster 的 N 由两侧组成 | 随机输入/种子、逐元素/位对照、运行返回/正确性，random cell verify · [2-CTA, K=64/128/512, two CTAs] |
| 双 CTA 分配返回相同列偏移，互写互读实验表明两侧各有自身 TMEM 内容 | 随机输入/种子、运行返回/正确性，random verify · [2-SM] |
| 所试 32 个 cluster2 都放在同 TPC 的相邻偶/奇 SM 对 | 运行返回/正确性，run · [two CTAs, 2-SM] |
| 在原 B300 环境中 group2 MMA 配双 CTA 分配和组屏障能执行 | 运行返回/正确性，run |
| 128 线程时开 cluster2 的驻留从 16 降为 8 CTA/SM，至少 256 线程的所测设置相同 | 设备属性，cudaOccupancy API · [two CTAs, 128-thread, 8 CTA, 256-thread, blockDim=512, 4 CTA] |
| 无真正 peer 的普通单 CTA launch 能 alloc group2，但双 SM MMA 计算会错 | 运行返回/正确性，run · [grid=1, 2-SM] |
| 单 CTA 普通启动可自映射并作 shared::cluster 本地访问 | 运行返回/正确性，run · [single CTA] |
| 两 CTA、512 线程的远端 u32 原子加和无返回归约都与参考精确一致 | 随机输入/种子、运行返回/正确性，random verify · [2-CTA, 512-thread] |
| 16 位 multicast 掩码逐 bit 选择对应 rank，0x1/5/F/A 的接收集合均吻合 | 随机输入/种子、运行返回/正确性，random verify |

<a id="cluster-dsmem-invalid-inputs"></a>

## cluster dsmem · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 各维 grid 须整除同维 cluster，零长度非法 | 运行返回/正确性，run |
| 只做 CTA 同步不足以保住远端共享内存生命周期，该例在对端退出后读失败 | 负对照，negative-control |
| 可移植上限 8，允许非移植到 16，所试 20 及以上启动失败 | 运行返回/正确性，run |
| 无效 rank 的 mapa 本身完成，实际 load 才报 launch 错误 | 运行返回/正确性，run |
| ptxas 拒绝对 shared::cluster 作 try_wait.parity，wait 仅在本 CTA | 编译可接受性，compile (ptxas) |

<a id="cluster-dsmem-machine-code"></a>

## cluster dsmem · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| cluster arrive 的 release 路径有 GPU fence/error barrier 后再 signal，relaxed 只发信号 | SASS 静态检查，SASS cuobjdump |
| DSMEM 远端读写用通用 LD.E/ST.E，局部共享用 LDS/STS | SASS 静态检查，SASS cuobjdump |
| mapa 生成 PRMT 等地址位运算，rank 起于 bit24 | SASS 静态检查，SASS cuobjdump |
| 组内坐标来自 SR_CgaCtaId，规模来自 SR_CgaSize | SASS 静态检查，SASS cuobjdump |
| 本机映射低 24 位为共享偏移，高字节为 rank | SASS 静态检查，SASS + bit-probe |
| arrive 可用 relaxed/release，wait 必为 acquire，relaxed 被拒 | SASS 静态检查、编译可接受性，compile (ptxas) + SASS |
| 合作组的 cluster.sync 展开成 cluster 的 arrive 与 wait | SASS 静态检查、运行返回/正确性，SASS + verify |
| 清 bit24 可对齐到偶数伙伴，在 cluster2 定位 leader，避免对事务字节重复计入 | SASS 静态检查，SASS + model · [2-CTA] |

<a id="cluster-dsmem-dependency-latency"></a>

## cluster dsmem · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| cluster wait 等待后执行 L1 失效以提供 acquire | SASS 静态检查，SASS cuobjdump |
| blockDim1、clock64 依赖指针追逐，本地/对端为 29.00/198.96 cyc/load | clock64 计时，clock64 pointer-chase latency · [blockDim=1] · 依赖结果的回读 |
| mapa 加地址重算的依赖链为 13.001 cyc/op，不能当独立 PRMT 发射率 | clock64 计时，clock64 throughput · 显式依赖链 |

<a id="cluster-dsmem-issue-rate"></a>

## cluster dsmem · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 吞吐口径的 ctarank/nctarank/tid 约 0.175 cyc/read，取 x 分量约 0.875 | clock64 计时，clock64 throughput |
| 双 CTA 全线程、5000 次的 arrive+wait 平均 356.46 cyc/barrier | clock64 计时，clock64 · [2-CTA] |
| 128 线程/CTA 的流水访问，对端/局部为 48.08/7.64 cyc/load、10.6/67.1 B/cyc | clock64 计时，clock64 throughput |
| 等每 SM 工作的匹配对照中 cluster2 慢约 21–35%，4096³ 为 355 对 539 TFLOP/s | 运行前后计时，TFLOPS timing head-to-head · [single CTA] |
| 8192×4096×4096 的双 CTA GEMM 得 394 TFLOP/s 且正确 | 运行前后计时、运行返回/正确性，timing+verify |

<a id="cluster-dsmem-independent-controls"></a>

## atom.shared::cluster.add.u32 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `atom.shared::cluster.add.u32` | 相同 u32 但普通 shared 和跨 CTA namespace 不同，D8 的本地 TMA 也属不同传输。 |
| `barrier.cluster.wait` | 同 wait.acquire 在 cluster 2/4/8 的 arrive.relaxed+wait 合成实验中：校正后 79/91/91 cycles（池化 87，experimental，含 cluster-size 检查）。 同 SASS 组件可引，没有单 wait 的独立延迟。 |

<a id="cluster-bulk-conditions"></a>

## cluster bulk · 测量与输入条件

多目的拷贝区分 rank0 自身完成和所有目的端到达，再比较 tile 与在途数。

共同输入：稀疏性=dense，page_gpu=GPU3。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=8，stages=1，tileBytes=8192，ctaMask_targets=8，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 77.39；返回延迟 (cyc) = 1709.4 | cyc_per_tile (cyc/tile) = 1709.4；dram_saving (x (reported traffic model)) = 8.0；dram_saving_x (x (reported traffic model)) = 8 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=8，stages=1，tileBytes=16384，ctaMask_targets=8，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 116.03；返回延迟 (cyc) = 2279.7 | cyc_per_tile (cyc/tile) = 2279.7；dram_saving (x (reported traffic model)) = 8.0；dram_saving_x (x (reported traffic model)) = 8 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=4，stages=1，tileBytes=8192，ctaMask_targets=4，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 38.96；返回延迟 (cyc) = 1696.6 | cyc_per_tile (cyc/tile) = 1696.6；dram_saving (x (reported traffic model)) = 4.0；dram_saving_x (x (reported traffic model)) = 4 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=2，stages=1，tileBytes=4096，ctaMask_targets=2，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 4096；带宽 (GB/s) = 10.05；返回延迟 (cyc) = 1646.0 | cyc_per_tile (cyc/tile) = 1646.0；dram_saving (x (reported traffic model)) = 2.0；dram_saving_x (x (reported traffic model)) = 2 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=4，stages=1，tileBytes=16384，ctaMask_targets=4，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 58.0；返回延迟 (cyc) = 2280.6 | cyc_per_tile (cyc/tile) = 2280.6；dram_saving (x (reported traffic model)) = 4.0；dram_saving_x (x (reported traffic model)) = 4 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=2，stages=1，tileBytes=16384，ctaMask_targets=2，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 29.79；返回延迟 (cyc) = 2220.4 | cyc_per_tile (cyc/tile) = 2220.4；dram_saving (x (reported traffic model)) = 2.0；dram_saving_x (x (reported traffic model)) = 2 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=2，stages=1，tileBytes=8192，ctaMask_targets=2，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 19.89；返回延迟 (cyc) = 1662.3 | cyc_per_tile (cyc/tile) = 1662.3；dram_saving (x (reported traffic model)) = 2.0；dram_saving_x (x (reported traffic model)) = 2 |
| cp.async.bulk.shared::cluster.shared::cta · ["UBLKCP.S.S"] · SMEM→peer-SMEM(cluster bulk) / on-chip SMEM / store(peer) / default，m5 是成对 expect_tx + 异步 peer 拷贝的连续发射间隔。 · cluster_dim=2，tileBytes=4096，格式=u32，访问模式=cluster peer-write，对齐=128B，执行单元=TMA/bulk-engine，逐位一致=consumer received producer tile (dbg0=0,dbgN=nW-1) | 事务大小 (B) = 4096；返回延迟 (cyc) = 191.07；B_per_cyc (B/cyc) = 21.44 | issue_cyc_per_op (cyc/op issue) = 191.07；B_per_cyc (B/cyc) = 21.44 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=8，stages=1，tileBytes=4096，ctaMask_targets=8，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 4096；带宽 (GB/s) = 39.04；返回延迟 (cyc) = 1693.9 | cyc_per_tile (cyc/tile) = 1693.9；dram_saving (x (reported traffic model)) = 8.0；dram_saving_x (x (reported traffic model)) = 8 |
| cp.async.bulk.shared::cluster.shared::cta · ["UBLKCP.S.S"] · SMEM→peer-SMEM(cluster bulk) / on-chip SMEM / store(peer) / default，受发射限制，m5 是成对 expect_tx + 异步 peer 拷贝的连续发射间隔。 · cluster_dim=2，tileBytes=1024，格式=u32，访问模式=cluster peer-write，对齐=128B，执行单元=TMA/bulk-engine，逐位一致=consumer received producer tile (dbg0=0,dbgN=nW-1) | 事务大小 (B) = 1024；返回延迟 (cyc) = 50.82；B_per_cyc (B/cyc) = 20.15 | issue_cyc_per_op (cyc/op issue) = 50.82；B_per_cyc (B/cyc) = 20.15 |
| cp.async.bulk.tensor.2d.tile.multicast::cluster · ["UTMALDG.2D.MULTICAST"] · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 · cluster_dim=4，stages=1，tileBytes=4096，ctaMask_targets=4，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 4096；带宽 (GB/s) = 19.66；返回延迟 (cyc) = 1681.2 | cyc_per_tile (cyc/tile) = 1681.2；dram_saving (x (reported traffic model)) = 4.0；dram_saving_x (x (reported traffic model)) = 4 |
| cp.async.bulk.shared::cluster.shared::cta · ["UBLKCP.S.S"] · SMEM→peer-SMEM(cluster bulk) / on-chip SMEM / store(peer) / default，m5 是成对 expect_tx + 异步 peer 拷贝的连续发射间隔。 · cluster_dim=2，tileBytes=16384，格式=u32，访问模式=cluster peer-write，对齐=128B，执行单元=TMA/bulk-engine，逐位一致=consumer received producer tile (dbg0=0,dbgN=nW-1) | 事务大小 (B) = 16384；返回延迟 (cyc) = 764.19；B_per_cyc (B/cyc) = 21.44 | issue_cyc_per_op (cyc/op issue) = 764.19；B_per_cyc (B/cyc) = 21.44 |

<a id="cluster-bulk-missing-fields"></a>

## cluster bulk · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.bulk.tensor.2d.tile.multicast::cluster | conflict、occupancy_pct、sector_util_pct 为 null | 9 |
| cp.async.bulk.shared::cluster.shared::cta | bw_gbps、conflict、occupancy_pct、sector_util_pct 为 null | 3 |

<a id="dsmem-conditions"></a>

## dsmem · 测量与输入条件

shared 地址位于本地或远端 CTA 会改变路径，必须核 cluster 大小和目标 rank。

共同输入：cluster_dim=2，格式=b32，对齐=4B，执行单元=LSU(cluster shared)，稀疏性=dense。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.shared.b32(local) · local SMEM→reg / peer-SMEM(cluster) / load / default · 访问模式=pointer-chase(single cycle) | 返回延迟 (cyc) = 38.01 | cyc_per_load=38.01 cyc/load |
| ld.shared.v4(local) · local SMEM→reg / peer-SMEM(cluster) / load / default · block=256，访问模式=128-bit streaming (256 thr) | 事务大小 (B) = 512；conflict/B_per_cyc (B/cyc) = 86.1 | B_per_cyc=86.10 B/cyc |
| ld.shared::cluster.b32(peer) · DSMEM peer(SM→SM)→reg / peer-SMEM(cluster) / load / default · 访问模式=pointer-chase(single cycle) | 返回延迟 (cyc) = 201.01 | cyc_per_load=201.01 cyc/load |
| ld.shared::cluster.v4(peer) · DSMEM peer(SM→SM)→reg / peer-SMEM(cluster) / load / default · block=256，访问模式=128-bit streaming (256 thr) | 事务大小 (B) = 512；conflict/B_per_cyc (B/cyc) = 18.4 | B_per_cyc=18.40 B/cyc |

状态：核验。

<a id="dsmem-missing-fields"></a>

## dsmem · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| ld.shared.b32(local)、ld.shared::cluster.b32(peer) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 2 |
| ld.shared.v4(local)、ld.shared::cluster.v4(peer) | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct 为 null | 2 |

[两个 CTA 的分配、释放与 N-split](../tensor/E20028-tensor-memory-allocation-and-release.md#two-cta-lifetime)

## 相关实验与规格

[TMA bulk 发起、预取与完成](E20021-tensor-memory-accelerator-bulk-and-prefetch.md) · [Tensor Core commit、wait 与 fence](../tensor/E20030-tensor-core-commit-wait-and-fence.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [mbarrier、fence、atom 和 cluster 同步](../../../../programming/ptx/E80004-barriers-fences-and-memory-orders.md#memory) · [双卡 NVLink 读写方向](E20005-peer-transfers-and-nvlink-direction.md#nvlink-p2p-missing-fields)
