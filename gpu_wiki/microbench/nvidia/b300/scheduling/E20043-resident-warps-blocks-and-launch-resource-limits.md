# E20043 驻留 warp、CTA 与各级资源预算

以 256 threads/CTA、128 reg32/thread、65,536 B shared 为例，加上每 CTA 的 1,024 B 后需 66,560 B；每块 8 warp、32,768 reg32。warp 槽/CTA 上限/寄存器/shared 分别允许 8/32/2/3 块，取最小为 2 CTA/SM，即理论 25% warp occupancy。

**用函数寄存器、静态/动态 shared、每 CTA 预留如何核对能否 launch？**

<a id="rejected-register-blocks"></a>

## 稀疏 warp 掩码下的整块寄存器预算

GPU1，独占，ILP64、拟执行 1536 轮，均无 spill。分配按整个 CTA 的静态线程数预留寄存器，随后才以 warp 掩码选发射者。三次 launch 均被拒绝，速率栏留空。

| 指令 | threads/CTA | warp 掩码 | 寄存器/thread | 裸乘 regs/CTA | lane-op/cyc/SM |
| --- | --- | --- | --- | --- | --- |
| HFMA2 | 928 | 0x11111111 | 77 | 71456 | |
| HFMA2 | 1024 | 0xffffffff | 77 | 78848 | |
| CVT_BF16X2 | 1024 | 0xffffffff | 79 | 80896 | |

第一行有 29 个 warp。按每 warp 256 寄存器取整，每 warp 需 ceil(77×32/256)×256=2560 个，整个 CTA 需 74240 个，超过 65536。只让 8 个 warp 做 HFMA2 仍使用同一份 CTA 静态资源。

<a id="carveout-threshold"></a>

## 显式 carveout 与 L1 延迟转折

在 B300 对每一档显式 shared carveout 请求扫描工作集，取最后一个平均载入低于 **165 cyc/load** 的点为有效 L1 下界。请求 0/12/25/37/50/62/75/87/100% 的下界分别为 240/240/208/160/128/96/56/24/24 KB（原单位）。50% 时 128 KB 仍通过，下一点 144 KB 已跨阈值，所以转折在 (128,144] KB。实验通过 cudaFuncAttributePreferredSharedMemoryCarveout 设置请求，以 8…288 KB 工作集作串行指针追逐，每次载入产生下一次的索引，ILP 为零。同卡参考延迟 L1/L2 为 36/293 cyc，阈值取近似中点 165 cyc。0% 与 12% 的下界相同，87% 与 100% 也相同；约 32 KB/12.5 个百分点只是整体变化尺度。只改变动态 shared 字节的结果还混入驱动的 carveout 选择。

附表末列以假设的约 256 KB 统一池减去下界；100% 得 232 KB，是模型差额。启动预算须使用设备属性，例如另一部署的 233472 B/SM = 228 KiB。[九档下界、转折范围及差额](E20043-carveout-working-sets.tsv)

<a id="dynamic-shared-residency"></a>

## 每 CTA 申请多少动态 shared 会从两块降到一块？

