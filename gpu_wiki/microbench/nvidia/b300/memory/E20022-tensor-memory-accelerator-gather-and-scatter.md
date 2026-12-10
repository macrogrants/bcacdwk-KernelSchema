# E20022 TMA gather4 与 scatter

random4、每行 512 B、2 stages、grid 148，2,048 B gather tile 的带宽为 1,184.29 GB/s。单次冷 gather 的时延还受四行排列影响；bulk.add 的 RMW 字节另算。

**四个离散行的排列、grid 与流水级数如何改变实得带宽？**

<a id="tma-gather-scatter-variants"></a>

## tma gather scatter · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `cp.async.bulk-linear` | 作者未给 | bandwidth=3966 GB/s [GB/s] |
| `cp.async.bulk.tensor.tile::gather4` | 作者未给 | latency=2375 cyc [cyc] / bandwidth=1967 GB/s [GB/s] |
| `cp.reduce.async.bulk.add` | 作者未给 | 作者判读 atomicity=pass [verdict] |
| `cp.reduce.async.bulk.add.f32` | 作者未给 | bandwidth=4515 GB/s [GB/s] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `cp.async.bulk-linear` | 实测 bandwidth 3966 GB/s | 旁证 · timing (d3) · 256 MB 流式搬运，线性 bulk 的 16/32 KB tile 为 3732/3966 GB/s。 |
| `cp.async.bulk.tensor.tile::gather4` | 实测 latency 2375 cyc，实测 bandwidth 1967 GB/s | 旁证 · clock64 (h1) · 256 MB 冷数据、每行 512 B，四条随机行的单次 gather4 中位数 2375 cyc，对照连续四行为 971。 旁证 · timing (h3) · 4 stages 持续搬运下，顺序/随机/同一行分别为 1925/1967/1921 GB/s。 |
| `cp.reduce.async.bulk.add.f32` | 实测 bandwidth 4515 GB/s | 旁证 · timing (c4) · 512 MB 大于 L2 的独立 tile，普通写 3120 GB/s，RMW 按两倍流量计 4515 GB/s，耗时为普通写的 1.38 倍。 |
| `cp.reduce.async.bulk.add` | 作者判读 atomicity pass | 旁证 · random verify (c5) · 512 CTA 对同一地址并发整数 bulk.add，和与参考一致。 |

<a id="tma-gather-scatter"></a>

## tma gather scatter：按拼法选择计量窗口

先核 tensor rank、索引集合、元素宽度和目标，按实际搬运的元素及调度方式读吞吐。

<a id="tma-gather-scatter-assembly-targets"></a>

## tma gather scatter：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `cp.reduce.async.bulk.global.shared::cta.bulk_group.add.u32 [b], [r1], 16;`<br>u32 shared::cta→global, 16 bytes | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 | rc=0 · PLOP3.LUT @0x0010（选段中 3 次，末 PC 0x0080）；UMOV @0x0040；ELECT @0x0050；UBLKRED.G.S.ADD @0x0060；BRA.U.ANY @0x0090 |

<a id="tma-gather-scatter-machine-code"></a>

## tma gather scatter · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| gather4 读限 2D，以 CTA 或 cluster 的 shared 为目的，使用完成字节通知。 | ptxas enumeration，编译可接受性 |
| 线性 bulk reduce 不用 TensorMap，从 CTA shared 写到 global，大小为 16 B 整数倍。 | ptxas + run，编译可接受性、运行返回/正确性 · dimensions=[16B] |
| tensor reduce 的目的和坐标由 TensorMap 指定，支持测试的 1D/2D/3D add。 | ptxas，编译可接受性 · workload=[tile legal.] |
| 线性 bulk 按方向区分 global→shared 的 mbarrier 与 shared→global 的 bulk_group，亦支持 cluster shared。 | ptxas，编译可接受性 |
| 全局 reduce 的算术/极值/位操作分别有可用类型集合，inc/dec 限 u32。 | ptxas，编译可接受性 |
| gather4 对应 UTMALDG.2D.GATHER4，线性 reduce 对应 UBLKRED.G.S 的操作和类型修饰。 | SASS cuobjdump，SASS 静态检查 |
| 该探针报告其测试写法在 sm_90a 被拒，gather4/scatter4 的 PTX 版本要求至少 8.6。通用 bulk 指令仍按具体变体核对。 | ptxas，编译可接受性 · gpu=[sm_100]，toolkit=[CUDA 12.4] |

