# E40017　B300 上怎样选 NCU 2026.1 的校准计数与分母

<a id="calibration"></a>

同一份校准记录中，matmul 的 489,064 次 shared bank conflict 只占 642,651,442 个 shared wavefront 的 **0.07610%**。另一 layernorm 记录的是 7.2%。先确定所问的是额外 wavefront 的份额、每次请求的额外批次，还是完成任务的时长，再选分母。

记录的设备名是 **B300 sm_103a**，工具只标 **Nsight Compute 2026.1**。下表和附表转述 ATH 在实际 kernel 上校准的结果。词表里可用的名字不保证另一次采集携带该字段。本组没有原 Session、逐 action 报告、重放设置、完整几何或 GPU ordinal；GPU1/2 只在另有身份的自测窗使用。[校准量与原 metric 对照表](E40017-metric-calibrations.tsv) · [GPU1/GPU2 的自测窗](E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)

<a id="gb110-collector-dictionary"></a>

## B300 的两个 2026.1 发行构建怎样核对？484 个名字代表什么？

B300 对应芯片 GB110（CC 10.3）。NVIDIA Ubuntu 22.04 x86_64 仓库的两个发行包及各自的 `ncu --version` 输出如下；历史 GPU1/GPU2 摘要仅标注 `2026.1`，无法反推对应表中哪一行。[B300 与 GB110 的对应表](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/latest/supported-gpus.html) · [2026.1 发行说明](https://archive.docs.nvidia.com/nsight-compute/2026.1/ReleaseNotes/index.html#gpu-support)

| 公开日期 | Debian 包名、版本 | 实际 collector |
| --- | --- | --- |
| 2026-03-09 | `nsight-compute-2026.1.0`，2026.1.0.9-1 | **2026.1.0.0 build 37166530** |
| 2026-04-13 | `nsight-compute-2026.1.1`，2026.1.1.2-1 | **2026.1.1.0 build 37634170** |

用各自的 collector 查询下列 11 个基名时，两份 GB110 返回表（含表头、顺序、单位和说明）逐字节相等。484 是 **11 个基名 × 4 种实例汇总 × 11 种计量方式**，适用于这组选定的基名。每项类型为 Counter。查询可在无 GPU 时运行。例如只查总 tensor 的全名可用：

```bash
ncu --query-metrics-mode suffix --chips gb110 --metrics sm__pipe_tensor_cycles_active --csv
```

| 基名（`{,_op_ld,_op_st}` 表示无后缀、读、写三种） | 基础量 |
| --- | --- |
| `l1tex__data_bank_conflicts_pipe_lsu_mem_shared{,_op_ld,_op_st}` | 由对应 shared 操作产生的 bank conflict 个数 |
| `l1tex__data_pipe_lsu_wavefronts_mem_shared{,_op_ld,_op_st}` | 对应 shared 操作在 L1TEX data stage 处理的 wavefront 个数 |
| `sm__cycles_active`、`sm__cycles_elapsed` | 至少有一个 warp 在途的 SM 周期、SM 经过的全部周期 |
| `sm__pipe_tensor_cycles_active`、`sm__pipe_tc_cycles_active`、`sm__pipe_tensor_subpipe_imma_cycles_active` | Tensor (All)、TC 管线、Tensor 的 IMMA 子管线各自的活动周期 |

完整名称先接 `.avg`、`.min`、`.max` 或 `.sum`，表示在相应单元实例上平均、取最小、取最大或求和；再选择下表的一种尾项。有活动/经过百分数时应对照同一基名同一 roll-up。[校准用的 23 个完整指标及其单位](E40017-gb110-metrics.tsv) · [2026.1 Profiling Guide 的 metric entities](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#metrics-entities)

| roll-up 后的尾项 | 表示的量 |
| --- | --- |
| 空 | 该计数本身。shared 项单位栏为空（事件个数），SM 计数单位 cycle |
| `.peak_sustained` | 该单元的持续峰值率 |
| `.peak_sustained_active`、`.peak_sustained_elapsed` | 单元活跃期间、全部经过期间所对应的持续峰值基数 |
| `.peak_sustained_active.per_second`、`.peak_sustained_elapsed.per_second` | 上述两种峰值按每秒表示 |
| `.per_cycle_active`、`.per_cycle_elapsed`、`.per_second` | 观测量按单元活跃周期、全部经过周期或秒归一 |
| `.pct_of_peak_sustained_active`、`.pct_of_peak_sustained_elapsed` | 占各自窗口持续峰值的百分比 |

<a id="gb110-shared-rule"></a>

## 汇总冲突占比和自动提示里的「几路」能互换吗？

同一 warp 的 shared 请求可拆成多个 wavefront 分拍处理。无后缀总冲突与总 wavefront 除读写外，还包含原子、LDGSTS、UMEMSETS 等操作；`_op_ld` 覆盖 LDS、LD、3D attribute loads 和 LDSM，`_op_st` 覆盖 STS、ST、3D attribute stores 和 STSM。未确认只有读写两类前，不能用两方向之和代替总计。

两版发行包内的 `SharedMemoryConflicts.py` 使用同一套计算：
- **冲突占比与提示阈值**：对存在实际 requests 的读/写方向，分别取 `_op_ld.sum` 或 `_op_st.sum` 的 `100 × bank_conflicts / wavefronts`，达到 **10%** 即触发提示（有 L1TEX 父权重时，估计收益再乘其 `utilization / 100`）。
- **平均路数（ways）**：另按 `wavefronts / requests` 计算，其中 requests 来自 `smsp__sass_inst_executed_op_shared_ld.sum`（读侧另加 `smsp__inst_executed_op_ldsm.sum`）或 `smsp__sass_inst_executed_op_shared_st.sum`。
- **缺省回退**：该规则将缺失的可选字段回退为 `0`（requests 为 0 时跳过，wavefronts 为 0 时给 `0.0`），因此诊断旧报告仍须区分未采、`n/a`、真实零与零分母。[Shared Memory 表的口径](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#shared-memory)

例如某只含读写的构造窗：读为 10 次冲突 / 40 wavefront（25%），写为 2 / 60（3.33%），总占比为 `12 / 100 = 12%`；若直接对两方向百分比求算术平均（14.17%）会错配权重。历史 matmul 汇总对得 **0.07610097%**（无法拆出各方向），layernorm 的 7.2% 则缺原始整数组合。[公开同核 stride 的时间和 stall](E40019-workload-preconditions-and-profiler-windows.md#shared-stride-reference)

<a id="gb110-tensor-chart-and-rule"></a>

## CC 10.3 在 Tensor 图表和 High Pipe Utilization 规则中各走哪条路径？

两版 `ComputeWorkloadAnalysis.section` 的 active 和 elapsed 图都列 **Tensor (All)** 与 **TC**，分别用 `sm__pipe_tensor_cycles_active` 和 `sm__pipe_tc_cycles_active`。TC 的图表筛选明列 CC 100、**103**、110；Tensor (All) 改用 `_v2` 的条件仅是 CC 89。两版 `HighPipeUtilization.py` 的 TC 点评候选却只列 100–100、110–110，CC 103 不入选该 TC 分支。Update 1 修过 High Pipe Utilization 规则，仍保留此筛选。于是 GB110 的 TC 字段能查询、在图表上有定义，同时自动点评可不提 TC。Tensor (All) 也不区分执行的 MMA opcode。[Update 1 的规则修订](https://archive.docs.nvidia.com/nsight-compute/2026.1/ReleaseNotes/index.html#updates-in-2026-1-1)

例如构造一个 tensor 管线的 `.avg` 为 240 cyc 的窗，同一计数的 `.avg.peak_sustained_active` 为 400 cyc、`.avg.peak_sustained_elapsed` 为 600 cyc，则 active=60%，elapsed=40%。GPU2 的 BF16 warp MMA 分别在默认和 deep + SASS 窗报 **93.78% / 93.74%**，都是 active。两次均缺同窗的峰值基数与 elapsed，无法反算管线活动周期或 elapsed 百分数。[GPU2 的 BF16 输入与两个采集窗](E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)

<a id="one-action-collection"></a>

## 要验证八个字段，如何保留一次可配对的采集？

保留原 `.ncu-rep`、Session 和 raw 导出，以同一设备、输入、kernel、匹配序号与 range/action 串起全部字段。下例是在 B300 上执行的模板（按负载替换 `./application`、kernel 名与匹配序号），一次采齐无方向筛选的 shared 两计数、ATOM/RED、活跃线程、分支一致性、Tensor 的 active/elapsed，并附方向冲突/wavefront、规则所用的三项 requests 与 Tensor 峰值基数：

```bash
bank=l1tex__data_bank_conflicts_pipe_lsu_mem_shared
wave=l1tex__data_pipe_lsu_wavefronts_mem_shared
te=sm__pipe_tensor_cycles_active.avg
req=l1tex__t_requests_pipe_lsu_mem_global_op
m="$bank.sum,$wave.sum,${req}_atom.sum,${req}_red.sum"
m="$m,smsp__thread_inst_executed_per_inst_executed.ratio,smsp__sass_average_branch_targets_threads_uniform.pct"
m="$m,$te.pct_of_peak_sustained_active,$te.pct_of_peak_sustained_elapsed"
m="$m,${bank}_op_ld.sum,${wave}_op_ld.sum,${bank}_op_st.sum,${wave}_op_st.sum"
m="$m,smsp__sass_inst_executed_op_shared_ld.sum,smsp__sass_inst_executed_op_shared_st.sum,smsp__inst_executed_op_ldsm.sum"
m="$m,$te,$te.peak_sustained_active,$te.peak_sustained_elapsed,gpu__time_duration.sum"
ncu --version
ncu --devices 0 --kernel-name matmul_kernel4 --launch-skip 0 --launch-count 1 \
    --replay-mode kernel --cache-control all --clock-control boost \
    --metrics "$m" --export b300-one ./application
ncu --import b300-one.ncu-rep --page session
ncu --import b300-one.ncu-rep --page raw --csv --print-units base
```

同时记 UUID、grid/block、driver、时钟实况、cache 和 replay 控制、实际 pass 数及重复次数。一次 action 可能需要多个 pass；短核的调度、缓存或时钟变化会影响不同 pass 所得比率。SDK 可查只说明该名称对 GB110 有定义；原 Session、重复样本和 raw 行才确定特定历史 action 上哪些值收集成功及其分散度。[2026.1 CLI 的 replay 和控制选项](https://archive.docs.nvidia.com/nsight-compute/2026.1/NsightComputeCli/index.html) · [多 pass 的精度边界](https://archive.docs.nvidia.com/nsight-compute/2026.1/ProfilingGuide/index.html#range-and-precision)

## 计数很大或为零时要查哪一项？

| 读者的问题 | 记录中的量 | 同一 launch 怎样判读 |
| --- | --- | --- |
| shared 拆成很多批次了吗？ | 同一 LSU shared 路径的额外冲突数 `l1tex__data_bank_conflicts_pipe_lsu_mem_shared.sum` / 总 wavefront `l1tex__data_pipe_lsu_wavefronts_mem_shared.sum` | matmul_kernel4 为 100 × 489064 / 642651442；layernorm_kernel3 仅存 7.2%，两列整数均未给出。分母为零则比率无定义。要问每条请求多几批，应另取同方向的 requests。 |
| 有原子或线程利用损失吗？ | 两核各报 global ATOM requests=0、RED requests=0、平均 32 threads/warp-inst、branch uniform=100% | 两类请求都看。不返回原值的 atomicAdd 可能计入 RED。后两项分别量每条已执行 warp 指令的活跃线程、分支目标的一致性。平均值不能定位某个 PC。附表给六个确切名字。 |
| 哪个方向占了更多 DRAM 字节？ | vecadd 的 `dram__bytes_read.sum / dram__bytes_write.sum` = 2.23 | 等宽元素执行两读一写，逻辑字节比为 2。缺绝对 bytes、时长或写分母为零时不能由 2.23 求 GB/s。 |
| 128 regs/thread 意味着 spill 吗？ | matmul_kernel4 的 launch 寄存器 128、LSU local load 0 B；未报 local store 字节 | 结合两方向 local bytes、相同目标的 ptxas spill 结果及 local 指令。栈或局部数组也可能访问 local。 |
| GELU 的 33.1% 应算哪种 stall？ | `smsp__issue_active.avg.pct_of_peak_sustained_active` = 66.9% | 100−66.9=33.1，分母为 active，不含未活跃周期。按此窗能说有多少未发射，分给 scoreboard、barrier 等原因还要各自的计数或采样。 |
| 填了多少 shared，会限制驻留吗？ | `launch__shared_mem_per_block_driver`、`_dynamic`、`_static` 三个全名见表；此 CSV 的单位均按 B/block 读 | 分开记 driver、启动时 dynamic 和编译 static。对照 launch 的 occupancy limit 与设备资源取整，不能把 driver 单列解释为三项之和。 |
| 访存合并、occupancy 或 TMEM 有浪费吗？ | 有效全局 load/store 字节占 sector 容量的估计曾报 32%；achieved warp occupancy 字段和 GEMM 的非零 TMEM allocation 各有独立量 | 按 ld/st 方向比同一窗的有用字节与 sector 容量；32% 没有原整数，不能设为跨核阈值。allocation 是分配量，流量与吞吐需另外计。 |

## 能否把 SM 和 Tensor 的峰值百分数相比较？

比较整个 action 先取 `sm__throughput.avg.pct_of_peak_sustained_elapsed` 和 `sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_elapsed`。若第二列仅有 `sm__pipe_tensor_cycles_active.avg.pct_of_peak_sustained_active`，其平均采用活跃周期，排除了无驻留 warp 的周期。两者各自的 sustained peak 仍指各自的硬件资源。缺对应 elapsed 时保留缺值，勿把混合分母取 max 后判断整窗饱和。曾试用的 HMMA 变体返回 n/a；通用 tensor 字段本身不编码发射的指令。经典 BF16 `mma.sync` 在自测中同样报出 93.78% active，确认 opcode 要核该二进制和实际 kernel。[经典 MMA 的工作量与两个窗口](E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)

| 可独立辨认的其他来源 | 该来源实际含有什么 |
| --- | --- |
| 固定 H100 PCIe attention，2025.1.1.0 build 35528883 | tensor elapsed 为 57.9798617%，同族 active 缺；六个 shared/branch/atom 校准字段全缺，DRAM 读写也缺。[H100 的 action 与导出差集](../../nvidia-sm90/2025.1.1.0/E40008-h100-pcie-traffic-and-stall-metrics.md#export-versus-sdk) |
| 公开 GB300 研究，报告设备 B300 SXM6 AC，2025.4.0.0 build 36690805 | 34 个独立 action 中 34 有 duration、28 有成对 DRAM read/write，六个校准字段和上述两个 tensor 字段均为 0/34 个 action 携带。热 4096³ 的一次实测为 (43,549,696+67,417,088) B / 84,864 ns。[原 action 的 GB/s](../2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot) |
| CycleScope 的 500 个 case，2026.1.1.0 build 37634170 | 每案三次 `sm__cycles_active.max` 周期摘要。它的精确生产版不能补到本页的 2026.1。[case、launch 与 cycle](../2026.1.1.0/E40009-active-cycles-case-identity.md) |

报告去重也影响「多少个 action 有字段」。上述 34 份公开报告仅有 18 个不同文件名，同名报告在不同实验目录可有不同字节。应按完整实验路径与报告内容摘要识别原件，再核 range/action；只按 basename 取末项会把不同窗口合并。

## FP32 结果超过旧峰值该检查什么？

FP32 FFMA 的结构模型为 `2 FLOP/FMA × 128 FMA/(cycle·SM) × SM数 × SM时钟(GHz) / 1000` TFLOP/s。旧系数 `115.4` 推出 69.3 TFLOP/s，低于 8 条独立链的观测值 72.75；GPU1 报告的结构参考为 76.98、测试清单另记 76.85（对应占比 94.51% 与 94.66%），校准摘要取约 77.0，但它们缺可合并为同一时钟窗的依据。

建模代码另取“结构值 × 0.95 并四舍五入到一位”作为可达参考（0.95 是软件近似）。实测方面，独立混合负载为 87 op/cyc/SM，纯 FFMA 负载约 128 FP32 元素/cyc/SM。预测特定 kernel 时，先确认指令组合、有效工作、启用 SM 数与时钟。[E20007 的 FP32 指令与驻留对照](../../../../microbench/nvidia/b300/arithmetic/E20007-fp32-alu-dependencies-and-issue-rate.md) · [B300 卡的板型与整卡精度](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#compute)
