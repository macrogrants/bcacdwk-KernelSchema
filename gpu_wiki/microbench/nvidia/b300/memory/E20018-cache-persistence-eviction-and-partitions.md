# E20018 缓存驻留、驱逐与分区

82,837,504 B 工作集复用 8 次、带 persisting 窗时为 10,480.45 GB/s。另一组 64 MiB、复用 32 次为 18,693.28 GB/s。要量化策略本身的收益，固定工作集、复用、并发与实际路径，只改策略。

**同一工作集重复访问或改变访问策略后可观察何种收益？**

<a id="l2-policy-comparisons"></a>

## 同样节省 0.16 GB，逐次提示、缓存策略和 stream 窗口各测了什么？

B300 的 32 MB 热区跨 6 次读取，普通策略的热读约 197 千 cyc，DRAM 约 1.21 GB。用 fractional 缓存策略配合带 cache_hint 的载入，热读约 85 千 cyc、L2 hit 0.04%→4.62%；用 stream 的 accessPolicyWindow（hitProp=Persisting、hitRatio=1.0）且载入不用 PTX hint，则约 133 千 cyc，原报 0.04%→9.36%，复核记录写 9.29%。两者 DRAM 都约 1.05 GB，与 5×32 MB 的重读差相符。各自热读时间比约 2.32 和 1.48。

在另一个 8 MB 热区加 256 MB 干扰的实验中，只改变逐条 load 的 evict-last 提示，普通读取为 754 cyc，带提示为 747 cyc，同窗 HBM 参照 746 cyc。另一个 100 MiB 连续扫八遍、grid 592×256 线程的 256-bit 读取报告 0.21213 ms、3954.5 GB/s；实际分子是 104857600×8 B，含计算的内核限制了绝对速率。这些访问策略各有自己的热区、驱逐负载和计时段。

<a id="hbm-and-l2-bandwidth"></a>

## rates 的参数与测量口径

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| 速率 / 带宽 / L2 / peak at 16mb | 29.4 TB/s 实测 | — |
| 速率 / datasheet reference / 数列 / hbm tbps | 8.0 TB/s vendor-spec | — |
| 速率 / datasheet reference / 数列 / l2 mb | 126 MB vendor-spec | — |

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 带宽 / DRAM | B/s 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| 带宽 / DRAM read | B/s 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| 带宽 / 速率 / 带宽 / L2 / peak at 16mb | 29.4 TB/s 未确定 / 程序/模型引用，代码/跨架构表 |
| 容量 / L2 bytes | B 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / DRAM | cyc 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / L2 | cyc 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| lat hbm cyc | 665 cyc 实测 / 程序/模型引用，代码/跨架构表 |
| hbm copy tb s | 6.59 TB/s 实测 / 程序/模型引用，代码/跨架构表 |
| lat l2 cyc | 293 cyc 实测，代码/跨架构表 |
| memory system / L2 / partitions | 4 未确定，代码/跨架构表 |
| memory system / L2 / total capacity mb | 126.5 未确定，代码/跨架构表 |

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| sm 100 / hbm copy tb s | 7.6 TB/s vendor-spec，代码/跨架构表 | — |
| sm 100 / hbm read tb s | 8.0 TB/s vendor-spec，代码/跨架构表 | — |
| sm 103 / hbm copy tb s | 6.59 TB/s 实测，代码/跨架构表 | — |
| sm 103 / hbm read tb s | 6.92 TB/s 实测，代码/跨架构表 | — |
| sm 80 / hbm copy tb s | 1.9 TB/s vendor-spec，代码/跨架构表 | — |
| sm 80 / hbm read tb s | 2.0 TB/s vendor-spec，代码/跨架构表 | — |
| sm 89 / hbm copy tb s | 0.82 TB/s vendor-spec，代码/跨架构表 | — |
| sm 89 / hbm read tb s | 0.864 TB/s vendor-spec，代码/跨架构表 | — |
| sm 90 / hbm copy tb s | 3.2 TB/s vendor-spec，代码/跨架构表 | — |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| hbm controller | HBM 访问经过控制器，具体 channel 地址映射及启用堆栈数在该拓扑中待核。 |
| hbm stack | 独立冷 DRAM 微测以 287 GB 报告容量，按 7680 bit×3996 MHz×2÷8 推出约 7.67 TB/s，持续读探针约 6.78 TB/s。 保留观测、计算与产品额定 7.7 TB/s 三种条件。 |
| hbm controller | — |
| l2 cache | L2 全 GPU 可见。 A100/H100 dual 对照与 B300 四分区模型按代际署名，B300 该页把四分区明标暂定。 |
| l2 partition | 独立微测 模型暂列四个 L2 分区、跨区惩罚估计约 150–250 cycle，归属和时钟条件须用探针确认。 设备的 slice 数不等同于这四个逻辑分区。 |
| l2 cache | — |
| l2 residency controller | access policy window 与 cache policy 可提高数据保留优先级，驻留受并发工作集和设备可用空间约束。 |

HGX B300 的单 GPU 资料列 270 GB HBM3E。 同一表的 GB300 NVL72 单 GPU 列为 279 GB。 MIG 620 的 B300 288 GB 产品与 DGX B300 用户指南的 8×288 GB 分列。 Moral 与 gpu004 各报 287,416,123,392 B，CycleScope 五个同 blob 的示例报 287,428,640,768 B。 两可见值相差 12,517,376 B（11.9375 MiB），分别约 267.6771、267.6888 GiB。 该实验的 287 沿字段单位 GB。 7g.269gb 为 MIG profile 名。 本批没有同板/同驱动 ECC、MIG、保留量与物理容量的配对定义。

