# 按待解释的现象选择一个改动


<a id="reuse"></a>

## 复用与算术强度由哪些字节决定

先算该 tile 的有效输入/输出和中间量，再和同工况 DRAM 字节对照。fusion 或 recompute 可能省掉写回、增加算术或寄存器压力。原窗口缺流量时只列可检验的假设。

## 固定实现如何使用 reuse


| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

<a id="ath-a9b2ce40e02267"></a><a id="author-a9b2ce40e"></a> **tiling。** 按复用轴选 tile，同时检查片上容量与尾 tile 代价。

<a id="ath-b762e1d8999b87"></a><a id="author-b762e1d89"></a> **reg blocking。** 以每线程输出小块增加寄存器复用，对照 spill 和 occupancy。

<a id="ath-014e544312c8f7"></a><a id="author-014e54431"></a> **recompute。** 以空余计算重算廉价中间量，比较节省的访存和新增加的管线压力。

<a id="ath-e8ab24bcec5851"></a><a id="author-e8ab24bce"></a> **fusion。** 在中间结果可留片上时合并生产和消费，按减少的往返字节计收益。

<a id="ath-a7f14a727aa548"></a><a id="author-a7f14a727"></a> **arithmetic intensity。** 提高每次 HBM 搬运承载的有效计算，用 ridge 与实际字节核对收益。

