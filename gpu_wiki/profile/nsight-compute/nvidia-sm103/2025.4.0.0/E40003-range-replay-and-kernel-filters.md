# E40003　选择 kernel、范围与重放方式

采集前先决定目标 kernel 能否独立重放，再用精确过滤锁定唯一 launch。不同重放模式、脚本开关与统计窗口对应不同的计时边界，比较性能时不能跨窗混算。

适用条件：Nsight Compute（SM103 采集实例，NCU `2025.4.0.0`；CLI 支持列表核对自 `2025.4.1.0`），请区分历史 report 与本机工具版本。

快速导航：[重放方式](#replay-which-state) · [过滤与导出](#measurement) · [section 与指标后缀](#filter-section) · [原始导出与偏差](#raw) · [时间线到 NCU](#timeline-to-kernel) · [分层排查与 stall](#counter-diagnosis-map) · [PM/PC 采样与多 rank](#pm-sampling-axis) · [基准脚本陷阱](#single) · [harness 与插桩对照](#profile-versus-harness) · [跨卡案例（SM120/RTX 5060/AMD）](#gdn-tool-windows) · [2025.4.1.0 CLI 与指标清单](#baseline-evidence)

---

<a id="replay-which-state"></a>
<a id="replay-reproducibility"></a>
<a id="detail-41"></a>

## 选择重放方式：kernel、application、range 与 CUDA Graph

| 模式 | 重放机制与前提 | 适用场景 |
| --- | --- | --- |
| `kernel`（默认） | 工具在多轮 collection pass 之间保存并按需恢复该 kernel 写过的可见设备内存（单 pass 可省去保存/恢复）；可能增加时间与显存占用 | 可独立执行的单核采集 |
| `application` | 多次重新启动整个程序，依赖可再现的输入、上下文与确定性 kernel 序列 | kernel 依赖主机介入，或无法隔离显存状态 |
| `range` | 捕获限定范围（NVTX 或 profiler start/stop）内受支持的 CUDA API 与多次依赖 launch 后整体重放 | 范围内多个 kernel 存在状态交换或必须并发 |
| `application-range` | 重跑整应用并配对指定范围，依赖可重复的应用行为 | 既需主机/跨核协同又只采局部范围 |
| CUDA Graph（整图 / 单节点） | 按 graph 采集保留整个工作负载与跨节点缓存效应；按 node 采集聚焦单一 kernel 节点 | Graph 含必须并发的节点时用整图，查单核时用单节点 |

需要通信对端或跨 kernel 交换状态的负载必须保留这些依赖，不能强行按单核重放。[九个 B300 BF16 action 的读写字节和时长](E40001-gemm-action-bandwidth.md#gemm-hot)

---

<a id="measurement"></a>
<a id="range"></a>
<a id="select-action"></a>
<a id="exact-launch-filter"></a>
<a id="whole-session-clock-cache"></a>

## 锁定目标 kernel、NVTX range 与第几次调用

1. **先做一次普通运行**：用单一输入与 stream 固定工作，确认实际 kernel 全名、发生顺序、grid/block、上下文/stream 及数值校验状态。
2. **明确跳过口径**：假设实际启动序列为 `warmup`、`foo`、`bar`、`foo`：
   - `-k foo -s 1 -c 1`（`--launch-skip` 只计**过滤命中**）→ 跳过第一个 `foo`，选中末尾的 `foo`。
   - `--launch-skip-before-match 1 -k foo -c 1`（`--launch-skip-before-match` 计**全部 launch**）→ 先跳过 `warmup`，再选中第一个 `foo`。
   - 也可直接用 `--kernel-id "::foo:2"`（名称与序号在对应上下文、stream 作用域内解释），或用 `-k regex:"foo|bar"` 匹配多核。
3. **限定范围、设备与作用域**：
   - NVTX push/pop 范围写 `--nvtx --nvtx-include "A_range/"`，带 domain 时加 `Domain-A@`。
   - 指定 GPU 用 `--devices 0,2`；计数作用域可选 `global`（全部命中共享）、`per-gpu`（逐卡计数）或 `per-launch-config`（按 grid/block/shared 配置分别计数）；需要提前结束进程时加 `--kill yes`。
4. **记录冷热控制并导出**：采集时记录 `--cache-control` 与 `--clock-control`（相同二进制可测出不同冷热窗）。例如 Moral 原 BF16 在预热后仅采范围内一次普通 launch，与另窗 CUDA Graph 多次计时分开；同一范围出现两次同名函数时，切勿把第一次计数除以第二次 duration。[B300 普通 launch 的实际采集边界](E40001-gemm-action-bandwidth.md#one-launch)

导出自己的 `.ncu-rep` 时，用首行定字段、单位行定 `ns`/`µs`/`B`，区分 range 与 launch：

```sh
ncu --import my.ncu-rep --page raw --csv --print-units base
```

---

<a id="filter-section"></a>
<a id="metric-suffix"></a>
<a id="detail-38"></a>
<a id="detail-39"></a>

## 选 section、查指标后缀与核对构建

采集前先在本机查询当前版本的可用集合、section 与芯片指标，不要套用旧表名：

```sh
ncu --list-sets
ncu --list-sections
ncu --query-metrics --chips gh100 --query-metrics-mode all
```

- **常用 section 分工**：先用 `SpeedOfLight` 看 compute/memory 容量比例；`MemoryWorkloadAnalysis` 区分带宽、存储单元忙与发射通路繁忙；`ComputeWorkloadAnalysis` 定位 SM 管线与指令率；`LaunchStats` 看 grid/block，`Occupancy` 看理论上限与驻留 warp，`SchedulerStats` 分开 `active` / `eligible` / `issued`；`WarpStateStats` 解释等待，`InstructionStats` 给 SASS 分布，`SourceCounters` 给有采样依据的源码分支与停顿，`PM Sampling` 按时间看计数变化。`basic` 偏重高层吞吐与启动/占用，`full` 收集全部可用 section。
- **后缀与口径**：`raw`、`ratio`、`throughput` 各有单位与分母；`.sum`/`.avg`/`.min`/`.max` 属不同实例 rollup；`per_cycle_active` 与 `per_cycle_elapsed` 不可互换。`pct_of_peak_sustained_elapsed` 等百分数须标明所属单元与时间窗（`sustained` 与 `burst` 峰值另查工具定义）。相加多个指标前须确认可加性；短窗口超过某项 sustained 参照不等于突破物理极限。
  - 本节涉及的指标名示例：`l1tex__data_bank_conflicts_pipe_lsu.sum.pct_of_peak_sustained_active`、`sm__`、`sm__throughput.avg`、`sm__throughput.avg.pct_of_peak_sustained_elapsed`（可采性仍以目标 chip 查询为准）。

<a id="checks"></a>
<a id="profile-build-evidence"></a>

**正确性、编译构建与对比前提：**
- 覆盖旧报告前先删同名文件并确认新 `.ncu-rep` 已生成，导入后逐个核对 action。默认 `--set full` 或 `--kill yes` 可能中断进程结尾的验证；CuTe 示例的 `--skip_ref_check`（或同义开关）只跳过验证动作，`--iterations`/`--warmup_iterations` 是应用调用次数，不等于 NCU 的 replay pass 数。**务必用相同输入在正常分支单独跑通正确性校验**。
- 保留原 cubin 并用同一编译目标核对 `ptxas` 资源与行号，`-G` 等 debug 选项会改变性能。`nvidia-smi` 的 GPU 利用率近 100% 只说明时间窗内有工作，不等价于每周期有用吞吐饱和。比较基线与候选须固定形状、进程/rank、cache/clock 控制，并确认收益超过当前基线噪声。

---

<a id="raw"></a>
<a id="tagged-reports"></a>
<a id="historical-metric-import"></a>
<a id="window-drift"></a>
<a id="counter-permissions-and-activity"></a>

## 读取原始导出、批量对比与处理跨 pass 偏差

- **宽 CSV 与 helper 防错**：先核对字段行、单位行与同一 launch 归属。L2 已给字节时不要再把另一列 sector 乘 32 叠加。原 helper 遇未命中可能回退到 range 0 / action 0，务必复核 `action.name()`。仅对可加计数求和，不同来源的比例或均值不可直接相加。[报告原始字段与分母](E40006-occupancy-and-counter-rollups.md#structure)
- **网关摘要截断边界**：固定网关先取最多 32 个 kernel、每 kernel 最多 64 个 metric，再按 64 KiB 回包预算裁剪，保留 `metric_count`、`metrics_omitted`、`kernels_omitted`（如单 kernel 有 70 个短名字段且未触预算时展示 64、标 `omitted=6`）。文本附件最多保留前 512 KiB，而 `size_bytes` 与 SHA256 对应完整原导出；`truncated` 为真时，不能用附件前缀证明字段未采。
- **批量报告打标**：固定批处理工具接收成对的 `--report` 与 `--tag`，按 tag 独立保存完整归档与筛选量；两路径只给一个 tag 会被数量检查拦截，两 tag 指向同一文件也不构成两次独立运行。比对前仍须核对 action、kernel、单位与工作量。
- **历史计时配对与锁频**：`gpu__time_duration.sum` 读本行单位，decode 表另用 ms，块首单位声明的 digest 沿用于同块，shape/mode/统计窗/kernel 名均须保留。该网关 NCU 固定传 `--clock-control none`，运行时锁频由 Agate 的 `--lock-clocks` 负责；非必需指标无权限时保留已有 kernel，空采集须保留退出状态与诊断；NCU `2026.1+` 的 rank/context 约束不能外推给旧采集器。
- **跨 pass 偏差（如命中率越界）**：分子与分母分属多个 pass 时，短 kernel 调度变化及并发显示/copy 引擎共用 L2/DRAM/PCIe 都会拉偏比值。应保留原分子分母、减少同时采集的指标、隔离旁路工作，并用更长且稳定的输入复测（旧指南经验线为 >20 µs）。
- **权限差异**：时间线可用不等于 PM 计数可用（例如 Modal 环境允许活动/墙钟追踪但内核驱动限制非管理员硬件计数，Verda 对应 B200 作业可读计数）。保留真实报错与环境，不能由活动时间反推缺失 PM 字段，也不可将单机权限误判为产品缺陷。

---

<a id="timeline-to-kernel"></a>
<a id="host-waits-vs-stall"></a>
<a id="latency-timeline-hints"></a>

## 先用时间线排宿主阻塞与空隙，再进 NCU 看 kernel 内停顿

先在 Nsight Systems 时间线把 NVTX 阶段与底层 CUDA 事件对齐，再决定是否进 NCU：

- **查 kernel 间隙与宿主阻塞**：两次 kernel 间有空隙先看 CPU 提交、Python/GIL 与 launch 时延（连续小提交可试 CUDA Graph）；HtoD/DtoH 与计算串行则查 stream、pinned buffer 与依赖事件。若 `cudaDeviceSynchronize` 或 `cudaStreamSynchronize` 在宿主线程视图占比很高（示例排查线为 50%），它可能只是在等已提交的 GPU 工作——先查前置 GPU 活动、隐式读回、训练迭代与 NVTX 界线，用事件收窄依赖，再只对高占比实际 launch 做 NCU 采集。
- **区分层级与分母**：Megatron 的 `--profile` 是应用开关，需按 rank/iteration 定位。`smsp__average_warp_latency_issue_stalled_dispatch_stall.pct` 属 warp 调度层，**不是**宿主线程等待占比；`nvidia-smi` GPU busy 也与设备内 occupancy / Tensor active 分母不同。
- **服务排查线索**：旧服务常以间隙 >15%、Memory >80% 或 5–10 µs 短核间隔作排查线索，但阈值及 Prometheus / py-spy / PyTorch 开销均随配置而变；合并 KV store 或用 `gputrc2graph` 聚合时间线时，须保留 rank、流与原始工作负载。

---

<a id="counter-diagnosis-map"></a>
<a id="detail-33"></a>
<a id="detail-34"></a>
<a id="sol-resources"></a>
<a id="roofline-and-occupancy"></a>
<a id="detail-50"></a>
<a id="warp-stall-classification"></a>
<a id="detail-16"></a>
<a id="detail-54"></a>
<a id="detail-57"></a>

## 从 Roofline、资源上限到管线与 stall 的分层排查

按以下顺序缩小低吞吐假设，每一步保留各自的分母：

1. **启动资源与理论/实得占用**：先核 grid/block/cluster、寄存器与静态/动态 shared。理论 occupancy 取 warp/CTA、寄存器、shared 等上限的最小值；实得 active warp 还受 grid 均衡与尾波影响。注意不同架构上限不同（如某示例 `kernel_B` 的 2 活跃 warp / 最大 32 = 6.25%，并受 48 KB/block shared 限制，其中 32 并非所有 GPU 的最大驻留 warp 数）。
2. **Roofline 与存储层分母**：Roofline 上界为 `min(峰值 FLOP/s, 带宽 × FLOP/byte)`，带宽须注明 HBM、L2 或其他层；算术强度高但 FLOP/s 低时，核对工作量/字节、SM 与 DRAM 各自峰值分母以及读写合并粒度。在 NCU `2025.4` 术语中：`request` 是一次硬件单元访问请求，可含多个 32 B 对齐 `sector`；一次请求至少形成一个 `wavefront`（同 wavefront 并行，多 wavefront 分多周期处理）。每 warp 连续读 32 个相邻 FP32 可推算 4 个对齐 sector，但单凭几何数无法得出 wavefront 数或 DRAM 字节。[按 lane 地址计算 32 B sector](../../../../programming/cuda-cpp/E50013-aligned-vector-io-and-tails.md#cuda-access-lane-address)
3. **管线活跃度、SASS 与流水深度**：在各自 sustained-peak 分母下看 SM、Tensor、L1/L2、DRAM；单指标无法证明专用 Tensor/LDST/SFU 饱和。
   - **Hopper/Blackwell 异步流水**：TMA、mbarrier 与消费 MMA 分属不同阶段，先定位是生产者还是消费者受阻。compute 与 DRAM 都低时不能盲目加 stage：例如另一份 B200 笔记在 `128×256×64` tile 下 AB stages 上限为 4，按供数窗 512 cycles 估算 `(4 − 1) × 512 = 1536 cycles`，但该模型与实测 stall、TMA/barrier、常驻 CTA 各有分母，新增 stage 还受每 CTA 动态 shared 限制。
   - **SASS 宽度与指令**：`LDG.E.32/128`、`STS.32/128`、`LDS.128` 仅说明指令位宽，扩到 128 位须满足对齐、连续性与尾部条件，并对照动态指令/sector 与时长（不能假设 128 位总最优）。`LDSM.16.M88.4`（shared 矩阵读）与 `HGMMA`（Hopper tensor）静态出现不决定动态占比。
4. **调度器与 warp stall 分类**：先看 `active`、`eligible`、`issued` warp，再解释各 stall（均基于特定采样/周期分母）：
   - `long_scoreboard`：未满足的长延迟依赖（如 L1TEX 路径，示例 45% 须结合同窗访问、eligible warp 与独立对照），**不能直接等同 HBM miss**。
   - `short_scoreboard` / `barrier` / `math` 或 `memory`（`MIO`）`throttle`：对应短依赖、屏障等待或发射/队列背压，须与 SASS 及 global/shared 拆分计数对齐。
   - `not_selected`：warp 已 eligible 但本次选中了其他 warp，并非阻塞。仅当参与线程与依赖全部限于单个 warp 时，才可用 warp 级同步替代更广的 barrier。

本排查路径涉及的常用 metric 名（实际可采性以目标 chip `--query-metrics` 为准）：`dram__bytes_read.sum`、`dram__bytes_write.sum`、`dram__throughput.avg.pct_of_peak_sustained_elapsed`、`gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed`、`gpu__time_duration.sum`、`l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld.sum`、`l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum`、`l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum`、`launch__block_size`、`launch__grid_size`、`launch__occupancy_limit_registers`、`launch__registers_per_thread`、`launch__shared_mem_per_block_static`、`lts__t_bytes.avg.pct_of_peak_sustained_elapsed`、`lts__t_bytes.sum`、`sm__inst_executed_pipe_tensor.avg.pct_of_peak_sustained_elapsed`、`sm__pipe_alu_cycles_active.avg.pct_of_peak_sustained_elapsed`、`sm__throughput.avg.pct_of_peak_sustained_elapsed`、`sm__warps_active.avg.pct_of_peak_sustained_active`、`smsp__inst_executed.avg.per_cycle_active`、`smsp__sass_average_data_bytes_per_sector_mem_global_op_ld.pct`、`smsp__warp_issue_stalled_`（具体含 `smsp__warp_issue_stalled_barrier.sum`、`smsp__warp_issue_stalled_imc_miss.sum`、`smsp__warp_issue_stalled_long_scoreboard.sum`、`smsp__warp_issue_stalled_membar.sum`、`smsp__warp_issue_stalled_mio_throttle.sum`、`smsp__warp_issue_stalled_no_instruction.sum`、`smsp__warp_issue_stalled_not_selected.sum`、`smsp__warp_issue_stalled_short_scoreboard.sum`）、`smsp__warps_eligible.avg.per_cycle_active`。

---

<a id="pm-sampling-axis"></a>
<a id="sample-map-source"></a>
<a id="detail-31"></a>
<a id="pm-warp-samples"></a>
<a id="detail-47"></a>

## PM 采样、PC/源码核对与多 rank 采集

**PM 采样与 PC 级 warp 采样：**
- PM sampled metric 给出随采样时间变化的值；warp/PC 采样给出归属指令地址与 stall 原因的样本数。使用前固定采样间隔、作用域并核对目标 chip 支持；文件名宏只控制报告路径，不能替代 rank/进程与 action 身份。
- **DeepGEMM `quick_plot_pm` 注意事项**：脚本先按 chip 查询可用指标（默认 `gb100`），再从 raw 导出的表头、单位与**第一条数据行**取第 12 列，按序尝试后缀并只保留含多个实例值的候选（如标量 `7` 跳过，聚合/实例串 `7 (2;12)` 取 `(2, 12)`）。横轴为 `0 .. 实例数−1`，无时间戳或采样间隔时不能把第 12 点叫作 `12 µs`；多 action 报告须先核第一行属谁，且 `--chip` / 默认文件名 / 候选列表本身不能证明报告来自哪张卡或哪版 NCU，PNG 仅是派生物。
- **从热点语句复核实际指令**：选同一 action 的源码与 SASS 映射，核对 inline PTX 或生成物的完整指令，切勿按函数名或代码行猜 PC。`no_instruction` / `imc_miss` 只提示前端/取指压力，须结合代码体积、spill、标量化、barrier、TMA/MMA 与另一构建同热点对照；缺 `--page source` 或关联信息时，只保留有据的聚合层。

<a id="cross-rank"></a>
<a id="mpi-worker-replay"></a>
<a id="detail-45"></a>

**多进程与多 rank 采集（TCP vs shmem）：**
- **通用前提**：需要跨进程/设备并发才能前进的 NCCL / NVSHMEM kernel 与独立 kernel 的 replay 条件不同。记录目标进程、rank、设备、匹配次序与各自唯一报告名；成组 lockstep launch 还需匹配 communicator，graph 模式另核单节点/整图边界（CLI 参数解析通过不等于完成 MPI/Slurm 实跑）。
- **TCP 路径（DeepGEMM / NCU `2025.4.1.0`）**：DeepGEMM 原脚本先暖 JIT 缓存，再用 application replay、`PmSampling` 与 `SourceCounters`，按多 rank 参与者设 TCP peers/lockstep 并筛具名 SM100 kernel（profile-only 与正确性分支分离）。迁到其他卡须重新解析函数名、rank 数、可用 section 与 `lineinfo`，确认每遍重放稳定命中同一调用，不能将 SM100 过滤名倒推成 B300 实测。NCU `2025.4.1.0` 支持 `--communicator tcp --communicator-tcp-num-peers 4`；旧 `--communicator-num-peers` 与 `shmem` 形式不能当本版可用。
- **shmem 单节点网关路径（NCU ≥2026.1）**：须满足 NCU ≥2026.1、实际可用的 `--communicator shmem` 与 `--communicator-shmem-num-peers`、共享内存对所有 rank 可见及对应 driver/计数权限。选定 kernel 全名或正则后，所有 rank 必须以相同顺序和次数执行匹配 kernel；只在 candidate 采样（baseline、正确性、输入生成、warmup 与跨 rank barrier 均在窗外），另做无 profiler 计时比较性能。
  - 例：4 个 rank 各跑 2 次 candidate、每次发 2 个匹配 kernel，`--launch-count 1` 仅采筛选后的 1 个 launch，不保证每卡一行或每次 candidate 一行。shmem 默认采每组首个 CUDA context（其余 rank 配合），首个 context **不保证是 rank 0**。务必核实 `process_id`、`device`、`context`、`stream`、`launch_id`（为空记缺）；匹配为零时查过滤式、skip/count 与真实序列。`2025.4.1.0` 支持 TCP 不代表支持 shmem 路径；默认 `nsys` 汇总含预热、baseline 与其他 rank，不能直接替代候选性能窗。

---

<a id="single"></a>
<a id="detail-17"></a>
<a id="flashinfer-profile-range"></a>
<a id="cula-profile-repeats"></a>
<a id="nvbench-stf-profiles"></a>
<a id="profile-only-mode"></a>
<a id="coalescing-requested-vs-actual"></a>
<a id="sm120-profiling-range"></a>
<a id="detail-59"></a>

## 常见基准与工具的 profiling 模式陷阱

遇到自带 `--profile` / `--ncu` 开关的脚本时，先核对实际执行的控制流，不要给示例命令补填 collector 或把占位值送进回归表：

- **FlashInfer 单次采集开关与 0.0 占位值**：
  - RoPE/FP8 cache 的 `--ncu-single` 只执行一次 `execute()`，在 NVTX range 弹出前同步 GPU 后直接返回 5 个空计时结果；普通路径才走 CUDA Graph 计时。
  - MTP 与 SOL sweep 的 `--ncu` 分支各调一次 kernel、同步后返回 `0.0` 控制值，跳过常规计时汇总；Mamba SSD combined 的 NCU 模式要求传 `--batch` 与 `--nchunks`，针对该配置发一次 kernel；`checkpointing_ssu` 的 `--profile` 则在参数遍历外围包 `cudaProfilerStart` / `cudaProfilerStop`，一个范围可含多组配置。**profiler 区间、单次 GPU action 与返回占位值是三种对象**，不能混用。
- **cuLA KDA 摘要的 30/200 与实际 1/1**：KDA decode 默认 30 次 warmup、200 次重复（`K=V=128`），Markdown 摘要仍打印入口参数与 `ncu_mode`；但传入 `--ncu` 时，计时函数会局部覆盖为 **warmup=1、rep=1**。同一形状还会依次跑 cuLA v-last、k-last 与 FLA v-last，并在开跑前做正确性对照与状态重置，因此 `1/1` 只描述单实现的计时构造，不代表整个进程只有一次 launch。同库的 intracard CP 计时器在 NCU 模式下也默认 1 次预热、1 次计时（先预热同步，再用一对 CUDA event 包计时循环），CP 开/关两列分开计时。
- **DeepGEMM / FlashMLA 批量脚本的解析差异**：
  - DeepGEMM mega-MoE 的 `--ncu-profile-only` 跳过正确性校验，`--local-rank-idx` 绑定单进程到本地 rank；另两套脚本按 `dev==gpu` 选 `ncu`、其余选 `acu`；`kernelkit` 按 profiler/sanitizer 环境变量判运行模式。环境检测与输出文件名都不能证明采集成功，正确性须在正常分支同输入另核。
  - **DeepGEMM-for-sail CSV 归并陷阱**：GPU 端 `major=8` 请求 tensor `pct_of_peak_sustained_active`，`major=9` 及其他请求 `pct_of_peak_sustained_elapsed`；ACU 端请求 `cu__we_pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed`。同名 `hbm efficiency` 列在 NCU 取 `dram__throughput.avg.pct_of_peak_sustained_elapsed`，在 ACU 取 `dram__bytes_read.sum.pct_of_peak_sustained_elapsed`（读流量与整条 DRAM 吞吐口径不同）。该脚本对含 `gemm`/`attention` 且不含 `metadata` 的行**累加 cycles**，但 `time`、`tc`、`hbm` **只保留最后一行**——例如两行分别为 `100 / 200 cycles`、`2 / 3 µs`，输出 `cycle=300` 而 `time=3 µs`，直接算 `300 / 3` 会混用分母！行数不配套或未匹配落全零失败行，`perf-only` 的 Pass 只要求非零 cycle（不含数值校验，且这里无对应原表 producer/设备号，不能给 PPU 或他卡补数）。
  - **FlashMLA-for-sail 批量规则**：从 `metadata` 或 `sparse prefill` 开始一个 case，带 `fwd` 的 kernel 累加 cycles 与 duration，`metadata` 单独记时；遇到 `sparse` 或 `splitkv_mla` 更新 tensor/L2/HBM 百分数，至 `combine` 或 `sparse prefill` 结束。NCU L2 用 sector hit rate，ACU 用 `l2__requests_hit_rate.pct`（分母为 requests）；查某次 dispatch 命中率须回原计数与 launch 身份。
- **NVBench 与 STF 保留源码/任务名**：CCCL 示例以 NVBench `--profile -d 0` 选单卡，配 `ncu --set full --import-source yes -o base.ncu-rep`（`-f` 会覆盖同名文件，宜用唯一文件名；`ncu-ui` 版本至少须不低于采集端）。STF 示例用 `--section=ComputeWorkloadAnalysis --nvtx --print-nvtx-rename=kernel` 按任务名定位。两者均为可复现采集方法，原命令未附 B300 实跑结果。
- **QuACK 低占用对照与 RTX 5060 范围**：`--blocks 1 --warps-per-block 1` 用于逐 warp 分析，其报告带宽以 requested useful bytes 除以时间计，不能代表满卡峰值（追真实 cache/DRAM 须另采 `SpeedOfLight` / `MemoryWorkloadAnalysis`）。QuACK 的 SM120 / RTX 5060 说明配合 `ncu --profile-from-start off` 排除宿主准备与预热，按单 action 比较资源、寄存器与时长（保持原卡身份）。
- **目录枚举不是采集**：`nvcc -arch=sm_89` 定编译目标、`--generate-line-info` 支持行映射；`nsys` 跟踪 CUDA/OSRT/NVTX；`ncu --query-metrics` 只枚举目录，`grep` 只过滤目录文本，真正带 `--metrics` 加待测程序才执行采集。load / store / LDSM 的 `l1tex`/`sm`/`smsp` 名称与 rollup 不可混用，1024³ 样例须核同一 binary、变体位及实际 action。

---

<a id="profile-versus-harness"></a>
<a id="external-instrumentation-bound"></a>
<a id="detail-26"></a>

## NCU 耗时、独立 harness、有效 GB/s 与外部插桩对照

- **NCU duration vs 独立 harness（切勿当通用换算系数）**：一组 B200（CUDA 13.2、`cutlass-dsl 4.3.4`、Triton 3.6）历史观察记录了两个负载：CuTe reduce 的 NCU 单核 13.15 µs 对独立 harness 约 0.9 µs（约 14.6×），另一 forward 为 11.58 µs 对约 1.5 µs（约 7.7×）；两窗均未保存 Session、pass 数、完整 shape 与波动分布。同章另记未改代码跨两台云 VM 为 0.33 ms 对 4.0 ms（约 12.1×），缺同版报告与负载对齐证据。评估收益须固定输入与边界、同进程交错跑 baseline/candidate，并用独立无 profiler 重复量化噪声。[B300 GPU1 背景竞争与独立程序吞吐](../2026.1/E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)
- **有效 GB/s vs 工具 throughput 百分比**：旧 cookbook 记某 shared/float4/XOR 转置为 323.6 GB/s（相对起点 2.73×）、理论带宽 84.2%、NCU compute memory throughput 92%；RTX 5060 另一 RoPE 记有效 325 GB/s、物理参照 337 GB/s（原文印 96.4%）、NCU 97%。各列分母不同，不能将百分比当实际 DRAM 字节，须先对齐有效读写字节与时间。
- **第三方动态插桩框架**：历史综述并列 CUPTI/NVBit 5.2%、eGPU 1.8% instrumentation overhead、PTX injection <20 µs、MemTrace <3%，但缺卡型、producer build 与未插桩/插桩原始时长，无法复算也不可移作 NCU 数值。自测 overhead 须保留同输入两窗算 `100 × (T有 − T无) / T无`，注入延迟单列。
  - 固定版 FlashInfer MLA 的 Perfetto 例（batch 64、seq 1,024、128 heads）配 1,048,576 个 `uint64` 槽（8 MiB），预热后清 buffer 留一次 instrumented run；首槽存 blocks/groups，余槽拆 `tag`/`timestamp` 两 `uint32` 归属区间，但因含 block fence 且异步 WGMMA 区间可重叠，区间之和不能当无插桩墙钟时长。`fi_trace` definition JSON 只记 API/shape/IO/检查，自动 dump 按名去重，文件数不能代 launch 数；两者皆无 NCU 逐 launch PM 分母。

---

<a id="gdn-tool-windows"></a>

## 跨卡与第三方工具案例对照

### 1. SM120a（RTX PRO 5000）GDN 阶段：V113 nsys 与 V122 NCU 跨版本窗口

RTX PRO 5000 Blackwell（SM120a），CuTe DSL chunk-forward（`B=1, T=6144, H=16, HV=32, K=V=128`，输入输出 BF16，累加与输出状态 FP32）。V113 用 Nsight Systems 取三核持续时间，V122 另用 NCU 取流量（原记录无逐 action profiler build）：

| 阶段 | V113 单次 nsys（µs） | V122 NCU（µs） | V122 DRAM 流量 / 带宽 | V122 L2 流量 / 带宽 / hit |
| --- | --- | --- | --- | --- |
| Q/K 预处理 K0 | 78.080 | 81.09 | 73.67 MB / 908.50 GB/s | 126.80 MB / 1.56 TB/s / 29.50% |
| inverse K_inv | 42.720 | 68.19 | 12.52 MB / 183.60 GB/s | 64.02 MB / 0.94 TB/s / 56.08% |
| 顺序 chunk 扫描 K1 | 383.456 | 565.09 | 152.45 MB / 269.78 GB/s | 1.62 GB / 2.87 TB/s / 91.32% |

V113 三项合计 504.256 µs（K1 占 76.04%）；V122 单独算 K1 得 `152.45 MB / 565.09 µs ≈ 269.78 GB/s`。跨列相除同时改变了实现版本与采集工具，无法隔离重放开销。[该实现的输入与正确性条件](../../../../programming/cute-dsl/E70012-sm120-state-layout-and-copy-limits.md)

<a id="rtx5060-rms-pingpong"></a>

### 2. RTX 5060 8 GB RMS epilogue：pingpong 开关对照

QuACK 在 RTX 5060 8 GB 上测 BF16 `4096³`、`cluster=(1,1)`、`dynamic persistence`：预热 500 ms，每次调用再 warmup 2，7 次 CUDA event 取第 2 小；独立 3 次调用取最好与次好（单位 ms）：

<a id="detail-14"></a>

| MMA tile | pingpong 关：最好 / 次好 | pingpong 开：最好 / 次好 |
| --- | --- | --- |
| 128×64 | 3.441 / 3.444 | 3.338 / 3.339 |
| 64×128 | 3.461 / 3.469 | 3.348 / 3.348 |

<a id="detail-15"></a>

作者将 `pingpong=False` 更快列为待查问题，但上表四行在该方阵上实际均为 `True` 更快（原记录无生产 NCU 版本与可复导报告）。若要归因，固定输入、tile、`swap_ab`、预热与 persistence，用 `ncu --profile-from-start off` 配原脚本 `--profile` 分开采集：先比每线程寄存器、每 CTA shared、实得占用与活跃 warp/CTA，再核 tensor/memory pipe 与 barrier stall，区分资源压力与 epilogue 串行。

<a id="detail-58"></a>

### 3. AMD 历史脚本（dispatch/ATT、Composable Kernel 与 ATH rocprof）

- **ATT 与 `stats_*.csv`**：脚本把最大的 `stats_*.csv` 当候选（示例约 115 KB，其余 <35 KB），但文件大小不能识别真 GPU kernel，须核 `dispatch_id`、kernel、设备与时间。原 ATT 参数为 `CU 1`、`SE/SIMD mask 0xf`、`buffer 0x6000000`（96 MiB）；CSV 排序只按列名读 latency/stall/hit，不产生新采样，解码器许可与采集器依各自来源。
- **Composable Kernel GEMM profiler**：过 `IsSupportedArgument` 后以 invoker 均值（ms）为分母，按 `2MNK` FLOP 与 `sizeof(A)MK + sizeof(B)KN + sizeof(C)MN` 算逻辑速率。例如 `M=N=K=1024`、A/B/C 均 2 B、均时 1 ms 时，纯算术得 `2.147483648 TFLOP/s` 与 `6.291456 GB/s`——此非特定 AMD 卡实测，更不能据逻辑 GB/s 还原某个 NCU action 的 DRAM traffic。ATH 同版 `rocprof` 后端虽可按名选中，但 `collect_metrics` 等 4 个方法均报未实现，已有 NVIDIA 阈值并未据此获得 AMD 校准。

以上两项第三方实现随内部固定源码树可核；NVIDIA SDK 的 A4500 六份示教 action 与 RTX 2080 Ti 手册图属外部旁证，不能合并报告或原机身份。[RTX A4500 的六个带生产版 action](../../nvidia-sm86/2023.3.0.0/E40018-rtx-a4500-sobel-transpose-and-double3-actions.md#samples) · [RTX 2080 Ti 手册图的四类分母](../../../../hardware/nvidia/E10027-geforce-rtx-2080-ti-device-and-measurements.md#profiler-memory-tables)

---

<a id="baseline-evidence"></a>
<a id="capture-baseline-candidate"></a>
<a id="detail-29"></a>
<a id="cli-pages"></a>
<a id="cli-import-repro"></a>

## 附：NCU `2025.4.1.0` 已核对 CLI 选项与基线指标清单

以下选项均已在 Nsight Compute `2025.4.1.0` 实机核对支持（按操作归类）：

| 用途 | `2025.4.1.0` 已核对支持的 CLI 选项 |
| --- | --- |
| 查询集合、section 与指标目录 | `--chips`, `--list-sections`, `--list-sets`, `--query-metrics`, `--query-metrics-mode` |
| 过滤进程、GPU、kernel 与调用次序 | `--call-stack-type`, `--devices`, `--kernel-id`, `--kernel-name`, `--kill`, `--launch-count`, `--launch-skip`, `--launch-skip-before-match`, `--nvtx`, `--nvtx-include`, `--python-include`, `--target-processes`, `--target-processes-filter` |
| 重放、缓存/时钟与多进程/图控制 | `--app-replay-match`, `--app-replay-mode`, `--cache-control`, `--clock-control`, `--communicator`, `--communicator-tcp-hostname`, `--communicator-tcp-num-peers`, `--graph-profiling`, `--lockstep-kernel-launch`, `--profile-from-start`, `--replay-mode` |
| 采样间隔、指标指定与报告导入导出 | `--csv`, `--export`, `--force-overwrite`, `--hostname`, `--import`, `--import-source`, `--metrics`, `--mode`, `--open-in-ui`, `--page`, `--pm-sampling-interval`, `--print-source`, `--print-summary`, `--section`, `--set`, `--warp-sampling-interval` |

基线对比节明确列出的 metric 名（可采性以目标 chip 查询为准）：`dram__throughput.avg.pct_of_peak_sustained_elapsed`、`l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld.sum`、`lts__t_bytes.avg.pct_of_peak_sustained_elapsed`、`sm__inst_executed_pipe_tensor.avg.pct_of_peak_sustained_elapsed`、`sm__throughput.avg.pct_of_peak_sustained_elapsed`、`sm__warps_active.avg.pct_of_peak_sustained_active`、`smsp__warp_issue_stalled_barrier.sum`、`smsp__warp_issue_stalled_long_scoreboard.sum`、`smsp__warp_issue_stalled_membar.sum`、`smsp__warp_issue_stalled_mio_throttle.sum`、`smsp__warp_issue_stalled_no_instruction.sum`、`smsp__warp_issue_stalled_short_scoreboard.sum`、`smsp__warps_eligible.avg.per_cycle_active`。

## 相关条目

[NCU 指标阈值、缺值与标签](E40004-metric-thresholds-and-missing-values.md) · [NCU 的相关 ID、绝对 PC 和源码](E40007-pc-correlation-and-source-lines.md)
