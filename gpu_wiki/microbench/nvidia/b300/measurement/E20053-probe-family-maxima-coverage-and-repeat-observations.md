# E20053 按字段看极值、覆盖数与重复观测

同一原子家族 27 个工况中，26 个有带宽，最高是 16 KiB bulk.add 的 5,890.88 GB/s；只有 1 个有单次依赖时延，为 532.7 cyc。每列分别选极值，保留有效数/总数与缺项。汇总中的同次回引不增加实验数。

**如何判断每列最大值是否同一工况，并区别已知回引与独立实验？**

复核逐列极值：六种连续读格式均有带宽与元素率，字节率最高的 BF16 为 6704.85 GB/s，元素率最高的 MXFP4 为 11732.32 Gelem/s。DSMEM 四窗中 2 个有时延，较大值为远端 201.01 cyc。每线程 cp.async 的 13/13 个带宽中最大为 6181.85 GB/s。算术全族统计以 985 个工况为分母，逐操作核查覆盖其中 392 个工况，326 个有回边直方图。

<a id="aggregate-metrics-conditions"></a>

## 按有效样本独立取极值

对原 family 分字段做 max 汇总。 每一列有自己的有效格数，最大值可以出自不同配置。 要解释延迟、带宽或事务字节，再到同族具名工况核单位、工作集和计时窗。

<a id="async-occupancy-coverage"></a>

## async occupancy · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| probe_baseline_cyc | 127.0 | cyc | 64/64 | 该字段独立极值 | 已列工况中有 5 项同值。例：cp.async.bulk.tensor.2d · UTMALDG.2D · TMA_ENGINE，中性对照判读 indistinguishable_from_neutral_control 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=1，网格 CTA=1，占用对象=[SMEM_dst, TMA_ENGINE, mbarrier]，对照操作=cp.async.bulk.tensor.2d，is_neutral_control=False |
| probe_peak_cyc | 354.0 | cyc | 64/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp · UTCCP.T.S · SMEM(不相干段) 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=ld.shared.other，is_neutral_control=True |
| peak_over_baseline_x | 6.211 | 倍 | 64/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp · UTCCP.T.S · SMEM(不相干段) 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=ld.shared.other，is_neutral_control=True |
| knee_delta_cyc | 1237.0 | cyc | 18/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp · UTCCP.T.S · SMEM(不相干段) 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=ld.shared.other，is_neutral_control=True |
| bytes_per_op | 8192 | B/op | 40/64 | 该字段独立极值 | 已列工况中有 9 项同值。例：tcgen05.mma · UTCQMMA · TMEM_wr，中性对照判读 target_effect_exceeds_neutral 每次连发数=4，TMA tile 字节=4096，probe_burst_kp=1，网格 CTA=148，占用对象=[TENSOR, TMEM_wr, SMEM_rd]，对照操作=tcgen05.st，is_neutral_control=False |
| resource_demand_B_per_cyc | 528.5 | B/cyc | 62/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.mma · UTCQMMA · TMEM_wr，中性对照判读 target_effect_exceeds_neutral 每次连发数=4，TMA tile 字节=4096，probe_burst_kp=1，网格 CTA=148，占用对象=[TENSOR, TMEM_wr, SMEM_rd]，对照操作=tcgen05.st，is_neutral_control=False |
| resource_occupancy_per_op_cyc | 85.0 | cyc/op | 64/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.mma · UTCQMMA · SMEM_dst/SMEM_rd(同段)，中性对照判读 target_effect_exceeds_neutral 每次连发数=1，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[TENSOR, TMEM_wr, SMEM_rd]，对照操作=ld.shared.same，is_neutral_control=False |
| resource_occupancy_per_op_marginal_slope_cyc | 78.75 | cyc/op | 7/64 | 该字段独立极值 | 已列工况中有 3 项同值。例：tcgen05.cp · UTCCP.T.S · SMEM_dst/SMEM_rd(同段)，中性对照判读 target_effect_exceeds_neutral 每次连发数=4，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=ld.shared.same，is_neutral_control=False |
| resource_occupancy_total_cyc | 1237.0 | cyc | 64/64 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp · UTCCP.T.S · SMEM(不相干段) 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=ld.shared.other，is_neutral_control=True |
| issue_occupancy_marginal_slope_cyc | 59.833 | cyc/op | 33/64 | 该字段独立极值 | 已列工况中有 6 项同值。例：tcgen05.cp · UTCCP.T.S · TMEM_wr，中性对照判读 indistinguishable_from_neutral_control 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=1，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=tcgen05.st，is_neutral_control=False |
| issue_per_op_cyc | 126.0 | cyc/op | 64/64 | 该字段独立极值 | 已列工况中有 9 项同值。例：cp.async.bulk.tensor.2d · UTMALDG.2D · SMEM_dst/SMEM_rd(同段)，中性对照判读 indistinguishable_from_neutral_control 每次连发数=1，TMA tile 字节=16384，probe_burst_kp=4，网格 CTA=1，占用对象=[SMEM_dst, TMA_ENGINE, mbarrier]，对照操作=ld.shared.same，is_neutral_control=False |
| issue_window_cyc | 913.0 | cyc | 64/64 | 该字段独立极值 | 已列工况中有 5 项同值。例：tcgen05.cp · UTCCP.T.S · TMEM_wr，中性对照判读 indistinguishable_from_neutral_control 每次连发数=16，TMA tile 字节=4096，probe_burst_kp=1，网格 CTA=1，占用对象=[SMEM_rd, TMEM_wr]，对照操作=tcgen05.st，is_neutral_control=False |
| completion_window_cyc | 1177.0 | cyc | 64/64 | 该字段独立极值 | — |

<a id="atomic-coverage"></a>

