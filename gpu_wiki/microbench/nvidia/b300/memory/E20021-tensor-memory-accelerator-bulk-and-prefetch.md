# E20021 TMA bulk 发起、预取与完成

无复用的 2 GB 连续区、256 threads/CTA、4 stages，linear bulk 的 16/32 KiB tile 测得 6,600.43/6,985.47 GB/s。2D 4 KiB tile 预取距离为 8 的 858 cyc 是完成窗口；线性拷贝、tensor map 和 multicast 分别匹配 rank、目标和等待。

**如何为 tile、在途请求及预取距离选同一组服务和带宽数据？**

<a id="issue-and-completion"></a>

## 发起、预取与完成

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / latency / tma full cyc | 878 cyc 实测 / tma_full_cyc | 接口列出的架构/类默认延迟，须看置信及来源，代码估计不升为硬件测量。 |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| LATENCY CYC / TMA full | cyc 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| tma full latency cyc | 878 cyc 实测，代码/跨架构表 |

| 参数、探针或派生请求 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| arch/issue_cost.tma_load.default.fixed_overhead_cyc | 319.8 cyc measured-proxy | [NREP=2000, R=2..16]，线性 bulk 作为 TMA 固定成本代理给 319.8 cyc，专门 TMA 探针 325 cyc，相差约 1.6%。 |
| arch/issue_cost.tma_load.default.issue_occupancy_cyc | 65.5 cyc measured-proxy | [NREP=2000, R=2..16]，旧线性 bulk 的 65.5 cyc 斜率混入 burst 末等待的完成成本，较 TMA 发起侧 44.8 cyc 高约 1.46 倍，保留两种窗口。 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.tma_engine` | TMA 把 tensor map 描述的全局 tile 异步搬至共享内存，可用事务 mbarrier 等待。 历史猜测直接进 TMEM 需另证。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.tma_engine` | 数据流向 gpu.cluster_cga、gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tma_engine、gpu.gpc.tpc.sm.tmem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.tma_engine` | 读取其描述符 gpu.l2_cache、gpu.mmu。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| tma engine | TMA 把 tensor map 描述的全局 tile 异步搬至共享内存，可用事务 mbarrier 等待。 历史猜测直接进 TMEM 需另证。 |

独立微测 对 4 KiB **二维 tensor** load 给 **44.8 cyc/条**的发起占用。 另一 **1 KiB linear bulk** 试验扫 R=2…16，65.5 cyc 为斜率，319.8 cyc 为截距。 旧来源对尾部的等待位置有两种描述，缺原探针中两个 clock 与最后一次 wait 的位置。 分开解释 发起开销 / tma load / 默认条件 / 发起占用（cyc）、发起开销 / bulk load / 默认条件 / 发起占用（cyc）、发起开销 / bulk load / 默认条件 / fixed overhead cyc。

该实验的 4 KiB 二维 tensor load 发起占用为 44.8 cyc/条。 1024 B linear bulk 的 65.5 是 R=2…16 的线性斜率，319.8 是原截距。 旧 probe 对 burst 内/尾部等待的两种描述需两个 clock 与末 wait 的原位置才能统一。 CycleScope 4 KiB UTMALDG service 的 55.9322 是发布模型 knot，completion 只有 256/8192 B 原点。

以 model 文件和 JSON pointer 作键。 16 KiB 的 dc0–1 线性 service/completion 为 126.65 cyc/op、515.56 cycles。 dc2/4 为 124.54、564.15。 4 KiB 的两组分别为 68.93/422.65 和 67.02/419.83。 12 个原坐标逐格处理。 多播 service 用 U=1/2/4 作 OLS，带 experimental。 completion 为 rank0 的校正单发差。 单播 16 KiB service 和 4 KiB completion 的 experimental 标签随工况。

独立微测 44.8 cyc/二维 issue、65.5 cyc/linear slope 和 319.8 cyc 截距各留主行，CycleScope 4 KiB tile 55.9322 cycles/op 是发布 knot，tile completion 仅 256/8192 两个 S5 实验点 独立微测 4 KiB 二维 / 1 KiB linear，CycleScope 同字节不同形式。 独立微测 1 KiB R2…16 slope 及旧截距，技术说明尾等矛盾，CycleScope OLS U≥1、U1−U0 扣 offset。 模型字段多版本，4 KiB tile completion 没有原 knot，linear issue/wait 精确 clock 仍缺

| 失败原因、输入与证据边界 |
| --- |
| TMA 的单轴 box 超过 256 元素，被编码器拒绝，D1_pair=DRAM→SMEM(TMA)，D2_instr=cp.async.bulk.tensor.1d.tile，D3_fmt=fp16/bf16(2B)，D4_shape=rank=1，tileX=512，tile_bytes=1024，nTilesPerCTA=1771，D5_pattern=contiguous-1D，D6_align=128B(TMA box)，D7_hint=default，D8_resid=cold-DRAM(>L2)，D9_conc=grid=592，block=256，stages=4，D10_dir=load，D11_unit=TMA-unit，D12_sparse=dense，负对照 |
| 四级缓冲所需 262144B 超过所报 232448B 容量，D1_pair=DRAM→SMEM(TMA)，D2_instr=cp.async.bulk.tensor.2d.tile，D3_fmt=fp16/bf16(2B)，D4_shape=rank=2，tileX=256，tileY=128，tile_bytes=65536，nTilesPerCTA=27，D5_pattern=contiguous-2D-tile，D6_align=128B(TMA box)，D7_hint=default，D8_resid=cold-DRAM(>L2)，D9_conc=grid=592，block=256，stages=4，D10_dir=load，D11_unit=TMA-unit，D12_sparse=dense，负对照 |

2 GB 不复用、4 stages、32 KiB tile 的 linear 流水测 6985.47 GB/s。2D 4 KiB tile、预取距离 8 的 858 cyc 及 multicast 的簇/目标数另列。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| cp async bulk tensor | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| cp async bulk tensor | 覆盖 TensorMap、tile/box、swizzle、事务完成、带宽和预取距离。 [CUDA 13.2]，[13.2, 580.105] |
| cp async bulk tensor | 普通 STS 写到异步 MMA 的发布要求仍按 PTX，本机最紧窗口加删额外 fence 均 12/12 正确。 [CUDA 13.2]，[13.2, 12/12] |
| cp async bulk tensor | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | TMA 的 2D/3D 形状、tile 字节、并发 stage 及工作集须同时比较，tensor 与 linear 分行。 归入 tma_bulk。 |
| memory | UTCCP 出现且执行时 pipe_tma 计数可以为零，探针还使用静态反汇编与数据对照。 |
| memory | 原子用独立地址数、是否返回旧值和每原子有效元素进行比较，bulk reduce 的单向字节须区别双向 RMW 计数。 |
| memory | GPU2 的后续扫描覆盖缓存控制、TMA 预取、TLB、256-bit 对齐和指令取数。 |
| memory | 分开测序列化 TMA 的冷读和提前 prefetch 时延，保留预取距离、tile 和 dtype。 |
| 本地 TMA 读 | 64 KiB 的 128×128 tile 从本地 DRAM 送入本 CTA 的 SMEM，1 CTA、1 个在途请求测得 138.71 GB/s、472.5 ns/call。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 55.932203389830505 cycles/op | global→shared tensor tile，dc0-1，OLS over U source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 132.30372748940678 cycles/op | global→shared tensor tile，dc0-1，OLS over U source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.async.service_start.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 260.6920352224576 cycles/op | global→shared tensor tile，dc0-1，OLS over U source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 312.9 cycles | Stage 5 Group L, dc0-1 tile, BRA behind SYNCS.PHASECHK long_scoreboard S5 window per registry and protocol-install-v1，field also cites prior r3, which is not this point source |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 387.4 cycles | Stage 5 Group L, dc0-1 tile, BRA behind SYNCS.PHASECHK long_scoreboard S5 window per registry and protocol-install-v1，field also cites prior r3, which is not this point source |
| storage.tma.completion.root/operation_class=UTMALDG/tma_form=tile/destination_count=0-1 466.076171875 cycles | global→shared tensor tile，dc0-1，own completion with issue offsets，field also cites source registration at field level，no raw timing samples or individual revision/quality flag for every knot，other ranks/forms not assigned |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / tma engine / descriptor size bytes | 128 实测 | — |
| SM / tma engine / latency cycles | 878 实测 | — |
| SM / tma engine / peak bw per call gbps | 151.7 实测 | — |
| SM / tma engine / prefetch tensor issue latency cycles | 116 实测 | — |
| SM / tma engine / tensormap host encode us | 0.053 实测 | — |
| SM / tma engine / tensormap setup cycles | 无单标量，据规格推导 | [B300] |

[E20021 cp async bulk tensor · 助记符、SASS 与时间窗](#cp-async-bulk-tensor-variants) · [E20021 tma bulk · 测量与输入条件](#tma-bulk-conditions) · [E20021 tma prefetch · 测量与输入条件](#tma-prefetch-conditions) · [E20023 cluster bulk · 测量与输入条件](E20023-cluster-shared-memory-and-multicast.md#cluster-bulk-conditions)

<a id="cp-async-bulk-tensor-variants"></a>

## cp async bulk tensor · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `cp.async.bulk.prefetch.tensor.2d` | 作者未给 | latency-hit=795 cyc [cyc] |
| `cp.async.bulk.tensor.2d` | 作者未给 | bandwidth=6350 GB/s [GB/s] / 作者判读 latency=1100-1550 [cyc] |
| `cp.async.bulk.tensor.multicast::cluster` | 作者未给 | dram-saving=1 x [x] / 作者判读 correctness=pass [作者判读] |
| `cp.async.bulk.tensor-vs-cp.async` | 作者未给 | sm-inst=6.8 x-fewer [x-fewer] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `cp.async.bulk.prefetch.tensor.2d` | 实测 latency-hit 795 cyc（初次冷态） | 旁证 · clock64 latency (f_prefetch_latency) · 256 MB 张量、clock64 发射至完成，冷读约 1630 cyc，提前至少 2000 cyc 预取后约 795 cyc。 |
| `cp.async.bulk.tensor-vs-cp.async` | 实测 sm-inst 6.8 x-fewer | 旁证 · ncu (i_cpasync_vs_tma) · 4 stages 的 TMA/cp.async 带宽为峰值的 82.8/80.3%，SM 执行指令数分别 1.89M/12.8M。 |
| `cp.async.bulk.tensor.2d` | 实测 bandwidth 6350 GB/s，作者判读 latency 1100-1550 cyc（初次冷态） | 旁证 · ncu bandwidth (d_bandwidth2, 256MB tensor) · 4 stages、64×128 box 的测量约 6.35 TB/s，16 KB 左右开始接近平台。 旁证 · clock64 latency (j_latency) · 工作集大于 L2 时 2D TMA 单读从发射至完成约 1100–1550 cyc，三个 box 宽度差异很小。 |
| `cp.async.bulk.tensor.multicast::cluster` | 实测 dram-saving 1 x，作者判读 correctness pass 作者判读 | 旁证 · ncu dram__bytes_read (e_bw_savings, e_bw_1cluster) · 两个具体多播对照均未省下可测 DRAM 字节，74 cluster 的两路径均读约 134.24 MB。 cluster_bulk 的目标数折算另计。 |

<a id="cp-async-bulk-tensor"></a>

## cp async bulk tensor：按拼法选择计量窗口

TMA 读写前确定 tensor map、方向、tile 与完成 barrier。 单次等待和多发后收尾测出的是不同的量。

<a id="cp-async-bulk-tensor-issue-rate"></a>

## cp async bulk tensor · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 此实例报告 148 SM、3996 MHz 内存时钟和 7680-bit 总线，作者折算理论约 7672 GB/s。 | deviceprop + spec，与规格/库对照 · gpu=[sm_103a]。DDR 的双沿时钟和 7,680-bit 数据总线用于理论折算。 |
| 该流水深度 1/2/3/4/6/8 时约为理论带宽的 53/74/81/82/81/80%。 | ncu bandwidth，NCU 计数器 · workload=[STAGES depth] |
| 等 tile 的 SW128 与 NONE 分别约 76.5% 和 77.2% 带宽。 | ncu bandwidth，NCU 计数器 · workload=[tile 76.5] |
| 256 MB 张量、clock64 发射至完成，冷读约 1630 cyc，提前至少 2000 cyc 预取后约 795 cyc。 | clock64 latency (f_prefetch_latency)，clock64 计时 · timing=[clock64]，dimensions=[256MB, 2.03GHz] · 完成往返、初次冷态 |
| 4 stages 的 TMA/cp.async 带宽为峰值的 82.8/80.3%，SM 执行指令数分别 1.89M/12.8M。 | ncu (i_cpasync_vs_tma)，NCU 计数器 · [1 thread, 128 threads]，workload=[tile per]，timing=[ncu]，dimensions=[16KB, 16B] |
| 工作集大于 L2 时 2D TMA 单读从发射至完成约 1100–1550 cyc，三个 box 宽度差异很小。 | clock64 latency (j_latency)，clock64 计时 · timing=[clock64]，dimensions=[2.03GHz, 8x64, 128x64, 256x64] · 初次冷态 |

<a id="cp-async-bulk-tensor-operands-and-participants"></a>

## cp async bulk tensor · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| CUDA 13.2 头文件的 Tiled 编码器 ABI，TensorMap 使用要求 64 B 对齐，TMA 适用 CC 9.0 起。 | header inspection，与规格/库对照 · toolkit=[CUDA 13.2] |
| CUDA 13.2 的映射枚举支持 BF16、整数及打包窄格式，FP8 传输按字节处理。 | header inspection，与规格/库对照 |
| 13.2 的 swizzle 枚举含 128B 新 atom 变体，interleave、L2promotion 各有独立枚举。 | header inspection，与规格/库对照 · toolkit=[CUDA 13.2]，dimensions=[16B, 32B, 64B, 128B] |
| 本探针构建需要显式 compute_103a/sm_103a 和 CUDA Driver 链接配置。 | compile/link + dryrun，编译可接受性 · gpu=[sm_103a] |
| 2D 参数中 SMEM 目的与 mbar 地址为 u32，tensorMap 指针为 u64，坐标以内维在前。 | compile，编译可接受性 |
| BF16 用枚举 9，FP8 以 UINT8 传输，打包 FP4 可用枚举 13，误作 FLOAT32 改变了字节步长。 | random cell verify + run，随机输入/种子、逐元素/位对照、运行返回/正确性 |
| globalDim 和 boxDim 均内维在前，rank−1 项 globalStrides 以字节计。 | random BF16 cell verify (b_encode_verify)，随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[stride semantics, tile shape] |
| CUtensorMap 的描述符占 128 B。 | compile inspection，编译可接受性、与规格/库对照 |
| host encode 接受了错位地址，设备访问偏移 8 B 的 map 出现 misaligned address。 | run，运行返回/正确性 · dimensions=[64B] |
| 按值传 __grid_constant__ 或传 64 B 对齐的 GMEM map 指针，两种路径均校验通过。 | random cell verify，随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[4KB, 64B] |
| 为 4 个专家各编码 map，再按 tile_to_expert 选取，6 个随机 tile 校验正确。 | random cell verify，随机输入/种子、逐元素/位对照、运行返回/正确性 |
| 256 个 map 单独编码约 11 µs，逐一 H2D 约 1985 µs，集中编码并一次拷贝约 22 µs。 | timing (b_timing_rigorous)，运行前后计时 · 完成往返 |
| swizzle 开启时内维 box 字节不能超过对应 swizzle 宽度。 | encode legality sweep (c_encode_legality)，编译可接受性、参数扫量 · dimensions=[512B, 32B, 64B, 128B] |
| 16 B chunk 在同一行内按 XOR 置换，SW128/SW64/SW32 的 key 分别为 row&7、(row>>1)&3、(row>>2)&1。 | random cell verify (c_decode_pattern)，随机输入/种子、逐元素/位对照、运行返回/正确性 · dimensions=[16B] |
| 4 stages、64×128 box 的测量约 6.35 TB/s，16 KB 左右开始接近平台。 | ncu bandwidth (d_bandwidth2, 256MB tensor)，NCU 计数器 · workload=[tile total, tile 2KB, tile saturates.]，timing=[ncu]。2/4/8/16/32 KB 的 tile 分别达到约 34%/58%/77%/81–83%/80%；分母是 7,672 GB/s，输入张量 256 MB。 |
| 边界外浮点元素可根据 OOB_FILL 枚举置零或 NaN，边界内值正确。 | random cell verify (d_oob_fill)，随机输入/种子、逐元素/位对照、运行返回/正确性 |
| 16 位多播 mask 以 cluster rank 为位索引，0x5 命中 rank 0、2。 | random BF16 verify (e_multicast_mask)，随机输入/种子、运行返回/正确性 |
| 两个具体多播对照均未省下可测 DRAM 字节，74 cluster 的两路径均读约 134.24 MB。cluster_bulk 的目标数折算另计。 | ncu dram__bytes_read (e_bw_savings, e_bw_1cluster)，NCU 计数器 · [two CTAs]，timing=[ncu]，dimensions=[134MB, 134.24MB, 132.6MB, 134.6MB, 134.34MB] |
| 共用一个 barrier 的多个 TMA 以传入字节数之和设置 expect_tx。 | random cell verify (g_expect_tx)，随机输入/种子、逐元素/位对照、运行返回/正确性 · [N=64] |
| TMA 写后等 mbar 再 MMA，未另加 proxy fence 的普通和多播样本均通过。 | random cell verify (ref_tma_n64, d7_multicast)，随机输入/种子、逐元素/位对照、运行返回/正确性 |
| 删除 mbar try_wait 后连续 5 次 8192 个结果全部错误。 | negative-control (h_hazard)，负对照 |
| 环形缓冲每槽按 (iter/STAGES)&1 翻相，2/3 stages 使用全局 iter&1 的测试挂起。 | random cell verify + negative-control (h_phase)，随机输入/种子、逐元素/位对照、负对照、运行返回/正确性 · [STAGES=3, STAGES=2]，workload=[STAGES=3,, STAGES=2, STAGES iters] |
| 独立生产/消费 warp 用每槽 full 和 empty 两种 barrier，2/3/4 stages 的 64 tile 测试均通过。 | random cell verify (i_ws_producer_consumer)，随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[STAGES 2/3/4] |
| 两种实现共享相同缓冲时均限 3 block/SM，TMA/cp.async 每线程寄存器为 19/32。 | ncu (i_cpasync_vs_tma)，NCU 计数器 |
| 把 BF16 误编码为 FLOAT32 的 map 编码成功，执行中越界。 | run isolated process，运行返回/正确性 · dimensions=[4B] |
| 没有 cluster launch 的多播访问不存在 rank 会报错，全越界坐标的合法 tile 返回零。 | run isolated process，运行返回/正确性 |

<a id="cp-async-bulk-tensor-machine-code"></a>

## cp async bulk tensor · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| 360 个汇编组合中 162 个通过，tile 支持 1–5D，gather4 限 2D，im2col 支持 3–5D。 | ptxas enumeration，编译可接受性 |
| multicast::cluster 需要 shared::cluster 目的。 | ptxas，编译可接受性 |
| Nd tensor 读对应 UTMALDG.ND，组、广播、gather4 和 im2col 有专门 SASS 修饰。 | SASS cuobjdump，SASS 静态检查 |
| 每条 Nd tensor load 对应一条 UTMALDG，描述符与坐标取自 uniform register。 | SASS cuobjdump，SASS 静态检查 |
| 普通 multicast 可在 sm_90a 汇编，cta_group::2 要求相应 Blackwell 加速目标。 | ptxas，编译可接受性 · gpu=[sm_103a, sm_100a, sm_103] |
| Tensor 预取只送到 L2，无 mbar 完成操作数。 | SASS + run，SASS 静态检查、运行返回/正确性 |
| sm_103a 汇编器接受 2D scatter4 的 shared→global bulk_group。 | ptxas compile-legality，编译可接受性 · gpu=[sm_103a] |
| sm_103a 接受 im2col_no_offs，不能与 .2d 搭配。 | ptxas compile-legality，编译可接受性 · gpu=[sm_103a] |

<a id="cp-async-bulk-tensor-dependency-latency"></a>

## cp async bulk tensor · 依赖与结果时延

| 结果 | 判定方法 |
| --- | --- |
| 合法的 rank/mode 可用两种 cta_group，group2 运行时依赖 cluster launch，cache_hint 另带 u64。 | ptxas，编译可接受性 · 完成往返 |
| tensor prefetch 对应 UTMAPF.L2.2D，bulk 等待对应 DEPBAR.LE。 | SASS cuobjdump，SASS 静态检查 |
| leader 发一次多播，每个目标 CTA 的相同 SMEM 偏移收到数据，各自先设置 expect_tx 并等待本地 barrier。 | random cell verify (e_multicast)，随机输入/种子、逐元素/位对照、运行返回/正确性 · [one CTA] |
| TMA global→shared 使用 mbarrier 的 complete_tx bytes，shared→global 使用 bulk_group 提交与等待。 | compile + random cell verify (g_store_commit_wait)，编译可接受性、随机输入/种子、逐元素/位对照、运行返回/正确性 · workload=[tile store] · 完成往返 |
| store 一侧的 wait_group N 等待剩余未完成 group 数不超过 N。 | run (g4)，运行返回/正确性 · [N=0] |
| 同线程等待 mbar 完成即能读到 SMEM，该探针 L2 命中/冷 DRAM 单发约 795/1630 cyc。 | random cell verify，随机输入/种子、逐元素/位对照、运行返回/正确性 · 完成往返 |
| expect_tx 报半数可能提前翻相，报两倍会一直等待。 | run，运行返回/正确性 |
| cuTensorMapEncodeTiled 拥有 Driver API 的头和链接依赖。 | link，方法类别见本行报告方法/试验名 |

<a id="cp-async-bulk-tensor-invalid-inputs"></a>

## cp async bulk tensor · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| TMA NONE/32/64/128B 与 MMA layout_type 匹配为 0/6/4/2，错误配对出现错值或非法访存。 | random cell mma verify (c4_lt_sweep, c5_sw64_sw32_lt)，随机输入/种子、参数扫量、运行返回/正确性 · [N=32, K=32, N=16, K=16] |
| 行 stride 要求 16 B 整除，200–206 B 编码失败，208 B 通过。 | run (d_oob_fill)，运行返回/正确性 · workload=[stride must]，dimensions=[16B, 206B, 208B] |
| SW128 内维超过 128 B 编码失败，小于 128 B 的错误布局可静默放错 3837/4096 个值。 | run，运行返回/正确性 · dimensions=[128B] |

<a id="tma-bulk-conditions"></a>

## tma bulk · 测量与输入条件

先对齐 TMA 形态、tile 和在途字节，再比较发起率或服务时间。

共同输入：稀疏性=dense。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.bulk(linear, UBLKCP.S.G) · ["UBLKCP.S.G"] · DRAM→SMEM / cold-DRAM(2GB buf, no reuse) / load / default，实测 · grid=592，block=256，STAGES=4，tile_bytes=16384，nTiles=64，distinct=True，格式=byte-agnostic，访问模式=contiguous-linear，对齐=16B，执行单元=TMA/bulk engine | 事务大小 (B) = 16384；带宽 (GB/s) = 6600.43；sector 利用率 (%) = 100.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=12，smem_bytes=98416，occ_pct=24.69，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 5856.44；sector 利用率 (%) = 100.0 | 占用率 (%) = 24.69；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=1，smem_bytes=8216，occ_pct=48.67，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 4657.63；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.67；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=65584，occ_pct=35.05，rank=2，tileX=128，tileY=64，tile_bytes=16384，nTilesPerCTA=110，格式=fp16/bf16(2B)，访问模式=contiguous-2D，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 6623.25；sector 利用率 (%) = 100.0 | 占用率 (%) = 35.05；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，接近平稳吞吐 · grid=592，block=256，stages=4，smem_bytes=196656，occ_pct=12.5，rank=2，tileX=192，tileY=128，tile_bytes=49152，nTilesPerCTA=36，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 49152；带宽 (GB/s) = 6671.13；sector 利用率 (%) = 100.0 | 占用率 (%) = 12.5；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile(UTMALDG.2D) · ["UTMALDG.2D"] · DRAM→SMEM / cold-DRAM / load / default，实测，冷访问 · single_issuer=True，rank=2，tileX=128，tileY=64，tileBytes=16384，格式=fp16/bf16(2B)，访问模式=random cold tiles(footprint>L2)，对齐=natural，执行单元=LSU | 返回延迟 (cyc) = 1413.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=8，smem_bytes=65616，occ_pct=35.41，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 5887.33；sector 利用率 (%) = 100.0 | 占用率 (%) = 35.41；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=65584，occ_pct=35.72，rank=2，tileX=128，tileY=64，tile_bytes=16384，nTilesPerCTA=110，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 6685.67；sector 利用率 (%) = 100.0 | 占用率 (%) = 35.72；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，受时延限制 · grid=592，block=256，stages=4，smem_bytes=32816，occ_pct=48.82，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 6274.45；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.82；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.3d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=32816，occ_pct=48.13，rank=3，tileX=32，tileY=32，tileZ=4，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-3D(z=4)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 6148.89；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.13；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.1d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，阻塞或无有效目标数，box 维度上限 · 受阻，, rank 1, grid/block 592/256，Moral unicast 2D, 148/128, CUDA events，historical issue/latency have their own clocks · method=tma· family=TMA calibration · grid=592，block=256，stages=4，smem_bytes=未给，occ_pct=未给，rank=1，tileX=512，tile_bytes=1024，nTilesPerCTA=1771，格式=fp16/bf16(2B)，访问模式=contiguous-1D，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 1024 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，阻塞或无有效目标数，超过动态共享容量 · 受阻，, rank 2, grid/block 592/256，Moral unicast 2D, 148/128, CUDA events，historical issue/latency have their own clocks · method=tma· family=TMA calibration · grid=592，block=256，stages=4，smem_bytes=未给，occ_pct=未给，rank=2，tileX=256，tileY=128，tile_bytes=65536，nTilesPerCTA=27，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 65536 | — |
| cp.async.bulk(linear, UBLKCP.S.G) · ["UBLKCP.S.G"] · DRAM→SMEM / cold-DRAM(2GB buf, no reuse) / load / default，实测 · grid=592，block=256，STAGES=4，tile_bytes=32768，nTiles=64，distinct=True，格式=byte-agnostic，访问模式=contiguous-linear，对齐=16B，执行单元=TMA/bulk engine | 事务大小 (B) = 32768；带宽 (GB/s) = 6985.47；sector 利用率 (%) = 100.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，受时延限制 · grid=592，block=256，stages=4，smem_bytes=8240，occ_pct=48.33，rank=2，tileX=32，tileY=32，tile_bytes=2048，nTilesPerCTA=885，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 2048；带宽 (GB/s) = 4404.42；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.33；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，接近平稳吞吐 · grid=592，block=256，stages=4，smem_bytes=131120，occ_pct=12.49，rank=2，tileX=128，tileY=128，tile_bytes=32768，nTilesPerCTA=55，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 32768；带宽 (GB/s) = 6673.63；sector 利用率 (%) = 100.0 | 占用率 (%) = 12.49；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，受时延限制 · grid=592，block=256，stages=4，smem_bytes=49200，occ_pct=49.12，rank=2，tileX=96，tileY=64，tile_bytes=12288，nTilesPerCTA=147，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 12288；带宽 (GB/s) = 6388.3；sector 利用率 (%) = 100.0 | 占用率 (%) = 49.12；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile(UTMALDG.2D) · ["UTMALDG.2D"] · DRAM→SMEM / cold-DRAM / load / default，实测，冷访问 · single_issuer=True，rank=2，tileX=8，tileY=64，tileBytes=1024，格式=fp16/bf16(2B)，访问模式=random cold tiles(footprint>L2)，对齐=natural，执行单元=LSU | 返回延迟 (cyc) = 1071.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=32816，occ_pct=49.07，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 6319.43；sector 利用率 (%) = 100.0 | 占用率 (%) = 49.07；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，受时延限制 · grid=592，block=256，stages=4，smem_bytes=16432，occ_pct=47.82，rank=2，tileX=64，tileY=32，tile_bytes=4096，nTilesPerCTA=442，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 4096；带宽 (GB/s) = 6201.26；sector 利用率 (%) = 100.0 | 占用率 (%) = 47.82；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.1d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=2096，occ_pct=48.18，rank=1，tileX=256，tile_bytes=512，nTilesPerCTA=3542，格式=fp16/bf16(2B)，访问模式=contiguous-1D(max box=256elem)，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 512；带宽 (GB/s) = 1315.68；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.18；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=131120，occ_pct=12.49，rank=2，tileX=128，tileY=64，tile_bytes=32768，nTilesPerCTA=55，格式=fp32/tf32(4B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 32768；带宽 (GB/s) = 6840.67；sector 利用率 (%) = 100.0 | 占用率 (%) = 12.49；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=4，smem_bytes=32816，occ_pct=48.97，rank=2，tileX=128，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp8/uint8(1B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 6282.68；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.97；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测，接近平稳吞吐 · grid=592，block=256，stages=4，smem_bytes=65584，occ_pct=35.32，rank=2，tileX=128，tileY=64，tile_bytes=16384，nTilesPerCTA=110，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 16384；带宽 (GB/s) = 6611.43；sector 利用率 (%) = 100.0 | 占用率 (%) = 35.32；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk(linear, UBLKCP.S.G) · ["UBLKCP.S.G"] · DRAM→SMEM / cold-DRAM(2GB buf, no reuse) / load / default，实测 · grid=592，block=256，STAGES=2，tile_bytes=32768，nTiles=64，distinct=True，格式=byte-agnostic，访问模式=contiguous-linear，对齐=16B，执行单元=TMA/bulk engine | 事务大小 (B) = 32768；带宽 (GB/s) = 6912.05；sector 利用率 (%) = 100.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=2，smem_bytes=16416，occ_pct=48.61，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 6182.94；sector 利用率 (%) = 100.0 | 占用率 (%) = 48.61；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile(UTMALDG.2D) · ["UTMALDG.2D"] · DRAM→SMEM / cold-DRAM / load / default，实测，冷访问 · single_issuer=True，rank=2，tileX=256，tileY=64，tileBytes=32768，格式=fp16/bf16(2B)，访问模式=random cold tiles(footprint>L2)，对齐=natural，执行单元=LSU | 返回延迟 (cyc) = 1602.0 | — |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=6，smem_bytes=49216，occ_pct=46.12，rank=2，tileX=64，tileY=64，tile_bytes=8192，nTilesPerCTA=221，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 8192；带宽 (GB/s) = 5434.53；sector 利用率 (%) = 100.0 | 占用率 (%) = 46.12；SASS measured_tma_inst (count) = 18944.0 |
| cp.async.bulk.tensor.2d.tile · ["UTMALDG.3D","UTMALDG.2D","UTMALDG.1D"] · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，实测 · grid=592，block=256，stages=2，smem_bytes=131104，occ_pct=12.5，rank=2，tileX=256，tileY=128，tile_bytes=65536，nTilesPerCTA=27，格式=fp16/bf16(2B)，访问模式=contiguous-2D，对齐=128B(TMA box)，执行单元=TMA-unit | 事务大小 (B) = 65536；带宽 (GB/s) = 6757.89；sector 利用率 (%) = 100.0 | 占用率 (%) = 12.5；SASS measured_tma_inst (count) = 15984.0 |

<a id="tma-bulk-missing-fields"></a>

## tma bulk · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.bulk(linear, UBLKCP.S.G) | conflict、latency_cyc、occupancy_pct 为 null | 3 |
| cp.async.bulk.tensor.2d.tile | D4_shape/tileZ、conflict、latency_cyc 为 null | 18 |
| cp.async.bulk.tensor.2d.tile(UTMALDG.2D) | bw_gbps、conflict、occupancy_pct、sector_util_pct、txn_bytes 为 null | 3 |
| cp.async.bulk.tensor.3d.tile | conflict、latency_cyc 为 null | 1 |
| cp.async.bulk.tensor.1d.tile | D4_shape/tileY、D4_shape/tileZ、D9_conc/occ_pct、D9_conc/smem_bytes、bw_gbps、conflict、latency_cyc、occupancy_pct、sass/measured_tma_inst、sector_util_pct 为 null | 1 |
| cp.async.bulk.tensor.2d.tile | D4_shape/tileZ、D9_conc/occ_pct、D9_conc/smem_bytes、bw_gbps、conflict、latency_cyc、occupancy_pct、sass/measured_tma_inst、sector_util_pct 为 null | 1 |
| cp.async.bulk.tensor.1d.tile | D4_shape/tileY、D4_shape/tileZ、conflict、latency_cyc 为 null | 1 |

<a id="tma-prefetch-conditions"></a>

## tma prefetch · 测量与输入条件

预取的收益依消费者何时发起及工作集是否驻留，单条发射与后继 load 的等待分开读。

共同输入：issuer=1 CTA/1 warp serialized，dim=2D，格式=fp16(2B)，访问模式=scattered tiles (LCG, footprint>L2 => cold)，对齐=TMA-tile，执行单元=TMA-engine，稀疏性=dense，page_gpu=GPU2。

固定条件：工况未给具体计时边界，实测。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=8，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 858.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=0，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 1127.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=2，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 850.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=0，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 883.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=1，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 851.0 | — |
| cp.async.bulk.tensor.2d(load,no-prefetch) · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMALDG.2D · DRAM→L2→SMEM (TMA) / cold-DRAM / load / default，冷访问 · prefetch_distance_tiles=0，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 1552.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=4，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 852.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=2，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 990.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=1，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 922.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=8，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 990.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=4，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 922.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=2，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 922.0 | — |
| cp.async.bulk.tensor.2d(load,no-prefetch) · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMALDG.2D · DRAM→L2→SMEM (TMA) / cold-DRAM / load / default，冷访问 · prefetch_distance_tiles=0，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 1281.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=0，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 1380.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=4，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 990.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=1，tile_bytes=16384，tileX=128，tileY=64，tile=16KB | 事务大小 (B) = 16384；返回延迟 (cyc) = 989.0 | — |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMAPF.L2.2D · DRAM→L2→SMEM (TMA) / L2-resident(prefetched) / load / prefetch.L2 · prefetch_distance_tiles=8，tile_bytes=8192，tileX=128，tileY=32，tile=8KB | 事务大小 (B) = 8192；返回延迟 (cyc) = 923.0 | — |
| cp.async.bulk.tensor.2d(load,no-prefetch) · ["UTMAPF.L2.2D","UTMALDG.2D"] / UTMALDG.2D · DRAM→L2→SMEM (TMA) / cold-DRAM / load / default，冷访问 · prefetch_distance_tiles=0，tile_bytes=4096，tileX=64，tileY=32，tile=4KB | 事务大小 (B) = 4096；返回延迟 (cyc) = 918.0 | — |

<a id="tma-prefetch-missing-fields"></a>

## tma prefetch · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| cp.async.bulk.prefetch.tensor.2d(UTMAPF.L2.2D)+load、cp.async.bulk.tensor.2d(load,no-prefetch) | bw_gbps、conflict、occupancy_pct、sector_util_pct 为 null | 18 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [cluster 本地、远端 shared 与多播](E20023-cluster-shared-memory-and-multicast.md#cluster-bulk-conditions) · [调度器放置与混合负载](../scheduling/E20015-warp-placement-and-contended-scheduler-issue.md#issue-cost-rates) · [mbarrier、fence、atom 和 cluster 同步](../../../../programming/ptx/E80004-barriers-fences-and-memory-orders.md#synchronization) · [扫描点、拟合与未给出的物理轴](../measurement/E20051-calibrated-sweep-coordinates-and-unknown-axes.md#axis-and-unit) · [按 SASS 操作校准依赖、结果和发射](../measurement/E20110-sass-dependency-and-issue-calibration.md#calibration-windows) · [UBLKCP 热缓存的服务和末次等待](../measurement/E20111-ublkcp-hot-cache-service-and-burst-completion.md#service-and-completion) · [按 CTA group 与 SS/TS 选峰值](../tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#architecture-and-limits)