<a id="tma-gather-scatter-operands-and-participants"></a>

## tma gather scatter · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| x0 给各行共同的首列、另四坐标分别给行号，SMEM 输出为紧密排列的四行。 | random bf16 cell verify (b1)，随机输入/种子、逐元素/位对照、运行返回/正确性 |
| TensorMap box={列数,1}，内维至多 256 个元素，expect_tx=4×列数×元素字节。 | run + encode，运行返回/正确性 · 完成往返 |
| box 第二维大于 1 可通过 host encode，在设备发 gather4 出现 illegal instruction。 | run (B2)，运行返回/正确性 |
| x0×elem_bytes 必须 16 B 对齐，BF16 首列为 8 的倍数时测试通过。 | run per-process probe (b7)，运行返回/正确性 · dimensions=[16B] |
| 五种 box 宽度各 20 次随机对齐 gather 全部通过，旋转参考行顺序全部不符。 | random + negative-control (b7)，随机输入/种子、负对照 |
| f32 加回读正确，bf16.noftz 对照匹配先高精度相加再舍入一次的参考。 | random fp32/bf16 verify (c1)，随机输入/种子、运行返回/正确性 · 完成往返 |
| 22 个操作/类型组合各 4096 随机输入与 host 参考比对。 | random + negative-control (c6_redop_sweep)，随机输入/种子、负对照、参数扫量 |
| 512 CTA 对同一地址并发整数 bulk.add，和与参考一致。 | random verify (c5)，随机输入/种子、运行返回/正确性 · [512 CTAs] |
| 8192 token、D=512 的 top-2 合并用原子加，最大误差约 8.9e-7。 | random verify (c2)，随机输入/种子、运行返回/正确性 |
| gather4 的 SW128 与普通 TMA tile 的行内 XOR 置换相同。 | random position-marker verify (b6)，随机输入/种子、运行返回/正确性 · workload=[tile row] |
| 256 MB 随机行中 gather4 与间接全局读取均约读 269 MB DRAM，L2 sector 数相近。 | ncu + timing (b4/b4b)，NCU 计数器、运行前后计时 · [single-thread]，timing=[ncu]，dimensions=[256MB, 269MB] |
| cluster 内 rank0→rank1 的 SMEM bulk 写，目标先设置本地 mbarrier 后校验正确。 | random fp32 verify (d4)，随机输入/种子、运行返回/正确性 |
| 3D im2col 每次装入一个卷积 tap，用 u16 偏移移动像素窗口。 | random position-marker verify (e1)，随机输入/种子、运行返回/正确性 · dimensions=[16B, 128B] |
| im2col 针对空间滑窗，按任意 token 索引的 MoE 数据流对应 gather。 | analysis (E3)，方法类别见本行报告方法/试验名 |
| gather4 和线性 load 在目的 SMEM 的 mbarrier 上计字节，向 global 的 reduce/store 走 bulk_group。 | run (F1)，运行返回/正确性 · 完成往返 |
| store 和 reduce 测试用 wait_group 深度 0/1/2/4 均通过。 | random fp32 verify (f2)，随机输入/种子、运行返回/正确性 |
| reduce 提交、wait_group<0>，后，同线程读回在有无额外 proxy fence 两种配置均正确。 | random verify (f3)，随机输入/种子、运行返回/正确性 · 完成往返 |
| T=4096、D=H=64、8 专家 top-2 的 gather4→GEMM→bulk.add 共 262144 个值，最大误差 2.3e-5。 | random verify (g3)，随机输入/种子、运行返回/正确性 · 完成往返 |
| 越界 BF16 行按 OOB fill 置零或 NaN，区间内随机数据正确。 | random verify (i1)，随机输入/种子、运行返回/正确性 |
| bf16 累加 fan-in 2/8/64/512 的误差约 0.004/0.036/0.24/2.18，f32 低于 2e-6。 | random verify (i4)，随机输入/种子、运行返回/正确性 |

