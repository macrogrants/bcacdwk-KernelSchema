# E20042 设备查询、实例身份与拓扑

Moral 的实机为 B300 SXM6 AC，PCI device/subsystem vendor/subsystem device 是 3182/10DE/20E6（十六进制），148 SM。记录 NVIDIA L20D 与 CC 10.3 的另一部署缺乏足以确定 B300 SKU 的字段。

**如何从同一实机读出 SM、GPC、数组/纹理属性和 MIG 范围？**

<a id="instance-query"></a>

## 同一实例的设备与查询字段

Moral 的设备属性按 CSV 列读。 CUDA 能力表、occupancy 模型与编译工具的接受条件分别标来源及版本。

用共享内存时，Moral 单个 block 默认 49,152 B，opt-in 可达 232,448 B，每个 SM 为 233,472 B。 寄存器准入还要看按 warp 分配的取整，138 reg32/thread 的 416 线程案例给出静态记账与准入检查的差别。

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| cudaDeviceProp::totalGlobalMem，multiProcessorCount | CUDA 查询的 totalGlobalMem 以 bytes 给设备可用 global memory，multiProcessorCount 给设备 SM 数，l2CacheSize 以 bytes，uuid 是 16-byte 标识。 bytes，SM，bytes/UUID | cudaDeviceProp::totalGlobalMem，multiProcessorCount，原厂字段定义，#structcudaDeviceProp_1983c292e2078dd5a4240f49c41d647f3，multiProcessorCount、l2CacheSize、uuid 各具名成员 |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 份报告来自同一台机器；这些设备字段没有附单位。

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_architecture | 416.00 |
| device__attribute_can_flush_remote_writes | 0.00 |
| device__attribute_can_tex2d_gather | 1.00 |
| device__attribute_can_use_stream_wait_value_nor | 1.00 |
| device__attribute_can_use_stream_wait_value_nor_v1 | 0.00 |
| device__attribute_chip | 419.00 |
| device__attribute_compute_capability_major | 10.00 |
| device__attribute_compute_capability_minor | 3.00 |
| device__attribute_compute_mode | 0.00 |
| device__attribute_compute_preemption_supported | 1.00 |
| device__attribute_concurrent_kernels | 1.00 |
| device__attribute_concurrent_managed_access | 1.00 |
| device__attribute_confidential_computing_mode | No-CC |
| device__attribute_device_index | 数值未公开 |
| device__attribute_display_name | NVIDIA B300 SXM6 AC |
| device__attribute_generic_compression_supported | 1.00 |
| device__attribute_gpu_overlap | 1.00 |
| device__attribute_handle_type_fabric_supported | 1.00 |
| device__attribute_handle_type_posix_file_descriptor_supported | 1.00 |
| device__attribute_handle_type_win32_handle_supported | 0.00 |
| device__attribute_handle_type_win32_kmt_handle_supported | 0.00 |
| device__attribute_host_native_atomic_supported | 0.00 |
| device__attribute_implementation | 419.00 |
| device__attribute_integrated | 0.00 |
| device__attribute_ipc_event_supported | 1.00 |
| device__attribute_kernel_exec_timeout | 0.00 |
| device__attribute_limits_num_tpcs | 74.00 |
| device__attribute_max_access_policy_window_size | 134217728.00 |
| device__attribute_mempool_supported_handle_types | 9.00 |
| device__attribute_mps_enabled | 0.00 |
| device__attribute_multi_gpu_board | 0.00 |
| device__attribute_multi_gpu_board_group_id | 数值未公开 |
| device__attribute_multicast_supported | 1.00 |
| device__attribute_numa_config | 0.00 |
| device__attribute_ram_location | 1.00 |
| device__attribute_ram_type | 0.00 |
| device__attribute_sass_level | 10.00 |
| device__attribute_single_to_double_precision_perf_ratio | 64.00 |
| device__attribute_stream_priorities_supported | 1.00 |
| device__attribute_tcc_driver | 0.00 |
| device__attribute_tensor_map_access_supported | 1.00 |
| device__attribute_unified_addressing | 1.00 |
| device__attribute_unified_function_pointers | 1.00 |
| device__attribute_virtual_address_management_supported | 1.00 |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| sm | 148 SM | NVIDIA B300 SXM6 AC，2026-10-12T22:50:21Z，driver 610.57.04，CUDA 12.9 |
| driver | 610.57.04 driver | NVIDIA B300 SXM6 AC，2026-10-12T22:50:21Z，driver 610.57.04，CUDA 12.9 |
| cuda | 12.9 version | NVIDIA B300 SXM6 AC，2026-10-12T22:50:21Z，driver 610.57.04，CUDA 12.9 |
| sm | 148 SM | NVIDIA B300 SXM6 AC，2026-11-05T23:44:00Z，driver 610.57.04，CUDA 12.9 |
| driver | 610.57.04 driver | NVIDIA B300 SXM6 AC，2026-11-05T23:44:00Z，driver 610.57.04，CUDA 12.9 |
| cuda | 12.9 version | NVIDIA B300 SXM6 AC，2026-11-05T23:44:00Z，driver 610.57.04，CUDA 12.9 |
| sm | 148 SM | NVIDIA B300 SXM6 AC，2026-11-05T23:46:50Z，driver 610.57.04，CUDA 12.9 |
| driver | 610.57.04 driver | NVIDIA B300 SXM6 AC，2026-11-05T23:46:50Z，driver 610.57.04，CUDA 12.9 |
| cuda | 12.9 version | NVIDIA B300 SXM6 AC，2026-11-05T23:46:50Z，driver 610.57.04，CUDA 12.9 |
| sm | 148 SM | NVIDIA B300 SXM6 AC，2026-11-05T23:46:52Z，driver 610.57.04，CUDA 12.9 |
| driver | 610.57.04 driver | NVIDIA B300 SXM6 AC，2026-11-05T23:46:52Z，driver 610.57.04，CUDA 12.9 |
| cuda | 12.9 version | NVIDIA B300 SXM6 AC，2026-11-05T23:46:52Z，driver 610.57.04，CUDA 12.9 |
| name | NVIDIA B300 SXM6 AC 源字段字符串 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| sm_count | 148 字段计数 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| smem_per_sm_bytes | 233472 byte（字段定义） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| smem_per_block_bytes | 49152 byte（字段定义） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| smem_per_block_optin_bytes | 232448 byte（字段定义） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| registers_per_sm | 65536 字段计数 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| registers_per_block | 65536 字段计数 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| max_threads_per_sm | 2048 字段计数 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| max_threads_per_block | 1024 字段计数 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| clock_rate_khz | 2032000 kHz（设备属性） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| memory_clock_rate_khz | 3996000 kHz（设备属性） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| memory_bus_width_bits | 7680 bit（设备属性） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| driver_version | 13.2 源字段字符串 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| cuda_version | 13.2 源字段字符串 | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| CUDA 查询的 totalGlobalMem 以 bytes 给设备可用 global memory，multiProcessorCount 给设备 SM 数，l2CacheSize 以 bytes，uuid 是 16-byte 标识。 | 历史 可在获准设备内本地核配置、单位和脱敏标识。 未公开本例的返回值、映射关系或 UUID。 |

