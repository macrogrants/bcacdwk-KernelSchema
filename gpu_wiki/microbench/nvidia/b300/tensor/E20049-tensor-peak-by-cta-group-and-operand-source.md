# E20049 按 CTA group 与 SS/TS 选峰值

148 SM、1.902 GHz 的 BF16 SS 模型从整卡 2,290.0 TFLOP/s 反算约 4,067.6 MAC/(周期·SM)。block-scaled FP4 K64 用 SS 时为 9,164 TFLOP/s，经 tcgen05.cp 为 A 供数的 TS 模型按 64.4/72 折为 8,196.7；非块缩放 E2M1 K32 为 4,582 TFLOP/s。

**怎样在 148 SM 实例、单/双 CTA 和不同精度之间选 MAC/周期的分母？**

每条 SASS 的逐精度字段中，FP16→FP32 记 2291、两种 FP4 为 4582/9164、DMMA 的 FP64 为 1.1，单项未另注 unit，父字段使用 TFLOP/s。FP4 同时在整卡推导中明确标为 TFLOP/s。FP16 的 2291 与整卡 BF16 模型 2290.0 分列。此模型的 tcgen05 INT8→INT32 字段为空，另有 warp 指令的实测。BF16 每 SM 的 MAC/cycle 由整卡值反算，重新乘 2×148×1.902/1000 回到整卡值只验证单位换算。

<a id="int8-denominators"></a>

## B300 INT8 的厂规、warp 实测与 tcgen05 字段各用什么分母？

| 查什么 | B300 的数值与取法 |
| --- | --- |
| HGX 单 GPU 产品峰值 | 4169750（Oct25）第 5 页右下栏印 307 sparse TOPS，按脚注 2 折为 153.5 dense TOPS。 |
| HGX 八卡平台均摊 | NVIDIA HGX 网页印 3 sparse POPS，3×1000/8=375 sparse TOPS/GPU，dense 为 187.5。两份原厂资料均未解释其与单 GPU 栏的差异。 |
| dense warp `mma.sync`，S8×S8→S32 | xzwgit 的整卡 event 报约 151 TOPS。AbiralShakya 的 B300 SXM6 AC 另测 503.814 op/(SM·cycle)，148 SM，校准 2032.39 MHz，折算约 151.54 TOPS。两组都有独立的设备与时间口径。 |
| `tcgen05.mma.kind::i8` | 同一组 M128N128、预热 16、三次取优的 per-kind 探针里，BF16 K16 成功，64.4 cyc/MMA、4,070 MAC/cyc，i8 在 sm_103a 组装时拒绝。这一行没有运行时间，模型的 INT8→INT32 标量也为空。 |