<a id="tma-gather-scatter-issue-rate"></a>

## tma gather scatter · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 512 MB 大于 L2 的独立 tile，普通写 3120 GB/s，RMW 按两倍流量计 4515 GB/s，耗时为普通写的 1.38 倍。 | timing (c4)，运行前后计时。同一组 512 MB 数据，RMW 的读写字节分别计入分子。 |
| 256 MB 流式搬运，线性 bulk 的 16/32 KB tile 为 3732/3966 GB/s。 | timing (d3)，运行前后计时 · 线性搬运。16 KB / 32 KB tile 的带宽分母均为同一 256 MB 流式窗口。 |
| 256 MB 冷数据、每行 512 B，四条随机行的单次 gather4 中位数 2375 cyc，对照连续四行为 971。 | clock64 (h1)，clock64 计时 · timing=[clock64]，dimensions=[256MB, 512B] · 初次冷态 |
| 4 stages 持续搬运下，顺序/随机/同一行分别为 1925/1967/1921 GB/s。 | timing (h3)，运行前后计时。离散访问粒度为 512 B，三种次序都约为 1.9 TB/s。 |

<a id="tma-gather-scatter-dependency-latency"></a>

## tma gather scatter · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 线性 bulk 的对齐字节范围在 load 与 store 之间往返，检查无差异。 | random fp32 verify (d1)，随机输入/种子、运行返回/正确性 · dimensions=[16B] · 完成往返 |

<a id="tma-gather-scatter-invalid-inputs"></a>

## tma gather scatter · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 不合规位/算术操作数类型在汇编阶段拒绝，f16/bf16 加还要求 .noftz。 | ptxas，编译可接受性 |

<a id="tma-gather-scatter-independent-controls"></a>

## cp.reduce.async.bulk.add 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `cp.reduce.async.bulk.add` | tensor reduce UTMAREDG 与本地线性 global.shared bulk UBLKRED.G.S.ADD 的 descriptor/完成机制不同。 |

<a id="gather-scatter"></a>

## 离散行与连续行

random4、stages=2、grid=148、每行 512 B、tile=2048 B 得 1184.29 GB/s。bulk.add 的 16 KiB tile 得 5890.88 GB/s。前者 gather，后者 RMW。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| tma gather scatter | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| tma gather scatter | gather4 的行粒度与 bulk reduce 的原子性、MoE 数据流及端到端缺口。 [sm_103a, CUDA 13.2, compute_103a]，[148 SM, 126.5MB, 267.7GB, 13.2, 9.2] |
| tma gather scatter | 所试 reduce 后 wait_group0 加删 proxy fence 的读取都对，跨代理的正式排序要求仍在。 |
| tma gather scatter | MoE I/O 用 CUDA core GEMM 验证，TCGEN 替换仅由布局证据支撑。 |
| tma gather scatter | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | GPU3 的后续扫描覆盖 DMA、gather4、cluster bulk、常量缓存、解压和宽 TMEM。 |
| memory | gather4 的 TMA 使用 4 行坐标，单发周期与深流水 GB/s 要按 box 宽和模式比较。 |
| gap spec | F4 用同一坐标结构比较连续、随机和重复行的 gather4。 |