**给定实例的参数，实测、规格推导与未知按值标示**

适用范围：B300 微测 / sm_103 系列，实验机/编译版本只取该键明示内容。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| README | 来源平台 NVIDIA B300 / sm_103a、CC10.3、148 SM、228KB SMEM/SM、CUDA13.2。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| README | 三种实测 TCGEN SASS 与受目标限制的 INT8 要区分。 [sm_100a]，[5, 110] |
| README | TMEM 每 SM 512 列×128 行，容量 256KB，读约 1.80 TB/s/SM，并行 MMA 的另一配置可达约 3.9。 [512, 128, 256 KB/S, ≈1.80 TB/s/S, ~3.9] |
| README | 该卡有 cluster/DSMEM、TMA、事务 barrier 和 warpgroup 寄存器重分配。 |

<a id="sm-and-gpc"></a>

## SM 与 GPC

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / gsp / observability | "缺实测" 缺实测 | — |

Blackwell Ultra 系列最多 160 SM。 Moral、gpu004 具名设备及 独立微测 各报 148。 另一微测报 8 GPC、18,944 CUDA 核。 历史规格的 20,480 是 160×128 的上限模型。 公开 Moral 返回 74 TPC、4 schedulers/SM。 具名机的完整 smid→GPC 映射与 L20D 启用 GPC 未取得。

