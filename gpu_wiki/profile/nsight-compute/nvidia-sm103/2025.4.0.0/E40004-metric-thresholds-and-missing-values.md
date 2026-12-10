# E40004　NCU 指标阈值、缺值与标签

SM 吞吐 20%、综合 memory 吞吐 40% 时，`store bytes/sector = 15` 触发 `D-medium`，等于 `16` 则落入后备 `_mem-medium`：判定 `D` 使用严格小于 `16`，且只有 `C`、`D`、`E`、`H` 命中才抑制 `_mem`。`long_scoreboard = 2.5` 且 `DRAM read = 40%` 时，`M-medium` 与 `_mem-medium` 同时成立。这些阈值只定义此版分类器，定位硬件根因仍须结合实际访问、字节、依赖与时窗。

适用条件：Nsight Compute 固定规则、B300 `2025.4.0.0` 的 34 份报告；人工边界复算无需 SDK。分类器按 Atrex Kernel Agent 公开实现的有限数值谓词重述（Copyright 2026 Alibaba Group）。

[给单个 action 分类](../../../../examples/profiling/ncu_classifier.py)

<a id="measurement"></a>
<a id="classifier"></a>

## 缺省值规则与 34 份报告的输入覆盖

单个 action 的原始指标须按完整 metric 名传入。**缺省处理**：仅 `atom sectors`、`red sectors`、`local loads`、`local stores` 四项缺失时按 `0` 处理，其余键缺失必须保持未知（`None`）。

- **34 份 B300 报告的实际覆盖**：它们只携带 24 个所需输入中的 5 类（SM 数、grid、寄存器、waves/SM、理论 warp occupancy），其余 19 项均缺。重算得 `A-high` 6 份（均为刻意只用 1 或 2 个 SM 的 UMMA 探针）、`K-medium` 3 份、无标签 25 份。
- **典型缺值与交互边界**：`long_sb = 4`、`DRAM read = 40%` 时 `E-medium` 与 `M-medium` 同时触发，且 `E` 会抑制 `_mem`；`DRAM read` 改为 `9%` 得 `E-high`，改为 `10%` 或缺失得 `E-medium`。`F` 在高 FMA 比例且 `tensor` 缺键时也会触发，归因前须先核缺省行为。

<a id="detail-3"></a>

## 从一条瓶颈标签选下一次 NCU 采集