## atomic · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 16384 | B | 26/27 | 该字段独立极值 | cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN)  grid=592，block=256，tile_bytes=16384，nTiles=64，格式=f32(4B)，访问模式=bulk async reduce shared→global，对齐=16B，单元=TMA/bulk-reduce engine |
| 带宽 | 5890.88 | GB/s | 26/27 | 该字段独立极值 | cp.reduce.async.bulk.add.f32(UBLKRED.G.S.ADD.F32.RN)  grid=592，block=256，tile_bytes=16384，nTiles=64，格式=f32(4B)，访问模式=bulk async reduce shared→global，对齐=16B，单元=TMA/bulk-reduce engine |
| 原子操作率 | 1074.837 | Gatom/s | 23/27 | 该字段独立极值 | atom.shared.add.f32(ATOMS.CAST.SPIN)  grid=592，block=256，contenders=151552，distinct_addrs_C=256，iters=64，格式=f32(4B)，访问模式=contention C=256 (partial)，对齐=4B，单元=SMEM-atomic-unit |
| 元素率 | 1084.45 | Gelem/s | 23/27 | 该字段独立极值 | red.global.add.bf16x2(ATOM.E.ADD.BF16)  grid=592，block=256，contenders=151552，distinct_addrs_C=151552，iters=64，格式=bf16x2(2x2B packed)，访问模式=contention C=151552 (no-contention)，对齐=4B，单元=LSU/L2-ALU |
| 返回或完成时延 | 532.7 | cyc | 1/27 | 该字段独立极值 | atom.global.add.f32(ATOMG)  线程=1，single_thread_dep_chain=True，N_addr=1048576，格式=f32(4B)，访问模式=dependency-chain(return feeds next addr)，对齐=natural，单元=LSU |
| sector 利用率 | — | % | ?/27 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/27 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/27 | 有效数未给，不能按零填 | — |

<a id="cache-control-coverage"></a>

## cache control · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 128 | B | 19/19 | 该字段独立极值 | 已列工况中有 12 项同值。例：ld.global.v4.f32 (LDG.E.128), K reuse passes · DRAM→L2→reg (reuse K=8) / 168MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 工作集 B=176160768，working_set_MB=168，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，单元=LSU |
| 递增操作率 | 31.317 | Gincr/s | 6/19 | 该字段独立极值 | naive: REDG.E.ADD.F32 per thread · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / default，实测 contenders=151552，contention_C=256，distinct_addrs_C=256，iters=4096，格式=f32(4B)，访问模式=atomic contention C=256，对齐=4B，单元=L2-ALU |
| 带宽 | 12663.96 | GB/s | 13/19 | 该字段独立极值 | ld.global.v4.f32 (LDG.E.128), K reuse passes  window=79MB carve-out)，实测，L2 驻留 工作集 B=41943040，working_set_MB=40，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，单元=LSU |
| persist_ratio | 1.198318227440337 | 比例 | 6/19 | 该字段独立极值 | ld.global.v4.f32 (LDG.E.128), K reuse passes  window=79MB carve-out)，实测 工作集 B=176160768，working_set_MB=168，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，单元=LSU |
| sector 利用率 | — | % | ?/19 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/19 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/19 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/19 | 有效数未给，不能按零填 | — |

<a id="cluster-bulk-coverage"></a>

## cluster bulk · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 16384 | B | 12/12 | 该字段独立极值 | 已列工况中有 4 项同值。例：cp.async.bulk.tensor.2d.tile.multicast::cluster · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 cluster_dim=8，stages=1，tileBytes=16384，ctaMask_targets=8，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，单元=TMA-unit |
| 带宽 | 116.03 | GB/s | 9/12 | 该字段独立极值 | cp.async.bulk.tensor.2d.tile.multicast::cluster · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 cluster_dim=8，stages=1，tileBytes=16384，ctaMask_targets=8，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，单元=TMA-unit |
| 服务字节 | 21.44 | B/cyc | 3/12 | 该字段独立极值 | 已列工况中有 2 项同值。例：cp.async.bulk.shared::cluster.shared::cta · SMEM→peer-SMEM(cluster bulk) / on-chip SMEM / store(peer) / default，m5 是成对 expect_tx + 异步 peer 拷贝的连续发射间隔。 cluster_dim=2，tileBytes=4096，格式=u32，访问模式=cluster peer-write，对齐=128B，单元=TMA/bulk-engine，逐位一致=consumer received producer tile (dbg0=0,dbgN=nW-1) |
| 返回或完成时延 | 2280.6 | cyc | 12/12 | 该字段独立极值 | cp.async.bulk.tensor.2d.tile.multicast::cluster · DRAM→N-CTA SMEM(multicast) / cold-DRAM(>L2) / load(multicast) / default，受时延限制 cluster_dim=4，stages=1，tileBytes=16384，ctaMask_targets=4，nTiles=512，格式=fp16(2B)，访问模式=broadcast(1 read → N CTA)，对齐=128B(TMA box)，单元=TMA-unit |
| sector 利用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/12 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |

<a id="compute-matrix-coverage"></a>

## compute matrix · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 带宽 | 24600 | GB/s | 8/20 | 该字段独立极值 | ld.global.v4(LDG.E.128) · L2→reg / L2 / load，综合矩阵，重引 global_ld/latency，L2 驻留 执行单元=LSU，探针族=global_ld/latency |
| 返回或完成时延 | 665 | cyc | 6/20 | 该字段独立极值 | ld.global.v8(LDG.E.128 x2) · DRAM→reg / DRAM / load，综合矩阵，重引 global_ld/latency 执行单元=LSU，探针族=global_ld/latency |

<a id="compute-units-ext-coverage"></a>