系列最多 160 SM，Moral 和 gpu004 各报 148 SM，独立微测 字段报 148 SM、8 GPC 启用 SM 和 GPC。 架构规格、实验机设备查询，34 个 report 来自同一研究机。 8 GPC 是 独立微测 自报，外部卡 GPC、私有 L20D 的商品 SKU 对应仍缺，同一实例

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu` | 设备模型从 GPC 的执行组织、L2/HBM 的存储路径、互联及功耗管理解释同一 launch。 顶层组件列表和数量记录需各自回设备或探针。 |
| `gpu.gpc` | CTA 整体驻同一 SM，cluster 以一个 GPC 为界同时准入。 独立微测 机报 8 GPC，SM 数落入 16/18/20，满尺寸 cluster 受最小 GPC 限制，空闲 SM 可被碎片化。 其 size-16 cluster 所见 smid 跨 2–109，连续编号不足以判断归属。 完整 smid→GPC 尚缺。 作者 occupancy 模型对 CUDA API 校 17/17。 |
| `gpu.gpc.tpc` | 独立微测 每 TPC 模型为双 SM，smid 曾成对出现。 知识页把双 CTA 配对描述为同 TPC，GPC 章仍标放置亲和是推测，硬件路由、共享哪侧以及实际增益待同机验证。 |
| `gpu.gpc.tpc.intra_tpc_network` | 双 SM 操作数共享是 独立微测 TPC 模型中的路径，物理协议、带宽或周期未由该图测得。 |
| `gpu.gpc.tpc.sm` | SM 由四个子分区发射 warp，驻留需要寄存器、共享内存和线程等同时容纳。 Moral 的逐 SM 设备字段可对照。 |
| `gpu.gpc.tpc.sm.subpartition` | 模型把一个 SM 划为四个 issue 子分区，各有 warp 选择和寄存器路径，整 SM 与单调度器的并发和速率口径分开。 |
| `gpu.gpc.tpc.sm.subpartition.ibuffer` | 作者把指令缓冲挂在子分区。 队列或 fetch/decode 宽度须凭另一个参数或实验定量。 |
| `gpu.gpc.tpc.sm.subpartition.rf_cache` | operand-reuse 行为可作寄存器读压力的候选解释，B300 上独立物理 RF cache 仍待确认。 |
| `gpu.gsp` | 组件图把片上微控制器列入调度辅助，B300 的具体职责来自推测，缺独立验证。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.ibuffer` | 数据流向 gpu.gpc.tpc.sm.subpartition.warp_scheduler。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.subpartition` | 将对方作为组件参数 fp64_pipe、l1_constant_cache、sfu。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.subpartition` | 包含 gpu.gpc.tpc.sm.subpartition.fp32_pipe、gpu.gpc.tpc.sm.subpartition.ibuffer、gpu.gpc.tpc.sm.subpartition.int_pipe、gpu.gpc.tpc.sm.subpartition.l0i_cache、gpu.gpc.tpc.sm.subpartition.ldst_unit、gpu.gpc.tpc.sm.subpartition.register_file、gpu.gpc.tpc.sm.subpartition.rf_cache、gpu.gpc.tpc.sm.subpartition.tensor_core、gpu.gpc.tpc.sm.subpartition.uniform_pipe、gpu.gpc.tpc.sm.subpartition.warp_scheduler。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm` | 将对方作为组件参数 l1_texture_cache。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm` | 包含 gpu.gpc.tpc.sm.collector_buffer、gpu.gpc.tpc.sm.decompression_engine、gpu.gpc.tpc.sm.mbarrier_hw、gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tma_engine、gpu.gpc.tpc.sm.tmem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm` | 包含 gpu.gpc.tpc.sm.subpartition。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm` | 与对方协作 gpu.gpc.tpc.sm。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm` | 共享地址空间 gpu.gpc.tpc.sm。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc` | 包含 gpu.gpc.tpc.intra_tpc_network。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc` | 包含 gpu.gpc.tpc.sm。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gsp` | 控制 gpu.cluster_launch_control、gpu.gigathread_engine。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu` | 将对方作为组件参数 pcie。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu` | 包含 gpu.cluster_cga、gpu.cluster_launch_control、gpu.gigathread_engine、gpu.gsp、gpu.pmu、gpu.sm_clock_domain、gpu.tc_clock_domain。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu` | 包含 gpu.gpc。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| gpc | CTA 整体驻同一 SM，cluster 以一个 GPC 为界同时准入。 独立微测 机报 8 GPC，SM 数落入 16/18/20，满尺寸 cluster 受最小 GPC 限制，空闲 SM 可被碎片化。 其 size-16 cluster 所见 smid 跨 2–109，连续编号不足以判断归属。 完整 smid→GPC 尚缺。 作者 occupancy 模型对 CUDA API 校 17/17。 |
| gpc | — |
| tpc | 独立微测 每 TPC 模型为双 SM，smid 曾成对出现。 知识页把双 CTA 配对描述为同 TPC，GPC 章仍标放置亲和是推测，硬件路由、共享哪侧以及实际增益待同机验证。 |
| intra tpc network | 双 SM 操作数共享是 独立微测 TPC 模型中的路径，物理协议、带宽或周期未由该图测得。 |
| tpc | — |
| sm | SM 由四个子分区发射 warp，驻留需要寄存器、共享内存和线程等同时容纳。 Moral 的逐 SM 设备字段可对照。 |
| sm | — |
| subpartition | 模型把一个 SM 划为四个 issue 子分区，各有 warp 选择和寄存器路径，整 SM 与单调度器的并发和速率口径分开。 |
| ibuffer | 作者把指令缓冲挂在子分区。 队列或 fetch/decode 宽度须凭另一个参数或实验定量。 |
| subpartition | — |
| rf cache | operand-reuse 行为可作寄存器读压力的候选解释，B300 上独立物理 RF cache 仍待确认。 |
| gsp | 组件图把片上微控制器列入调度辅助，B300 的具体职责来自推测，缺独立验证。 |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPC / TPC / intra tpc network / cta pair 2sm / compute ceiling 2sm 51pct REFUTED | true 实测 | — |
| GPC / TPC / intra tpc network / cta pair 2sm / compute ceiling 2sm vs 1sm ratio | 无单标量，未确定 | — |
| GPC / TPC / intra tpc network / cta pair 2sm / h007 net gemm speedup verdict | "CONFIRMED" 实测 | [B300] |
| GPC / TPC / intra tpc network / cta pair 2sm / 实测 speedup b300 | 1.18 实测 | — |
| GPC / TPC / intra tpc network / cta pair 2sm / supported | true 据规格推导 | [b300] |
| GPC / TPC / intra tpc network / cta pair 2sm / traffic l2read ratio 2sm over 1sm | 0.78 实测 | [NCU] |
| GPC / TPC / intra tpc network / cta pair 2sm / traffic reduction factor square | 1.33 据规格推导 | — |
| GPC / TPC / intra tpc network / cta pair 2sm / traffic sharing mechanism real | true 实测 | [NCU] |
| GPC / TPC / intra tpc network / cta pair 2sm / two sm atom layout | 该两 SM atom 对 A 的 M 和 B 的 N 各分半，两侧都持有本侧 C 的全 N，C 采用 tmem_frg_2sm。 与按 N 剥半的其他 kernel 配置分列。 据规格推导 | — |
| GPC / TPC / intra tpc network / operand share bw bytes per cycle | 11 实测 | — |
| GPC / TPC / intra tpc network / operand share latency cycles | 223 实测 | — |
| GPC / TPC / intra tpc network / protocol | 无单标量，缺实测 | — |
| SM / l1 texture cache / capacity kb | 256 实测 | — |
| SM / l1 texture cache / latency cycles | 38 实测 | — |
| SM / l1 texture cache / note | 这条组件记录把 L1 数据/纹理缓存与共享存储放在同一 256 KB 池中。 可用 L1 的阶梯和实测转折另见 carveout 曲线。 未确定 | — |
| SM / max resident warps per sm | 64 实测 | — |
| SM / subpartition / ibuffer / depth instructions | 无单标量，缺实测 | — |
| SM / subpartition / ibuffer / per warp | true 据规格推导 | — |
| SM / subpartition / rf cache / 容量 | 无单标量，缺实测 | [SASS] |
| SM / subpartition / rf cache / present | true 实测 | [SASS] |
| SM / subpartition / rf cache / role | 操作数复用缓存是解释 RF 读取及 bank 冲突的模型。 该组件页对 B300 实物是否存在仍标需复测。 未确定 | — |

<a id="texture-and-surface"></a>

## 数组、纹理及 surface 的维度上限

适用范围：Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致，设备级字段

表内字段的 CSV 单位行为空。

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_maximum_surface1d_layered_layers | 2048.00 |
| device__attribute_maximum_surface1d_layered_width | 32768.00 |
| device__attribute_maximum_surface1d_width | 32768.00 |
| device__attribute_maximum_surface2d_height | 65536.00 |
| device__attribute_maximum_surface2d_layered_height | 32768.00 |
| device__attribute_maximum_surface2d_layered_layers | 2048.00 |
| device__attribute_maximum_surface2d_layered_width | 32768.00 |
| device__attribute_maximum_surface2d_width | 131072.00 |
| device__attribute_maximum_surface3d_depth | 16384.00 |
| device__attribute_maximum_surface3d_height | 16384.00 |
| device__attribute_maximum_surface3d_width | 16384.00 |
| device__attribute_maximum_surfacecubemap_layered_layers | 2046.00 |
| device__attribute_maximum_surfacecubemap_layered_width | 32768.00 |
| device__attribute_maximum_surfacecubemap_width | 32768.00 |
| device__attribute_maximum_texture1d_layered_layers | 2048.00 |
| device__attribute_maximum_texture1d_layered_width | 32768.00 |
| device__attribute_maximum_texture1d_linear_width | 268435456.00 |
| device__attribute_maximum_texture1d_mipmapped_width | 32768.00 |
| device__attribute_maximum_texture1d_width | 131072.00 |
| device__attribute_maximum_texture2d_gather_height | 32768.00 |
| device__attribute_maximum_texture2d_gather_width | 32768.00 |
| device__attribute_maximum_texture2d_height | 65536.00 |
| device__attribute_maximum_texture2d_layered_height | 32768.00 |
| device__attribute_maximum_texture2d_layered_layers | 2048.00 |
| device__attribute_maximum_texture2d_layered_width | 32768.00 |
| device__attribute_maximum_texture2d_linear_height | 65000.00 |
| device__attribute_maximum_texture2d_linear_pitch | 2097120.00 |
| device__attribute_maximum_texture2d_linear_width | 131072.00 |
| device__attribute_maximum_texture2d_mipmapped_height | 32768.00 |
| device__attribute_maximum_texture2d_mipmapped_width | 32768.00 |
| device__attribute_maximum_texture2d_width | 131072.00 |
| device__attribute_maximum_texture3d_depth | 16384.00 |
| device__attribute_maximum_texture3d_depth_alternate | 32768.00 |
| device__attribute_maximum_texture3d_height | 16384.00 |
| device__attribute_maximum_texture3d_height_alternate | 8192.00 |
| device__attribute_maximum_texture3d_width | 16384.00 |
| device__attribute_maximum_texture3d_width_alternate | 8192.00 |
| device__attribute_maximum_texturecubemap_layered_layers | 2046.00 |
| device__attribute_maximum_texturecubemap_layered_width | 32768.00 |
| device__attribute_maximum_texturecubemap_width | 32768.00 |

<a id="device-observations"></a>

## 设备实测与软件模型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | Graphics Processing Clusters (GPCs) | Value = 8 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | Streaming Multiprocessors (SMs) | Value = 160 (consistent with 20,480 CUDA cores at 128 cores/SM) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units，160 是整系列最高值，Moral 及 gpu004 报 148。 |
| B300 | CUDA Cores | Value = 20,480 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units，按 160×128 的上限模型，独立微测 记录 18944，具体启用卡据设备。 |
| B300 | Tensor Cores (5th gen) | Value = 640 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | RT Cores (4th gen) | Value = 160 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | Texture Units | Value = 640 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | CUDA Cores per SM | Value = 128 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | Tensor Cores per SM | Value = 4 (5th gen) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| B300 | RT Cores per SM | Value = 1 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units |
| Blackwell Ultra / SM103 | Warp size | Value = 32 threads | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，32 threads per warp |
| Blackwell Ultra / SM103 | CUDA Cores per SM | Value = 128 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Basis for FP32/INT32/element-wise throughput |
| Blackwell Ultra / SM103 | Tensor Cores per SM | Value = 4 (5th gen, enhanced FP4) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Enhanced FP4 throughput vs sm_100 |
| Blackwell Ultra / SM103 | RT Cores per SM | Value = 1 (4th gen) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Ray tracing acceleration |
| Blackwell Ultra / SM103 | Warp Schedulers per SM | Value = 4 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Supports concurrent warp execution |
| B300 | TMA | SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra / SM103 | Registers | Size = 256 KB / SM, up to 255 regs/thread，Bandwidth/Latency = Fastest Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy，High register pressure rapidly reduces occupancy |
| Blackwell Ultra / SM103 | Attention | FA / SM103 Path = Dedicated SM103 UMMA fast path | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips，Leverage TMEM for persistent accumulators |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| `gpu` | 设备模型从 GPC 的执行组织、L2/HBM 的存储路径、互联及功耗管理解释同一 launch。 顶层组件列表和数量记录需各自回设备或探针。 |
| `gpu` | — |
| xbar | 组件模型用 SM↔L2 的互连解释远近惩罚，四分区和 150–250 cycle 数依原模型/计时核实。 |

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| summary | NVIDIA B300 GPU Hardware Compute Specification Table (Blackwell Ultra) |
| gpcs | 8 count |
| sm_count | 160 count |
| cuda_cores | 20480 count |
| rt_cores | 160 count |
| texture_units | 640 count |
| cuda_cores_per_sm | 128 /SM |
| rt_cores_per_sm | 1 /SM |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. |

**给定实例的参数，实测、规格推导与未知按值标示**

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| gap spec | 设备之间分配任务的历史信息作为运行条件。 |

<a id="identity"></a>

## 型号、设备与板型

NVIDIA 的 MIG 620 将 B300 列为 GB110、CC 10.3。 CUDA 产品表中的 B300 和 GB300 都列在 10.3。 HGX、DGX 表示系统，SXM6 AC 是具体产品行。 L20D 用作本任务历史检索名。 字段分存产品、原设备名、CC、编译目标和系统。 8 卡 HGX 与 NVL72 在规格表有不同的列。

五次采集报告 NVIDIA L20D、CC 10.3。 标准 PCI device 与 subsystem 组合能匹配驱动表的一条 L20 记录，extended device 单独能匹配 B300 SXM6 AC，extended device 与该 subsystem 合并时没有完整匹配。 该部署的 OEM SKU 未确定。

GB110，3182/10DE/20E6 是一个 SXM6 AC 支持项 按产品列和 PCI Device/Subsystem Vendor/Subsystem Device。 发布支持表。 产品身份主行，查具体部署需该部署同批标识

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 芯片规模 / cuda core count | 18944 实测 | — |
| 芯片规模 / gpc count | 8 实测 | [B300] |
| 芯片规模 / SM 数 | 148 SM 实测 | — |
| 芯片规模 / tdp w | 1100 实测 | [B300] |
| 芯片规模 / gpc count | 8 未确定，代码/跨架构表 | — |
| 芯片规模 / SM 数 | 148 未确定，代码/跨架构表 | — |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | Form Factor | Value = SXM (revision depends on the deployed HGX/DGX platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications |
| B300 | Compute Capability | B300 (GB300 / sm_103) = 10.3 (sm_103) | B300 vs B200 Key Differences |
| Blackwell Ultra / SM103 | Compute Capability | Value = 10.3 (sm_103) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units，Blackwell Ultra data center / inference-optimized |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `b300` | nvidia / blackwell-ultra / b300 / sm_103 / 10.3 | — |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| B300 / Blackwell / GB110 | Compute Capability 10.3，Memory Size 288GB，最多 7 个 MIG 实例。 GB，实例数，CC | B300 / Blackwell / GB110，原厂产品支持表，#supported-gpus，表 Product=B300 |
| NVIDIA B300，NVIDIA GB300 | 两个产品均被列在 10.3。 CC | NVIDIA B300，NVIDIA GB300，原厂产品支持表，#ieiyg5，Data Center / 10.3 / NVIDIA B300 |
| NVIDIA B300 SXM6 AC | 3182 / 10DE / 20E6 分别是十六进制 Device、Subsystem Vendor、Subsystem Device ID。 十六进制 ID | NVIDIA B300 SXM6 AC，原厂驱动支持表，#devid3182_10DE_20E6，Appendix A / Device PCI ID 脚注 |
| PCI 产品三元组 | 3182 / 10DE / 20E6 hex，Device / Subsystem Vendor / Subsystem Device | NVIDIA B300 SXM6 AC，ext_device_id 12674=0x3182，830607582=0x318210de，551948510=0x20e610de。 按高低 16 位复算。 |
| 五次采集报告 NVIDIA L20D、CC 10.3。 标准 PCI device 与 subsystem 组合能匹配驱动表的一条 L20 记录，extended device 单独能匹配 B300 SXM6 AC，extended device 与该 subsystem 合并时没有完整匹配。 该部署的 OEM SKU 未确定。 | 五次采集报告 NVIDIA L20D、CC 10.3。 标准 PCI device 与 subsystem 组合能匹配驱动表的一条 L20 记录，extended device 单独能匹配 B300 SXM6 AC，extended device 与该 subsystem 合并时没有完整匹配。 该部署的 OEM SKU 未确定。 | 五次采集，CC 10.3，OEM SKU 未确定。 |

**给定实例的参数，实测、规格推导与未知按值标示**

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 两个产品均被列在 10.3。 | 只凭 major/minor 无法分辨这两个产品。 |
| Compute Capability 10.3，Memory Size 288GB，最多 7 个 MIG 实例。 | 该命名不含 L20D，公开表没有把案件设备字符串绑定到 PCI SKU。 |
| 3182 / 10DE / 20E6 分别是十六进制 Device、Subsystem Vendor、Subsystem Device ID。 | 单行识别该 subsystem，不能把 CUDA PCI 总线设备位址当作这组三 ID。 |
| name NVIDIA B300 SXM6 AC text | 同一采集指纹，2026-10-21，build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 / 独立 SKU 条件，不将 NVIDIA L20D 映射到此 SKU |
| power_limit 1100.00 W | 同一采集指纹，2026-10-21，build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 / 独立 SKU 条件，不将 NVIDIA L20D 映射到此 SKU |
| driver_version 610.43.02 version | 同一采集指纹，2026-10-21，build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 / 独立 SKU 条件，不将 NVIDIA L20D 映射到此 SKU |
| sm_count 148 SM | 2×SXM6 AC, 2026-10-12T22:50:21Z，driver 610.57.04, CUDA 12.9，root fields，gemm_shapes has a different driver / 独立软件可见配置，同名 148 SM 公开工程与 独立微测 按各自设备 |
| memory_bytes 287416123392 byte | 2×SXM6 AC, 2026-10-12T22:50:21Z，driver 610.57.04, CUDA 12.9，root fields，gemm_shapes has a different driver / 独立软件可见配置，同名 148 SM 公开工程与 独立微测 按各自设备 |
| compute_capability 10.3 CC | 2×SXM6 AC, 2026-10-12T22:50:21Z，driver 610.57.04, CUDA 12.9，root fields，gemm_shapes has a different driver / 独立软件可见配置，同名 148 SM 公开工程与 独立微测 按各自设备 |
| device_name NVIDIA B300 SXM6 AC text | 2×SXM6 AC, 2026-10-12T22:50:21Z，driver 610.57.04, CUDA 12.9，root fields，gemm_shapes has a different driver / 独立软件可见配置，同名 148 SM 公开工程与 独立微测 按各自设备 |

<a id="gpc-and-cluster"></a>

## GPC 放置与 CTA cluster

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPC / cluster gang scheduled | true 实测 | [16 CTA] |
| GPC / count per gpu | 8 实测 | [B300] |
| GPC / is cluster scope boundary | true 实测 | — |
| GPC / max cluster size | 16 实测 | [B300] |
| GPC / max cluster size portable | 8 实测 | — |
| GPC / sm per gpc distribution | [16, 18, 18, 18, 18, 20, 20, 20] 实测 | [B300] |

<a id="mig"></a>

## MIG 实例配置

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| B300 288 GB product | 1g.34gb 的 memory 1/8、SM 1/7，可 7 实例，7g.269gb 的 memory、SM、L2 标 Full，至多 1 实例。 profile 名，资源份额，实例数 | B300 288 GB product，原厂 MIG profile 支持，#b300-mig-profiles，Table 6 / MIG 1g.34gb，MIG 7g.269gb |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 1g.34gb 的 memory 1/8、SM 1/7，可 7 实例，7g.269gb 的 memory、SM、L2 标 Full，至多 1 实例。 | 269gb、34gb 是 profile 名。 尚无证据显示 首个输入 开启 MIG。 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [驻留 warp、CTA 与各级资源预算](../scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#execution-limits) · [启动几何、共享内存与可驻留块数](../../../../programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md#resources) · [占用预算、周期和计数归一化](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40006-occupancy-and-counter-rollups.md#occupancy) · [L20D 多 launch 的五窗中位](../../../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) · [一次 GEMM 的 DRAM 字节与带宽](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#one-launch) · [TCGEN05 MMA 的发射、完成和供数](../tensor/E20003-tcgen05-mma-issue-and-completion.md#mma-issue) · [TMEM 与寄存器之间的读写及等待](../tensor/E20006-tensor-memory-load-store-and-wait.md#load-wait)
