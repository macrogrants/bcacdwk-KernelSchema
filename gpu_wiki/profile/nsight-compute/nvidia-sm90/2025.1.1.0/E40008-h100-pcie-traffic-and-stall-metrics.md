# E40008　H100 PCIe 的流量和停顿计数

<a id="same-launch"></a>

H100 PCIe（CC 9.0）的一次 attention 采集由 NCU `2025.1.1.0` 生成、`2025.4.1.0` 导入。其 raw 导出缺 `dram__bytes.sum`、`dram__bytes_read.sum`、`dram__bytes_write.sum` 与 achieved active warp 计数，无法用这份报告算 DRAM 物理带宽或实得占用；已采到的 `duration` 仍可作为单次 launch 时长。

适用条件：Nsight Compute、H100 PCIe、采集端 `2025.1.1.0`（原始 `.ncu-rep` 未随包发布）。后文另附 Hopper 通用判读口径与其他设备/监控工具的对照。

<a id="h100-launch-residency"></a>

## 同一 H100 PCIe action 的理论驻留为什么只有 18.75%？

采集器为 NCU `2025.1.1.0 build 35528883`，range 0 / action 0，函数 `_attn_fwd_ws_tma_txl3`。原报告记录 **114 SM**、`grid=(8, 512, 1)`、`block=(384, 1, 1)`（每 CTA `384 / 32 = 12` 个 warp）、每线程 168 个寄存器。`launch__occupancy_limit_*` 给出的每 SM 驻留 CTA 上限如下：

| registers | shared_mem | barriers | warps | blocks |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 6 | 5 | 32 |

每 CTA 的 shared 分别为 dynamic **196,728 B**、static **0 B**、driver 预留 **1,024 B**；`launch__shared_mem_per_block` 为 **197,752 B/block**，计入分配粒度取整后的 `launch__shared_mem_per_block_allocated` 为 **197,760 B/block**。寄存器与 shared 同时将上限卡在 1 CTA/SM，只解除其中一项仍无法提高驻留。

报告给出 `device__attribute_max_warps_per_multiprocessor = 64`、`sm__maximum_warps_avg_per_active_cycle = 12`、`sm__maximum_warps_per_active_cycle_pct = 18.75%`，与 `1 × 12 / 64` 一致。每满波最多 114 个 CTA，`4096 / (114 × 1) = 35.9298 waves`，与 `launch__waves_per_multiprocessor` 一致（该算式按理论并发容量折算，不反映真实调度时间线）。同一报告无 achieved active warps 字段，单次 launch 的实得占用与 DRAM 字节率均缺各自原分子。

<a id="export-versus-sdk"></a>

## 同一 H100 报告为何 SDK 有 1,303 项，raw 只有 1,295 项？

同一份报告（采集端 Target `2025.1.1.0 build 35528883`、导入端 `2025.4.1.0`，range 0 / action 0，`_attn_fwd_ws_tma_txl3`）中：SDK `metric_names()` 返回 **1,303** 个不重复名字；raw CSV 共 1,306 列，去掉 11 个身份列（`ID`、`Process ID`、`Process Name`、`Host Name`、`Kernel Name`、`Context`、`Stream`、`Block Size`、`Grid Size`、`Device`、`CC`）后剩 **1,295** 个不同 metric 名，无重复列，raw 独有项为 0。多出的 8 项均来自 SDK 独有的 `breakdown:` 前缀（每行将前缀、rollup、后缀用点连接）：

| SDK 独有前缀 | rollup（各 4 项） | 共同后缀 |
| --- | --- | --- |
| `breakdown:gpu__compute_memory_throughput` | `avg`、`max`、`min`、`sum` | `pct_of_peak_sustained_elapsed` |
| `breakdown:sm__throughput` | `avg`、`max`、`min`、`sum` | `pct_of_peak_sustained_elapsed` |