## compute units ext · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 操作率 | 126.493 | op/cyc/SM | 916/985 | 该字段独立极值 | CVT_CTL_XOR · 实测，接近平稳吞吐 线程=1024，掩码=0xffffffff，活动 warp=[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31]，调度器=[0, 1, 2, 3]，独立累加器=8，依赖=all-independent |
| 元素率 | 127.995 | elem/cyc/SM | 790/985 | 该字段独立极值 | — |
| 有效操作率 | 44.514 | lane-op/cyc/SM | 48/985 | 该字段独立极值 | — |
| 返回或完成时延 | 64.015 | cyc | 27/985 | 该字段独立极值 | 已列工况中有 2 项同值。例：DADD · 依赖链 · 斜率估计 线程=32，掩码=0x1，活动 warp=[0]，调度器=[0]，独立累加器=1，依赖=single-chain (slope-fit) |
| 单 warp 执行单元占用 | 1297.7874 | cyc/unit/warp | 916/985 | 该字段独立极值 | — |
| 回边指令均摊 | 324.2552 | cyc/instr | 793/985 | 该字段独立极值 | — |
| 结构上限比例 | 88.9 | % | 295/985 | 该字段独立极值 | — |
| serialization_factor_vs_div1 | — | 相对无分歧倍率 | ?/985 | 有效数未给，不能按零填 | — |
| fit | — | 拟合对象 | ?/985 | 有效数未给，不能按零填 | — |
| note | — | 定性备注 | ?/985 | 有效数未给，不能按零填 | — |
| coexist_degradation | — | 共跑退化对象 | ?/985 | 有效数未给，不能按零填 | — |
| occupancy_gate | — | 启动状态 | ?/985 | 有效数未给，不能按零填 | — |

<a id="constant-cache-coverage"></a>

## constant cache · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 4 | B | 12/12 | 该字段独立极值 | — |
| 返回或完成时延 | 2513.79 | cyc | 12/12 | 该字段独立极值 | ld.const(LDC)  lanes=32，wsBytes=65536，n_elem=16384，访问模式=divergent(per-lane addr) |
| 带宽 | — | GB/s | ?/12 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/12 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |

<a id="copy-engine-coverage"></a>

## copy engine · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 1073741824 | B | 41/41 | 该字段独立极值 | 已列工况中有 5 项同值。例：cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，接近平稳吞吐 nstreams=1，bytes=1073741824，host_mem=pinned |
| 带宽 | 3193.53 | GB/s | 41/41 | 该字段独立极值 | cudaMemcpyAsync · DRAM→DRAM / DMA / d2d / default，接近平稳吞吐 nstreams=1，bytes=1073741824，host_mem=pinned |
| fixed_us | 28.96 | µs | 10/41 | 该字段独立极值 | cudaMemcpyAsync · DRAM→Host / DMA / d2h / default，固定开销 nstreams=1，bytes=65536，host_mem=pageable |
| sector 利用率 | — | % | ?/41 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/41 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/41 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/41 | 有效数未给，不能按零填 | — |

<a id="cp-async-coverage"></a>

## cp async · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 512 | B | 13/13 | 该字段独立极值 | 已列工况中有 11 项同值。例：cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b)  stages=2，smem_bytes=16400，occ_pct=47.57，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B |
| 带宽 | 6181.85 | GB/s | 13/13 | 该字段独立极值 | cp.async.cg.shared.global(16B/LDGSTS.BYPASS.128b)  stages=4，smem_bytes=32784，occ_pct=46.56，tile_bytes=8192，cp_size_B=16，chunks_per_thread=2，对齐=16B |
| 占用率 | 48.59 | % | 13/13 | 该字段独立极值 | — |
| sector 利用率 | — | % | ?/13 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/13 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/13 | 有效数未给，不能按零填 | — |

<a id="decompression-engine-coverage"></a>

## decompression engine · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 1073741824 | B | 24/25 | 该字段独立极值 | 已列工况中有 3 项同值。例：cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 batch=256，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True |
| 带宽 | 654.81 | GB/s | 24/25 | 该字段独立极值 | cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，接近平稳吞吐 batch=256，outBytesPerBlk=4194304，compBytes=165920，ratio=25.28，格式=deflate，逐位一致=True |
| latency_ms | 0.41821 | ms | 6/25 | 该字段独立极值 | cuMemBatchDecompressAsync · DRAM(compressed)→DRAM(decompressed) / DMA/engine / decompress / default，实测，固定开销 · 受时延限制 batch=1，outBytesPerBlk=4194304，compBytes=859379，ratio=4.88，格式=snappy，逐位一致=True |
| sector 利用率 | — | % | ?/25 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/25 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/25 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/25 | 有效数未给，不能按零填 | — |

<a id="dsmem-coverage"></a>

## dsmem · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 512 | B | 2/4 | 该字段独立极值 | 已列工况中有 2 项同值。例：ld.shared.v4(local)  block=256，访问模式=128-bit streaming (256 thr) |
| 返回或完成时延 | 201.01 | cyc | 2/4 | 该字段独立极值 | ld.shared::cluster.b32(peer)  访问模式=pointer-chase(single cycle) |
| 带宽 | — | GB/s | ?/4 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/4 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/4 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/4 | 有效数未给，不能按零填 | — |

<a id="format-xbytes-coverage"></a>

