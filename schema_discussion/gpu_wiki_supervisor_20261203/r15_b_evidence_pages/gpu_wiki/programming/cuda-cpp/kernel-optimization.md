# 按待解释的现象选择一个改动



<a id="reuse"></a>

## 复用与算术强度由哪些字节决定

先算该 tile 的有效输入/输出和中间量，再和同工况 DRAM 字节对照。fusion 或 recompute 可能省掉写回、增加算术或寄存器压力。原窗口缺流量时只列可检验的假设。

## 固定实现如何使用 reuse



| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
| <a id="impl-2b7707353a6b"></a>H100 的层级归约示例把 peak_bandwidth_TBps=3.35 传给带宽上界估算，分母为该工作负载的模型输入。 | 固定源中的构建或调用条件 | [nvidia.generic.any.ref-docs.hierarchical-reduction-memory-bound.json L97](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/kernel_wiki/records/doc/nvidia/generic/any/any/nvidia.generic.any.ref-docs.hierarchical-reduction-memory-bound.json#L97) |

<a id="ath-technique"></a>

### 可测试的改动

<a id="ath-a7f14a727aa548"></a> 提高每次 HBM 搬运承载的有效计算，用 ridge 与实际字节核对收益。 （reference-derived，`get t:arithmetic_intensity`）。

<a id="ath-e8ab24bcec5851"></a> 在中间结果可留片上时合并生产和消费，按减少的往返字节计收益。 （reference-derived，`get t:fusion`）。

<a id="ath-014e544312c8f7"></a> 以空余计算重算廉价中间量，比较节省的访存和新增加的管线压力。 （reference-derived，`get t:recompute`）。

<a id="ath-b762e1d8999b87"></a> 以每线程输出小块增加寄存器复用，对照 spill 和 occupancy。 （reference-derived，`get t:reg_blocking`）。

<a id="ath-a9b2ce40e02267"></a> 按复用轴选 tile，同时检查片上容量与尾 tile 代价。 （reference-derived，`get t:tiling`）。

<a id="precision"></a>

## 改变指令精度后怎样验算

分别固定 A/B/scale 编码、累加和输出转换。packed SIMD 须对每个 lane 的值与 NaN/舍入条件校验；把普通或整数 MMA 的支持搬到另一矩阵形状前先查实参。

SFU 条目原值 16，原单位栏空。实验出处说明接近饱和的实测为 15.84/cycle/SM；分母按 SM，不能再按子分区数乘一次。[该原机测量及其分母](../../hardware/nvidia/B300_hardware_datasheet.md#sfu-throughput-per-sm)。

<a id="ath-technique-precision"></a>

### 可测试的改动

<a id="ath-d95ce14605205f"></a> 按误差合同选窄输入或存储并单算 scale 成本，累加精度独立选择。 （reference-derived，`get t:mixed_precision`）。

<a id="ath-a1d6349adb950f"></a> 打包算术可省寄存器或指令；元素吞吐增益须按具体指令、管线、精度实测。 （reference-derived，`get t:packed_math`）。

<a id="ath-f5bbbe1f0c701d"></a> 把适配的矩阵/超越运算映射到 TC/SFU，确认数据准备和专用管线利用。 （reference-derived，`get t:specialized_units`）。

<a id="memory"></a>

## 为什么向量宽度和命中率都不足以定结论

核每 lane 地址、跨行对齐、有效掩码、cache selector 与工作集。shared bank conflict 要在实际访存宽度和 bank 映射上解释；缓存比率使用同一请求子集的分母。

<a id="ath-technique-memory"></a>

### 可测试的改动

<a id="ath-0f2076dca4642f"></a> 在共享内存转置或归约中验证 bank 重放，再比较 padding 或 swizzle 的容量代价。 （reference-derived，`get t:bank_conflict`）。

<a id="ath-e739ae0bb61eea"></a> 确认跨 CTA 的复用工作集及有效 L2 容量后评估驻留策略。 （reference-derived，`get t:cache_residency`）。

<a id="ath-91015f32b88fb8"></a> 检查同 warp 的地址连续性、sector 使用率及有效流量。 （reference-derived，`get t:coalescing`）。

<a id="ath-f75f0eac55cf1d"></a> 连续且自然对齐的数据用宽加载降低指令压力，按有效字节比较。 （reference-derived，`get t:vectorize`）。

<a id="pipeline"></a>

## 增加 stage 或并发度该检查哪项

明确生产者提交、消费者等待与每 stage 在途数据。MLP、软件 pipeline 和 warp specialization 采用不同并行度；比较前固定问题规模、可占用 CTA、同步频率及计时窗。

<a id="ath-technique-pipeline"></a>

### 可测试的改动

<a id="ath-2c51425c181dfc"></a> 分开搬运与独立计算并验证完成顺序和实际重叠。 （reference-derived，`get t:async_exec`）。

<a id="ath-b022c5ec516873"></a> 带宽未满且访问可并行时增加独立在途请求。 （reference-derived，`get t:mlp`）。

<a id="ath-d7f9f9b9b9d717"></a> 在可重叠的时间窗口内提前发访问，检查缓存污染和距离。 （reference-derived，`get t:prefetch`）。

<a id="ath-0fd145bb75eb90"></a> 缩小参与同步的线程范围或使用 warp 集合操作，维护相同可见性。 （reference-derived，`get t:reduce_sync`）。

<a id="ath-059648a105556a"></a> 令不同 tile 的载入与计算重叠，缓冲深度不能超过片上容量。 （reference-derived，`get t:software_pipeline`）。

<a id="ath-9e6e6dda25596c"></a> 拆分生产 warp 与计算 warp，核对队列空间、驻留和握手代价。 （reference-derived，`get t:warp_specialization`）。

<a id="parallelism"></a>

## 怎么区分尾波、负载不均和指令依赖

把 tile 数、grid、实际驻留与每组有效任务配起来。小网格可能设计来测部分 SM。分支发散、ILP、持久队列和波次量化需分别用相应实测验证。

<a id="ath-technique-parallelism"></a>

### 可测试的改动

<a id="ath-ca2eedfd814595"></a> 整理数据相关分支或用谓词避免同一 warp 重复执行两条长路径。 （reference-derived，`get t:avoid_divergence`）。

<a id="ath-3913adf4284257"></a> 延迟受限可尝试更多独立累加器，检查寄存器增长与驻留损失。 （reference-derived，`get t:ilp`）。

<a id="ath-c519cb0629a09c"></a> 动态分配、split-K 或 stream-K 可降低尾波，额外归约须计入。 （reference-derived，`get t:load_balance`）。

<a id="ath-438523c915d944"></a> 找出限制驻留的具体寄存器、SMEM 或线程槽，核对更高并行度是否遮住延迟。 （reference-derived，`get t:occupancy`）。

<a id="ath-8a2ca2fd9bdb08"></a> 轻量多 tile 的启动与尾部负载可用常驻 CTA 摊销。 （reference-derived，`get t:persistent`）。

<a id="ath-33565ab218ad53"></a> 按 SM 波宽协调 tile 和 grid，稀疏尾波可通过切分或累计工作缩短。 （reference-derived，`get t:wave_quantization`）。

<a id="diagnostic-selection"></a>

## 原子库的映射能回答哪个问题

方法映射将症状连到候选技术、探针和待验证的量。例如研究 L1 carveout 时要显式设档并扫工作集，按每档实际有效容量解释。映射、代码中的回退周期和真实运行返回各自注明。

[返回 GPU Wiki 目录](../../README.md#by-problem)

<a id="ath-wf-work-op"></a>

### wf work op

该标签是软件模型可接受的操作类。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-2fddd60b2e2af2"></a> `atomic` | `atomic` | 软件分类 | `get m:wf_work_op/atomic` |
| <a id="ath-2a77e7420a5cc1"></a> `cluster_bar` | `cluster_bar` | 软件分类 | `get m:wf_work_op/cluster_bar` |
| <a id="ath-31408dc84957af"></a> `commit` | `commit` | 软件分类 | `get m:wf_work_op/commit` |
| <a id="ath-541c18b898e67f"></a> `elect` | `elect` | 软件分类 | `get m:wf_work_op/elect` |
| <a id="ath-294cee768482bb"></a> `fence` | `fence` | 软件分类 | `get m:wf_work_op/fence` |
| <a id="ath-3ddd884c6bb717"></a> `grid_bar` | `grid_bar` | 软件分类 | `get m:wf_work_op/grid_bar` |
| <a id="ath-55969e0177a058"></a> `mbar_arrive` | `mbar_arrive` | 软件分类 | `get m:wf_work_op/mbar_arrive` |
| <a id="ath-3a07f31101287e"></a> `mbar_init` | `mbar_init` | 软件分类 | `get m:wf_work_op/mbar_init` |
| <a id="ath-c9a45d48c8f6d9"></a> `mbar_wait` | `mbar_wait` | 软件分类 | `get m:wf_work_op/mbar_wait` |
| <a id="ath-297ea3e00b851a"></a> `mma` | `mma` | 软件分类 | `get m:wf_work_op/mma` |
| <a id="ath-7948feb9113009"></a> `named_bar` | `named_bar` | 软件分类 | `get m:wf_work_op/named_bar` |
| <a id="ath-306928a2315803"></a> `reduce` | `reduce` | 软件分类 | `get m:wf_work_op/reduce` |
| <a id="ath-b9ff326c451911"></a> `setmaxnreg` | `setmaxnreg` | 软件分类 | `get m:wf_work_op/setmaxnreg` |
| <a id="ath-09e467b9dbc8ab"></a> `sfu` | `sfu` | 软件分类 | `get m:wf_work_op/sfu` |
| <a id="ath-06fb1e38465c9b"></a> `smem_cp` | `smem_cp` | 软件分类 | `get m:wf_work_op/smem_cp` |
| <a id="ath-b0be1a95c38c78"></a> `smem_ld` | `smem_ld` | 软件分类 | `get m:wf_work_op/smem_ld` |
| <a id="ath-b8264e66b89d16"></a> `smem_st` | `smem_st` | 软件分类 | `get m:wf_work_op/smem_st` |
| <a id="ath-e34d6d94782691"></a> `tma_load` | `tma_load` | 软件分类 | `get m:wf_work_op/tma_load` |
| <a id="ath-a6b4aa6dc09165"></a> `tmem_ld` | `tmem_ld` | 软件分类 | `get m:wf_work_op/tmem_ld` |
| <a id="ath-1f757346797b29"></a> `tmem_st` | `tmem_st` | 软件分类 | `get m:wf_work_op/tmem_st` |
| <a id="ath-9b5db324eb8a89"></a> `vec_math` | `vec_math` | 软件分类 | `get m:wf_work_op/vec_math` |

<a id="ath-wf-track-technique"></a>

### wf track technique

给特定资源瓶颈配候选优化方向。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-f027785c525273"></a> `DRAM` | `fusion、mixed_precision、cache_residency` | 软件分类 | `get m:wf_track_technique/DRAM` |
| <a id="ath-e5d19942eb25dc"></a> `FP32` | `packed_math、fusion` | 软件分类 | `get m:wf_track_technique/FP32` |
| <a id="ath-b738317840a6a5"></a> `INT` | `specialized_units` | 软件分类 | `get m:wf_track_technique/INT` |
| <a id="ath-2a0c33f374829f"></a> `L2` | `tiling、cache_residency` | 软件分类 | `get m:wf_track_technique/L2` |
| <a id="ath-f5dbf508839260"></a> `LSU` | `vectorize、coalescing` | 软件分类 | `get m:wf_track_technique/LSU` |
| <a id="ath-9f595011056371"></a> `SFU` | `mixed_precision、recompute` | 软件分类 | `get m:wf_track_technique/SFU` |
| <a id="ath-959d93895c4ce9"></a> `SMEM` | `async_exec、bank_conflict` | 软件分类 | `get m:wf_track_technique/SMEM` |
| <a id="ath-dc3e8d5ec7f831"></a> `SMEM2TMEM` | `mixed_precision、tiling` | 软件分类 | `get m:wf_track_technique/SMEM2TMEM` |
| <a id="ath-248c2e868b6cea"></a> `TENSOR` | `mixed_precision` | 软件分类 | `get m:wf_track_technique/TENSOR` |
| <a id="ath-648bbd3f8e9393"></a> `TMEM_rd` | `fusion` | 软件分类 | `get m:wf_track_technique/TMEM_rd` |
| <a id="ath-ad190def96f1b2"></a> `TMEM_wr` | `reg_blocking` | 软件分类 | `get m:wf_track_technique/TMEM_wr` |

<a id="ath-wf-track-group"></a>

### wf track group

按资源/传输级给调度轨分类。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-dd11610cbc129b"></a> `DRAM` | `memory` | 软件分类 | `get m:wf_track_group/DRAM` |
| <a id="ath-98293647f56c0f"></a> `FP32` | `compute` | 软件分类 | `get m:wf_track_group/FP32` |
| <a id="ath-733d31cff553d0"></a> `INT` | `compute` | 软件分类 | `get m:wf_track_group/INT` |
| <a id="ath-e8aff2cbbf5537"></a> `L2` | `memory` | 软件分类 | `get m:wf_track_group/L2` |
| <a id="ath-5fdfa21ba06343"></a> `LSU` | `compute` | 软件分类 | `get m:wf_track_group/LSU` |
| <a id="ath-fda591cd2870aa"></a> `REG_32b` | `capacity` | 软件分类 | `get m:wf_track_group/REG_32b` |
| <a id="ath-3021f49b7b93e7"></a> `SFU` | `compute` | 软件分类 | `get m:wf_track_group/SFU` |
| <a id="ath-d75b2da1c99f58"></a> `SMEM` | `memory` | 软件分类 | `get m:wf_track_group/SMEM` |
| <a id="ath-d4f86ac202a103"></a> `SMEM2TMEM` | `memory` | 软件分类 | `get m:wf_track_group/SMEM2TMEM` |
| <a id="ath-6d4cd2ba9fca7c"></a> `SMEM_bytes` | `capacity` | 软件分类 | `get m:wf_track_group/SMEM_bytes` |
| <a id="ath-af42e55ae60ec0"></a> `TENSOR` | `compute` | 软件分类 | `get m:wf_track_group/TENSOR` |
| <a id="ath-0787c46c3767ec"></a> `TMEM_cols` | `capacity` | 软件分类 | `get m:wf_track_group/TMEM_cols` |
| <a id="ath-b4a9a9566e2f33"></a> `TMEM_rd` | `memory` | 软件分类 | `get m:wf_track_group/TMEM_rd` |
| <a id="ath-173971ed8235a4"></a> `TMEM_wr` | `memory` | 软件分类 | `get m:wf_track_group/TMEM_wr` |

<a id="ath-wf-symptom-technique"></a>

### wf symptom technique

把瓶颈症状接到可验证的候选技术。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-073fac333f2017"></a> `bank_conflict` | `bank_conflict` | 软件分类 | `get m:wf_symptom_technique/bank_conflict` |
| <a id="ath-94a8577f268041"></a> `compute_bound` | `mixed_precision、specialized_units、packed_math、reg_blocking` | 软件分类 | `get m:wf_symptom_technique/compute_bound` |
| <a id="ath-49a7e2d9904fd7"></a> `divergence` | `avoid_divergence` | 软件分类 | `get m:wf_symptom_technique/divergence` |
| <a id="ath-dafa8b153571d4"></a> `latency` | `occupancy、ilp、software_pipeline、prefetch、mlp` | 软件分类 | `get m:wf_symptom_technique/latency` |
| <a id="ath-6a2d2b5a71c3bf"></a> `low_coalesce` | `coalescing、vectorize` | 软件分类 | `get m:wf_symptom_technique/low_coalesce` |
| <a id="ath-a76bac495a9ff7"></a> `low_occupancy` | `occupancy、ilp` | 软件分类 | `get m:wf_symptom_technique/low_occupancy` |
| <a id="ath-332c9078d7207d"></a> `memory_bound` | `arithmetic_intensity、fusion、tiling、mixed_precision、coalescing、vectorize` | 软件分类 | `get m:wf_symptom_technique/memory_bound` |
| <a id="ath-f766e479e4242b"></a> `reg_limited` | `occupancy、ilp、reg_blocking` | 软件分类 | `get m:wf_symptom_technique/reg_limited` |
| <a id="ath-27768ad7ec6a81"></a> `smem_limited` | `occupancy、bank_conflict` | 软件分类 | `get m:wf_symptom_technique/smem_limited` |

<a id="ath-wf-probe-contract"></a>

### wf probe contract

探针合同的受测量、轴与可验证优化在结构字段中分开。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-eebd51e0530902"></a> `capacity_depth` | 受测轴 `carveout_pct`；证据形式 `sweep_ratio`；可核的量 `carveout_step、l1_capacity、depth_tradeoff`；实验读法 `显式设 carveout 档 × 扫工作集 → 每档有效 L1 容量(**不要**用声明的动态 SMEM 反推, 那个映射非单调)` | 软件分类 | `get m:wf_probe_contract/capacity_depth` |
| <a id="ath-d391c77c7f2121"></a> `clock_droop` | 受测轴 `duty_pct`；证据形式 `sweep_ratio`；可核的量 `clock_domain、dvfs、droop_model`；实验读法 `扫占空比测有效时钟; 判 droop 是线性还是阈值型(本平台已实测为阈值型)` | 软件分类 | `get m:wf_probe_contract/clock_droop` |
| <a id="ath-a3e01d0ef9e2ff"></a> `issue_slot` | 受测轴 `burst`；证据形式 `sweep_slope`；可核的量 `issue_slots、issuer_scope、queue_depth`；实验读法 `burst 斜率法测发射槽占用; 扫 warps 定 issuer_scope(线性=per_warp)` | 软件分类 | `get m:wf_probe_contract/issue_slot` |
| <a id="ath-6b65968b9ac6ac"></a> `lane_rate` | 受测轴 `warps`；证据形式 `sweep_ratio`；可核的量 `lane_rate、sfu_per_opcode、fp32_peak`；实验读法 `source_pointer_needed=启用，identifiers=ex2.approx、mad.s32、per_opcode` | 软件分类 | `get m:wf_probe_contract/lane_rate` |
| <a id="ath-7d179f3635ea4e"></a> `latency_hiding` | 受测轴 `warps_per_block`；证据形式 `bound_class`；候选技术 `occupancy、ilp、software_pipeline`；实验读法 `依赖链×occupancy: 验藏延迟(Little's Law)——低occ暴露latency-bound(wait), 高occ被藏(throughput)` | 软件分类 | `get m:wf_probe_contract/latency_hiding` |
| <a id="ath-c843e1e9c3eb20"></a> `mem_pattern` | 受测轴 `mode`；证据形式 `sweep_ratio`；候选技术 `coalescing、vectorize、mlp`；实验读法 `连续v4 vs 随机gather: 验有效带宽(对照 LOAD_PATTERNS 6154 vs 1070 GB/s)` | 软件分类 | `get m:wf_probe_contract/mem_pattern` |
| <a id="ath-c17a97c7692c1f"></a> `pipeline_depth` | 受测轴 `stages`；证据形式 `sweep_ratio`；候选技术 `software_pipeline、prefetch、async_exec`；实验读法 `单缓冲 vs 双缓冲cp.async: 验软件流水把load藏进compute(稳态 sum→max)` | 软件分类 | `get m:wf_probe_contract/pipeline_depth` |
| <a id="ath-30ad691384bd0e"></a> `sync_handshake` | 受测轴 `scope`；证据形式 `sweep_ratio`；可核的量 `sync_cost、handshake`；候选技术 `warp_specialization`；实验读法 `bar.sync vs mbarrier arrive+try_wait 的往返 cyc; 定 handshake 代价量级` | 软件分类 | `get m:wf_probe_contract/sync_handshake` |

<a id="ath-wf-op-source-token"></a>

### wf op source token

用技术 token 识别一类源操作，只作导航。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-2390d109e80587"></a> `act` | 识别信号 `silu、sigmoid、__expf、gelu、tanhf` | 软件分类 | `get m:wf_op_source_token/act` |
| <a id="ath-9d6968673eae13"></a> `async_copy` | 识别信号 `cp.async.bulk、cp.async、tma、cuTensorMap、__pipeline` | 软件分类 | `get m:wf_op_source_token/async_copy` |
| <a id="ath-710023c8d87b4e"></a> `atomic` | 识别信号 `atomicAdd、red.global、atom.global` | 软件分类 | `get m:wf_op_source_token/atomic` |
| <a id="ath-cee6ddcf61f0fc"></a> `cp_decomp` | 识别信号 `tcgen05.cp` | 软件分类 | `get m:wf_op_source_token/cp_decomp` |
| <a id="ath-b5510d777a9956"></a> `dequant` | 识别信号 `__nv_fp4、prmt、lop3` | 软件分类 | `get m:wf_op_source_token/dequant` |
| <a id="ath-d7abe96a9cd478"></a> `gather` |  | 软件分类 | `get m:wf_op_source_token/gather` |
| <a id="ath-7d658481d5cbb6"></a> `ld_global` | 识别信号 `ld.global、ldg、__ldg、ld.e.` | 软件分类 | `get m:wf_op_source_token/ld_global` |
| <a id="ath-1eef0dfa363d72"></a> `mbarrier` | 识别信号 `mbarrier、barrier.cluster、cp.async.bulk.commit` | 软件分类 | `get m:wf_op_source_token/mbarrier` |
| <a id="ath-75a5f9de274aa1"></a> `mma` | 识别信号 `tcgen05.mma、mma.sync、wgmma、hmma、umma` | 软件分类 | `get m:wf_op_source_token/mma` |
| <a id="ath-c4f26e18e9d47d"></a> `mma_fp4` |  | 软件分类 | `get m:wf_op_source_token/mma_fp4` |
| <a id="ath-862f75b1bb1c5a"></a> `quant` |  | 软件分类 | `get m:wf_op_source_token/quant` |
| <a id="ath-236643dbb89747"></a> `reduce` | 识别信号 `__shfl、redux.sync、__reduce` | 软件分类 | `get m:wf_op_source_token/reduce` |
| <a id="ath-d13e93292ac0b9"></a> `setmaxnreg` | 识别信号 `setmaxnreg` | 软件分类 | `get m:wf_op_source_token/setmaxnreg` |
| <a id="ath-9dfbd765c6bf1c"></a> `st_global` | 识别信号 `st.global、stg、st.e.` | 软件分类 | `get m:wf_op_source_token/st_global` |
| <a id="ath-a136d0264eb06d"></a> `vectorized` | 识别信号 `float4、int4、.v4、.v8、128b` | 软件分类 | `get m:wf_op_source_token/vectorized` |
| <a id="ath-94cb2e53599ec6"></a> `warpgroup` | 识别信号 `warpgroup` | 软件分类 | `get m:wf_op_source_token/warpgroup` |

<a id="ath-wf-metric-calibration"></a>

### wf metric calibration

读 NCU 比率时保留具体 kernel、归一分母和所示对照。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-99a794eab36f2f"></a> `bank_conflicts` | atom_requests `0`；branch_uniform_pct `100`；kernels `matmul_kernel4、layernorm_kernel3`；layernorm `conflict_pct=7.2`；matmul `bank_conflicts=489064，conflict_pct=0.076，shared_wavefronts=642651442，verdict=不是瓶颈`；指标解释 `source_pointer_needed=启用，numeric_terms=0、32、100，identifiers=threads_per_inst、branch_uniform`；red_requests `0`；threads_per_inst `32` | 软件分类 | `get m:wf_metric_calibration/bank_conflicts` |
| <a id="ath-fc867b4b36947d"></a> `dram_read_bytes` | dram_read_write_ratio `2.23`；控制条件 `2 load + 1 store`；参考 kernel `vecadd`；指标解释 `读-bound 与写-bound 修法不同(读: 预取/减读入/复用; 写: 融合/减输出/降精度)` | 软件分类 | `get m:wf_metric_calibration/dram_read_bytes` |
| <a id="ath-627a66dc7b5d3a"></a> `dyn_smem_bytes` | returns_unit `byte/block`；split `dynamic、static`；why_split `worker 常问「是不是动态 smem 撑爆了占用」, 两者必须分开读` | 软件分类 | `get m:wf_metric_calibration/dyn_smem_bytes` |
| <a id="ath-e20f56c720026a"></a> `gld_efficiency_pct` | calibrated_on `B300 sm_103a + ncu 2026.1`；discovered_by `matmul agent`；enabled `启用`；observed_by `ncu 估算`；observed_pct `32`；指标解释 `每 sector 实际用了多少字节(%); 低 = 非合并(scatter/strided)` | 软件分类 | `get m:wf_metric_calibration/gld_efficiency_pct` |
| <a id="ath-5b0490fe5d8cd9"></a> `issue_active_pct` | issue_active_pct `66.9`；参考 kernel `gelu`；指标解释 `活跃周期里真正发射了指令的比例; 补数 = 因停顿而空发的周期占比`；stalled_pct_approx `33` | 软件分类 | `get m:wf_metric_calibration/issue_active_pct` |
| <a id="ath-7cbfc339dd4c27"></a> `local_ld_bytes` | 参考 kernel `matmul_kernel4`；local_ld_bytes `0`；指标解释 `GPU 的 local memory 就是每线程寄存器溢出空间, local ld/st 字节>0 即 spill`；regs_per_thread `128`；spill `关闭`；supersedes_proxy `lg_op_ld` | 软件分类 | `get m:wf_metric_calibration/local_ld_bytes` |
| <a id="ath-17c2473cd5ee2a"></a> `sm_103a` | every_metric_verified_on_real_kernel `启用`；gpu `B300 sm_103a`；ncu `2026.1`；uncalibrated_metrics_admitted `关闭` | 软件分类 | `get m:wf_metric_calibration/sm_103a` |
| <a id="ath-42ad609acbaa37"></a> `smem_bytes_block` | discovered_by `layernorm agent`；metric_key `OCCUPANCY.smem_bytes_block`；ncu_name_stays_in_client `启用`；not_unit `KB`；returns_unit `byte`；surface `--csv` | 软件分类 | `get m:wf_metric_calibration/smem_bytes_block` |
| <a id="ath-b9a63bf901fe01"></a> `st_ffma` | bug_fixed `实测 72.75 > 旧峰值 69.3 ⇒ 一个完全正常的 FMA 核会触发「超过物理峰值」的反作弊门`；measured_pct_of_new_peak `94.5`；measured_tf `72.75`；new_fma_per_cyc_sm `128`；new_peak_tf `77.0`；old_fma_per_cyc_sm `115.4`；old_formula_tf `69.3`；probe `st_ffma` | 软件分类 | `get m:wf_metric_calibration/st_ffma` |
| <a id="ath-8873933aeecdf0"></a> `tensor_pct` | arch `Blackwell`；broken_returns `n/a`；broken_variant `hmma`；metric_key `SOL.tensor_pct`；required_variant `tcgen05` | 软件分类 | `get m:wf_metric_calibration/tensor_pct` |
| <a id="ath-23f990ecdfa16f"></a> `tensor_pct_elapsed` | active_denominator_excludes `没有常驻 warp 的周期`；consequence `对 SM 驻留差的核系统性虚高; 与 elapsed 分母的 sm_pct 混进同一个 max() 会把喂数饿死的核误判成算力饱和`；fix `补一个同分母(elapsed)的张量利用率口径再比`；trap `_active vs _elapsed 分母不同` | 软件分类 | `get m:wf_metric_calibration/tensor_pct_elapsed` |
| <a id="ath-24511551c87e56"></a> `warps_act_pct` | achieved_occupancy_metric `SOL.warps_act_pct`；calibrated `启用`；tmem_metric `COMPUTE.tmem_bytes`；tmem_nonzero_on `GEMM` | 软件分类 | `get m:wf_metric_calibration/warps_act_pct` |

<a id="ath-wf-lever-probe"></a>

### wf lever probe

将优化动作配到具名验证探针。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-0d0a99a5df506e"></a> `async_exec` | `pipeline_depth` | 软件分类 | `get m:wf_lever_probe/async_exec` |
| <a id="ath-ba9b70fba88390"></a> `coalescing` | `mem_pattern` | 软件分类 | `get m:wf_lever_probe/coalescing` |
| <a id="ath-a5222523930cdc"></a> `ilp` | `latency_hiding` | 软件分类 | `get m:wf_lever_probe/ilp` |
| <a id="ath-c4f535b4f380f2"></a> `mlp` | `mem_pattern` | 软件分类 | `get m:wf_lever_probe/mlp` |
| <a id="ath-d3a861d975acd1"></a> `occupancy` | `latency_hiding` | 软件分类 | `get m:wf_lever_probe/occupancy` |
| <a id="ath-63fa98c5a84637"></a> `prefetch` | `pipeline_depth` | 软件分类 | `get m:wf_lever_probe/prefetch` |
| <a id="ath-3f0ce8fbf2f6a5"></a> `software_pipeline` | `pipeline_depth` | 软件分类 | `get m:wf_lever_probe/software_pipeline` |
| <a id="ath-ca609b3a1c7716"></a> `vectorize` | `mem_pattern` | 软件分类 | `get m:wf_lever_probe/vectorize` |
| <a id="ath-1a2ee626ff7b97"></a> `warp_specialization` | `pipeline_depth` | 软件分类 | `get m:wf_lever_probe/warp_specialization` |

<a id="ath-wf-inline-signal"></a>

### wf inline signal

源码语法信号供识别内联或设备端实现。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-aa234f233f043c"></a> `__global__` | 识别信号 `__global__` | 软件分类 | `get m:wf_inline_signal/__global__` |
| <a id="ath-2d6f92590d4252"></a> `__shared__` | 识别信号 `__shared__` | 软件分类 | `get m:wf_inline_signal/__shared__` |
| <a id="ath-f3207c40627fa9"></a> `syncs` | 识别信号 `__syncthreads、mbarrier、bar.sync、cluster.sync` | 软件分类 | `get m:wf_inline_signal/syncs` |
| <a id="ath-f12cbd3b45ab2b"></a> `tmem` | 识别信号 `tcgen05.alloc、tcgen05.ld、tcgen05.st、tcgen05.cp、tmem` | 软件分类 | `get m:wf_inline_signal/tmem` |

<a id="ath-technique-lever"></a>

### technique lever

技术名与受影响轴、相应证据的映射。 软件分类、候选或估计只解释该版本的模型。实际延迟、有效吞吐及数据流须用同一具体变体的测量或构建确认。

| 对象 | 值、适用角色或单位 | 条件 | 原权限键 |
|---|---|---|---|
| <a id="ath-370b6aeac3833f"></a> `arithmetic_intensity` |  | 软件分类 | `get m:technique_lever/arithmetic_intensity` |
| <a id="ath-4ee5a821fbf888"></a> `async_exec` | 改变的实验轴 `pipeline_depth` | 软件分类 | `get m:technique_lever/async_exec` |
| <a id="ath-33c0614e38c58a"></a> `avoid_divergence` |  | 软件分类 | `get m:technique_lever/avoid_divergence` |
| <a id="ath-863a8d3373bade"></a> `bank_conflict` | 改变的实验轴 `access_pattern`；作者交叉来源 `q:arch/smem_bandwidth.swizzle_recovery、q:arch/smem_layout.xor_swizzle.perf_consequence` | 软件分类 | `get m:technique_lever/bank_conflict` |
| <a id="ath-56a65b741733bb"></a> `cache_residency` | 作者交叉来源 `q:arch/rates.bandwidth.l2.peak_at_16mb、q:arch/global_layout.l2_working_set_cliff.curve[4]` | 软件分类 | `get m:technique_lever/cache_residency` |
| <a id="ath-36eb83a44e4dd5"></a> `coalescing` | 改变的实验轴 `access_pattern`；作者交叉来源 `q:arch/rates.load_patterns.items.ld_global_v4_128b、q:arch/rates.load_patterns.items.ld_global_gather_random` | 软件分类 | `get m:technique_lever/coalescing` |
| <a id="ath-6e4e41c33d1e07"></a> `fusion` |  | 软件分类 | `get m:technique_lever/fusion` |
| <a id="ath-3c7907f17f79c3"></a> `ilp` | 改变的实验轴 `register_budget`；作者交叉来源 `c:compute_units_ext/6136b07e、c:compute_units_ext/04cd13f6` | 软件分类 | `get m:technique_lever/ilp` |
| <a id="ath-a4888be3e6afc3"></a> `issue_parallelism` | 改变的实验轴 `issuer_count`；作者交叉来源 `q:arch/issue_cost.mma.default.issuer_split_speedup.curve[0]、q:arch/issue_cost.mma.default.issuer_split_speedup.curve[1]、q:arch/issue_cost.mma.default.issuer_split_speedup.curve[2]、q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve[3]` | 软件分类 | `get m:technique_lever/issue_parallelism` |
| <a id="ath-a87a268f6e727d"></a> `load_balance` |  | 软件分类 | `get m:technique_lever/load_balance` |
| <a id="ath-ac63534f3ee492"></a> `mixed_precision` |  | 软件分类 | `get m:technique_lever/mixed_precision` |
| <a id="ath-38d239bf8c6710"></a> `mlp` | 改变的实验轴 `register_budget`；作者交叉来源 `q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]、q:arch/issue_cost.mma.default.queue_credit_depth` | 软件分类 | `get m:technique_lever/mlp` |
| <a id="ath-0371300b1f68a0"></a> `occupancy` | 改变的实验轴 `register_budget` | 软件分类 | `get m:technique_lever/occupancy` |
| <a id="ath-91b74bbb4e7045"></a> `packed_math` |  | 软件分类 | `get m:technique_lever/packed_math` |
| <a id="ath-b9faa9d3b804e3"></a> `persistent` | 改变的实验轴 `grid_mode`；作者交叉来源 `q:arch/clock_model.prologue.kernel_launch_us.variants[0]、q:arch/clock_model.prologue.kernel_launch_us.variants[1]、q:arch/sync_cost.grid_barrier.floor_round_trip_cyc、q:arch/clocks.cudacore_ghz` | 软件分类 | `get m:technique_lever/persistent` |
| <a id="ath-093ae37f3e6c52"></a> `prefetch` | 改变的实验轴 `pipeline_depth` | 软件分类 | `get m:technique_lever/prefetch` |
| <a id="ath-4107d4ab55c5ec"></a> `recompute` |  | 软件分类 | `get m:technique_lever/recompute` |
| <a id="ath-2f25ed38e048c1"></a> `reduce_sync` | 改变的实验轴 `work_item_count`；作者交叉来源 `q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items[0]、q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items[5]、q:arch/issue_cost.mma.default.queue_credit_depth` | 软件分类 | `get m:technique_lever/reduce_sync` |
| <a id="ath-19bc3acfb1dd09"></a> `reg_blocking` | 改变的实验轴 `register_budget` | 软件分类 | `get m:technique_lever/reg_blocking` |
| <a id="ath-589913e8eee58f"></a> `software_pipeline` | 改变的实验轴 `pipeline_depth`；作者交叉来源 `q:arch/capacity.tmem.total、q:arch/capacity.tmem.legal_sizes、q:arch/capacity.tmem.budget_scope` | 软件分类 | `get m:technique_lever/software_pipeline` |
| <a id="ath-a8b92a96e605c5"></a> `specialized_units` |  | 软件分类 | `get m:technique_lever/specialized_units` |
| <a id="ath-1f94a188e255d0"></a> `tiling` |  | 软件分类 | `get m:technique_lever/tiling` |
| <a id="ath-fa76340bdfcd4a"></a> `vectorize` | 改变的实验轴 `work_item_key、work_item_count`；作者交叉来源 `q:arch/rates.load_patterns.items.ld_global_v4_128b` | 软件分类 | `get m:technique_lever/vectorize` |
| <a id="ath-5f2b833753b184"></a> `warp_specialization` | 改变的实验轴 `pipeline_depth、agent_placement`；作者交叉来源 `q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve[3]` | 软件分类 | `get m:technique_lever/warp_specialization` |
| <a id="ath-a5aa089eb9de45"></a> `wave_quantization` | 改变的实验轴 `grid_mode`；作者交叉来源 `q:code/facts._build_b300.sm_per_gpc、q:l2/gpu.gpc.sm_per_gpc_distribution` | 软件分类 | `get m:technique_lever/wave_quantization` |