HGX B300 单 GPU 标称 7.7 TB/s。 同页 GB300 NVL72 为 8 TB/s。 该实验的接口频率推导约 7.67 TB/s，另有持续读字段 6,784 GB/s。 历史 B300 参考模型用 8.0 TB/s。 复制的有效字节、DRAM 读写计数、实际 kernel 用时与额定分母须分别保留。 历史资料与另一产品数值相同不足以确认其来自该产品。

HGX 单卡 270 GB、7.7 TB/s，DGX 指南 8×288 GB、2.3 TB，DGX 数据表 2.1 TB，MIG 产品 288GB、7g.269gb，两公开实例各 287416123392 B 额定容量、profile 名和实际 device-visible 全局内存。 发布表、device__attribute、napkin 元数据。 可见 287.416123392 GB，267.677 GiB（约），独立微测 287 沿单位。 来源未给 270 与 288 间 ECC/MIG/SKU 转换因果

五份 CycleScope 都给 287428640768 B、132644864 B L2、148 SM，Moral 与 gpu004 各报 287416123392 B。 两值差 12517376 B 各 capture 的 total_mem_bytes，Moral report 的 device_visible_bytes，gpu004 主快照 memory_bytes。 每例设备元数据或设备查询，5 个 case 不等于5台不同主机。 这项差值仅描述报数，不推导 SKU/ECC/MIG，设备名相同也不能对齐私有 L20D。 标称规格仍用 hbm

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | VRAM | Value = 288 GB HBM3e (8 stacks, 12-high) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications |
| B300 | Memory Interface | Value = 4096-bit | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications，历史 4096-bit，Moral 公开实例 global_memory_bus_width 字段为 7680。 |
| B300 | Memory Bandwidth | Value = 8.0 TB/s | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications，历史模型用 8.0 TB/s，HGX 单 GPU 额定 7.7 TB/s。 |
| B300 | VRAM | B300 (GB300 / sm_103) = 288 GB HBM3e | B300 vs B200 Key Differences |
| B300 | Memory capacity | SM103 (B300 Blackwell Ultra) = 288 GB | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra / SM103 | HBM3e | Size = 288 GB (8 stacks, 12-high)，Bandwidth/Latency = 8.0 TB/s | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy，50% more capacity than B200，same bandwidth |

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.copy_engine` | DMA 路径承担 host/device 和 peer 拷贝。 技术说明约 775 GB/s 属特定 P2P 拷贝，选行还需核 CE/SM、方向和载荷。 |
| `gpu.hbm_controller` | HBM 访问经过控制器，具体 channel 地址映射及启用堆栈数在该拓扑中待核。 |
| `gpu.hbm_controller.hbm_stack` | 独立冷 DRAM 微测以 287 GB 报告容量，按 7680 bit×3996 MHz×2÷8 推出约 7.67 TB/s，持续读探针约 6.78 TB/s。 保留观测、计算与产品额定 7.7 TB/s 三种条件。 |
| `gpu.l2_cache` | L2 全 GPU 可见。 A100/H100 dual 对照与 B300 四分区模型按代际署名，B300 该页把四分区明标暂定。 |
| `gpu.l2_cache.l2_partition` | 独立微测 模型暂列四个 L2 分区、跨区惩罚估计约 150–250 cycle，归属和时钟条件须用探针确认。 设备的 slice 数不等同于这四个逻辑分区。 |
| `gpu.l2_residency_controller` | access policy window 与 cache policy 可提高数据保留优先级，驻留受并发工作集和设备可用空间约束。 |
| `gpu.mmu` | 地址转换由 MMU/TLB 模型承担，普通 load 与 TMA 的虚址行为应按各自访问模式量。 |
| `gpu.mmu.tlb` | 普通地址和 TMA 地址均涉及翻译。 前代 A100 的 14 组及约 2 GB 线索不直接填入 B300 容量。 |
| `gpu.nvlink_controller` | 作者以 18×53.125 推出单向 956.25 GB/s，原厂架构按 18×100 GB/s 双向标称。 CE、peer TMA 与 LD/ST 的有效载荷和并发各异，实际吞吐各归相应格。 |
| `gpu.xbar` | 组件模型用 SM↔L2 的互连解释远近惩罚，四分区和 150–250 cycle 数依原模型/计时核实。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.copy_engine` | 与对方双向连接 gpu.hbm_controller.hbm_stack、gpu.nvlink_controller、pcie。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.hbm_controller` | 与对方双向连接 gpu.hbm_controller.hbm_stack。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.hbm_controller` | 包含 gpu.hbm_controller.hbm_stack。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.l2_cache.l2_partition` | 与对方双向连接 gpu.hbm_controller。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.l2_cache` | 包含 gpu.l2_cache.l2_partition。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.l2_residency_controller` | 控制 gpu.l2_cache。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.mmu` | 包含 gpu.mmu.tlb。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.nvlink_controller` | 与对方双向连接 gpu.l2_cache、pcie。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.xbar` | 与对方双向连接 gpu.l2_cache.l2_partition。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu` | 包含 gpu.copy_engine、gpu.hbm_controller、gpu.l2_cache、gpu.l2_residency_controller、gpu.mmu、gpu.nvlink_controller、gpu.xbar。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `pcie` | 与对方双向连接 gpu.l2_cache。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

**厂商单 GPU 规格**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| HGX B300，Individual Blackwell Ultra GPU Specifications | 270 GB HBM3E，7.7 TB/s，TDP 可配置至 1,100 W。 GB，TB/s，W | HGX B300，Individual Blackwell Ultra GPU Specifications，原厂单 GPU 规格，#page=5，单 GPU GPU Memory，Bandwidth、Max Thermal Design Power / HGX B300 |

Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致，设备级字段

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_can_map_host_memory | 1.00 CSV 单位行为空 |
| device__attribute_can_use_64_bit_stream_mem_ops | 1.00 CSV 单位行为空 |
| device__attribute_can_use_64_bit_stream_mem_ops_v1 | 0.00 CSV 单位行为空 |
| device__attribute_can_use_stream_mem_ops_v1 | 0.00 CSV 单位行为空 |
| device__attribute_deferred_mapping_cuda_array_supported | 1.00 CSV 单位行为空 |
| device__attribute_direct_managed_mem_access_from_host | 0.00 CSV 单位行为空 |
| device__attribute_ecc_enabled | 1.00 CSV 单位行为空 |
| device__attribute_fb_bus_width | 7680.00 CSV 单位行为空，bit（设备属性） |
| device__attribute_fbp_count | 16.00 CSV 单位行为空 |
| device__attribute_global_memory_bus_width | 7680.00 CSV 单位行为空，bit（设备属性） |
| device__attribute_managed_memory | 1.00 CSV 单位行为空 |
| device__attribute_max_pitch | 2147483647.00 CSV 单位行为空 |
| device__attribute_mem_sync_domain_count | 4.00 CSV 单位行为空 |
| device__attribute_memory_pools_supported | 1.00 CSV 单位行为空 |
| device__attribute_pageable_memory_access | 1.00 CSV 单位行为空 |
| device__attribute_pageable_memory_access_uses_host_page_tables | 0.00 CSV 单位行为空 |
| device__attribute_sparse_cuda_array_supported | 1.00 CSV 单位行为空 |
| device__attribute_surface_alignment | 512.00 CSV 单位行为空 |
| device__attribute_texture_alignment | 512.00 CSV 单位行为空 |
| device__attribute_texture_pitch_alignment | 32.00 CSV 单位行为空 |
| device__attribute_total_constant_memory | 65536.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_total_memory | 287416123392.00 CSV 单位行为空，byte（字段定义） |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC，2026-10-12T22:50:21Z，driver 610.57.04，CUDA 12.9 |
| visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC，2026-11-05T23:44:00Z，driver 610.57.04，CUDA 12.9 |
| visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC，2026-11-05T23:46:50Z，driver 610.57.04，CUDA 12.9 |
| visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC，2026-11-05T23:46:52Z，driver 610.57.04，CUDA 12.9 |
| total_mem_bytes | 287428640768 byte（字段定义） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |
| capacity_gb | 288 GB | b300，arch=blackwell-ultra，sm_arch=sm_103，cc=10.3 |

**历史技术参数**

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 270 GB HBM3E，7.7 TB/s，TDP 可配置至 1,100 W。 | 发布表未说明 270 与 CUDA bytes 的换算，TDP 未给运行时电力和频率。 |

**实机报告或工作负载**

| NCU 设备字段 | 报告值 |
| --- | --- |
| device__attribute_l2_cache_size | 132644864.00 CSV 单位行为空，byte（字段定义） |
| device__attribute_max_persisting_l2_cache_size | 82903040.00 CSV 单位行为空，byte（字段定义） |

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| l2_cache_bytes | 132644864 byte（字段定义） | NVIDIA B300 SXM6 AC，两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 |

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| l2_cache_mb | 126 MB |

<a id="cache-and-memory-conditions"></a>

## cache and memory · 测量与输入条件

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| tcgen05 / cp / 128x256b / latency cyc | 173.94 cyc 实测 / 程序/模型引用，代码/跨架构表 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| memory | B300 / sm_103a 的传输探针按完整配置定位，单个峰值的使用范围由其格的轴和测法决定。 |
| memory | D1/D2 是传输路径与指令，D3–D12 分别限定格式、形状、模式、对齐、缓存策略、驻留、并发、方向、执行单元及稀疏。 |
| memory | 每格分别回答事务/字节、有效带宽、sector 利用、冲突、延迟、占用、工作区间与 SASS，各指标可能为 null。 |
| memory | 工作集跨缓存容量、tile 深度改变 SMEM 占用、对齐影响访问有效性，而驻留和在途请求共同影响吞吐。 |
| memory | 测量键需附部分或完整 D 轴以及实测输出，技术页摘要与同族 cell 共享原始观测。 |
| memory | 带宽来自无 profiler 开销的计时，延迟用依赖链，编译及目标指令的核验另记。 |
| memory | 指针存下一个地址，clock64 测 p=*p、循环展开 32，大遍历取得 DRAM 工作集，避免 flush 与地址算术进计时。 归入 latency。 |
| memory | 相同数据移动的 GB/s 与 Gelem/s 有不同分母，亚字节格式需包含 scale 字节。 归入 format_xbytes。 |
| memory | 跨单元矩阵转引各传输族、compute_units 及规格，不同传输的频率和计数单位由各自的计时窗口决定。 |
| memory | L0i 以代码字节规模和每条 FFMA 的周期衡量，属于指令获取。 |
| memory | 只在满足主机内存类型、方向、流数、块大小后比较 H2D/D2H/D2D。 |
| memory | constant buffer 的 warp 一致地址由广播服务，分歧地址在 LDC 路径出现序列化，__ldg 对照另走读路径。 |
| gap spec | 初版访存补测方案，其中预期值只用于测试设计。 |
| gap spec | F1–F12 的问题按传输端点和测量轴列出，各自以执行后的 cell 和复核页入表。 |
| gap spec | 每个方向定义工作集、可观测量和退出条件，实际完成状态回到各族结果。 |
| gap spec | F1 用方向、块大小和流数对照 DMA 固定开销与饱和吞吐。 |
| gap spec | F3 区分 cache hint、持久窗口和工作集过量三种机制。 |
| gap spec | F6 按提前距离与 tile 区分预取发射和后继搬运完成。 |
| gap spec | F7 每页一次依赖读取测翻译压力，硬件结构细节保留缺测。 |
| gap spec | F11 改变指令工作集以测访问 L0i 的代价。 |
| gap spec | 规格中的拟测项与后来的实测及阻塞结果分别回指。 |
| 交叉测量 | GPU3 复查参考表与联合探针，每项按观测、误差来源及模型用法给裁定。 |
| 交叉测量 | 历史完整性检查将受测路径、补充探针和未解决的形状分别登记。 |
| 交叉测量 | 已覆盖的同类指标可通过旧 idiom 与 12 轴 cell 对齐。 |
| 交叉测量 | 旧模型承重值的保守口径和后续替换分开追踪。 |
| 交叉测量 | 指令机制与组件引用沿各自字段保留。 |
| 交叉测量 | 涉及代码读取的数据须先辨认消费者所用的单位。 |
| 交叉测量 | 2026-08-05 执行部分以保守指针和注释为主。 |
| 交叉测量 | 作者回归的是代码路径，不能将测试通过数当作新硬件结果。 |
| 交叉测量 | 后续复核又核了冲突、缺项和模型输入。 |
| 交叉测量 | 22 个裁定含方法差、用错层级及修正的建模量。 |
| 交叉测量 | 高价值项目另经新探针补测，结果回到对应 transfer family。 |
| 交叉测量 | 历史处理保留各自有消费者或比较用途的数据记录。 |
| 交叉测量 | 回归通过表明既有消费者仍能运行。 |
| 交叉测量 | 模型后续接入按模式/层级取出的实测量，和原始测量、定性机制保持独立来源。 |
| 交叉测量 | 加载器在不改变 opcode 账户的前提下，用联合数据更新相应的 memory 项。 |
| 交叉测量 | 仿真 timeline 中的时长及 bound 判定是回归输出，单独标记模型来源。 |
| issue cost.tmem ld.default.issue occupancy cyc.curve | 异步探针的 TMEM LD 在 NB=1/4/16/64 时，整段 issue 窗口 8/11/23/71 cyc，另一个字段的均摊为 8/2.75/1.438/1.109 cyc/条，边际斜率 1.0 cyc/条。 |

<a id="sequential-bandwidth"></a>

## 不同测量窗的原次结果

**实机观测，统计窗口见各列**

| 对象与单位 | 10-12 22:50:21 | 11-05 23:44:00 | 11-05 23:46:50 | 11-05 23:46:52 | 测量边界 |
| --- | --- | --- | --- | --- | --- |
| hbm_gbps（GB/s） | 6494.490119710981 | 6403.212052773039 | 6487.9600507968535 | 6399.060100487952 | 设备拷贝 kernel，2×copy_bytes，读写之和 / CUDA-event 时间。 |
| elementwise_gbps（GB/s） | 3996.510162045647 | 3906.7055465783874 | 3971.847610162569 | 3900.528963052854 | 向量加，读两数组写一数组，3×数组字节 / CUDA event。 |
| elementwise_gbps，ms，各列为最小 / 中位 / 最大 | 0.20145759582519532 / 0.2015023946762085 / 0.20156641006469728 | 0.20602400302886964 / 0.20613439083099366 / 0.20629758834838868 | 0.20265278816223145 / 0.20275359153747557 / 0.20285921096801757 | 0.20635199546813965 / 0.2064608097076416 / 0.20655839443206786 | 向量加，读两数组写一数组，3×数组字节 / CUDA event。 |
| hbm_gbps，ms，各列为最小 / 中位 / 最大 | 0.1652191996574402 / 0.16533119678497316 / 0.16535520553588867 | 0.1676800012588501 / 0.16768800020217894 / 0.16778240203857422 | 0.1654736042022705 / 0.16549760103225708 / 0.16556160449981688 | 0.1677567958831787 / 0.16779680252075196 / 0.16783839464187622 | 设备拷贝 kernel，2×copy_bytes，读写之和 / CUDA-event 时间。 |

<a id="hbm-controllers"></a>

## hbm controllers

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / copy engine / tau sync us | 1.5 µs 实测 | — |
| GPU / hbm controller / channel count | 无单标量，缺实测 | — |
| GPU / hbm controller / hbm read latency cycles | 746 cyc 实测 | dimensions=[256MB] |
| GPU / hbm controller / memory bus width bits | 7680 bit 实测 | — |
| GPU / hbm controller / memory clock mhz | 3996 MHz 实测 | — |
| GPU / hbm controller / sustained copy bw gbps | 6446 GB/s 实测 | — |
| GPU / hbm controller / sustained read bw gbps | 6784 GB/s 实测 | ld.cg sum-reduce 的 4 GB 工作集 |
| GPU / hbm controller / theoretical peak bw tbps | 7.67 TB/s 实测 | — |
| GPU / hbm controller / total hbm gb | 287 GB 实测 | dimensions=[287428771840 B, 267.7 GiB, 287 GB] |

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| GPU / hbm controller / hbm stack / note | HBM 参数页给出理论 7.67、实测读 6.78 TB/s，位宽 7680 bit、内存时钟 3996 MHz。 未确定 |
| GPU / hbm controller / hbm stack / stack count | 无单标量，缺实测 |
| GPU / hbm controller / hbm stack / total capacity gb | 287 GB 实测 |
| GPU / hbm controller / hbm stack / type | HBM3e 据规格推导 |

<a id="l2-capacity"></a>

## HBM stack 的模型

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / l2 cache / hbm latency cycles | 746 cyc 实测 | dimensions=[256MB] |
| GPU / l2 cache / llc latency cycles | 309 cyc 实测 | dimensions=[64KB, 4MB] |
| GPU / l2 cache / partitions | 4 count 据规格推导 | — |
| GPU / l2 cache / total capacity mb | 126.5 MB 实测 | dimensions=[132644864 B, 126.5MB] |

<a id="l2-partitions"></a>

## l2 partitions

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| GPU / l2 cache / l2 partition / count per l2 | 4 count 据规格推导 |
| GPU / l2 cache / l2 partition / far hit latency cycles | cyc 无单标量，缺实测 |
| GPU / l2 cache / l2 partition / far miss latency cycles | cyc 无单标量，缺实测 |
| GPU / l2 cache / l2 partition / near hit latency cycles | cyc 无单标量，缺实测 |
| GPU / l2 cache / l2 partition / near miss latency cycles | cyc 无单标量，缺实测 |

<a id="persistence-window"></a>

## 工作集与 persisting 窗

适用范围：B300 微测 / sm_103 系列，实验机/编译版本只取该键明示内容。

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| GPU / l2 residency controller / createpolicy available | True 实测 | — |
| GPU / l2 residency controller / max access policy window mb | 128.0 MB 实测 | dimensions=[134217728B] |
| GPU / l2 residency controller / max persisting l2 carveout mb | 79.1 MB 实测 | dimensions=[82914304B] |
| GPU / l2 residency controller / per load evict last hint effect | none-measurable 实测 | dimensions=[256MB] |

82837504 B 工作集复用 8 次、带 persisting 窗一格 10480.45 GB/s。工作集 64 MiB 复用 32 次的另一格 18693.28 GB/s。非同输入的开启/关闭对照。

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| cache control | 实验设备为 NVIDIA B300，目标与环境参数见本行，FP4 专页的环境字段单独按文。 [NVIDIA B300, sm_103a, CUDA 13.2]，[10.3, 148 SM, 228 KB, 13.2] |
| cache control | 跟踪缓存策略构造、预取、驱逐和驻留的层级及作用域。 [CUDA 13.2, ncu 2026.1]，[126 MB, 79 MB, 128 MB, 13.2, 2026.1] |
| cache control | sm_103a 跨主要工具版本未在本族完成，已有 sm_100a 对照不能外推，且需区分 12.9 与更早版本。 [sm_103a, sm_100a]，[12., ≥12.9, 13., 12.9/13.0/13.1] |
| cache control | 512 跳的链热身后在 L2，不能用来定纯 DRAM miss 的单 load 延迟。 [512] |
| cache control | 随机输入对 host 逐元素/位校验，clock64 计时、NCU 读吞吐与带宽，cuobjdump 对码，ptxas 核合法，按各操作的测法。 |
| memory | 报告实例 CC 10.3、148 SM、L2 126.50 MB，连续负载的驻留层随工作集而变。 归入 global_ld。 |
| memory | 热集合、persist window 与 warp 聚合会改变不同指标，流式访问的逐次 evict_last 不能代替已证明的持久化窗口。 |
| 交叉测量 | 比较跨工作集、宽度、波数或 cache policy 时保留条件，旧的 L2=2×DRAM 是估算。 |
| 交叉测量 | 16 MB L2 驻留复用实测约 29.4 TB/s，旧 13.18 TB/s 为两倍 DRAM 的估算。 |

[E20018 cache control · 助记符、SASS 与时间窗](#cache-control-variants) · [E20018 cache control · 测量与输入条件](#cache-control-conditions) · [E20017 global ld · 测量与输入条件](E20017-global-vector-access-and-alignment.md#global-ld-conditions)

<a id="cache-control-variants"></a>

## cache control · 助记符、SASS 与时间窗

| 指令或特定变体 | 作者 SASS | 报告的字段与单位 |
| --- | --- | --- |
| `createpolicy.fractional.L2::evict_last` | 作者未给 | speedup=2.32 x [x] |
| `discard.global.L2` | 作者未给 | 作者判读 note=net-negative [verdict] |
| `ld.global.L1::evict_last` | 作者未给 | l1-promote=45.3 percent [percent] |
| `prefetch.global.L2` | 作者未给 | speedup=2.56 x [x] |

| 操作与实际 SASS | 观测 | 方法与独立对照 |
| --- | --- | --- |
| `createpolicy.fractional.L2::evict_last` | 实测 speedup 2.32 x | 旁证 · ncu + clock64 · fractional evict_last 配 cache_hint 后热读约 197K→85K cyc、DRAM 1.21→1.05 GB。 ncu dram__bytes · 32 MB 热缓冲跨 6 次读，驻留少读回约 160 MB。 |
| `discard.global.L2` | 作者判读 note net-negative | 旁证 · ncu + timing · 丢冷行使热数据 L2 hit 33.99%→58.18%，逐条 CCTL 让总耗时增至约 5–7 倍。 |
| `ld.global.L1::evict_last` | 实测 l1-promote 45.3 percent | 旁证 · ncu + timing · 倾斜样本把热权重标 evict_last、冷权重留常规替换，L1 hit 由 1.2% 升到 45.3%。 |
| `prefetch.global.L2` | 实测 speedup 2.56 x | 旁证 · clock64 · 128 个 block 把并行计算从 0 加到 200000 次，预取的后继读加速由 1.74 倍升至 2.56 倍。 |

<a id="cache-control"></a>

## 缓存驻留与驱逐：按拼法选择计量窗口

驱逐策略、cache operator 与工作集决定实际驻留。 可汇编的 cache hint 仍需用命中率、流量或延迟检验。

<a id="cache-control-assembly-targets"></a>

## 缓存驻留与驱逐：按拼法选择计量窗口 · 这组操作数在哪些目标上可汇编

| PTX 9.1 输入（ptxas 13.1.115） | sm_103 | sm_103f | sm_103a |
| --- | --- | --- | --- |
| `discard.global.L2 [b], 128;`<br>exact form | rc=0 · 0020: CCTL.E.RML2 [R2] | rc=0 · 0020: CCTL.E.RML2 [R2] | rc=0 · 0020: CCTL.E.RML2 [R2] |

<a id="cache-control-machine-code"></a>

## cache control · 机器码与编译条件

| 结果 | 判定方法 |
| --- | --- |
| L1/L2 预取、L2 evict_last 预取、丢弃与降级分别对应 CCTL 的 PF1/PF2/PML2/RML2/DML2。 | cuobjdump SASS，SASS 静态检查 |
| createpolicy 用 uniform ALU 打包 64 位描述符，常数 fraction 可折叠。 | SASS，SASS 静态检查 |
| 带 L2 hint 的读写仍是 LDG/STG，策略在 descriptor，bulk prefetch 用 UBLKPF.L2。 | SASS，SASS 静态检查 |
| L1 evict_normal/last/first/unchanged/no_allocate 分别对应缺省、EL、EF、EU、NA 的 LDG。 | SASS，SASS 静态检查 |
| sm_100a 的 ptxas 12.8.93/13.2 对缓存操作编码一致，12.8 不接受 sm_103a。 | SASS diff，SASS 静态检查 · gpu=[sm_100a, sm_103a]，toolkit=[ptxas 12.8.93] |
| discard 对整条 128 B L2 行失效且不回写。 | SASS，SASS 静态检查 · dimensions=[128B] |

<a id="cache-control-operands-and-participants"></a>

## cache control · 操作数及参与者

| 结果 | 判定方法 |
| --- | --- |
| 受测 discard 长度参数只接受 128 B。 | compile probe，编译可接受性 |
| fractional policy 需要 eviction 修饰且仅接收一个 fraction，range 的次级优先级为 evict_unchanged、长度寄存器为 u32。 | compile probe，编译可接受性 |
| applypriority 可设置 evict_normal 以降级缓存行。 | compile + ncu，编译可接受性、NCU 计数器 |
| 512 MB、单 warp、领先 32 次预取将 L2 sector hit 从 2.88% 提到 20.15%。 | ncu -c1 -s1，NCU 计数器 · [single-warp]，workload=[warp lead]，dimensions=[512MB] |
| 128 个 block 把并行计算从 0 加到 200000 次，预取的后继读加速由 1.74 倍升至 2.56 倍。 | clock64，clock64 计时 · timing=[clock64] · 初次冷态 |
| 脏写后立刻 discard 再读，约 99.9999% 不符，先以 512 MB 逐出再丢弃的对照通过。 | random hash write/read compare, 2 seeds，随机输入/种子 · dimensions=[512MB] |
| 丢冷行使热数据 L2 hit 33.99%→58.18%，逐条 CCTL 让总耗时增至约 5–7 倍。 | ncu + timing，NCU 计数器、运行前后计时 · timing=[ncu]，dimensions=[128B] · 初次冷态 |
| 32 MB 热缓冲跨 6 次读，驻留少读回约 160 MB。 | ncu dram__bytes，NCU 计数器 · dimensions=[1.05GB, 160MB, 32MB] |
| 64×2 MB tile、MT=8，改变网格遍历次序使 3.10→1.55 ms，叠加驻留后 0.62 ms。 | ncu + timing，NCU 计数器、运行前后计时 · workload=[Grid swizzle]，timing=[ncu]，dimensions=[64×2, 128MB, 1.06GB, 137MB] |
| 24 个专家的 Zipf 样本中只保护热专家 5.23→3.78 ms，再对冷数据 discard 为 4.68 ms。 | ncu + timing，NCU 计数器、运行前后计时 · timing=[ncu]，dimensions=[6MB, 144MB, 582MB, 569MB] · 初次冷态 |
| 均匀专家分布中使用热保护后 6.39→5.74 ms。 | timing，运行前后计时 · dimensions=[1.11GB] |
| 倾斜样本把热权重标 evict_last、冷权重留常规替换，L1 hit 由 1.2% 升到 45.3%。 | ncu + timing，NCU 计数器、运行前后计时 · timing=[ncu] · 初次冷态 |
| 512 个工作项中最热三个专家占 239，按 token 计数识别热集合。 | sampling，方法类别见本行报告方法/试验名 |
| 倾斜权重时 LRU 基线已约 75% L2 hit，约 30% 改善上限为作者估算。 | analysis + ncu，NCU 计数器 · timing=[ncu] |
| 越界 64 GB 的预取完成，同地址全局负载触发访问错误。 | run，运行返回/正确性 · dimensions=[64GB] |
| 设备查询报告 L2 126 MB、最大持久化 79 MB、最大 access policy window 128 MB（单位）。 | cudaDeviceGetAttribute，方法类别见本行报告方法/试验名 · dimensions=[126MB, 79MB, 128MB] |

<a id="cache-control-issue-rate"></a>

## cache control · 发射率与独立负载

| 结果 | 判定方法 |
| --- | --- |
| 128 次/线程的 L2 预取发射约 3090 cyc，128 KB 的 DRAM 取数约 17800 cyc。 | clock64，clock64 计时 · dimensions=[128KB] |
| 单 warp 领先距离扫描每次读约 708 cyc，禁用预取约 534 cyc，共享 GPU 的命中率波动。 | ncu, honest limitation，NCU 计数器 · [Single-warp, single-warp]，workload=[warp lead, warp throughput]，timing=[ncu] |
| 128 KB 的逐访问 CCTL 与块 UBLKPF 发射分别约 3090、1533 cyc，后继读分别提速 1.74–2.56、1.47 倍。 | SASS + clock64，SASS 静态检查、clock64 计时 · [single-thread]，workload=[tile issue]，timing=[clock64]，dimensions=[128KB, 128×1024] |
| fractional evict_last 配 cache_hint 后热读约 197K→85K cyc、DRAM 1.21→1.05 GB。 | ncu + clock64，clock64 计时、NCU 计数器 · dimensions=[1.05GB] |
| range evict_last 的热读约 86K cyc，DRAM 1.05 GB。 | ncu，NCU 计数器 · dimensions=[1.05GB] |
| host 持久化窗口 hitRatio=1 时热读 197K→133K cyc，DRAM 1.21→1.05 GB。 | ncu + clock64，clock64 计时、NCU 计数器 · timing=[ncu, clock64]，dimensions=[1.05GB] |
| 把缓存行从 evict_last 降至 evict_normal 后复读约 95K cyc，维持优先级约 56K cyc。 | clock64，clock64 计时 |
| 该指针链 L1/L2 为约 206/296 cyc，cg/no_allocate 走 L2，保留与另一指针链的独立口径。 | clock64 pointer-chase，clock64 计时 · timing=[clock64] · 依赖结果的回读 |
| 同一线程对不同地址连续发 CCTL，每条 L2/L1 预取、discard、降级各约 106/107/133/123 cyc，range policy 227 cyc。 | clock64，clock64 计时 · [single-thread]，timing=[clock64] · 背靠背 |
| 持久化上限约 79 MB，热集从 48 增至 110 MB，耗时 154K→646K cyc。 | clock64，clock64 计时 · dimensions=[48MB, 79MB, 110MB] |

<a id="cache-control-invalid-inputs"></a>

## cache control · 失败输入与运行边界

| 结果 | 判定方法 |
| --- | --- |
| 无效 L2 policy 句柄测试未见结果差异或错误。 | random hash compare，随机输入/种子 |
| 64/128/256 B 的 L2 预取长度提示生成带 LTC 的负载，store 汇编拒绝相应修饰。 | SASS/compile，SASS 静态检查、编译可接受性 · dimensions=[64B, 128B, 256B] |

<a id="cache-control-independent-controls"></a>

## discard.global.L2 的近邻证据 · 独立实现或原件的适用边界

| 变体 | 邻近测法与未测部分 |
| --- | --- |
| `discard.global.L2` | pointer-chase cache control、旁路或 scratch sweep 是测量工况，不是 CCTL.E.RML2 指令 issue/latency。 |

<a id="cache-control-conditions"></a>

## cache control · 测量与输入条件

按操作、输入和计时器核探针。

共同输入：grid=592，block=256，稀疏性=dense，page_gpu=GPU2。

固定条件：工况未给具体计时边界。

**历史微测，执行状态、拟合量与计数随各工况列示**

| 操作、路径与输入条件 | 实测、拟合或缺项（随量标单位） | 执行资源、计数及静态 SASS |
| --- | --- | --- |
| naive: REDG.E.ADD.F32 per thread · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / default，实测 · contenders=151552，contention_C=8，distinct_addrs_C=8，iters=4096，格式=f32(4B)，访问模式=atomic contention C=8，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 5.26；争用度 (count) = 8 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 168MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 · 工作集 B=176160768，working_set_MB=168，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 4612.99 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 256MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 · 工作集 B=268435456，working_set_MB=256，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 4609.44 | — |
| warp-aggregate: MATCH.ANY+REDUX.SUM → 1 REDG.E.ADD.F32/warp · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / warp-aggregate，实测 · contenders=151552，contention_C=1，distinct_addrs_C=1，iters=4096，格式=f32(4B)，访问模式=atomic contention C=1，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 21.037；争用度 (count) = 1；conflict/wagg_speedup (ratio) = 32.019786910197865 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 79MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测 · 工作集 B=82837504，working_set_MB=79，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 10480.45；persist_ratio (ratio) = 0.9119429816470654 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 126MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测 · 工作集 B=132120576，working_set_MB=126，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 6031.8；persist_ratio (ratio) = 0.9455803001752643 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 168MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测 · 工作集 B=176160768，working_set_MB=168，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 5527.83；persist_ratio (ratio) = 1.198318227440337 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 100MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 · 工作集 B=104857600，working_set_MB=100，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 9279.43 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 126MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 · 工作集 B=132120576，working_set_MB=126，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 6378.94 | — |
| naive: REDG.E.ADD.F32 per thread · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / default，实测 · contenders=151552，contention_C=1，distinct_addrs_C=1，iters=4096，格式=f32(4B)，访问模式=atomic contention C=1，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 0.657；争用度 (count) = 1 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 256MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测 · 工作集 B=268435456，working_set_MB=256，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 5181.35；persist_ratio (ratio) = 1.1240736401818878 | — |
| warp-aggregate: MATCH.ANY+REDUX.SUM → 1 REDG.E.ADD.F32/warp · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / warp-aggregate，实测 · contenders=151552，contention_C=8，distinct_addrs_C=8，iters=4096，格式=f32(4B)，访问模式=atomic contention C=8，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 21.036；争用度 (count) = 8；conflict/wagg_speedup (ratio) = 3.9992395437262362 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 40MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测，L2 驻留 · 工作集 B=41943040，working_set_MB=40，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 12587.95 | — |
| ld.global.L2::evict_last.v4.b64 (LDG.E.ELL2.256, per-load evict-last hint) · ["LDG.E.ELL2.256"] / LDG.E.ELL2.256 · DRAM→L2→reg (reuse K=8) / 100MB reused 8x / load / per-load .L2::evict_last (requires 256-bit .v8.b32/.v4.b64 on sm_103a)，measured-qualitative，原 cache 操作和分配/驱逐条件决定范围，NCU 重放 cache policy 与 PTX／程序逐指令 cache 操作分列。 · working_set_MB=100，K_passes=8，格式=b64x4(256-bit)，访问模式=contiguous streaming reuse，对齐=32B，执行单元=LSU | 事务大小 (B) = 32；带宽 (GB/s) = 3954.5 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 100MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测 · 工作集 B=104857600，working_set_MB=100，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 7031.76；persist_ratio (ratio) = 0.7577793032546181 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 79MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / default (LRU)，实测 · 工作集 B=82837504，working_set_MB=79，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 11492.44 | — |
| ld.global.v4.f32 (LDG.E.128), K reuse passes · ["LDG.E.ELL2.256","LDG.E.128.CONSTANT"] · DRAM→L2→reg (reuse K=8) / 40MB reused 8x (L2=126.5MB, carve-out=79.1MB) / load / persisting-window (createpolicy.fractional/accessPolicyWindow, hitRatio=1, hitProp=Persisting, window=79MB carve-out)，实测，L2 驻留 · 工作集 B=41943040，working_set_MB=40，K_passes=8，dim=1D，格式=fp32(4B)，访问模式=contiguous streaming, K-pass reuse，对齐=16B，执行单元=LSU | 事务大小 (B) = 128；带宽 (GB/s) = 12663.96；persist_ratio (ratio) = 1.0060383144197425 | — |
| warp-aggregate: MATCH.ANY+REDUX.SUM → 1 REDG.E.ADD.F32/warp · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / warp-aggregate，实测 · contenders=151552，contention_C=256，distinct_addrs_C=256，iters=4096，格式=f32(4B)，访问模式=atomic contention C=256，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 31.269；争用度 (count) = 256；conflict/wagg_speedup (ratio) = 0.998467286138519 | — |
| naive: REDG.E.ADD.F32 per thread · ["REDG.E.ADD.F32.FTZ.RN.STRONG.GPU","MATCH.ANY"] · reg→L2/DRAM RMW (atomic) / L2/DRAM / atomic/RMW / default，实测 · contenders=151552，contention_C=256，distinct_addrs_C=256，iters=4096，格式=f32(4B)，访问模式=atomic contention C=256，对齐=4B，执行单元=L2-ALU | 事务大小 (B) = 4；Gincr_s (Gincr/s) = 31.317；争用度 (count) = 256 | — |

<a id="cache-control-missing-fields"></a>

## cache control · 缺测字段及工况数

| 操作 | 未单列的物理量 | 对应工况数 |
| --- | --- | --- |
| naive: REDG.E.ADD.F32 per thread | bw_gbps、conflict/wagg_speedup、latency_cyc、occupancy_pct、sector_util_pct 为 null | 3 |
| ld.global.v4.f32 (LDG.E.128), K reuse passes | conflict、latency_cyc、occupancy_pct、persist_ratio、sector_util_pct 为 null | 6 |
| warp-aggregate: MATCH.ANY+REDUX.SUM → 1 REDG.E.ADD.F32/warp | bw_gbps、latency_cyc、occupancy_pct、sector_util_pct 为 null | 3 |
| ld.global.v4.f32 (LDG.E.128), K reuse passes、ld.global.L2::evict_last.v4.b64 (LDG.E.ELL2.256, per-load evict-last hint) | conflict、latency_cyc、occupancy_pct、sector_util_pct 为 null | 7 |

## 相关实验与规格

[B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [全局向量读写、对齐与事务](E20017-global-vector-access-and-alignment.md#global-ld-conditions) · [一次 GEMM 的 DRAM 字节与带宽](../../../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot)