## format xbytes · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 带宽 | 6704.85 | GB/s | 6/6 | 该字段独立极值 | occ_pct=96.36，data_bytes=2147483648，scale_bytes=0，格式=bf16(2B) |
| 元素率 | 11732.32 | Gelem/s | 6/6 | 该字段独立极值 | occ_pct=93.89，data_bytes=536870912，scale_bytes=33554432，格式=mxfp4(0.5B+e8m0/32) |
| scale/payload | 12.5 | % | 6/6 | 该字段独立极值 | occ_pct=94.11，data_bytes=536870912，scale_bytes=67108864，格式=nvfp4(0.5B+fp8 scale/16) |
| sector 利用率 | 100.0 | % | 6/6 | 该字段独立极值 | 已列工况中有 4 项同值。例：occ_pct=96.3，data_bytes=2147483648，scale_bytes=0，格式=fp16(2B) |
| 占用率 | 96.36 | % | 6/6 | 该字段独立极值 | — |
| 事务字节 | — | B | ?/6 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/6 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/6 | 有效数未给，不能按零填 | — |

<a id="global-ld-coverage"></a>

## global ld · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 1024 | B | 6/41 | 该字段独立极值 | ld.global.v4.f32x2 · DRAM→reg / cold-DRAM / load / default，实测 grid=592，block=256，occ_pct=48.17，bytes=536870912，dim=1D，per_thread_bytes=32，访问模式=contiguous，对齐=16B |
| 带宽 | 29420.81 | GB/s | 40/41 | 该字段独立极值 | ld.global.v4.f32 · DRAM→reg / L2-resident / load / default，实测，L2 驻留 grid=592，block=256，bytes=16777216，dim=1D，reuse_K=128，total_moved=2147483648，访问模式=contiguous，对齐=16B |
| sector 利用率 | 100.0 | % | 26/41 | 该字段独立极值 | 已列工况中有 19 项同值。例：ld.global.f32(32-bit) · DRAM→reg / cold-DRAM / load / default，实测 grid=592，block=256，bytes=268435456，dim=1D，访问模式=contiguous，对齐=64B-offset(scalar) |
| 占用率 | 49.88 | % | 21/41 | 该字段独立极值 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/41 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/41 | 有效数未给，不能按零填 | — |

<a id="grid-sched-coverage"></a>

## grid sched · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| bar_cyc_total_med | 53696735.0 | cyc | 94/269 | 该字段独立极值 | — |
| 是否收敛 | true | 布尔 | 36/269 | 布尔状态 | — |
| cta_us_max | 835.392 | µs | 100/269 | 该字段独立极值 | — |
| cta_us_med | 689.312 | µs | 100/269 | 该字段独立极值 | — |
| cta_us_min | 276.224 | µs | 100/269 | 该字段独立极值 | — |
| cyc_spread_max | 53704679.0 | cyc | 88/269 | 该字段独立极值 | — |
| cyc_spread_min | 53519738.0 | cyc | 88/269 | 该字段独立极值 | — |
| dispatch_order_exact_pct | 100 | % | 100/269 | 该字段独立极值 | — |
| dispatch_spearman_rho | 1.0 | Spearman ρ | 100/269 | 该字段独立极值 | — |
| endtime_dispersion | 0.9992 | 比例 | 100/269 | 该字段独立极值 | — |
| endtime_dispersion_p90 | 0.9988 | 比例 | 100/269 | 该字段独立极值 | — |
| idle_frac | 0.9924 | 比例 | 100/269 | 该字段独立极值 | — |
| max_active_clusters | 148 | clusters | 25/269 | 该字段独立极值 | — |
| max_resident_cta | 148 | CTA | 25/269 | 该字段独立极值 | — |
| neutral_ctrl_cyc_total | 1011220.0 | cyc | 94/269 | 该字段独立极值 | — |
| nsm_distinct | 148 | SM 数 | 125/269 | 该字段独立极值 | — |
| per_launch_bb_cyc | 34524.7 | cyc | 20/269 | 该字段独立极值 | — |
| per_launch_bb_us | 17.024 | µs | 20/269 | 该字段独立极值 | — |
| per_launch_sync_us | 23.712 | µs | 15/269 | 该字段独立极值 | — |
| persistent_speedup_x | 1.1921 | 倍 | 28/269 | 该字段独立极值 | — |
| prev_ncta | 1776 | CTA 数 | 110/269 | 该字段独立极值 | — |
| round_trip_cyc | 16849.99 | cyc | 94/269 | 该字段独立极值 | — |
| round_trip_us | 8.2212 | µs | 88/269 | 该字段独立极值 | — |
| span_us | 6485.664 | µs | 125/269 | 该字段独立极值 | — |
| spin_iters_per_bar | 0.0 | spin iterations/barrier | 88/269 | 该字段独立极值 | — |
| step_vs_prev_x | 3.576 | 倍 | 110/269 | 该字段独立极值 | — |
| tiles_per_cta_imbalance_x | 9.0 | 倍 | 28/269 | 该字段独立极值 | — |
| timeouts | 0 | count | 88/269 | 该字段独立极值 | — |
| util | 1.0 | 比例 | 100/269 | 该字段独立极值 | — |
| wall_us | 6491.776 | µs | 125/269 | 该字段独立极值 | — |
| wall_us_med | 6492.448 | µs | 100/269 | 该字段独立极值 | — |
| wall_us_multiwave | 3465.632 | µs | 28/269 | 该字段独立极值 | — |
| wall_us_persistent | 3465.12 | µs | 28/269 | 该字段独立极值 | — |
| wave2_first_bid_frac | 1.0 | 比例 | 100/269 | 该字段独立极值 | — |
| wave_quant_loss_pct | 99.92 | % | 100/269 | 该字段独立极值 | — |
| convergence_vs_nbar | — | 各屏障次数的收敛状态 | ?/269 | 有效数未给，不能按零填 | — |

<a id="l0i-icache-coverage"></a>