在 CC 10.3、driver 580.105.08、nvcc 13.2.51 上，历史探针以 1 KiB 步长改变每块声明的 dynamic shared，查询 `cudaOccupancyMaxActiveBlocksPerMultiprocessor`。下列 CTA/SM 是驱动对该函数返回的最大可驻留数；实际运行中的活跃块数需另有计数或时间序列。每块预留 1024 B，每 SM 有 233472 B。在所试 kernel 上，两块各可声明 115712 B（113 KiB），因为 2×(115712+1024)=233472；每块改成 114 KiB 时，2×(116736+1024)=235520 B，只余一块。三块降两块也有独立边界：75 KiB 动态量加 1 KiB 预留，每块 76 KiB，恰容三块；76 KiB 动态量则只容两块。零动态量时驱动对该 kernel 返回 16 CTA/SM，还受其余启动资源约束。此处的 KiB 是每块声明量，前表的 KB 是用于探测 L1 的工作集。 函数超过默认每块额度时须设置 opt-in，并合并静态、动态 shared 及其余资源核准驻留。[每块默认与 opt-in、每 SM 容量](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#execution-limits) · [单次 NCU 的实际分配与理论 occupancy](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources)

<a id="shared-memory"></a>

## shared 容量、档位与限制

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / 带宽 / smem2tmem | 18.5 TB/s 实测 | dimensions=[128x256] |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / SMEM l1 read legacy | 745.0 B/cyc/SM 未确定 / 程序/模型引用，代码/跨架构表 |
| 带宽 / 速率 / 带宽 / smem2tmem | 18.5 TB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 容量 / shared 字节数 | B 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| 全卡 shared 总量（字段 KB） | 37888 据规格推导 |
| 容量 / shared / 分配粒度（B） | 128 未确定，代码/跨架构表 |
| 容量 / shared / 每 CTA opt-in 上限（B） | 232448 未确定，代码/跨架构表 |
| 容量 / shared / 每 CTA 预留（B） | 1024 未确定，代码/跨架构表 |
| 容量 / shared / total | 233472 未确定，代码/跨架构表 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.smem` | 矩阵共享内存描述符以 64 bit 编码基址、步长、布局版本和 swizzle。 源示意的 32/64/128 B 模式取决于描述符类型和编码，共享 SRAM 池、每 SM 及每 block 限额分列。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| smem | 矩阵共享内存描述符以 64 bit 编码基址、步长、布局版本和 swizzle。 源示意的 32/64/128 B 模式取决于描述符类型和编码，共享 SRAM 池、每 SM 及每 block 限额分列。 |

**按已知横轴取点，未知轴保留顺序**

| 曲线 | 返回下标 → 原值 | 单位、来源与测量轴 |
| --- | --- | --- |
| 显式 shared carveout 请求，0…100% | [九档有效 L1 工作集](#carveout-threshold) | KB，阈值 <165 cyc/load。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 容量 / shared / budget scope | per_sm 实测 | — |
| 容量 / shared / carveout step | 32 KB_of_L1_per_12.5pct_carveout 实测 | probe=[carveout_probe]，dimensions=[288 KB] |
| 容量 / shared / effective l1 kb | KB 无单标量，实测 | probe=[carveout_probe] |
| 容量 / shared / effective l1 kb / derived unified l1 smem kb | 约 256 KB，由有效工作集及可用 shared 推算 | 随机替换及组相联会影响有效容量下界。参见[九档扫描](#carveout-threshold)。 |
| 容量 / shared / 分配粒度（B） | 128 B 实测 | — |
| 容量 / shared / max dynamic smem 1cta bytes | 232448 B 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] |
| 容量 / shared / max dynamic smem 2cta bytes | 115712 B 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] |
| 容量 / shared / occupancy ladder | 每 SM 的 SMEM 预算整除每 block 的动态请求与预留量之和。 实测 | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] |
| 容量 / shared / 每 CTA opt-in 上限（B） | 232448 B/block 实测 | — |
| 容量 / shared / 每 CTA 预留（B） | 1024 B 实测 | — |
| 容量 / shared / tma write path shares lsu read port | False 实测 | gpu=[GPU2]，workload=[nrep=4000, warp 共同原点, grid=1]，并发访存与资源占用对照 |
| 容量 / shared / total | 233472 B/SM 实测 | dimensions=[228KB] |

**历史技术参数**

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 每 SM 与每 block 均最多 64 K × 32-bit 寄存器，每线程最多 255。 SM 共享内存 228 KB，单 block 227 KB，bank 32，统一数据缓存 256 KB，可配置 SMEM carveout。 | KB 按表，脚注 3 要求超过 48 KB/block 时采用动态共享内存并显式 opt-in。 上限不能直接替代 kernel 分配数。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / shared / bank stride bytes | 4 据规格推导 | — |
| SM / shared / banks | 32 实测 | — |
| SM / shared / capacity kb per sm | 256 实测 | — |
| SM / shared / encoding / LBO | "主维步长" 据规格推导 | — |
| SM / shared / encoding / SBO | "次维步长" 据规格推导 | — |
| SM / shared / encoding / base | "SMEM 基址（编码后的）" 据规格推导 | — |
| SM / shared / encoding / swizzle | 列出的 swizzle 选择为无、32 B、64 B、128 B。 能否用于具体张量与布局需查描述符和对应操作的合同。 据规格推导 | — |
| SM / shared / encoding / version | "descriptor 版本" 据规格推导 | — |
| SM / shared / l1 latency cycles | 29 实测 | — |
| SM / shared / static default kb | 48 据规格推导 | — |
| SM / subpartition / ldst unit / smem ld throughput bytes per cycle per sm | 90.7 实测 | — |

<a id="registers"></a>

## 寄存器数量、粒度与取整

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 容量 / REG 32b | reg32 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| total register per chip kb | 无单标量，未确定 |
| 容量 / 寄存器 / 分配粒度 | 256 未确定，代码/跨架构表 |
| 容量 / 寄存器 / total | 65536 未确定，代码/跨架构表 |
| warp alloc gran | 4 warp 据规格推导，代码/跨架构表 |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.register_file` | 设备报告 65536 个 32-bit reg/SM，作者 FFMA 三源与 FADD/FMUL 双源均约 107.8 ops/cyc/SM，只能说明该工作负载未见额外读惩罚。 物理 bank / 读口数被 collector/reuse 遮蔽。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.register_file` | 与对方双向连接 fp64_pipe、gpu.gpc.tpc.sm.subpartition.fp32_pipe、gpu.gpc.tpc.sm.subpartition.int_pipe、gpu.gpc.tpc.sm.subpartition.ldst_unit、sfu。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.subpartition.register_file` | 数据流向 gpu.gpc.tpc.sm.subpartition.tensor_core。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| register file | 设备报告 65536 个 32-bit reg/SM，作者 FFMA 三源与 FADD/FMUL 双源均约 107.8 ops/cyc/SM，只能说明该工作负载未见额外读惩罚。 物理 bank / 读口数被 collector/reuse 遮蔽。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| Nsight Compute 2025.4.1 模型给 registers_per_sm=65536、reg_allocation_unit_size=256、reg_allocation_granularity=warp、warps_allocation_granularity=4。 | GB11x 是该模型的家族标签，参数源为离线模型。 实际资源错误码未提供。 |
| 138 regs/thread，416/448 线程的模型 registers/block 分别 59904/64512，模型均分配 0 CTA。 将同形状改成 128 regs 时各 1 CTA，138 regs、384 线程也是 1 CTA。 | 控制 SMEM 配置 233472 B、申请 SMEM 0 B、1 个 barrier。 模型在零占用时列四种 limiter，该结果进一步支持资源门禁假设，不能还原原 launch error。 |

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 容量 / 寄存器 / 分配粒度 | 256 reg32/warp 实测 | workload=[warp 取整单元] |
| 容量 / 寄存器 / budget scope | per_sm 实测 | — |
| capacity.registers.setmaxnreg_range · /value/0 · 容量 / 寄存器 / setmaxnreg range | 24 reg32/thread 实测 | — |
| capacity.registers.setmaxnreg_range · /value/1 · 容量 / 寄存器 / setmaxnreg range | 256 reg32/thread 实测 | — |
| 容量 / 寄存器 / total | 65536 reg32/SM 实测 | — |

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| register_file_kb_per_sm | 256 KB/SM |
| register_file_kb_total | 40960 KB |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / register file / banks | 无单标量，缺实测 | [SASS] |
| SM / subpartition / register file / read ports per bank | 无单标量，缺实测 | — |
| SM / subpartition / register file / regs per sm | 65536 实测 | — |
| SM / subpartition / register file / size per sm kb | 256 实测 | — |
| SM / subpartition / register file / write ports per bank | 无单标量，缺实测 | — |

<a id="occupancy"></a>

## 寄存器、shared 与常驻上限

**按给定资源或峰值推导**

| 计算对象与参数 | 计算结果 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| 理论驻留 | — | — | 各算线程/warp 槽、块数上限、分配粒度后的寄存器和共享内存容量，取限制驻留的最小值。 |
| 理论驻留 regs 128 smem 65536 threads 256 | blocks_per_sm=2，warps_per_sm=16，occupancy_pct=25.0 | 输入 regs_per_thread=128，输入 smem_bytes_per_block=65536，输入 threads_per_block=256，limits_per_sm / warp_slots=8，limits_per_sm / hw_block_slots=32，limits_per_sm / registers=2，limits_per_sm / smem=3，取整中间量 warps_per_block=8，取整中间量 regs_per_warp_rounded=4096，取整中间量 regs_per_block=32768，取整中间量 smem_per_block_rounded=66560 | 各算线程/warp 槽、块数上限、分配粒度后的寄存器和共享内存容量，取限制驻留的最小值。 |

| 配置或入口 | 实际字段、单位与限制 |
| --- | --- |
| cfbi::rows_kernel | ctas_per_sm=2 CTA/SM，dynamic_smem=0 B，label=api，registers=128 regs/thread，static_smem=8192 B，threads=256 |
| cfbi::ref::rows_kernel | ctas_per_sm=6 CTA/SM，dynamic_smem=0 B，label=api，registers=40 regs/thread，static_smem=8192 B，threads=256 |
| carveout/b300 | kernel=cfbi::rows_kernel，label=实测，reports=6，shared_mem_config_bytes=65536 |
| launch/b300 | commit=800250b，dynamic_smem=0 B，label=source，path=，threads=256 |
| production/b300 | arch=sm_103a |
| production/b300/base | label=compiler，registers=128 regs/thread，same_as_conda=True，spill_loads=8，spill_stores=12，stack=112，static_smem=8192 B |
| production/b300/reference | label=compiler，registers=40 regs/thread，same_as_conda=False，spill_loads=0，spill_stores=0，stack=0，static_smem=8192 B |
| b300 | commit=800250b，label=api，registers_per_sm=65536，reserve_per_cta=1024，shared_per_sm=233472，sm_count=148，threads_per_sm=2048 |
| base | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=api，dynamic_bytes=0，formula=row_smem，l1_after_measured_carveout_bytes=196608，l1_after_measured_carveout_label=model，l1_label=arithmetic，l1_upper_bound_bytes=243712，label=compiler，per_cta_bytes=9216，slack_bytes=215040，static_bytes=8192，static_within_cap=True，two_ctas_bytes=18432，two_ctas_fit=True |
| e_tile | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=67584，formula=row_smem + e_tile，l1_label=arithmetic，l1_upper_bound_bytes=108544，label=arithmetic，per_cta_bytes=76800，slack_bytes=79872，static_bytes=8192，static_within_cap=True，two_ctas_bytes=153600，two_ctas_fit=True |
| kd_tile | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=0，formula=row_smem + kd_tile，l1_label=arithmetic，l1_upper_bound_bytes=178176，label=arithmetic，per_cta_bytes=41984，slack_bytes=149504，static_bytes=40960，static_within_cap=True，two_ctas_bytes=83968，two_ctas_fit=True |
| a_fragments | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=0，formula=row_smem + a_fragments，l1_label=arithmetic，l1_upper_bound_bytes=231424，label=arithmetic_with_plan_estimate，per_cta_bytes=15360，slack_bytes=202752，static_bytes=14336，static_within_cap=True，two_ctas_bytes=30720，two_ctas_fit=True |
| e_tile_a_fragments | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=67584，formula=row_smem + e_tile + a_fragments，l1_label=arithmetic，l1_upper_bound_bytes=96256，label=arithmetic_with_plan_estimate，per_cta_bytes=82944，slack_bytes=67584，static_bytes=14336，static_within_cap=True，two_ctas_bytes=165888，two_ctas_fit=True |
| e_tile_kd_tile_aliased_with_a_fragments | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=67584，formula=row_smem + e_tile + max(kd_tile, a_fragments)，l1_label=arithmetic，l1_upper_bound_bytes=43008，label=arithmetic_with_plan_estimate，per_cta_bytes=109568，slack_bytes=14336，static_bytes=40960，static_within_cap=True，two_ctas_bytes=219136，two_ctas_fit=True |
| e_tile_kd_tile_a_fragments_without_alias | ctas_per_sm=2 CTA/SM，ctas_per_sm_label=arithmetic_at_the_register_ceiling，dynamic_bytes=67584，formula=row_smem + e_tile + kd_tile + a_fragments，l1_label=arithmetic，l1_upper_bound_bytes=30720，label=arithmetic_with_plan_estimate，per_cta_bytes=115712，slack_bytes=2048，static_bytes=47104，static_within_cap=True，two_ctas_bytes=231424，two_ctas_fit=True |
| /meta/devices/b300 | cc=10.3，gating=True，gpu=NVIDIA B300 SXM6 AC，sm_count=148 |

**静态汇编检查**

| 配置 / 入口 | 寄存器与静态 SMEM | spill loads / stores / stack（字段） | 适用条件和来源 |
| --- | --- | --- | --- |
| base / cfbi::rows_kernel | 128 regs/thread，static 8192 B | 8 / 12 / 112 | the optimised row engine of the base tree · compiler |
| trims / cfbi::rows_kernel | 128 regs/thread，static 8192 B | 24 / 32 / 24 | the trims prototype as committed · compiler · gate_excess/0=spill_loads，gate_excess/1=spill_stores，prototype=row-critical-path-re-pipelining，step=trims |
| e_tile_with_paired_m_loads / cfbi::rows_kernel | 128 regs/thread，static 8192 B | 232 / 428 / 336 | the staged E tile prototype as committed: it also carries the paired-column loads of the M tiles, which are not part of the tile step · compiler · gate_excess/0=stack，gate_excess/1=spill_loads，gate_excess/2=spill_stores，prototype=coalesced-state-access-path，step=e_tile |
| kd_tile / cfbi::rows_kernel | 128 regs/thread，static 40960 B | 60 / 152 / 160 | the chunk-end KD tile prototype as committed · compiler · gate_excess/0=stack，gate_excess/1=spill_loads，gate_excess/2=spill_stores，prototype=chunk-end-row-offload，step=kd_tile |
| single_launch_off / cfbi::rows_kernel<Lb0E> | 128 regs/thread，static 8192 B | 8 / 12 / 112 | the single-launch prototype with the decode path compiled out · compiler · prototype=launch-chain-collapse，step=single_launch |
| single_launch_on / cfbi::rows_kernel<Lb1E> | 128 regs/thread，static 8192 B | 0 / 0 / 96 | the single-launch prototype with the decode path compiled in · compiler · prototype=launch-chain-collapse，step=single_launch |
| operand_swap_off / cfbi::rows_kernel<Lb0E> | 128 regs/thread，static 8192 B | 8 / 12 / 112 | the operand-swap prototype with the swap compiled out · compiler · prototype=operand-swapped-mma-tiles，step=operand_swap |
| operand_swap_on / cfbi::rows_kernel<Lb1E> | 128 regs/thread，static 8192 B | 16 / 20 / 48 | the operand-swap prototype with the swap compiled in · compiler · gate_excess/0=spill_loads，gate_excess/1=spill_stores，prototype=operand-swapped-mma-tiles，step=operand_swap |
| value_split_128 / cfbi::rows_kernel<Li128E> | 128 regs/thread，static 8192 B | 8 / 12 / 112 | the value-split prototype with one slice of 128 value columns · compiler · prototype=value-split-decode-ctas，step=value_split |
| value_split_64 / cfbi::rows_kernel<Li64E> | 128 regs/thread，static 8192 B | 12 / 12 / 80 | the value-split prototype with slices of 64 value columns · compiler · gate_excess/0=spill_loads，prototype=value-split-decode-ctas，step=value_split |
| value_split_32 / cfbi::rows_kernel<Li32E> | 128 regs/thread，static 8192 B | 12 / 12 / 80 | the value-split prototype with slices of 32 value columns · compiler · gate_excess/0=spill_loads，prototype=value-split-decode-ctas，step=value_split |
| value_split_16 / cfbi::rows_kernel<Li16E> | 128 regs/thread，static 8192 B | 24 / 32 / 96 | the value-split prototype with slices of 16 value columns · compiler · gate_excess/0=spill_loads，gate_excess/1=spill_stores，prototype=value-split-decode-ctas，step=value_split |
| reference / cfbi::ref::rows_kernel | 48 regs/thread，static 8192 B | 0 / 0 / 0 | the frozen reference row engine · compiler |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

Moral 实验机的默认共享内存 49,152 B/block，opt-in 上限 232,448 B/block，全 SM 233,472 B。 每 CTA 预留 1,024 B。 CC 10.x 每 SM 与每 block 的寄存器上限各为 65,536 个 32-bit 寄存器。 函数寄存器、静态/动态 SMEM、carveout 与分配粒度共同限制驻留。 FlashKDA 的 2/6 CTA/SM 是另一对特定函数的 occupancy API 结果。

条件与窗口：[clock64, cudaEvent, 148 CTA, NREP=8000, cc10.3]

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| identity / die layout | "dual-die" 实测 | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 启动阶段 / mma cold latency cyc | 733 实测 |
| 启动阶段 / tcgen05 launch overhead cyc | 507 实测 |
| 启动阶段 / tma cold latency cyc | 1550 实测 |
| 容量 / warps / max blocks per sm | 32 未确定，代码/跨架构表 |
| 容量 / warps / total | 64 未确定，代码/跨架构表 |
| cc | sm_103 实测 / 程序/模型引用，代码/跨架构表 |
| cluster nonportable max | 16 CTA 据规格推导，代码/跨架构表 |
| cluster portable max | 8 CTA 据规格推导，代码/跨架构表 |
| max threads per sm | 2048 thread/SM derived，代码/跨架构表 |
| name | "B300" 实测，代码/跨架构表 |
| sm per gpc | [16, 18, 18, 18, 18, 20, 20, 20] SM/GPC 实测，代码/跨架构表 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| hwinfo / FP32 FMA PER CYC SM | 128.0 FMA/cyc/SM 据规格推导，代码/跨架构表 | — |
| sm 103 / name | "B300 / GB110 (Blackwell Ultra, sm_103)" 实测，代码/跨架构表 | — |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Blackwell Ultra GPU | 2 dies，208B transistors（TSMC 4NP），NV-HBI 带宽 10 TB/s，系列可达 160 SM 和 288 GB，原脚注称启用 SM 和 HBM 容量随 SKU 而异。 dies，billion transistors，TB/s，SM，GB | Blackwell Ultra GPU，原厂架构级上限，#dual-reticle_design_one_gpu，Fig 1 脚注，#nvidia_gpu_chip_summary_comparison / 表 2 |
| CC 10.3 | warp 32，最多 1024 threads/block，最多 32 blocks、64 warps、2048 threads/SM，标量 FP32:FP64 吞吐比表列 64:1（脚注 2 指 Non-Tensor Core throughputs）。 threads/block，blocks/SM，warps/SM，threads/SM，ratio | CC 10.3，原厂架构可用上限，#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability，10.3 列 |
| sm_103 / GB11x | Nsight Compute 2025.4.1 模型给 registers_per_sm=65536、reg_allocation_unit_size=256、reg_allocation_granularity=warp、warps_allocation_granularity=4。 reg32，warp | sm_103 / GB11x，原厂工具静态模型，实际调用 get_gpu_data(10,3)，模型实现见 occ_so，方法见 occup#ncu_occupancy.get_gpu_data |
| sm_103 | 138 regs/thread，416/448 线程的模型 registers/block 分别 59904/64512，模型均分配 0 CTA。 将同形状改成 128 regs 时各 1 CTA，138 regs、384 线程也是 1 CTA。 regs/thread，threads，regs/block，CTA/SM | sm_103，此处离线计算，无真机运行，此处 原版本记录 /（6 条），occup#ncu_occupancy.OccupancyCalculator.get_resource_utilization |
| CC 10.x，本例代入 10.3 资源 | 每 warp 的寄存器按 256 向上取整。 138×32=4416，实际每 warp 算 4608。 416/448 线程给 13/14 warp，分配记账分别 59904/64512，硬件准入检查对 warp 数按 4 个子分区向上取整，两者各算 16×4608=73728>65536。 该分支会把 CTA 上限置零。 reg32/warp，reg32/CTA | CC 10.x，本例代入 10.3 资源，原厂准入算法＋代入推导，include/cuda_occupancy.h:675–732、1523–1546，cudaOccMaxBlocksPerSMRegsLimit |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致，设备级字段

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_can_use_host_pointer_for_registered_mem | 1.00 CSV 单位行为空 |
| device__attribute_cluster_launch | 1.00 CSV 单位行为空 |
| device__attribute_cooperative_launch | 1.00 CSV 单位行为空 |
| device__attribute_cooperative_multi_device_launch | 1.00 CSV 单位行为空 |
| device__attribute_host_register_supported | 1.00 CSV 单位行为空 |
| device__attribute_limits_max_cta_per_sm | 32.00 CSV 单位行为空 |
| device__attribute_max_block_dim_x | 1024.00 CSV 单位行为空 |
| device__attribute_max_block_dim_y | 1024.00 CSV 单位行为空 |
| device__attribute_max_block_dim_z | 64.00 CSV 单位行为空 |
| device__attribute_max_blocks_per_multiprocessor | 32.00 CSV 单位行为空 |
| device__attribute_max_grid_dim_x | 2147483647.00 CSV 单位行为空 |
| device__attribute_max_grid_dim_y | 65535.00 CSV 单位行为空 |
| device__attribute_max_grid_dim_z | 65535.00 CSV 单位行为空 |
| device__attribute_max_ipc_per_multiprocessor | 4.00 CSV 单位行为空 |
| device__attribute_max_ipc_per_scheduler | 1.00 CSV 单位行为空 |
| device__attribute_max_registers_per_block | 65536.00 CSV 单位行为空 |
| device__attribute_max_registers_per_multiprocessor | 65536.00 CSV 单位行为空 |
| device__attribute_max_registers_per_thread | 255.00 CSV 单位行为空 |
| device__attribute_max_shared_memory_per_block | 49152.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_max_shared_memory_per_block_optin | 232448.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_max_shared_memory_per_multiprocessor | 233472.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_max_threads_per_block | 1024.00 CSV 单位行为空 |
| device__attribute_max_threads_per_multiprocessor | 2048.00 CSV 单位行为空 |
| device__attribute_max_warps_per_multiprocessor | 64.00 CSV 单位行为空 |
| device__attribute_max_warps_per_scheduler | 16.00 CSV 单位行为空 |
| device__attribute_multiprocessor_count | 148.00 CSV 单位行为空 |
| device__attribute_num_schedulers_per_multiprocessor | 4.00 CSV 单位行为空 |
| device__attribute_num_tex_per_multiprocessor | 1.00 CSV 单位行为空 |
| device__attribute_reserved_shared_memory_per_block | 1024.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_warp_size | 32.00 CSV 单位行为空 |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| ctas_per_sm | 2 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| dynamic_smem | 0 byte（字段口径） | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| label | "api" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| name | "cfbi::rows_kernel" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| registers | 128 reg32/thread | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| static_smem | 8192 byte（字段口径） | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| threads | 256 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| ctas_per_sm | 6 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| name | "cfbi::ref::rows_kernel" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| registers | 40 reg32/thread | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| kernel | "cfbi::rows_kernel" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| label | "实测" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| reports | 6 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| shared_mem_config_bytes | 65536 byte（字段口径） | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| commit | "800250b" 字段计数或标签 | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| device | "b300" 字段计数或标签 | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| label | "api" 字段计数或标签 | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| registers_per_sm | 65536 regs/SM | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| reserve_per_cta | 1024 byte（字段口径） | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| shared_per_sm | 233472 byte（字段口径） | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| sm_count | 148 字段计数或标签 | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| threads_per_sm | 2048 字段计数或标签 | B300 (sm_103a compiler values are static)，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| cc | "10.3" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| gating | true 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| gpu | "NVIDIA B300 SXM6 AC" 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |
| sm_count | 148 字段计数或标签 | B300，kernel 配置见同一 api_instances index，0 为 rows_kernel、1 为 ref::rows_kernel。 |

适用范围：b300，arch=blackwell-ultra，sm_arch=sm_103，cc=10.3

**给定实例的参数，实测、规格推导与未知按值标示**

| 值与单位 | 适用范围 |
| --- | --- |
| 列出前代参数切换到 B300 时待重测的时钟、资源或机制，前代值不作新卡观测。 | B300 微测 / sm_103 系列，B300 微测 / sm_103 系列 · 1–9, 10–14, 15–21, 22–35, 36–48, 49–57, 58–68, 69–77, 78–88 |
| 成本模型 schema 和字段定义，供参数溯源，该页不构成设备采样。 | B300 微测 / sm_103 系列，B300 微测 / sm_103 系列 · 1–11, 12–15, 16–18, 19–24, 25–31, 32–38, 39–49, 50–58, 59–64, 65–73, 74–84, 85–112, 113–119, 120–127, 128–133, 134–137, 138–142, 143–143, 144–145, 146–156, 157–163, 164–168, 169–178, 179–185, 186–208, 209–214 |
| 原资料为数据或模型使用导航，synthetic 示例是校验工具的构造数据。 | B300 微测 / sm_103 系列，B300 微测 / sm_103 系列 · 1–2, 3–19, 20–31, 32–56, 57–73, 74–84, 85–87, 88–90, 91–93, 94–96, 97–99 |
| 工具依赖图和 SSA 分析接口，属实现/方法，不形成板卡测量。 | B300 微测 / sm_103 系列，B300 微测 / sm_103 系列 · 1–11, 12–23, 24–36, 37–63, 64–86, 87–105, 106–110, 111–120, 121–133, 134–141, 142–156, 157–170, 171–191 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 2 dies，208B transistors（TSMC 4NP），NV-HBI 带宽 10 TB/s，系列可达 160 SM 和 288 GB，原脚注称启用 SM 和 HBM 容量随 SKU 而异。 | 160 是架构上限。 未取得单 GPU 额定 148、实际 148 所属板卡的公开映射，也未取到 GPC 启用数。 |
| warp 32，最多 1024 threads/block，最多 32 blocks、64 warps、2048 threads/SM，标量 FP32:FP64 吞吐比表列 64:1（脚注 2 指 Non-Tensor Core throughputs）。 | 具名 kernel 的 resident blocks、选择的线程数与 SKU 使用率仍须查询或单测。 |
| 每 warp 的寄存器按 256 向上取整。 138×32=4416，实际每 warp 算 4608。 416/448 线程给 13/14 warp，分配记账分别 59904/64512，硬件准入检查对 warp 数按 4 个子分区向上取整，两者各算 16×4608=73728>65536。 该分支会把 CTA 上限置零。 | 这是明确可复算的失败条件。 原运行的属性、CUDA 错误码和实测 launch 未重取，仍需证实触发了这一分支。 |

<a id="resident-warps"></a>

## 常驻 warp 的资源分母

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 容量 / warps / max blocks per sm | 32 实测 | — |
| 容量 / warps / total | 64 warp/SM 实测 | — |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [同一 NCU action 的寄存器与实际分配量](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#resources)