<a id="impl-2b7707353a6b"></a>H100 的层级归约示例把 peak_bandwidth_TBps=3.35 传给带宽上界估算，分母为该工作负载的模型输入。 | 固定源中的构建或调用条件 | [nvidia.generic.any.ref-docs.hierarchical-reduction-memory-bound.json L97](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/kernel_wiki/records/doc/nvidia/generic/any/any/nvidia.generic.any.ref-docs.hierarchical-reduction-memory-bound.json#L97) |

<a id="precision"></a>

## 改变指令精度后怎样验算

分别固定 A/B/scale 编码、累加和输出转换。packed SIMD 须对每个 lane 的值与 NaN/舍入条件校验；把普通或整数 MMA 的支持搬到另一矩阵形状前先查实参。

SFU 项的原 unit 为空；来源描述中原测接近饱和的 15.84/cycle/SM 取整为 16。字段路径含 subpartition，并没有改变实验的每 SM 分母。[原机单位与来源](../../hardware/nvidia/B300_hardware_datasheet.md#sfu-throughput-per-sm)。

<a id="software-exp-conditions"></a> **B300 上是否值得把 exp2 换成 FMA 多项式？** 旧作者针对 B200 的 SM/SFU 与矩阵吞吐失衡设计软件近似。把指数写成 2ⁿ·P(r)，选整 n、r∈[−0.5,0.5]；算 eˣ 时先令 y=x·log₂e 后再降阶。稳定 softmax 中先减行最大值，非 NaN 输入的 y≤0，仍要检查极大负数的下溢、精度及最后归一。旧记录的“四条依赖 FMA”是在原模型下的一条成本估算；B300 的 attention 应用加速倍率不能单独证明 SFU 吞吐也按同倍变化。分别测 SFU、FMA 与全层时延再选路径。[B300 原机每 SM 的 SFU 计量](../../hardware/nvidia/B300_hardware_datasheet.md#sfu-throughput-per-sm)。

<a id="ath-f5bbbe1f0c701d"></a><a id="author-f5bbbe1f0"></a> **specialized units。** 把适配的矩阵/超越运算映射到 TC/SFU，确认数据准备和专用管线利用。

<a id="ath-a1d6349adb950f"></a><a id="author-a1d6349ad"></a> **packed math。** 打包算术可省寄存器或指令；元素吞吐增益须按具体指令、管线、精度实测。

<a id="ath-d95ce14605205f"></a><a id="author-d95ce1460"></a> **mixed precision。** 按误差合同选窄输入或存储并单算 scale 成本，累加精度独立选择。

<a id="memory"></a>

## 为什么向量宽度和命中率都不足以定结论

核每 lane 地址、跨行对齐、有效掩码、cache selector 与工作集。shared bank conflict 要在实际访存宽度和 bank 映射上解释；缓存比率使用同一请求子集的分母。

<a id="ath-f75f0eac55cf1d"></a><a id="author-f75f0eac5"></a> **vectorize。** 连续且自然对齐的数据用宽加载降低指令压力，按有效字节比较。

<a id="ath-91015f32b88fb8"></a><a id="author-91015f32b"></a> **coalescing。** 检查同 warp 的地址连续性、sector 使用率及有效流量。

<a id="ath-e739ae0bb61eea"></a><a id="author-e739ae0bb"></a> **cache residency。** 确认跨 CTA 的复用工作集及有效 L2 容量后评估驻留策略。

<a id="ath-0f2076dca4642f"></a><a id="author-0f2076dca"></a> **bank conflict。** 在共享内存转置或归约中验证 bank 重放，再比较 padding 或 swizzle 的容量代价。

<a id="pipeline"></a>

## 增加 stage 或并发度该检查哪项

明确生产者提交、消费者等待与每 stage 在途数据。MLP、软件 pipeline 和 warp specialization 采用不同并行度；比较前固定问题规模、可占用 CTA、同步频率及计时窗。

<a id="ath-9e6e6dda25596c"></a><a id="author-9e6e6dda2"></a> **warp specialization。** 拆分生产 warp 与计算 warp，核对队列空间、驻留和握手代价。

<a id="ath-059648a105556a"></a><a id="author-059648a10"></a> **software pipeline。** 令不同 tile 的载入与计算重叠，缓冲深度不能超过片上容量。

<a id="ath-0fd145bb75eb90"></a><a id="author-0fd145bb7"></a> **reduce sync。** 缩小参与同步的线程范围或使用 warp 集合操作，维护相同可见性。

<a id="ath-d7f9f9b9b9d717"></a><a id="author-d7f9f9b9b"></a> **prefetch。** 在可重叠的时间窗口内提前发访问，检查缓存污染和距离。

<a id="ath-b022c5ec516873"></a><a id="author-b022c5ec5"></a> **mlp。** 带宽未满且访问可并行时增加独立在途请求。

<a id="ath-2c51425c181dfc"></a><a id="author-2c51425c1"></a> **async exec。** 分开搬运与独立计算并验证完成顺序和实际重叠。

<a id="parallelism"></a>

## 怎么区分尾波、负载不均和指令依赖

把 tile 数、grid、实际驻留与每组有效任务配起来。小网格可能设计来测部分 SM。分支发散、ILP、持久队列和波次量化需分别用相应实测验证。

<a id="ath-33565ab218ad53"></a><a id="author-33565ab21"></a> **wave quantization。** 按 SM 波宽协调 tile 和 grid，稀疏尾波可通过切分或累计工作缩短。

<a id="ath-8a2ca2fd9bdb08"></a><a id="author-8a2ca2fd9"></a> **persistent。** 轻量多 tile 的启动与尾部负载可用常驻 CTA 摊销。

<a id="ath-438523c915d944"></a><a id="author-438523c91"></a> **occupancy。** 找出限制驻留的具体寄存器、SMEM 或线程槽，核对更高并行度是否遮住延迟。

<a id="ath-c519cb0629a09c"></a><a id="author-c519cb062"></a> **load balance。** 动态分配、split-K 或 stream-K 可降低尾波，额外归约须计入。

<a id="ath-3913adf4284257"></a><a id="author-3913adf42"></a> **ilp。** 延迟受限可尝试更多独立累加器，检查寄存器增长与驻留损失。

<a id="ath-ca2eedfd814595"></a><a id="author-ca2eedfd8"></a> **avoid divergence。** 整理数据相关分支或用谓词避免同一 warp 重复执行两条长路径。

<a id="diagnostic-selection"></a>

## 原子库的映射能回答哪个问题

方法映射将症状连到候选技术、探针和待验证的量。例如研究 L1 carveout 时要显式设档并扫工作集，按每档实际有效容量解释。映射、代码中的回退周期和真实运行返回各自注明。

[返回 GPU Wiki 目录](../../README.md#by-problem)

### 改动会影响哪个测量轴


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 哪些源标记可帮助找到内联实现


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 怎样为一次改动选对照探针


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 有对照值时如何检查分子与分母


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 有哪些源内信号可以找实际下沉


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 探针实际验证什么


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 从症状挑第一项可证伪的改动


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 怎样区分计算、内存与容量限制


| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

### 改变某一资源瓶颈用哪些控制

原授权软件模型按下列关系组织问题；分类或候选并不自动构成某次运行使用它的证据。

| 输入或具名对象 | 原模型给出的解释 / 可检查的条件 |
|---|---|
|

<a id="ath-2fddd60b2e2af2"></a><a id="ath-2a77e7420a5cc1"></a><a id="ath-31408dc84957af"></a><a id="ath-541c18b898e67f"></a><a id="ath-294cee768482bb"></a><a id="ath-3ddd884c6bb717"></a><a id="ath-55969e0177a058"></a><a id="ath-3a07f31101287e"></a><a id="ath-c9a45d48c8f6d9"></a><a id="ath-297ea3e00b851a"></a><a id="ath-7948feb9113009"></a><a id="ath-306928a2315803"></a><a id="ath-b9ff326c451911"></a><a id="ath-09e467b9dbc8ab"></a><a id="ath-06fb1e38465c9b"></a><a id="ath-b0be1a95c38c78"></a><a id="ath-b8264e66b89d16"></a><a id="ath-e34d6d94782691"></a><a id="ath-a6b4aa6dc09165"></a><a id="ath-1f757346797b29"></a><a id="ath-9b5db324eb8a89"></a><a id="work-operations"></a> 建模输入把一个 workload 分成操作种类，例如原子、cluster barrier 或 commit。这些是工作分类，手上只有标签时不能推出动态指令数。可用的具名操作为 `atomic`, `cluster_bar`, `commit`, `elect`, `fence`, `grid_bar`, `mbar_arrive`, `mbar_init`, `mbar_wait`, `mma`, `named_bar`, `reduce`, `setmaxnreg`, `sfu`, `smem_cp`, `smem_ld`, `smem_st`, `tma_load`, `tmem_ld`, `tmem_st`, `vec_math`。

<a id="ath-f027785c525273"></a><a id="model-wf-track-technique-42ef3f1f"></a>`DRAM` | `fusion`、`mixed_precision`、`cache_residency` |
| <a id="ath-e5d19942eb25dc"></a><a id="model-wf-track-technique-e56308a2"></a>`FP32` | `packed_math`、`fusion` |
| <a id="ath-b738317840a6a5"></a><a id="model-wf-track-technique-e6f0ec21"></a>`INT` | `specialized_units` |
| <a id="ath-2a0c33f374829f"></a><a id="model-wf-track-technique-a15c349d"></a>`L2` | `tiling`、`cache_residency` |
| <a id="ath-f5dbf508839260"></a><a id="model-wf-track-technique-18babe33"></a>`LSU` | `vectorize`、`coalescing` |
| <a id="ath-9f595011056371"></a><a id="model-wf-track-technique-9a6af7ef"></a>`SFU` | `mixed_precision`、`recompute` |
| <a id="ath-959d93895c4ce9"></a><a id="model-wf-track-technique-d74febaf"></a>`SMEM` | `async_exec`、`bank_conflict` |
| <a id="ath-dc3e8d5ec7f831"></a><a id="model-wf-track-technique-723c61ba"></a>`SMEM2TMEM` | `mixed_precision`、`tiling` |
| <a id="ath-248c2e868b6cea"></a><a id="model-wf-track-technique-64f8dea8"></a>`TENSOR` | `mixed_precision` |
| <a id="ath-648bbd3f8e9393"></a><a id="model-wf-track-technique-0f2010d9"></a>`TMEM_rd` | `fusion` |
| <a id="ath-ad190def96f1b2"></a><a id="model-wf-track-technique-c7022822"></a>`TMEM_wr` | `reg_blocking` |

<a id="ath-dd11610cbc129b"></a><a id="ath-e8aff2cbbf5537"></a><a id="ath-d75b2da1c99f58"></a><a id="ath-d4f86ac202a103"></a><a id="ath-b4a9a9566e2f33"></a><a id="ath-173971ed8235a4"></a><a id="model-wf-track-group-0520208e"></a>`DRAM`、`L2`、`SMEM`、`SMEM2TMEM`、`TMEM_rd`、`TMEM_wr` | `memory` |
| <a id="ath-98293647f56c0f"></a><a id="ath-733d31cff553d0"></a><a id="ath-5fdfa21ba06343"></a><a id="ath-3021f49b7b93e7"></a><a id="ath-af42e55ae60ec0"></a><a id="model-wf-track-group-4a91d7dd"></a>`FP32`、`INT`、`LSU`、`SFU`、`TENSOR` | `compute` |
| <a id="ath-fda591cd2870aa"></a><a id="ath-6d4cd2ba9fca7c"></a><a id="ath-0787c46c3767ec"></a><a id="model-wf-track-group-39ce860c"></a>`REG_32b`、`SMEM_bytes`、`TMEM_cols` | `capacity` |

<a id="ath-073fac333f2017"></a><a id="model-wf-symptom-technique-9243824b"></a>`bank_conflict` | `bank_conflict` |
| <a id="ath-94a8577f268041"></a><a id="model-wf-symptom-technique-45d2bf6d"></a>`compute_bound` | `mixed_precision`、`specialized_units`、`packed_math`、`reg_blocking` |
| <a id="ath-49a7e2d9904fd7"></a><a id="model-wf-symptom-technique-a32e3142"></a>`divergence` | `avoid_divergence` |
| <a id="ath-dafa8b153571d4"></a><a id="model-wf-symptom-technique-11be5ed8"></a>`latency` | `occupancy`、`ilp`、`software_pipeline`、`prefetch`、`mlp` |
| <a id="ath-6a2d2b5a71c3bf"></a><a id="model-wf-symptom-technique-97f8e74f"></a>`low_coalesce` | `coalescing`、`vectorize` |
| <a id="ath-a76bac495a9ff7"></a><a id="model-wf-symptom-technique-6715780a"></a>`low_occupancy` | `occupancy`、`ilp` |
| <a id="ath-332c9078d7207d"></a><a id="model-wf-symptom-technique-3b48892c"></a>`memory_bound` | `arithmetic_intensity`、`fusion`、`tiling`、`mixed_precision`、`coalescing`、`vectorize` |
| <a id="ath-f766e479e4242b"></a><a id="model-wf-symptom-technique-c3495ee4"></a>`reg_limited` | `occupancy`、`ilp`、`reg_blocking` |
| <a id="ath-27768ad7ec6a81"></a><a id="model-wf-symptom-technique-b05043e8"></a>`smem_limited` | `occupancy`、`bank_conflict` |

<a id="ath-eebd51e0530902"></a><a id="model-wf-probe-contract-97c78d58"></a>`capacity_depth` | 受测轴 `carveout_pct`；证据形式 `sweep_ratio`；可核的量 `carveout_step、l1_capacity、depth_tradeoff`；实验读法 `显式设 carveout 档 × 扫工作集 → 每档有效 L1 容量(**不要**用声明的动态 SMEM 反推, 那个映射非单调)` |
| <a id="ath-d391c77c7f2121"></a><a id="model-wf-probe-contract-c2df4593"></a>`clock_droop` | 受测轴 `duty_pct`；证据形式 `sweep_ratio`；可核的量 `clock_domain、dvfs、droop_model`；实验读法 `扫占空比测有效时钟; 判 droop 是线性还是阈值型(本平台已实测为阈值型)` |
| <a id="ath-a3e01d0ef9e2ff"></a><a id="model-wf-probe-contract-9906f0c9"></a>`issue_slot` | 受测轴 `burst`；证据形式 `sweep_slope`；可核的量 `issue_slots、issuer_scope、queue_depth`；实验读法 `burst 斜率法测发射槽占用; 扫 warps 定 issuer_scope(线性=per_warp)` |
| <a id="ath-6b65968b9ac6ac"></a><a id="model-wf-probe-contract-017ae486"></a>`lane_rate` | 受测轴 `warps`；证据形式 `sweep_ratio`；可核的量 `lane_rate、sfu_per_opcode、fp32_peak`；实验读法 `source_pointer_needed=启用，identifiers=ex2.approx、mad.s32、per_opcode` |
| <a id="ath-7d179f3635ea4e"></a><a id="model-wf-probe-contract-9c118046"></a>`latency_hiding` | 受测轴 `warps_per_block`；证据形式 `bound_class`；候选技术 `occupancy、ilp、software_pipeline`；实验读法 `依赖链×occupancy: 验藏延迟(Little's Law)——低occ暴露latency-bound(wait), 高occ被藏(throughput)` |
| <a id="ath-c843e1e9c3eb20"></a><a id="model-wf-probe-contract-c72fad6e"></a>`mem_pattern` | 受测轴 `mode`；证据形式 `sweep_ratio`；候选技术 `coalescing、vectorize、mlp`；实验读法 `连续v4 vs 随机gather: 验有效带宽(对照 LOAD_PATTERNS 6154 vs 1070 GB/s)` |
| <a id="ath-c17a97c7692c1f"></a><a id="model-wf-probe-contract-e502dd58"></a>`pipeline_depth` | 受测轴 `stages`；证据形式 `sweep_ratio`；候选技术 `software_pipeline、prefetch、async_exec`；实验读法 `单缓冲 vs 双缓冲cp.async: 验软件流水把load藏进compute(稳态 sum→max)` |
| <a id="ath-30ad691384bd0e"></a><a id="model-wf-probe-contract-1cca7ed8"></a>`sync_handshake` | 受测轴 `scope`；证据形式 `sweep_ratio`；可核的量 `sync_cost、handshake`；候选技术 `warp_specialization`；实验读法 `bar.sync vs mbarrier arrive+try_wait 的往返 cyc; 定 handshake 代价量级` |

<a id="ath-d7abe96a9cd478"></a><a id="ath-c4f26e18e9d47d"></a><a id="ath-862f75b1bb1c5a"></a><a id="model-wf-op-source-token-4e315736"></a>`gather`、`mma_fp4`、`quant` |  |
| <a id="ath-2390d109e80587"></a><a id="model-wf-op-source-token-4607c035"></a>`act` | 识别信号 `silu、sigmoid、__expf、gelu、tanhf` |
| <a id="ath-9d6968673eae13"></a><a id="model-wf-op-source-token-fdda50fb"></a>`async_copy` | 识别信号 `cp.async.bulk、cp.async、tma、cuTensorMap、__pipeline` |
| <a id="ath-710023c8d87b4e"></a><a id="model-wf-op-source-token-79e4ef85"></a>`atomic` | 识别信号 `atomicAdd、red.global、atom.global` |
| <a id="ath-cee6ddcf61f0fc"></a><a id="model-wf-op-source-token-47f07994"></a>`cp_decomp` | 识别信号 `tcgen05.cp` |
| <a id="ath-b5510d777a9956"></a><a id="model-wf-op-source-token-62af8c3c"></a>`dequant` | 识别信号 `__nv_fp4、prmt、lop3` |
| <a id="ath-7d658481d5cbb6"></a><a id="model-wf-op-source-token-94455bc8"></a>`ld_global` | 识别信号 `ld.global、ldg、__ldg、ld.e.` |
| <a id="ath-1eef0dfa363d72"></a><a id="model-wf-op-source-token-f1fc66bf"></a>`mbarrier` | 识别信号 `mbarrier、barrier.cluster、cp.async.bulk.commit` |
| <a id="ath-75a5f9de274aa1"></a><a id="model-wf-op-source-token-51e5590e"></a>`mma` | 识别信号 `tcgen05.mma、mma.sync、wgmma、hmma、umma` |
| <a id="ath-236643dbb89747"></a><a id="model-wf-op-source-token-38d3e21f"></a>`reduce` | 识别信号 `__shfl、redux.sync、__reduce` |
| <a id="ath-d13e93292ac0b9"></a><a id="model-wf-op-source-token-b60f652f"></a>`setmaxnreg` | 识别信号 `setmaxnreg` |
| <a id="ath-9dfbd765c6bf1c"></a><a id="model-wf-op-source-token-7a44e01c"></a>`st_global` | 识别信号 `st.global、stg、st.e.` |
| <a id="ath-a136d0264eb06d"></a><a id="model-wf-op-source-token-59c5368e"></a>`vectorized` | 识别信号 `float4、int4、.v4、.v8、128b` |
| <a id="ath-94cb2e53599ec6"></a><a id="model-wf-op-source-token-2515da96"></a>`warpgroup` | 识别信号 `warpgroup` |

<a id="ath-99a794eab36f2f"></a><a id="model-wf-metric-calibration-716ab9a6"></a>`bank_conflicts` | 对照 `作者已列工况`。`atom_requests`=`0`, `branch_uniform_pct`=`100`, `kernels`=`['matmul_kernel4', 'layernorm_kernel3']`, `layernorm`=`{'conflict_pct': 7.2}`, `matmul`=`{'bank_conflicts': 489064, 'conflict_pct': 0.076, 'shared_wavefronts': 642651442, 'verdict': '不是瓶颈'}`, `red_requests`=`0`, `threads_per_inst`=`32`。{'source_pointer_needed': True, 'numeric_terms': ['0', '32', '100'], 'identifiers': ['threads_per_inst', 'branch_uniform']} |
| <a id="ath-fc867b4b36947d"></a><a id="model-wf-metric-calibration-418ca9df"></a>`dram_read_bytes` | 对照 `vecadd`。`dram_read_write_ratio`=`2.23`。条件：2 load + 1 store。读-bound 与写-bound 修法不同(读: 预取/减读入/复用; 写: 融合/减输出/降精度) |
| <a id="ath-627a66dc7b5d3a"></a><a id="model-wf-metric-calibration-e7b0ff91"></a>`dyn_smem_bytes` | 对照 `作者已列工况`。`returns_unit`=`byte/block`, `split`=`['dynamic', 'static']`, `why_split`=`worker 常问「是不是动态 smem 撑爆了占用」, 两者必须分开读` |
| <a id="ath-e20f56c720026a"></a><a id="model-wf-metric-calibration-4e06b97e"></a>`gld_efficiency_pct` | 对照 `作者已列工况`。`calibrated_on`=`B300 sm_103a + ncu 2026.1`, `discovered_by`=`matmul agent`, `enabled`=`True`, `observed_by`=`ncu 估算`, `observed_pct`=`32`。每 sector 实际用了多少字节(%); 低 = 非合并(scatter/strided) |
| <a id="ath-5b0490fe5d8cd9"></a><a id="model-wf-metric-calibration-c7142b64"></a>`issue_active_pct` | 对照 `gelu`。`issue_active_pct`=`66.9`, `stalled_pct_approx`=`33`。活跃周期里真正发射了指令的比例; 补数 = 因停顿而空发的周期占比 |
| <a id="ath-7cbfc339dd4c27"></a><a id="model-wf-metric-calibration-9874598f"></a>`local_ld_bytes` | 对照 `matmul_kernel4`。`local_ld_bytes`=`0`, `regs_per_thread`=`128`, `spill`=`False`, `supersedes_proxy`=`lg_op_ld`。GPU 的 local memory 就是每线程寄存器溢出空间, local ld/st 字节>0 即 spill |
| <a id="ath-17c2473cd5ee2a"></a><a id="model-wf-metric-calibration-5a103f4e"></a>`sm_103a` | 对照 `作者已列工况`。`every_metric_verified_on_real_kernel`=`True`, `gpu`=`B300 sm_103a`, `ncu`=`2026.1`, `uncalibrated_metrics_admitted`=`False` |
| <a id="ath-42ad609acbaa37"></a><a id="model-wf-metric-calibration-2c0a3161"></a>`smem_bytes_block` | 对照 `作者已列工况`。`discovered_by`=`layernorm agent`, `metric_key`=`OCCUPANCY.smem_bytes_block`, `ncu_name_stays_in_client`=`True`, `not_unit`=`KB`, `returns_unit`=`byte`, `surface`=`--csv` |
| <a id="ath-b9a63bf901fe01"></a><a id="model-wf-metric-calibration-a3e1a6cf"></a>`st_ffma` | 对照 `作者已列工况`。`bug_fixed`=`实测 72.75 > 旧峰值 69.3 ⇒ 一个完全正常的 FMA 核会触发「超过物理峰值」的反作弊门`, `measured_pct_of_new_peak`=`94.5`, `measured_tf`=`72.75`, `new_fma_per_cyc_sm`=`128`, `new_peak_tf`=`77.0`, `old_fma_per_cyc_sm`=`115.4`, `old_formula_tf`=`69.3`, `probe`=`st_ffma` |
| <a id="ath-8873933aeecdf0"></a><a id="model-wf-metric-calibration-9dd8b965"></a>`tensor_pct` | 对照 `作者已列工况`。`arch`=`Blackwell`, `broken_returns`=`n/a`, `broken_variant`=`hmma`, `metric_key`=`SOL.tensor_pct`, `required_variant`=`tcgen05` |
| <a id="ath-23f990ecdfa16f"></a><a id="model-wf-metric-calibration-32883091"></a>`tensor_pct_elapsed` | 对照 `作者已列工况`。`active_denominator_excludes`=`没有常驻 warp 的周期`, `consequence`=`对 SM 驻留差的核系统性虚高; 与 elapsed 分母的 sm_pct 混进同一个 max() 会把喂数饿死的核误判成算力饱和`, `fix`=`补一个同分母(elapsed)的张量利用率口径再比`, `trap`=`_active vs _elapsed 分母不同` |
| <a id="ath-24511551c87e56"></a><a id="model-wf-metric-calibration-5c1b76b2"></a>`warps_act_pct` | 对照 `作者已列工况`。`achieved_occupancy_metric`=`SOL.warps_act_pct`, `calibrated`=`True`, `tmem_metric`=`COMPUTE.tmem_bytes`, `tmem_nonzero_on`=`GEMM` |

<a id="ath-0d0a99a5df506e"></a><a id="ath-63fa98c5a84637"></a><a id="ath-3f0ce8fbf2f6a5"></a><a id="ath-1a2ee626ff7b97"></a><a id="model-wf-lever-probe-56994d39"></a>`async_exec`、`prefetch`、`software_pipeline`、`warp_specialization` | `pipeline_depth` |
| <a id="ath-ba9b70fba88390"></a><a id="ath-c4f535b4f380f2"></a><a id="ath-ca609b3a1c7716"></a><a id="model-wf-lever-probe-2a9e693f"></a>`coalescing`、`mlp`、`vectorize` | `mem_pattern` |
| <a id="ath-a5222523930cdc"></a><a id="ath-d3a861d975acd1"></a><a id="model-wf-lever-probe-feec46fd"></a>`ilp`、`occupancy` | `latency_hiding` |

<a id="ath-aa234f233f043c"></a><a id="model-wf-inline-signal-03109668"></a>`__global__` | 识别信号 `__global__` |
| <a id="ath-2d6f92590d4252"></a><a id="model-wf-inline-signal-cb99f6d7"></a>`__shared__` | 识别信号 `__shared__` |
| <a id="ath-f3207c40627fa9"></a><a id="model-wf-inline-signal-d2337bcc"></a>`syncs` | 识别信号 `__syncthreads、mbarrier、bar.sync、cluster.sync` |
| <a id="ath-f12cbd3b45ab2b"></a><a id="model-wf-inline-signal-fcf60983"></a>`tmem` | 识别信号 `tcgen05.alloc、tcgen05.ld、tcgen05.st、tcgen05.cp、tmem` |

<a id="ath-370b6aeac3833f"></a><a id="ath-33c0614e38c58a"></a><a id="ath-6e4e41c33d1e07"></a><a id="ath-a87a268f6e727d"></a><a id="ath-ac63534f3ee492"></a><a id="ath-91b74bbb4e7045"></a><a id="ath-4107d4ab55c5ec"></a><a id="ath-a8b92a96e605c5"></a><a id="ath-1f94a188e255d0"></a><a id="model-technique-lever-8eb10182"></a>`arithmetic_intensity`、`avoid_divergence`、`fusion`、`load_balance`、`mixed_precision`、`packed_math`、`recompute`、`specialized_units`、`tiling` |  |
| <a id="ath-4ee5a821fbf888"></a><a id="ath-093ae37f3e6c52"></a><a id="model-technique-lever-a1477882"></a>`async_exec`、`prefetch` | 改变的实验轴 `pipeline_depth` |
| <a id="ath-0371300b1f68a0"></a><a id="ath-19bc3acfb1dd09"></a><a id="model-technique-lever-70cb029b"></a>`occupancy`、`reg_blocking` | 改变的实验轴 `register_budget` |
| <a id="ath-863a8d3373bade"></a><a id="model-technique-lever-02e7ecf1"></a>`bank_conflict` | 改变的实验轴 `access_pattern`；作者交叉来源 `q:arch/smem_bandwidth.swizzle_recovery、q:arch/smem_layout.xor_swizzle.perf_consequence` |
| <a id="ath-56a65b741733bb"></a><a id="model-technique-lever-c18f6e36"></a>`cache_residency` | 作者交叉来源 `q:arch/rates.bandwidth.l2.peak_at_16mb、q:arch/global_layout.l2_working_set_cliff.curve[4]` |
| <a id="ath-36eb83a44e4dd5"></a><a id="model-technique-lever-2fa55fbb"></a>`coalescing` | 改变的实验轴 `access_pattern`；作者交叉来源 `q:arch/rates.load_patterns.items.ld_global_v4_128b、q:arch/rates.load_patterns.items.ld_global_gather_random` |
| <a id="ath-3c7907f17f79c3"></a><a id="model-technique-lever-7aae0e66"></a>`ilp` | 改变的实验轴 `register_budget`；作者交叉来源 `c:compute_units_ext/6136b07e、c:compute_units_ext/04cd13f6` |
| <a id="ath-a4888be3e6afc3"></a><a id="model-technique-lever-914887f4"></a>`issue_parallelism` | 改变的实验轴 `issuer_count`；作者交叉来源 `q:arch/issue_cost.mma.default.issuer_split_speedup.curve[0]、q:arch/issue_cost.mma.default.issuer_split_speedup.curve[1]、q:arch/issue_cost.mma.default.issuer_split_speedup.curve[2]、q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve[3]` |
| <a id="ath-38d239bf8c6710"></a><a id="model-technique-lever-dc3323ee"></a>`mlp` | 改变的实验轴 `register_budget`；作者交叉来源 `q:arch/issue_cost.mma.default.back_to_back_cyc.curve[0]、q:arch/issue_cost.mma.default.queue_credit_depth` |
| <a id="ath-b9faa9d3b804e3"></a><a id="model-technique-lever-c2006111"></a>`persistent` | 改变的实验轴 `grid_mode`；作者交叉来源 `q:arch/clock_model.prologue.kernel_launch_us.variants[0]、q:arch/clock_model.prologue.kernel_launch_us.variants[1]、q:arch/sync_cost.grid_barrier.floor_round_trip_cyc、q:arch/clocks.cudacore_ghz` |
| <a id="ath-2f25ed38e048c1"></a><a id="model-technique-lever-d87bf0c1"></a>`reduce_sync` | 改变的实验轴 `work_item_count`；作者交叉来源 `q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items[0]、q:arch/mma_handshake.cyc_per_mma_wait_each_group.curve.items[5]、q:arch/issue_cost.mma.default.queue_credit_depth` |
| <a id="ath-589913e8eee58f"></a><a id="model-technique-lever-8e1eeed7"></a>`software_pipeline` | 改变的实验轴 `pipeline_depth`；作者交叉来源 `q:arch/capacity.tmem.total、q:arch/capacity.tmem.legal_sizes、q:arch/capacity.tmem.budget_scope` |
| <a id="ath-fa76340bdfcd4a"></a><a id="model-technique-lever-3130f134"></a>`vectorize` | 改变的实验轴 `work_item_key、work_item_count`；作者交叉来源 `q:arch/rates.load_patterns.items.ld_global_v4_128b` |
| <a id="ath-5f2b833753b184"></a><a id="model-technique-lever-19de801f"></a>`warp_specialization` | 改变的实验轴 `pipeline_depth、agent_placement`；作者交叉来源 `q:arch/coexistence.victim_slows_mma.root_cause_is_scheduler_sharing.curve[3]` |
| <a id="ath-a5aa089eb9de45"></a><a id="model-technique-lever-59162525"></a>`wave_quantization` | 改变的实验轴 `grid_mode`；作者交叉来源 `q:code/facts._build_b300.sm_per_gpc、q:l2/gpu.gpc.sm_per_gpc_distribution` |