该 action 的已采关键值为：`gpu__time_duration.sum = 999,552 ns`、`sm__cycles_active.max = 1,005,970 cycles`、`launch__registers_per_thread = 168`、`sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed = 57.9798617%`；同族 `active`、achieved active warp 与 long-scoreboard 原始 PC 采样均缺。导出数量差可由名字集合差直接核实，不能解读成 8 次 launch 或丢失 8 个 PC。

另注意读取 SDK scalar dump 时的格式边界：固定导出器按 `metric_names()` 逐项尝试取标量 `value` 与 `unit`，失败项带 `error` 但仍计入总条目数，且不保存 correlation IDs 与 per-PC 实例数组。即便导出全部 1,303 项，要做 PC 份额仍须直接打开对应 metric 的实例与 IDs。

<a id="missing-counters"></a>

## 本报告缺失的四个关键指标与自查命令

本报告 raw 缺失 `dram__bytes.sum`、`dram__bytes_read.sum`、`dram__bytes_write.sum` 和 `sm__warps_active.avg.pct_of_peak_sustained_active`。读取自己的 `.ncu-rep` 时，先导出表头核对实际携带的键：

```sh
ncu --import my.ncu-rep --page raw --csv --print-units base
```

缺键不能填 `0`，SM / DRAM / memory 三个 sustained 峰值百分比也无法反推出缺失的总字节或活跃 warp 数。

---

<a id="archived-method-840"></a>

## Hopper 与 NCU 通用口径：Roofline、指令采样与 stall 术语

**Roofline 分母。** 固定输入、精度与计时范围，给出有效工作 \(F\)（FLOP）和算法最少搬运量 \(B\)（byte），将 \(F/B\) 与 H100 PCIe 同精度的峰值算力/峰值带宽比较。要算实测 DRAM 流量，仍须同一 action 的原始读写字节与时长，不能用算法字节补齐本报告留空的 DRAM 字段。[单 action 的字节与 ns 算例](../../nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot)

<a id="archived-method-841"></a>