## l0i icache · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| cyc_per_inst | 5.6358 | cyc/instr | 7/7 | 该字段独立极值 | nops=16384，codeBytes=262144，codeKB=256.0，ffma_emitted=16384 |
| slowdown_vs_smallest | 5.3032840877011385 | 相对最小工作集倍率 | 7/7 | 该字段独立极值 | nops=16384，codeBytes=262144，codeKB=256.0，ffma_emitted=16384 |
| 事务字节 | — | B | ?/7 | 有效数未给，不能按零填 | — |
| 带宽 | — | GB/s | ?/7 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/7 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/7 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/7 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/7 | 有效数未给，不能按零填 | — |

<a id="latency-coverage"></a>

## latency · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 8 | B | 10/10 | 该字段独立极值 | 已列工况中有 9 项同值。例：ld.global(LDG, void** chase)  B=32768，依赖步数=16384，格式=ptr(8B) |
| 返回或完成时延 | 797.51 | cyc | 10/10 | 该字段独立极值 | ld.global(LDG, void** chase)  B=1073741824，依赖步数=33554432，格式=ptr(8B) |
| 带宽 | — | GB/s | ?/10 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/10 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/10 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/10 | 有效数未给，不能按零填 | — |

<a id="mma-shape-ext-coverage"></a>

## mma shape ext · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| R1_cyc_per_burst | 274.9 | cyc/burst | 1/11 | 该字段独立极值 | — |
| cyc_per_mma | 67.46 | cyc/MMA | 2/11 | 该字段独立极值 | — |
| eff_K | 64 | K 元素 | 2/11 | 该字段独立极值 | — |
| eff_pct_perSM | 100.0 | % | 6/11 | 该字段独立极值 | — |
| flop_per_mma | 2097152 | FLOP/MMA | 6/11 | 该字段独立极值 | — |
| intercept_cyc | 229.1 | cyc | 1/11 | 该字段独立极值 | — |
| issue_cyc | 119.0 | cyc | 6/11 | 该字段独立极值 | — |
| knee_R | 5 | 在途操作数 | 1/11 | 该字段独立极值 | — |
| pipe_cyc | 128.16 | cyc | 6/11 | 该字段独立极值 | — |
| slope_cyc | 45.51 | cyc | 1/11 | 该字段独立极值 | — |
| curve_cyc_per_mma | — | 曲线，cyc/MMA | ?/11 | 有效数未给，不能按零填 | — |
| slope_points | — | 拟合点 | ?/11 | 有效数未给，不能按零填 | — |

<a id="mmu-tlb-coverage"></a>

## mmu tlb · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 返回或完成时延 | 288.7 | cyc | 10/11 | 该字段独立极值 | ld.global (LDG, void** chase, zero addr-arith) · DRAM→reg (pointer-chase, 1 node/page) / data L1/L2-resident，PTEs = nPages / load / default，实测，接近平稳吞吐 issuer=1 thread (latency)，nPages=16384，pageBytes=2097152，footprintMB=32768.0，touchedDataKB=2048.0，page_size=2MB，格式=ptr(8B)，访问模式=random single-cycle pointer-chase, 1 hop = 1 new page (stride=2MB)，对齐=8B，单元=LSU+MMU，稀疏性=dense |
| 事务字节 | — | B | ?/11 | 有效数未给，不能按零填 | — |
| 带宽 | — | GB/s | ?/11 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/11 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/11 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/11 | 有效数未给，不能按零填 | — |

<a id="nvlink-p2p-coverage"></a>

## nvlink p2p · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 65536 | B | 10/22 | 该字段独立极值 | 已列工况中有 2 项同值。例：cp.async.bulk.tensor.2d(TMA) · local DRAM → CTA SMEM，原 D8=peer-DRAM 与 D1/mode=tmalocal/peer=0 冲突，实测 grid=1，block=128，in_flight=1，tile=128x128，tilebytes=65536，dim=2D，格式=fp32(4B)，访问模式=tile，单元=TMA(dedicated) |
| 带宽 | 1486.68 | GB/s | 21/22 | 该字段独立极值 | cudaMemcpyPeerAsync x2 (copy-engine) · peerDRAM<→DRAM / peer-DRAM(NVLink) / bidir / default，实测 nstreams=2，dirs=2，bytes=268435456，dim=1D，格式=raw-bytes，访问模式=contiguous，单元=copy-engine(DMA) |
| sector 利用率 | — | % | ?/22 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/22 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/22 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/22 | 有效数未给，不能按零填 | — |

<a id="sched-issue-coverage"></a>