若把 event 报告的整数 151 分别除以两种 dense 规格，会得到约 98.4% 和 80.5%。两数描述同一个已发布读数选用两个参照时的算术结果。event 运行没有披露其功耗、SM 数或实际频率，无法由这些百分数判定两张厂规产生差异的原因。[原厂列头、倍率和出处](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#hgx-int8) · [两次指令测量的输入和时间窗](E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp) · [PTX i8 带目标的支持表](E20041-fp4-matrix-operand-layout-and-scale.md#precision-and-packed-input)

<a id="architecture-and-limits"></a>

## 架构资源与基线参数

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| 容量 / max blocks | block 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| 容量 / max warps | warp 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / L1 | cyc 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / MMA N128 | cyc 无单标量，derived / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / 发起开销 / mbar arrive / 默认条件 / 发起占用（cyc） | 24 cyc 未确定 / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / 发起开销 / mbar wait / 默认条件 / 完成时延（cyc） | 487 cyc 未确定 / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / 发起开销 / mbar wait / 默认条件 / 发起占用（cyc） | 50 cyc 未确定 / 程序/模型引用，代码/跨架构表 |
| LATENCY CYC / 速率 / misc rulings / cluster barrier cyc | 356.46 cyc 未确定 / 程序/模型引用，代码/跨架构表 |

| 操作或负载 | 可用条件或失败原因 |
| --- | --- |
| issue cost.tma load.default.issue occupancy cyc | 4 KiB 的二维 tensor load 实测发起占用 44.8 cyc/条。 1024 B 的 linear bulk 给 65.5 cyc 的 R=2…16 斜率，保留为 linear 观测和旧 tensor 代理。 |

实机测值、软件模型与系列规格在各表带有来源。 双 CTA 的操作数分布、线程束发射、FP4 的 scale 和操作数来源分别选择。

双 SM 的一项协作 GEMM 记录 1.18× 加速，另列 L2 read 比 0.78。 相同标签下的平方形流量折算系数为 1.33，字段标为推导。 改 tile 或地址映射时要核实际分享的 A/B 数据。

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 vs B200 Key Differences | VRAM | Delta = +60% | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP4 Peak (dense) | Delta = +50% | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP4 Peak (sparse) | Delta = Same | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP16/BF16 Tensor | Delta = Same | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP8 Tensor | Delta = Same | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | INT8 Tensor | Delta = −95.8%，Blackwell Ultra prioritizes FP4 rather than INT8 | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP32 CUDA | Delta = Same | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | FP64 CUDA | Delta = −96.6% (inference-optimized) | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | PCIe | Delta = Verify against the deployed platform documentation | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | TDP | Delta = Power limits are platform-specific | B300 vs B200 Key Differences |
| B300 vs B200 Key Differences | Cooling | Delta = Mandatory liquid cooling | B300 vs B200 Key Differences，原比较行对液冷作了普遍化推断，DGX 标准系统资料明确风冷。 |
| B300 vs B200 Key Differences | Compute Capability | Delta = Minor arch revision | B300 vs B200 Key Differences |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP4 Tensor throughput | Optimization Implication = B300 has +50% FP4 dense throughput | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP64 CUDA throughput | Optimization Implication = B300 NOT suitable for FP64 HPC | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP32 CUDA throughput | Optimization Implication = Same | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | Memory capacity | Optimization Implication = B300 fits larger models without sharding | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | PCIe generation | Optimization Implication = Verify the host interface exposed by the deployed platform | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | tcgen05.mma | UMMA / Optimization Implication = Same Tensor Core instruction path | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | TMEM | Optimization Implication = Accumulators in Tensor Memory | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | TMA | Optimization Implication = Bulk global-to-shared memory transfers | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |

<a id="ss-ts-peak"></a>

## 操作数供给与整卡峰值

B300 微测库的 `peak_tflops` 按精度和 A 的位置选取上界，使用 148 SM、1.902 GHz，每个 MAC 计 2 FLOP。SS 指 A、B 都从 shared 读；此处的 TS 折损只计须用 `tcgen05.cp` 将 A 送入 TMEM 的情形。按同样的分母，可以从 9,164×64.4/72 得到约 8,196.7 TFLOP/s。[两种 FP4 指令的名称、K 与模型输入](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#fp4-operand-peak)

| 计算对象与参数 | 计算结果 | 同次输入、中间量与可比较的分支 | 公式和使用条件 |
| --- | --- | --- | --- |
| peak_tflops | 具体分支见同一行 | bf16 peak_tflops=2290.0，bf16 mac_per_cyc_per_sm=4067.6，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops bf16=2290.0，SS / derate_x=1.0，TS / peak_tflops bf16=2048.3，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 报告限制：alt_path_ceiling=1，cited_claim_chars=90，per_precision=5 |
| peak_tflops precision bf16 operand-form ss | GEMM / selected_peak_tflops bf16=2290.0 | bf16 peak_tflops=2290.0，bf16 mac_per_cyc_per_sm=4067.6，bf16 flop_per_cyc_per_sm=8135.1，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops bf16=2290.0，SS / derate_x=1.0，TS / peak_tflops bf16=2048.3，TS / derate_x=1.118，备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6，备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6，备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 报告限制：per_precision_cross_check=1 |
| peak_tflops precision bf16 operand-form ts | GEMM / selected_peak_tflops bf16=2048.3 | bf16 peak_tflops=2290.0，bf16 mac_per_cyc_per_sm=4067.6，bf16 flop_per_cyc_per_sm=8135.1，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops bf16=2290.0，SS / derate_x=1.0，TS / peak_tflops bf16=2048.3，TS / derate_x=1.118，备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6，备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6，备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 报告限制：per_precision_cross_check=1 |
| peak_tflops precision fp16 operand-form ss | GEMM / selected_peak_tflops fp16=2290.0 | fp16 peak_tflops=2290.0，fp16 mac_per_cyc_per_sm=4067.6，fp16 flop_per_cyc_per_sm=8135.1，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp16=2290.0，SS / derate_x=1.0，TS / peak_tflops fp16=2048.3，TS / derate_x=1.118，备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6，备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6，备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 报告限制：per_precision_cross_check=1 |
| peak_tflops precision fp16 operand-form ts | GEMM / selected_peak_tflops fp16=2048.3 | fp16 peak_tflops=2290.0，fp16 mac_per_cyc_per_sm=4067.6，fp16 flop_per_cyc_per_sm=8135.1，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp16=2290.0，SS / derate_x=1.0，TS / peak_tflops fp16=2048.3，TS / derate_x=1.118，备选管线 / mma_sync_mac_per_cyc_per_sm value=1015.6，备选管线 / tcgen05_mac_per_cyc_per_sm=4067.6，备选管线 / tcgen05_faster_x=4.01 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 报告限制：per_precision_cross_check=1 |
| peak_tflops precision fp4 operand-form ss | GEMM / selected_peak_tflops fp4=9164.0 | fp4 peak_tflops=9164.0，fp4 mac_per_cyc_per_sm=16277.3，fp4 flop_per_cyc_per_sm=32554.6，fp4 value=4582，fp4 value=9164，fp4 max_delta_pct=50.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp4=9164.0，SS / derate_x=1.0，TS / peak_tflops fp4=8196.7，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision fp4 operand-form ts | GEMM / selected_peak_tflops fp4=8196.7 | fp4 peak_tflops=9164.0，fp4 mac_per_cyc_per_sm=16277.3，fp4 flop_per_cyc_per_sm=32554.6，fp4 value=4582，fp4 value=9164，fp4 max_delta_pct=50.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp4=9164.0，SS / derate_x=1.0，TS / peak_tflops fp4=8196.7，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision fp8 operand-form ss | GEMM / selected_peak_tflops fp8=4581.0 | fp8 peak_tflops=4581.0，fp8 mac_per_cyc_per_sm=8136.9，fp8 flop_per_cyc_per_sm=16273.8，fp8 value=4581，fp8 max_delta_pct=0.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp8=4581.0，SS / derate_x=1.0，TS / peak_tflops fp8=4097.5，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision fp8 operand-form ts | GEMM / selected_peak_tflops fp8=4097.5 | fp8 peak_tflops=4581.0，fp8 mac_per_cyc_per_sm=8136.9，fp8 flop_per_cyc_per_sm=16273.8，fp8 value=4581，fp8 max_delta_pct=0.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops fp8=4581.0，SS / derate_x=1.0，TS / peak_tflops fp8=4097.5，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision nvfp4 operand-form ss | GEMM / selected_peak_tflops nvfp4=9164.0 | nvfp4 peak_tflops=9164.0，nvfp4 mac_per_cyc_per_sm=16277.3，nvfp4 flop_per_cyc_per_sm=32554.6，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops nvfp4=9164.0，SS / derate_x=1.0，TS / peak_tflops nvfp4=8196.7，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision nvfp4 operand-form ts | GEMM / selected_peak_tflops nvfp4=8196.7 | nvfp4 peak_tflops=9164.0，nvfp4 mac_per_cyc_per_sm=16277.3，nvfp4 flop_per_cyc_per_sm=32554.6，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops nvfp4=9164.0，SS / derate_x=1.0，TS / peak_tflops nvfp4=8196.7，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision tf32 operand-form ss | GEMM / selected_peak_tflops tf32=1146.0 | tf32 peak_tflops=1146.0，tf32 mac_per_cyc_per_sm=2035.6，tf32 flop_per_cyc_per_sm=4071.1，tf32 value=1146，tf32 max_delta_pct=0.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops tf32=1146.0，SS / derate_x=1.0，TS / peak_tflops tf32=1025.0，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |
| peak_tflops precision tf32 operand-form ts | GEMM / selected_peak_tflops tf32=1025.0 | tf32 peak_tflops=1146.0，tf32 mac_per_cyc_per_sm=2035.6，tf32 flop_per_cyc_per_sm=4071.1，tf32 value=1146，tf32 max_delta_pct=0.0，GEMM / cadences mma_pipe_occupancy_cyc value=64.4，GEMM / cadences tcgen05_cp_cyc_per_cp value=72，SS / peak_tflops tf32=1146.0，SS / derate_x=1.0，TS / peak_tflops tf32=1025.0，TS / derate_x=1.118 | 整卡峰按每周期每 SM 的 MAC×2×SM 数×张量时钟换算，SS 直接供给两操作数，TS 还受 cp 节奏约束。 |

<a id="software-peak-assumptions"></a>

## 跨架构峰值参考与软件参数

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| fp32 per cyc sm | 87.0 op/cyc/SM 实测，代码/跨架构表 |
| lane rate / int / aggregate | 63.0 未确定，代码/跨架构表 |
| memory system / HBM / total bw tb per s | 6.92 TB/s 未确定 / 程序/模型引用，代码/跨架构表 |

条件与窗口：精度/架构的来源字面量，按精度、活跃 SM 与时钟推算整卡上限。

**软件参数与选择条件**

| 物理量或条件 | 值、单位与证据等级 |
| --- | --- |
| sm 100 / Tensor 峰值（TFLOP/s） / bf16 | 2250.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 100 / Tensor 峰值（TFLOP/s） / fp16 | 2250.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 100 / Tensor 峰值（TFLOP/s） / fp4 | 9000.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 100 / Tensor 峰值（TFLOP/s） / fp8 | 4500.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 100 / Tensor 峰值（TFLOP/s） / nvfp4 | 9000.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 100 / Tensor 峰值（TFLOP/s） / tf32 | 1125.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 80 / Tensor 峰值（TFLOP/s） / bf16 | 312.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 80 / Tensor 峰值（TFLOP/s） / fp16 | 312.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 80 / Tensor 峰值（TFLOP/s） / tf32 | 156.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 89 / Tensor 峰值（TFLOP/s） / bf16 | 366.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 89 / Tensor 峰值（TFLOP/s） / fp16 | 366.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 89 / Tensor 峰值（TFLOP/s） / fp8 | 733.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 89 / Tensor 峰值（TFLOP/s） / tf32 | 183.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 90 / Tensor 峰值（TFLOP/s） / bf16 | 989.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 90 / Tensor 峰值（TFLOP/s） / fp16 | 989.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 90 / Tensor 峰值（TFLOP/s） / fp8 | 1979.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |
| sm 90 / Tensor 峰值（TFLOP/s） / tf32 | 495.0 TFLOPS vendor-spec / 原标签下的峰值来源声明，代码/跨架构表 |

<a id="tensor-peak"></a>

## Tensor Core 峰值与实测口径

| 模型内标识 | 组件的技术作用与取证边界 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.tensor_core` | idesc 用于选 MMA 形状与数据类型，NVFP4 用 E4M3 block scale、MX 用 E8M0。SS/TS 从不同路径供给 A。旧 UTC/Q/O 简写须经同版反汇编核对。早期关于独立 TC 时钟的说法已更正。 |

| 起点 | 关系和全部具名端点 |
| --- | --- |
| `gpu.gpc.tpc.sm.subpartition.tensor_core` | 与对方双向连接 gpu.gpc.tpc.sm.tmem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |
| `gpu.gpc.tpc.sm.subpartition.tensor_core` | 数据流向 gpu.gpc.tpc.sm.collector_buffer、gpu.gpc.tpc.sm.smem。 本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 |

| 具名元件 | 原说明的技术结论与限制 |
| --- | --- |
| tensor core | idesc 用于选 MMA 形状与数据类型，NVFP4 用 E4M3 block scale、MX 用 E8M0。SS/TS 从不同路径供给 A。旧 UTC/Q/O 简写须经同版反汇编核对。早期关于独立 TC 时钟的说法已更正。 |

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| tensor_cores | 640 count |
| tensor_cores_per_sm | 4 /SM |

| 物理量或条件 | 值、单位与证据等级 | 条件与时间窗 |
| --- | --- | --- |
| SM / subpartition / tensor core / commit scope / covers all prior uncommitted mma | true 实测 | — |
| SM / subpartition / tensor core / commit scope / queue depth limit upto n32 | false 实测 | — |
| SM / subpartition / tensor core / commit scope / single commit fixed overhead cycles | 342 实测 | — |
| SM / subpartition / tensor core / encoding / IMMA | "整数 MMA" 据规格推导 | — |
| SM / subpartition / tensor core / encoding / OMMA | "8-bit（octal）" 据规格推导 | — |
| SM / subpartition / tensor core / encoding / m dim / n dim | "MMA tile 的 M、N 维" 据规格推导 | — |
| SM / subpartition / tensor core / legacy isa on sm103 / mma sp ampere sparse 2of4 / available | true 实测 | [m16n8k32] |
| SM / subpartition / tensor core / legacy isa on sm103 / mma sp ampere sparse 2of4 / effective speedup vs dense | 1.87 实测 | [m16n8k16, m16n8k32]，["m16n8k16","m16n8k32"] |
| SM / subpartition / tensor core / legacy isa on sm103 / mma sync volta warp mma / available | true 实测 | — |
| SM / subpartition / tensor core / legacy isa on sm103 / wgmma hopper warpgroup mma / available | false 实测 | [ptxas, sm_103a]，["ptxas","sm_103a","B300"] ["ptxas","sm_103a"] |
| SM / subpartition / tensor core / tcgen05 mma / accumulator halving on b300 | false 实测 | — |
| SM / tensor cores per sm | 4 据规格推导 | [b300] |

HGX 单 GPU FP4 Tensor Core 原表按 sparse / dense 给出 18 / 14 PFLOPS（HGX 八卡为 144 / 108 PFLOPS，dense 均摊 13.5；相邻 GB300 NVL72 单 GPU 为 20 / 15 PFLOPS）。历史规格 L30 写 TOPS、比较栏写 TFLOPS；此处保留原列并以厂商 PFLOPS 为主规格。额定表不含实钟、SS/TS、依赖链或实作吞吐，各项目须使用独立分母。

HGX B300 单 GPU BF16/FP16 原印 `4.5 PLFOPS`，对照八卡 36 PFLOPS 与稀疏脚注校读为 4.5 PFLOPS sparse、2.25 PFLOPS dense；单 GPU INT8 为 307 TOPS sparse（dense 153.5），八卡 3 POPS 均摊为 375 sparse（dense 187.5）；FP8/FP6 为 9 sparse、4.5 dense PFLOPS；TF32 为 2.2 sparse、1.1 dense PFLOPS。独立微测的 BF16 2,290 TFLOPS 属作者模型输入。另有一组 148 SM 全设备 UMMA BF16 的实测：CUDA events 全核 2,108.57 / 2,102.74 TFLOP/s（隔离单/双 SM 15.50 / 30.75），独立 30 s 功耗约 1,095.55 / 1,091.37 W（实验机限额 1,100 W）；测量与规格分列，各自保留原形状、时钟及窗口。

在 148 SM 模型中，FP4 的 SS/TS 估算上界为 9,164.0 / 8,196.7 TFLOPS，BF16 为 2,290.0 / 2,048.3 TFLOPS。公式假定经 `tcgen05.cp` 向 A 供数的 TS 受约 72 cyc/cp 节奏约束，MMA 参数为 64.4 cyc/tile-MMA；若 softmax warp 已用 `tcgen05.st` 写好 P（如 PV），TS 的 A 已在 TMEM，此段不走该 `cp`（见 [QK 与 PV 的供数、N128 五组计时](E20003-tcgen05-mma-issue-and-completion.md#operand-supply-by-form)）。该模型接口与时钟参数既不能给厂商 18/14 PFLOPS 额定补加未披露的 SS/TS，也不能直接当作任意 kernel 的持续量。

条件与窗口：精度/架构的来源字面量，按精度、活跃 SM 与时钟推算整卡上限。

**软件参数与选择条件**

该软件的默认 Tensor 峰值和 `sm 103` 覆盖表对六个精度键给出相同的整卡参数。源表把输入标为“实测”；调用方取它们作为峰值上界，每一行均未附特定 GEMM 的工作量和实测时长。选择 FP4 的 kind 与 SS/TS 路径时，使用[操作数供给模型](#ss-ts-peak)。

| 软件精度键 | 默认和 sm_103 两个入口采用的整卡上界（TFLOP/s） |
| --- | ---: |
| bf16、fp16 | 2,290.0 |
| fp4、nvfp4 | 9,164.0 |
| fp8 | 4,581.0 |
| tf32 | 1,146.0 |

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| B300 | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 1,100 TFLOPS，With 2:4 Sparsity = 2,200 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)，Training / inference matrix multiply |
| B300 | FP16 | BF16 (Tensor Core) / Peak TFLOPS / TOPS = 2,250 TFLOPS，BF16 (Tensor Core) / With 2:4 Sparsity = 4,500 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)，Training / inference |
| B300 | FP8 | FP6 (Tensor Core, FP32 Accumulate) / Peak TFLOPS / TOPS = 4,500 TFLOPS，FP6 (Tensor Core, FP32 Accumulate) / With 2:4 Sparsity = 9,000 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)，Inference / low-precision training |
| B300 | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 187.5 TOPS，With 2:4 Sparsity = 375 TOPS | HGX B300 八卡平台的均摊值。公式、单 GPU 独立规格与测窗见 [INT8 分母](#int8-denominators)。 |
| B300 | FP4 Peak (dense) | B300 (GB300 / sm_103) = 13,500 TFLOPS (13.5 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences，按数据格式、执行单元及稠密／结构稀疏选择矩阵计算分母。 |
| B300 | FP4 Peak (sparse) | B300 (GB300 / sm_103) = 18,000 TFLOPS (18 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences，按数据格式、执行单元及稠密／结构稀疏选择矩阵计算分母。 |
| B300 | FP16/BF16 Tensor | B300 (GB300 / sm_103) = 2,250 TFLOPS | B300 vs B200 Key Differences |
| B300 | FP8 Tensor | B300 (GB300 / sm_103) = 4,500 TFLOPS | B300 vs B200 Key Differences |
| HGX B300 | INT8 Tensor | 187.5 dense TOPS/GPU（八卡平台均摊） | 历史 B300/B200 比较所用的 B300 一侧分母。 |
| B300 | FP4 Tensor throughput | SM103 (B300 Blackwell Ultra) = 13.5 PFLOPS dense / 18 PFLOPS sparse | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| B300 | tcgen05.mma | UMMA / SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| Blackwell Ultra / SM103 | FP16 | BF16 GEMM / SM103 Path = tcgen05.mma (UMMA) | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips，Warp-group level MMA with TMEM accumulators |
| Blackwell Ultra / SM103 | TF32 GEMM | SM103 Path = tcgen05.mma (UMMA) | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips，TF32 path with FP32 accumulate |
| Blackwell Ultra / SM103 | FP8 | FP6 GEMM / SM103 Path = Block-scaled UMMA | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips，Handle scale factors，FP6 support added in sm_103 |
| Blackwell Ultra / SM103 | FP4 GEMM | SM103 Path = NVFP4 / MXFP4 enhanced UMMA | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips，Primary inference target，+50% dense throughput vs sm_100 |

**厂商单 GPU 规格**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| FP4 Tensor Core / HGX B300 | 18 PFLOPS sparse、14 PFLOPS dense（原表整数精度）。 PFLOPS | FP4 Tensor Core / HGX B300，原厂单 GPU 规格，#page=5，同一单 GPU 表 / FP4 Tensor Core¹，脚注 1 |
| INT8，TF32，FP64/FP64 Tensor Core | INT8 307 TOPS sparse，TF32 2.2 PFLOPS sparse。 合并标签 FP64/FP64 Tensor Core 为 1.2 TFLOPS。 TOPS，PFLOPS，TFLOPS | INT8，TF32，FP64/FP64 Tensor Core，原厂单 GPU 规格，#page=5，单 GPU INT8 Tensor Core²、TF32 Tensor Core²、FP64/FP64 Tensor Core |
| FP8/FP6 Tensor Core | 9 PFLOPS sparse，依据脚注 2 换算 4.5 PFLOPS dense。 PFLOPS | FP8/FP6 Tensor Core，原厂单 GPU 规格＋脚注换算，#page=5，单 GPU FP8/FP6 Tensor Core² / HGX B300 |
| FP16/BF16 Tensor Core | 原页单位印作 4.5 PLFOPS，结合 HGX 八卡页 36 PFLOPS sparse ÷8，单位可校读为 PFLOPS，再按脚注得到 2.25 PFLOPS dense。 PLFOPS（原误植），PFLOPS | FP16/BF16 Tensor Core，原厂单 GPU 原表印字，#page=5，单 GPU FP16/BF16 Tensor Core² / HGX B300 |

适用范围：Moral 的 00_ldgsts_s2_bif16 报告，NCU 2025.4.0.0。

**实机报告或工作负载**

| 属性或实验项 | 值与单位 |
| --- | --- |
| active_sms | 1 count |
| cluster_count | 0 count |
| mean_tflops | 15.501544 TFLOP/s |
| mean_tflops_per_sm | 15.501544 TFLOP/s/SM |
| mean_effective_sm_clock_mhz | 1916.987440 MHz |
| smi_mean_sm_clock_mhz | 2032.000000 MHz |
| mean_temperature_c | 48.214815 °C |
| active_sms | 148 count |
| mean_tflops | 2108.574292 TFLOP/s |
| mean_tflops_per_sm | 14.247124 TFLOP/s/SM |
| mean_effective_sm_clock_mhz | 1766.893242 MHz |
| smi_mean_sm_clock_mhz | 1906.765152 MHz |
| mean_temperature_c | 65.909091 °C |
| active_sms | 2 count |
| cluster_count | 1 count |
| mean_tflops | 30.747125 TFLOP/s |
| mean_tflops_per_sm | 15.373562 TFLOP/s/SM |
| mean_effective_sm_clock_mhz | 1916.912615 MHz |
| mean_temperature_c | 48.939394 °C |
| cluster_count | 74 count |
| mean_tflops | 2102.743555 TFLOP/s |
| mean_tflops_per_sm | 14.207727 TFLOP/s/SM |
| mean_effective_sm_clock_mhz | 1776.411565 MHz |
| smi_mean_sm_clock_mhz | 1920.646465 MHz |
| mean_temperature_c | 66.618687 °C |

适用范围：B300 微测 / sm_103 系列，精度/架构的来源字面量，按精度、活跃 SM 与时钟推算整卡上限。

**给定实例的参数，实测、规格推导与未知按值标示**

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| 18 PFLOPS sparse、14 PFLOPS dense（原表整数精度）。 | 原行写 FP4，未指定 SS/TS、矩阵形状和功率时钟。 此处采用 sparse / dense 两个明示值。 |
| 9 PFLOPS sparse，依据脚注 2 换算 4.5 PFLOPS dense。 | 脚注的二分之一只用于 ² 的行，各 operand form 实际吞吐另证。 |
| 原页单位印作 4.5 PLFOPS，结合 HGX 八卡页 36 PFLOPS sparse ÷8，单位可校读为 PFLOPS，再按脚注得到 2.25 PFLOPS dense。 | “PLFOPS”保留为源误植。 2.25 为换算，非来自特定 BF16 probe。 |
| INT8 307 TOPS sparse，TF32 2.2 PFLOPS sparse。 合并标签 FP64/FP64 Tensor Core 为 1.2 TFLOPS。 | 前两行按脚注 2 dense 为一半。 FP64 源行未拆出独立 Tensor Core 通路，CC 手册类型表和具体指令另核。 |

<a id="execution-precision"></a>

## 原架构对照

HGX B300 单 GPU 原表的 FP32 CUDA 峰值为 75 TFLOPS（八卡 600÷8 的历史规格均摊得同值；以单卡原表为主引，并保留八卡总量与均摊推导链，持续时钟与单指令速度另证）。该列的 FP64/FP64 Tensor Core 合列为 1.2 TFLOPS（历史规格 FP64 项为 1.25）；GB300 NVL72 相邻单 GPU 列为 FP32 80、FP64 合列 1.3 TFLOPS。CC 表的 64∶1 限非 Tensor FP32∶FP64，合列本身不足以认定专门 FP64 Tensor 管线。

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.25 TFLOPS，With 2:4 Sparsity = — | NVIDIA B300 Data Center GPU (GB300 / sm_103)，历史整机均摊 1.25，HGX 单卡原表合列 FP64/FP64 Tensor Core 1.2 TFLOPS。 Compatibility only，inference-optimized design minimizes FP64 |
| FP32 (CUDA Core) | Peak TFLOPS / TOPS = 75 TFLOPS，With 2:4 Sparsity = — | NVIDIA B300 Data Center GPU (GB300 / sm_103)，600÷8 的历史均摊，HGX 单 GPU 另有 75 TFLOPS。 Official HGX B300 total (600 TFLOPS / 8 GPUs) |
| FP32 CUDA | B300 (GB300 / sm_103) = 75 TFLOPS | B300 vs B200 Key Differences |
| FP64 CUDA | B300 (GB300 / sm_103) = 1.25 TFLOPS | B300 vs B200 Key Differences |
| FP64 CUDA throughput | SM103 (B300 Blackwell Ultra) = 1.25 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |
| FP32 CUDA throughput | SM103 (B300 Blackwell Ultra) = 75 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) |

**厂商单 GPU 规格**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| Individual Blackwell Ultra GPU Specifications / HGX B300 | FP32 75 TFLOPS，此行未列 Tensor 或 sparsity 脚注。 TFLOPS | Individual Blackwell Ultra GPU Specifications / HGX B300，原厂单 GPU 规格，#page=5，Individual Blackwell Ultra GPU Specifications / FP32 / HGX B300 |

| 可作的判断 | 适用条件与未确定项 |
| --- | --- |
| FP32 75 TFLOPS，此行未列 Tensor 或 sparsity 脚注。 | 归于该表的 HGX B300 单 GPU。 未给基频、boost、持续功耗和实机时钟，勿用额定峰值回算具体 SM 数。 |

<a id="sfu-throughput"></a>

| 测量对象 | 原定量字段 | 实验给出的分母与用途 |
| --- | --- | --- |
| SFU，近饱和测量 | throughput_per_cycle = 16，该单项未注明单位 | 2026-07-09 的 compute_throughput_fp32_fp64_int_sfu 来源给 achieved **15.84/cyc/SM**，约为 **16/cyc/SM**。 SFU 的组件路径经过 subpartition，原实测按每个完整 SM 归一。 估算整机时采用实际活跃 SM 数，单条 MUFU 的依赖延迟须另按指令查。 |

<a id="cta-group-topology"></a>

## 跨架构代码采用的峰值

B300 微测 / sm_103 系列，实验机/编译版本只取该键明示内容。

证据：SM / subpartition / ldst unit / coalescing / throughput by stride gbps。

[无轮询的 FP4/FP8 同窗 MAC 与周期](E20041-fp4-matrix-operand-layout-and-scale.md#scale-read-and-fp4-rates)

## 相关实验与规格

[TCGEN05 MMA 的发射、完成和供数](E20003-tcgen05-mma-issue-and-completion.md) · [屋顶线、带宽分母与缓冲级数](../measurement/E20046-roofline-bandwidth-compute-and-stage-budgets.md) · [整核 GEMM 的形状、精度和计时](E20048-whole-kernel-gemm-shape-and-clock.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [设备查询、实例身份与拓扑](../measurement/E20042-device-attributes-identity-and-topology.md#sm-and-gpc) · [例 89 的 SFA、SFB 地址与容量](../../../../programming/cute-cpp/E60001-blockscaled-scale-layout.md#scale-layout)