[E20022 tma gather scatter · 机器码与编译条件](#tma-gather-scatter-machine-code) · [E20022 tma gather4 · 测量与输入条件](#tma-gather4-conditions) · [E20020 atomic · 测量与输入条件](E20020-atomic-contention-returned-values-and-reductions.md#atomic-conditions)

<a id="tma-gather4-conditions"></a>

## tma gather4 · 测量与输入条件

随机四行、grid=148、nGathers=512、4 stages 时，每行 256/512/1024 B 对应每次 gather 的有效载荷 1024/2048/4096 B，实测为 592.43/1186.32/2371.47 GB/s。每行 512 B 的另一项四级持续微测给 1967 GB/s，两组没有相同的完整实验条件。[另一次冷 gather 的 cycles 与稳态 GB/s](E20022-tensor-memory-accelerator-gather-and-scatter.md#tma-gather-scatter-variants) · [32/64 KiB bulk 等待一次完成](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#bulk-tile-windows)

共同输入：rows_per_gather=4，格式=u32(4B)，对齐=128B(TMA box)，执行单元=TMA-unit，稀疏性=dense，逐位一致=256/256 (verify)，page_gpu=GPU3。

固定条件：DRAM→SMEM(TMA gather4) / cold-DRAM(>L2) / load(gather) / default，工况未给具体计时边界，实测。

共同值：sector_util_pct = 100.0 %。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=2，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=random4 | 事务大小 (B) = 2048；带宽 (GB/s) = 1184.29 | cyc_per_gather4=497.4 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=256，rowBytes=1024，tile_bytes=4096，nGathers=512，访问模式=contig4 | 事务大小 (B) = 4096；带宽 (GB/s) = 2218.51 | cyc_per_gather4=531.1 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=8，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=random4 | 事务大小 (B) = 2048；带宽 (GB/s) = 1180.83 | cyc_per_gather4=494.3 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · stages=1，grid=1，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=128，访问模式=contig4 | 事务大小 (B) = 2048；带宽 (GB/s) = 5.45；返回延迟 (cyc) = 639.6 | cyc_per_gather4=639.6 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · stages=1，grid=1，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=128，访问模式=random4 | 事务大小 (B) = 2048；带宽 (GB/s) = 5.37；返回延迟 (cyc) = 625.8 | cyc_per_gather4=625.8 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=64，rowBytes=256，tile_bytes=1024，nGathers=512，访问模式=broadcast4 | 事务大小 (B) = 1024；带宽 (GB/s) = 614.19 | cyc_per_gather4=477.5 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=64，rowBytes=256，tile_bytes=1024，nGathers=512，访问模式=contig4 | 事务大小 (B) = 1024；带宽 (GB/s) = 555.01 | cyc_per_gather4=531.1 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=256，rowBytes=1024，tile_bytes=4096，nGathers=512，访问模式=broadcast4 | 事务大小 (B) = 4096；带宽 (GB/s) = 2458.64 | cyc_per_gather4=477.5 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · stages=1，grid=1，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=128，访问模式=broadcast4 | 事务大小 (B) = 2048；带宽 (GB/s) = 5.8；返回延迟 (cyc) = 594.6 | cyc_per_gather4=594.6 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 受时延限制 · stages=1，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=random4 | 事务大小 (B) = 2048；带宽 (GB/s) = 891.15 | cyc_per_gather4=639.8 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=contig4 | 事务大小 (B) = 2048；带宽 (GB/s) = 1110.78 | cyc_per_gather4=531.1 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=256，rowBytes=1024，tile_bytes=4096，nGathers=512，访问模式=random4 | 事务大小 (B) = 4096；带宽 (GB/s) = 2371.47 | cyc_per_gather4=496.4 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=64，rowBytes=256，tile_bytes=1024，nGathers=512，访问模式=random4 | 事务大小 (B) = 1024；带宽 (GB/s) = 592.43 | cyc_per_gather4=496.4 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=random4 | 事务大小 (B) = 2048；带宽 (GB/s) = 1186.32 | cyc_per_gather4=496.4 cyc/gather4 |
| cp.async.bulk.tensor.2d.tile::gather4 · ["UTMALDG.2D.GATHER4"] · 接近平稳吞吐 · stages=4，grid=148，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=512，访问模式=broadcast4 | 事务大小 (B) = 2048；带宽 (GB/s) = 1228.7 | cyc_per_gather4=477.5 cyc/gather4 |

状态：核验。

<a id="tma-gather4-missing-fields"></a>

## tma gather4 · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.bulk.tensor.2d.tile::gather4 | conflict、latency_cyc、occupancy_pct 为 null | 12 |
| cp.async.bulk.tensor.2d.tile::gather4 | conflict、occupancy_pct 为 null | 3 |

[PTX 的异步 bulk copy 与地址空间](../../../../programming/ptx/E80003-async-bulk-copy-and-address-spaces.md)

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [原子争用、返回旧值与批量归约](E20020-atomic-contention-returned-values-and-reductions.md#atomic-conditions)