## sched issue · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| cyc_per_mma | 31728.01 | cyc/MMA | 35/35 | 该字段独立极值 | FFMA_ILP32 · 窗口未包住被测工作，只支持下界 S1_issuer_warp=0，S2_victim_warps=[4, 8, 12]，n_on_issuer_sched=3，S2_victim_scheds=[0, 0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=False，nrep=256000 |
| degradation_x | 494.2 | 倍 | 35/35 | 该字段独立极值 | FFMA_ILP32 · 窗口未包住被测工作，只支持下界 S1_issuer_warp=0，S2_victim_warps=[4, 8, 12]，n_on_issuer_sched=3，S2_victim_scheds=[0, 0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=False，nrep=256000 |
| victim_cyc_per_instr | 42.15 | cyc/instr | 34/35 | 该字段独立极值 | 已列工况中有 2 项同值。例：MUFU_chain(极低发射率对照P4) · 实测 S1_issuer_warp=0，S2_victim_warps=[1, 2, 3, 4]，n_on_issuer_sched=1，S2_victim_scheds=[1, 2, 3, 0]，S2_hits_issuer_sched=True，victim_kind=MUFU_chain(极低发射率对照P4)，contained=True |
| window_containment | 1.01 | 比例 | 34/35 | 该字段独立极值 | FFMA_ILP32 · 窗口未包住被测工作，只支持下界 S1_issuer_warp=0，S2_victim_warps=[4, 8, 12]，n_on_issuer_sched=3，S2_victim_scheds=[0, 0, 0]，S2_hits_issuer_sched=True，victim_kind=FFMA_ILP32，contained=False |

<a id="smem-bank-coverage"></a>

## smem bank · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 512 | B | 13/14 | 该字段独立极值 | ld.shared.v4.b32 · SMEM→reg / SMEM / load / default，实测，涉及冲突/重放 活动 warp=1，lanes=32，smem_words=8192，elem_stride=1，格式=b128，访问模式=contiguous 128-bit (4-phase)，对齐=16B，单元=LSU(shared) |
| 返回或完成时延 | 39.54 | cyc | 1/14 | 该字段独立极值 | ldmatrix.m8n8.x1(LDSM.16.M88) · SMEM→reg(matrix) / SMEM / load / default，实测 warp=1，shape=m8n8，x=1，格式=b16(matrix)，访问模式=dependency-chain(loaded data feeds next row addr)，对齐=natural，单元=LSU |
| 带宽 | — | GB/s | ?/14 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/14 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/14 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/14 | 有效数未给，不能按零填 | — |

<a id="tcgen05-cp-coverage"></a>

## tcgen05 cp · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 4096 | B | 10/12 | 该字段独立极值 | 已列工况中有 9 项同值。例：tcgen05.cp.128x256b (pipelined) · 实测，接近平稳吞吐 · 受时延限制 grid=296，warps_per_SM=2，in_flight_cp=32，shape=128x256b，bytes_per_cp=4096，in_flight_batch=32 |
| 带宽 | 17830.0 | GB/s | 10/12 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp.128x256b (peak) · 实测，接近平稳吞吐 grid=296，in_flight_cp=128，shape=128x256b，in_flight_batch=128 |
| 返回或完成时延 | 173.94 | cyc | 2/12 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.cp.cta_group::1.128x128b · 实测，完成窗口 · 受时延限制 活动 warp=1，SMs=1，in_flight=1，shape=128x128b，bytes_per_cp=2048 |
| sector 利用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/12 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/12 | 有效数未给，不能按零填 | — |
| correctness | — | 正确性结果 | ?/12 | 有效数未给，不能按零填 | — |

<a id="tcgen05-ldst-coverage"></a>

## tcgen05 ldst · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 16384 | B | 11/16 | 该字段独立极值 | 已列工况中有 2 项同值。例：tcgen05.ld.32x32b.x128 · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，同源码操作拆成多条 活动 warp=1，lanes=32，xN=128，regs_per_lane=128，bytes_per_op=16384，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，单元=tcgen05/TMEM |
| Bcyc_singlewarp | 1494.9 | B/cyc/warp | 8/16 | 该字段独立极值 | tcgen05.ld.32x32b.x32 · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，实测，受发射限制 活动 warp=1，lanes=32，xN=32，regs_per_lane=32，bytes_per_op=4096，访问模式=TMEM col-sequential，对齐=TMEM 32b cell，单元=tcgen05/TMEM |
| 返回或完成时延 | 545.81 | cyc | 3/16 | 该字段独立极值 | tcgen05.ld.32x32b.x128 · TMEM→reg / TMEM(on-SM) / load(TMEM→reg) / default，measured-qualitative，混入旁路工作 · 寄存器压力，比较 shape、.xN、生产者、独立 LD 间隔、ld+wait+consume 或 st+wait 组合窗，不能因 .xN 相同而合成同次测量。 活动 warp=1，lanes=32，xN=128，regs_per_lane=128，bytes_per_op=16384，访问模式=TMEM col-sequential(dep-chain)，对齐=TMEM 32b cell，单元=tcgen05/TMEM |
| 带宽 | — | GB/s | ?/16 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/16 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/16 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/16 | 有效数未给，不能按零填 | — |

<a id="tma-bulk-coverage"></a>

## tma bulk · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 65536 | B | 25/28 | 该字段独立极值 | 已列工况中有 2 项同值。例：cp.async.bulk.tensor.2d.tile · DRAM→SMEM(TMA) / cold-DRAM(>L2) / load / default，阻塞或无有效目标数，超过动态共享容量 · 受阻，, rank 2, grid/block 592/256，Moral unicast 2D, 148/128, CUDA events，historical issue/latency have their own clocks · method=tma· family=TMA calibration grid=592，block=256，stages=4，smem_bytes=未给，occ_pct=未给，rank=2，tileX=256，tileY=128，tile_bytes=65536，nTilesPerCTA=27，格式=fp16/bf16(2B)，访问模式=contiguous-2D-tile，对齐=128B(TMA box)，单元=TMA-unit |
| 带宽 | 6985.47 | GB/s | 23/28 | 该字段独立极值 | cp.async.bulk(linear, UBLKCP.S.G) · DRAM→SMEM / cold-DRAM(2GB buf, no reuse) / load / default，实测 grid=592，block=256，STAGES=4，tile_bytes=32768，nTiles=64，distinct=True，格式=byte-agnostic，访问模式=contiguous-linear，对齐=16B，单元=TMA/bulk engine |
| sector 利用率 | 100.0 | % | 23/28 | 该字段独立极值 | 已列工况中有 23 项同值。例：cp.async.bulk(linear, UBLKCP.S.G) · DRAM→SMEM / cold-DRAM(2GB buf, no reuse) / load / default，实测 grid=592，block=256，STAGES=4，tile_bytes=16384，nTiles=64，distinct=True，格式=byte-agnostic，访问模式=contiguous-linear，对齐=16B，单元=TMA/bulk engine |
| 返回或完成时延 | 1602.0 | cyc | 3/28 | 该字段独立极值 | cp.async.bulk.tensor.2d.tile(UTMALDG.2D) · DRAM→SMEM / cold-DRAM / load / default，实测，冷访问 single_issuer=True，rank=2，tileX=256，tileY=64，tileBytes=32768，格式=fp16/bf16(2B)，访问模式=random cold tiles(footprint>L2)，对齐=natural，单元=LSU |
| 占用率 | 49.12 | % | 20/28 | 该字段独立极值 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/28 | 有效数未给，不能按零填 | — |

<a id="tma-gather4-coverage"></a>

## tma gather4 · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 4096 | B | 15/15 | 该字段独立极值 | 已列工况中有 3 项同值。例：cp.async.bulk.tensor.2d.tile::gather4 · 接近平稳吞吐 stages=4，grid=148，boxW_elems=256，rowBytes=1024，tile_bytes=4096，nGathers=512，访问模式=contig4 |
| 带宽 | 2458.64 | GB/s | 15/15 | 该字段独立极值 | cp.async.bulk.tensor.2d.tile::gather4 · 接近平稳吞吐 stages=4，grid=148，boxW_elems=256，rowBytes=1024，tile_bytes=4096，nGathers=512，访问模式=broadcast4 |
| sector 利用率 | 100.0 | % | 15/15 | 该字段独立极值 | — |
| 返回或完成时延 | 639.6 | cyc | 3/15 | 该字段独立极值 | cp.async.bulk.tensor.2d.tile::gather4 stages=1，grid=1，boxW_elems=128，rowBytes=512，tile_bytes=2048，nGathers=128，访问模式=contig4 |
| 冲突分类/子指标 | — | 嵌套字段 | ?/15 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/15 | 有效数未给，不能按零填 | — |

<a id="tma-prefetch-coverage"></a>

## tma prefetch · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 16384 | B | 18/18 | 该字段独立极值 | 已列工况中有 6 项同值。例：cp.async.bulk.tensor.2d(load,no-prefetch) / UTMALDG.2D · DRAM→L2→SMEM (TMA) / cold-DRAM / load / default，冷访问 prefetch_distance_tiles=0，tile_bytes=16384，tileX=128，tileY=64，tile=16KB |
| 返回或完成时延 | 1552.0 | cyc | 18/18 | 该字段独立极值 | cp.async.bulk.tensor.2d(load,no-prefetch) / UTMALDG.2D · DRAM→L2→SMEM (TMA) / cold-DRAM / load / default，冷访问 prefetch_distance_tiles=0，tile_bytes=16384，tileX=128，tileY=64，tile=16KB |
| 带宽 | — | GB/s | ?/18 | 有效数未给，不能按零填 | — |
| sector 利用率 | — | % | ?/18 | 有效数未给，不能按零填 | — |
| 冲突分类/子指标 | — | 嵌套字段 | ?/18 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/18 | 有效数未给，不能按零填 | — |
| note | — | 定性备注 | ?/18 | 有效数未给，不能按零填 | — |

<a id="v8-align-coverage"></a>

## v8 align · 逐指标的最大值与有效数

**各列独立汇总**

| 物理量或状态 | 报告最大值 | 单位/类型 | 有效数/命中数 | 取值性质 | 同族已列工况中的同字段同值示例 |
| --- | --- | --- | --- | --- | --- |
| 事务字节 | 32 | B | 14/14 | 该字段独立极值 | 已列工况中有 10 项同值。例：ld.global.v8.f32(LDG.E.256) / LDG.E.ENL2.256 · 实测 grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=32B (natural=32B) |
| 带宽 | 6756.83 | GB/s | 8/14 | 该字段独立极值 | ld.global.v8.f32(LDG.E.256) / LDG.E.ENL2.256 · 实测 grid=1184，vec_bits=256，per_thread_bytes=32，对齐=offset=0B (natural=32B) |
| sector 利用率 | 100.0 | % | 8/14 | 该字段独立极值 | 已列工况中有 8 项同值。例：ld.global.v8.f32(LDG.E.256) / LDG.E.ENL2.256 · 实测 grid=592，vec_bits=256，per_thread_bytes=32，对齐=offset=32B (natural=32B) |
| 冲突分类/子指标 | — | 嵌套字段 | ?/14 | 有效数未给，不能按零填 | — |
| 返回或完成时延 | — | cyc | ?/14 | 有效数未给，不能按零填 | — |
| 占用率 | — | % | ?/14 | 有效数未给，不能按零填 | — |

<a id="repeated-measurements"></a>

## 汇总回引与独立实验

比较计算单元时检查是否同一输入类型、相同算术计数和 SM 分母。 独发吞吐与混发窗口分列。

共同输入：格式=various，访问模式=saturation/peak。

固定条件：未给定计时起止。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| ld.global.v4(LDG.E.128) · L2→reg / L2 / load，综合矩阵，重引 global_ld/latency，L2 驻留 · 执行单元=LSU | 带宽=24600 GB/s，返回延迟=293 cyc | — |
| tcgen05.cp.128x256b(UTCCP.T.S.128) · SMEM→TMEM / SMEM / load，综合矩阵，重引 tcgen05_cp，受时延限制 · 执行单元=tcgen05-engine | 带宽=6790 GB/s，返回延迟=174 cyc | — |
| MUFU.SIN · RF→SFU / RF / load，综合矩阵，重引 compute_units · 执行单元=SFU(MUFU) | 仅有执行状态或计数，未给该性能量 | — |
| ld.shared.b32(LDS) · SMEM→reg / SMEM / load，综合矩阵，重引 smem_bank/dsmem/latency · 执行单元=LSU | 返回延迟=29 cyc | — |
| st.global.v4(STG.E.128) · reg→DRAM / reg / store/rmw，综合矩阵，重引 global_ld · 执行单元=LSU | 带宽=6220 GB/s | — |
| IMAD · RF→ALU / RF / load，综合矩阵，重引 compute_units · 执行单元=INT-ALU | 仅有执行状态或计数，未给该性能量 | — |
| FFMA · RF→ALU / RF / load，综合矩阵，重引 compute_units · 执行单元=FP32-ALU | 仅有执行状态或计数，未给该性能量 | — |
| cp.reduce.async.bulk.add.f32(UBLKRED) · SMEM→DRAM(reduce) / SMEM / store/rmw，综合矩阵，重引 atomic · 执行单元=TMA-engine | 带宽=5890 GB/s | — |
| cp.async.bulk.tensor.2d(UTMALDG) · DRAM→SMEM / DRAM / load，综合矩阵，重引 tma_bulk，接近平稳吞吐 · 执行单元=TMA-engine | 带宽=6670 GB/s | — |
| ldmatrix(LDSM.16.M88) · SMEM→reg(matrix) / SMEM / load，综合矩阵，重引 smem_bank，涉及冲突/重放 · 执行单元=LSU | 仅有执行状态或计数，未给该性能量 | — |
| ld.shared::cluster · DSMEM peer→reg / DSMEM peer / load，综合矩阵，重引 dsmem · 执行单元=LSU | 返回延迟=201 cyc | — |
| ld.global(L1 hit) · L1→reg / L1 / load，综合矩阵，重引 latency · 执行单元=LSU | 返回延迟=36 cyc | — |
| tcgen05.mma (A from TMEM) · TMEM→TC(A-from-TMEM) / TMEM / load，综合矩阵，重引 (ref facts) · 执行单元=TensorCore(MMA)，探针族=(ref facts) | 仅有执行状态或计数，未给该性能量 | — |
| red.global.add.f32(REDG) · reg→L2/DRAM(RMW) / reg / store/rmw，综合矩阵，重引 atomic，接近平稳吞吐 · 执行单元=LSU | 带宽=2280 GB/s | — |
| tcgen05.mma (desc from SMEM) · SMEM→TC(A/B desc) / SMEM / load，综合矩阵，重引 (ref facts tensor TFLOPS) · 执行单元=TensorCore(MMA)，探针族=(ref facts tensor TFLOPS) | 仅有执行状态或计数，未给该性能量 | — |
| cp.async.cg.shared.global(LDGSTS.E.128.BYPASS) · DRAM→SMEM / DRAM / load，综合矩阵，重引 cp_async · 执行单元=LSU(LDGSTS) | 带宽=6180 GB/s | — |
| tcgen05.ld.32x32b(LDTM.xN) · TMEM→reg / TMEM / load，综合矩阵，重引 tcgen05_ldst · 执行单元=tcgen05-engine | 仅有执行状态或计数，未给该性能量 | — |
| tcgen05.st.32x32b(STTM) · reg→TMEM / reg / load，综合矩阵，重引 tcgen05_ldst · 执行单元=tcgen05-engine | 仅有执行状态或计数，未给该性能量 | — |
| ld.global.v8(LDG.E.128 x2) · DRAM→reg / DRAM / load，综合矩阵，重引 global_ld/latency · 执行单元=LSU | 带宽=6730 GB/s，返回延迟=665 cyc | — |
| DADD/DFMA · RF→ALU / RF / load，综合矩阵，重引 compute_units · 执行单元=FP64-ALU | 仅有执行状态或计数，未给该性能量 | — |

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| MUFU.SIN、IMAD、FFMA、ldmatrix(LDSM.16.M88)、tcgen05.mma (A from TMEM)、tcgen05.mma (desc from SMEM)、tcgen05.ld.32x32b(LDTM.xN)、tcgen05.st.32x32b(STTM)、DADD/DFMA | bw_gbps、latency_cyc 为 null | 9 |
| ld.shared.b32(LDS)、ld.shared::cluster、ld.global(L1 hit) | bw_gbps 为 null | 3 |
| st.global.v4(STG.E.128)、cp.reduce.async.bulk.add.f32(UBLKRED)、cp.async.bulk.tensor.2d(UTMALDG)、red.global.add.f32(REDG)、cp.async.cg.shared.global(LDGSTS.E.128.BYPASS) | latency_cyc 为 null | 5 |

<a id="unknown-coverage"></a>

## 带宽与时延各自的覆盖范围

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| INDEX | 这份历史清单聚焦 GEMM/MoE/attention，有列出的族未覆盖。 |
| INDEX | 历史算术缺清单含标量、DP4A/DP2A 和 FP64 超越，其中 FP32 FMA 已有新实测，要逐键核对。 |
| INDEX | 位操作、谓词判断和 activemask 是作者列出的测量缺口。 |
| INDEX | WGMMA/WMMA 是此层未覆盖的其它架构候选。 |
| INDEX | 多卡/跨空间地址操作和 tensormap 操作列为存在性线索。 |
| INDEX | 纹理、surface 和视频 SIMD 没有本层时序。 |
| INDEX | 栈操作、nanosleep、pmevent 未列 B300 时序。 |
| INDEX | 该段来自 PTX 规格，只声称可能存在，性能须另查。 |

## 相关实验与规格

[原子争用、返回旧值与批量归约](../memory/E20020-atomic-contention-returned-values-and-reductions.md) · [打包载荷、scale 与有效字节](../memory/E20025-packed-payload-scale-and-transfer-bytes.md) · [cluster 本地、远端 shared 与多播](../memory/E20023-cluster-shared-memory-and-multicast.md) · [每线程 cp.async 的载荷与时窗](../memory/E20032-asynchronous-per-thread-global-to-shared-copy.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md)