| 分支 | 本版 CPU 分类谓词 | 这项还能怎样解释 | 最小下一步 |
| --- | --- | --- | --- |
| A high | `waves is not None and waves < 0.5` | 网格填充低；短 probe 有意只激活少数 SM | 查 grid、cluster、SM 数和目的，拆分同工况普通 kernel vs 单 SM 探针 |
| A medium | `else(waves is not None and waves < 0.5) AND grid is not None and sm_count is not None and (grid < sm_count)` | block 总数小于 SM；cluster 配对及 block 驻留限制亦改变分布 | 同 grid 核 launch 的 waves/SM 与设备可见 SM |
| B medium | `waves is not None and waves > 1.0 AND tail_idle > 0.15` | 假定各波 CTA 等长，按向上取整波数计算均匀容量的空槽份额；不测真实末波时长 | 先核 CTA 加载不均/输入长度；必要时只收相同输入的分时轴 |
| C high | `sectors is not None and requests is not None and (requests > 0) AND ratio > 5` | LSU global load 平均超过 5 sectors/request；宽向量、warp 活跃 lane、地址步长、对齐均可改变比值 | 同一 PC/源访问核每线程字节和活跃 lane，再查 sector 分布 |
| D medium | `st_bytes_ratio is not None and st_bytes_ratio < 16` | global store 的有效字节/sector 小；掩码尾块或窄标量写入也会降低 | 按同形状、宽度和活跃掩码比较 store sector 和字节 |
| E high | `long_sb > 3，且 dram_rd_pct 有值并 < 10` | 长 scoreboard 相对高且 DRAM 读率低，命中 E 会抑制 _mem | 核同一 action 的请求、等待与工作集，比较可隐藏延迟的独立工作 |
| E medium | `long_sb > 3，且 dram_rd_pct 缺失或 ≥ 10` | 仅有 long scoreboard，DRAM 缺失仍能报 medium | 先补 DRAM 读写及实际时长；依赖类型留待实证 |
| F high | `fma_pct is not None and fma_pct > 50 and (tc_pct is None or tc_pct < 1)` | FMA 指标按 active，tensor 指标按 elapsed；FMA 高且 tensor 缺值也触发 | 先查目标卡支持的 tensor 路径实际计数、精度和对应代码 |
| G low | `atom + red > 0 and lg_throttle is not None and (lg_throttle > 1.0)` | 有 atomic sector 与 LG throttle；不同地址的原子也可同现，未证同址竞争 | 确认地址分布/聚合，再做相同原子数但不同碰撞率的对照 |
| H low | `short_sb is not None and short_sb > 2` | short scoreboard 表征短依赖，shared bank conflict、其他 MIO 依赖均可能 | 只补同路径的 shared load/store bank-conflict 或 actual 与 ideal wavefront，再核源/PC |
| I medium | `barrier is not None and barrier > 2` | barrier 等待可能源自抵达不齐，包括工作分配、前置访存、分支 | 核 warp 角色与屏障位置，若 issue 低再采该 PC 的 stall |
| J medium | `theoretical_occ is not None and achieved_occ is not None and (theoretical_occ > 50) and (achieved_occ < theoretical_occ * 0.5)` | 实际 occupancy 低于理论上限一半；尾部、短 grid、调度与资源配置均需分清 | 看 waves 和 active/elapsed，改变瓶颈资源前先核 limiter |
| K high | `local_ld > 0 or local_st > 0` | 观测到 local load 或 local store；局部数组/寻址也用 local，不能证明寄存器 spill | 核同构建 ptxas spill/stack、LDL/STL 源位置与该 launch 动态计数 |
| K medium | `else(local_ld > 0 or local_st > 0) AND regs is not None and regs > 128` | 仅凭寄存器数超过启发式阈值也触发，local 指令缺失默认 0 | 先查动态 local load/store 与同目标编译资源报告 |
| L medium | `fp64 is not None and fp64 > 1.0` | 激活 FP64 管线；分类实现未阅读预期 dtype，可能为明确要求的双精度 | 核数据合同、转换及相应 SASS 操作 |
| M medium | `long_sb is not None and long_sb > 2 and (dram_rd_pct is not None) and (dram_rd_pct > 30)` | 长依赖与 DRAM 读率共现；同一汇总不能给出计算与搬运的时间重叠 | 先核 eligible/issue 与 DRAM 读/写，仍需时间重叠才采分时轴 |
| N medium | `active_per_warp is not None and active_per_warp < 24` | 每条 warp 指令平均活跃线程不足 24；尾块掩码、边界、分支均可造成 | 核维度、predication 及源处分支，必要时改变对齐整除性对照 |
| _mem medium | `sm_throughput is not None and mem_throughput is not None and (mem_throughput > sm_throughput * 1.5) and (mem_throughput > 30) AND not already_has_mem` | memory 综合吞吐超过独立阈值；构成项可能是 L2、L1 或其他内存路径 | 看具体 breakdown 与同窗 DRAM 实际字节；已命中 C、D、E、H 的任一项便抑制这个 fallback |

<a id="metric-names"></a>

## 输入名与计数范围

各谓词简写对应的原始 NCU metric 名如下，查询工具返回的缺项均保留缺失状态：