**指令采样与 PC 份额。** 按设备、range 和 action 锁定一次 kernel，核对函数名与 grid；确认采集到的 stall 指标带有逐 PC 原始计数与关联 ID，再把绝对 PC 映回同一报告的 SASS（一行源码可对应多条指令）。若某 action 给出 5 个 PC 的 long-scoreboard 计数，各地址份额的分母仅为这一个 reason 的全部命中。[可离线读取的 NCU SDK 样例与命令](../../../../examples/profiling/README.md#run)

<a id="tool-layer-and-lineinfo"></a>

**从 NVTX 范围追到 SASS。** Kineto 用算子、shape、分配与 activity 定位热段，NVTX 标定范围，Nsight Systems 对齐 CPU/GPU 流与拷贝，再进 NCU 看单个 action 的 occupancy / roofline / stall。`CC 7.0+`、`CC 9.0/TMA` 等旧表标签仍须以目标版本实查为准；以 `nvcc -O3 -lineinfo -arch=sm_90` 为例，行号必须与同一 cubin 和报告配对，Linux `perf` 的 fabric 事件不能替代 kernel 级 PM 字段。

<a id="logical-and-physical-memory"></a>

**LDL、L2 sector、DRAM 字节与模型带宽的边界。** 同一 launch 的物理 DRAM 读写总字节除秒得 B/s，再除 \(10^9\) 得十进制 GB/s；逻辑字节率、L2 sector 数与 `dram__throughput.avg.pct_of_peak_sustained_elapsed` 不共用分母。`LDL` 表示线程 local 空间访问（局部数组、栈或 spill 皆可触发），须对照 `ptxas` 与同窗流量：如 Liger `N=65K` 带宽从约 3 TB/s 降至 2 TB/s，作者结合 SASS 提出 spill 解释；另一 persistent case 的 L2 hit 从 61.11% 变为 52.93%（差 8.18 个百分点），须同步核对访问顺序与工作集。

<a id="verified-hopper-stall-terms"></a>
<a id="detail-11"></a>

**Hopper 的 launch、wavefront 与 warp stall 常见误读。**
- CLI 未传 `-o` 仍可在终端显示结果；固定 `skip=10` 可能命中 `aten/cat`，务必核实实际 kernel/action。`launch__registers_per_thread` 与静态/动态 shared 属启动资源，实测 occupancy 须查 active warp 原时间分母；shared load/store wavefront 是处理批次（一次请求可拆出多个），`.sum` 指令数须除以同窗时间或周期才能得速率。
- 在 NCU `2025.4.1` 的 `WarpStateStatistics` 中，以下原因各自独立：`Wait`（`smsp__average_warps_issue_stalled_wait_per_issue_active.ratio`）是等待固定延迟执行依赖；`Barrier` 是等待同 CTA 其他 warp 抵达屏障；`warpgroup_arrive` 解释 WARPGROUP 等待；`Long Scoreboard` 不唯一指向 DRAM miss，`Short Scoreboard` 不唯一指向 shared 冲突；`Not Selected` 表示 warp 已 eligible 但本次选中了别的 warp，单凭此项不能推断 occupancy 不足；`Math Pipe Throttle` 与 `MIO Throttle` 对应发射/队列背压。tile swizzle 须对照实际 L2 sector、其 hit 子分母与 DRAM 实际读字节。
- 注意：本页 H100 PCIe 的固定 action 共 1,303 个指标名，其中**没有任何带 `stall` 的项**；因此以上只用于区分 `2025.4.1` 术语定义，不能替该 action 补填任何 stall 数值。

---

<a id="measurement"></a>
<a id="other-cards"></a>

## 其他卡与外部监控工具的口径对照

以下记录均来自独立设备或外部导出器，用于演示分母差异，**不能用来填补上方 H100 PCIe 报告缺失的字段**。

- **H100 SXM Hadamard 对照**：BF16、`M=16,384, N=32,768`、1 CTA/SM；`EPT=32/64` 配 `1,024/512` 线程，作者测得有效带宽 2,512 / 2,102 GB/s（按相同逻辑字节计）。
- **SM120 与 Jetson Orin 摘要**：SM120 GDN 的 global LSU load `lookup_hit`/`lookup_miss` 命中率分母小于综合 L1 sector；Jetson Orin（SM 8.7）decode 另用单 kernel 与框架累计时间。

<a id="sm120-tma-sectors"></a>

### SM120 的 TMA 核为何同时显示 49.93% 和 88.89%？

一份 SM120、CuTe 4.4.2、NCU 2025.2.1 的 V2-TMA 记录测试 `M=6144, K=4096`：384 CTA × 8 列块 × 2 缓冲 = 6,144，实测 TMA 管线指令数也为 6,144；另有 990 条 global load、196,608 条 shared load，local-load sectors 与 LDSM 均为 0。在 LSU global-load 的 990 sectors 中，880 次 lookup hit、110 次 miss，窄口径命中率为 `880 / (880 + 110) = 88.89%`。

L1/TEX 总体命中率在专门列计数的表中印为 **49.93%**，同案例优化记录印为 **49.92%**；两处均未给总体指标的原始命中/总 sector 数或可配对 Session。196,608 的单位是 shared **指令**，不能与 880 个命中 **sector** 合算。总体 L1/TEX 指标与 LSU global-load 指标必须分开报告，也无法据此反推全部 shared 指令贡献或 Hopper 的计数规则。

<a id="sm120-gdn-memory-peak"></a>

### GDN decode 的 Max BW、DRAM 和拷贝带宽各用什么分母？

另一台报为 RTX PRO 5000 Blackwell 的 SM120 机器（110 SM、48 GB GDDR7、driver 580.105、CUDA 13.0）上，FP32 状态、BF16 Q/K/V 的 decode（`B=64`）：V6 报 389 µs、Max BW 96%，但 DRAM throughput 仅约 34%、L1 hit 约 81%；同形状 V13 为 246 µs、FLA 为 247 µs。

V13 的 NCU 摘要报 SOL Memory Throughput 87.68%、L1/TEX hit 33.6%、L2 hit 59.8%、MIO stall 36%、compute SM throughput 27.6%、achieved occupancy 79.23%；作者另按应用字节算出 1,040 GB/s，对比同机较大 D2D 拷贝实测 1,032 GB/s（`1040 / 1032 ≈ 100.8%`）。要把 87.68% 归因到 DRAM，仍须该 action 的具名 DRAM metric 或完整 SOL 分项；百分比算术差不能直接换算成可省时间。

<a id="detail-3"></a>
<a id="nccl-inspector-source-panels"></a>

### Grafana 与 NCCL Inspector 面板的节点过滤及聚合标签

固定 dashboard（Grafana `schemaVersion=42`，非 NCU 采集版）中的 panel 244 标题写 `Exec Time (us) NVLink Only`，但实际查询 `nccl_p2p_exec_time_microseconds` 时筛的是 `Send` 且 `n_nodes != "1"`（按 `message_size, nranks, n_nodes` 求均值），标题与过滤条件不符；相邻的 Send 单节点 panel 242 才筛 `n_nodes = "1"`。所有面板均受 `cluster` 和 `slurm_job_id` 过滤，时间单位 µs，bus bandwidth 沿用导出器原名 `gbs`；`n_nodes = 1` 只代表单节点作业，单/跨节点过滤本身都不核实消息实际经过的物理链路（是否 NVLink）。

<a id="detail-5"></a>

| Panel | 消息/collective | n_nodes | 实际指标 | 取 avg 的分组 |
| --- | --- | --- | --- | --- |
| 246 | Recv | =1 | nccl_p2p_bus_bandwidth_gbs | message_size, nranks |
| 247 | Recv | =1 | nccl_p2p_exec_time_microseconds | message_size, nranks |
| 243 | Recv | !=1 | nccl_p2p_bus_bandwidth_gbs | message_size, nranks, n_nodes |
| 249 | Recv | !=1 | nccl_p2p_exec_time_microseconds | message_size, nranks, n_nodes |
| 241 | Send | =1 | nccl_p2p_bus_bandwidth_gbs | message_size, nranks |
| 242 | Send | =1 | nccl_p2p_exec_time_microseconds | message_size, nranks |
| 248 | Send | !=1 | nccl_p2p_bus_bandwidth_gbs | message_size, nranks, n_nodes |
| 244 | Send | !=1 | nccl_p2p_exec_time_microseconds | message_size, nranks, n_nodes |
| 236 | ReduceScatter | =1 | nccl_bus_bandwidth_gbs | message_size, nranks |
| 237 | ReduceScatter | =1 | nccl_collective_exec_time_microseconds | message_size, nranks |
| 238 | ReduceScatter | !=1 | nccl_bus_bandwidth_gbs | message_size, nranks, n_nodes |
| 239 | ReduceScatter | !=1 | nccl_collective_exec_time_microseconds | message_size, nranks, n_nodes |
| 231 | AllReduce | =1 | nccl_bus_bandwidth_gbs | message_size, nranks |
| 232 | AllReduce | =1 | nccl_collective_exec_time_microseconds | message_size, nranks |
| 233 | AllReduce | !=1 | nccl_bus_bandwidth_gbs | message_size, nranks, n_nodes |
| 234 | AllReduce | !=1 | nccl_collective_exec_time_microseconds | message_size, nranks, n_nodes |
| 216 | AllGather | =1 | nccl_bus_bandwidth_gbs | message_size, nranks |
| 227 | AllGather | =1 | nccl_collective_exec_time_microseconds | message_size, nranks |
| 228 | AllGather | !=1 | nccl_bus_bandwidth_gbs | message_size, nranks, n_nodes |
| 229 | AllGather | !=1 | nccl_collective_exec_time_microseconds | message_size, nranks, n_nodes |

## 相关条目

[选择 kernel、范围与重放方式](../../nvidia-sm103/2025.4.0.0/E40003-range-replay-and-kernel-filters.md) · [占用预算、周期和计数归一化](../../nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md)