| 指标含义 / 规则简写 | NCU metric 名 |
| --- | --- |
| waves | `launch__waves_per_multiprocessor` |
| blocks / grid | `launch__grid_size` |
| sms / sm_count | `device__attribute_multiprocessor_count` |
| load_sectors / sectors | `l1tex__t_sectors_pipe_lsu_mem_global_op_ld.sum` |
| load_reqs / requests | `l1tex__t_requests_pipe_lsu_mem_global_op_ld.sum` |
| store_bytes_per_sector / st_bytes_ratio | `smsp__sass_average_data_bytes_per_sector_mem_global_op_st.ratio` |
| long_scoreboard / long_sb | `smsp__average_warps_issue_stalled_long_scoreboard_per_issue_active.ratio` |
| dram_read / dram_rd_pct | `dram__bytes_read.sum.pct_of_peak_sustained_elapsed` |
| fma / fma_pct | `sm__inst_executed_pipe_fma.avg.pct_of_peak_sustained_active` |
| tensor / tc_pct | `sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed` |
| atom_sectors / atom | `l1tex__t_sectors_pipe_lsu_mem_global_op_atom.sum` |
| red_sectors / red | `l1tex__t_sectors_pipe_lsu_mem_global_op_red.sum` |
| lg_throttle | `smsp__average_warps_issue_stalled_lg_throttle_per_issue_active.ratio` |
| short_scoreboard / short_sb | `smsp__average_warps_issue_stalled_short_scoreboard_per_issue_active.ratio` |
| barrier / barrier | `smsp__average_warps_issue_stalled_barrier_per_issue_active.ratio` |
| theoretical_occ / theoretical_occ | `sm__maximum_warps_per_active_cycle_pct` |
| achieved_occ / achieved_occ | `sm__warps_active.avg.pct_of_peak_sustained_active` |
| local_loads / local_ld | `smsp__sass_inst_executed_op_local_ld.sum` |
| local_stores / local_st | `smsp__sass_inst_executed_op_local_st.sum` |
| regs / regs | `launch__registers_per_thread` |
| fp64 / fp64 | `sm__pipe_fp64_cycles_active.avg.pct_of_peak_sustained_active` |
| active_lanes / active_per_warp | `smsp__thread_inst_executed_per_inst_executed.ratio` |
| sm / sm_throughput | `sm__throughput.avg.pct_of_peak_sustained_elapsed` |
| mem / mem_throughput | `gpu__compute_memory_throughput.avg.pct_of_peak_sustained_elapsed` |

<a id="sm120-rule-speedup"></a>

## 跨卡实测对照：同一次改动能否既降某项 stall 又增加整段耗时？

在 RTX PRO 5000 Blackwell（SM120，CUDA C++，CUDA 12.8，driver 580.x，未记三轮各自 NCU collector build）的 INT32 MoE 数据准备（`T=6144, E=256`）上，三组实验对比了 NCU 规则估算与 CUDA Graph 实测时长：

| 改动与建议 | Graph 前后（µs） | 同版本条件下的观测 |
| --- | --- | --- |
| V7→V8，消除 shared bank conflict，规则估算 27.52% | 24.62→30.65 | warp 聚合原子后冲突没有消失，时长增加 24.5%。 |
| V9→V10，改进 global store 合并，规则估算 48.85% | 24.61→34.83 | a_map 的未合并比例 68%→61%，总 sector 反增，issued instructions 为 101888→590288，约 5.79 倍；时长增加 41.5%。 |
| V9→V11-A，降低 barrier stall，规则估算 45.27% | 24.61→30.78 | warp 周期/指令约降 43%，achieved occupancy 约 64%→21%，时长增加 25.1%。 |

另看 V7→V9（V9 含四份各 256 个 INT32 的 histogram 副本共 4 KiB，外加 1 KiB 合并区）：`eligible warps/scheduler` 从 0.31 升至 0.47（约 +52%），`warp cycles/issued instruction` 从 49.33 降至 44.11（约 −10.6%），但 Graph 耗时仍为 24.62 µs 对 24.61 µs，计数改善未转化为可辨时延收益。以 V10 为例，规则估算的 48.85% 基于原状态推算，而实测增幅 `34.83 / 24.61 − 1 ≈ +41.53%` 来自实现后的 Graph 墙钟时长，二者不能混用。

## 相关条目

[占用预算、周期和计数归一化](E40006-occupancy-and-counter-rollups.md) · [NCU 的相关 ID、绝对 PC 和源码](E40007-pc-correlation-and-source-lines.md)

[B300 NCU 2026.1 校准字段与分母](../2026.1/E40017-calibration-denominators-and-metric-scope.md#calibration) · [超过 100% 的 L2 hit、短核与失效前置条件](../2026.1/E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)
