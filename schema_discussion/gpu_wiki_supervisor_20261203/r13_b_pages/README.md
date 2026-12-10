# GPU Wiki 读者入口 · R13 讨论稿

任务中的 L20D 是检索别名。选卡时看设备原名和 CC；选源码时看库版本、目标与产品；读报告时看这一次 launch 的采集器和字段。

| 从什么问题进入 | 第一步 | 可继续读的原问题 |
|---|---|---|
| 这是哪一块卡，能申请多少片上资源？ | B300 单卡主档 `hardware/nvidia/B300_hardware_datasheet.md#identity`、`#execution-limits`，公开板型和历史部署分别登记。[A 的卡档编排](../r13_a.md) | [函数的实际资源申请](programming/cuda-cpp/launch-and-data-movement.md#resources) · [理论占用与活跃 warp](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#occupancy) |
| 这条指令的吞吐或依赖延迟是多少？ | `microbench/nvidia/B300/warp-collectives.md#credux-max-f32` 唯一归集 CREDUX 的独立热循环与另一套依赖链，分别给 warp-inst/clk/SM 与 cyc。[A 的计时段](../r13_a.md) | [精确操作数与支持目标](programming/ptx/operand-and-synchronization-contracts.md#operands) · [SASS 表的适用架构](programming/sass/b300-blockscaled-mma.md#opcode-model) |
| 缓存、点对点和 TMA 路径的字节怎么读？ | `microbench/nvidia/B300/memory.md#pointer-chase`、`#p2p`、`#ldgsts-tma`；先选依赖、方向、工作集和计时窗。[A 的测量索引](../r13_a.md) | [公开 LDGSTS 单 launch](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window) · [TMA 单播校准](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#tma-byte-calibration) |
| 首次修改 L20D 的 MXFP4 GEMM | [原 ABI 与参考](programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) → [CuTe C++ 例 89](programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89) 或 [CuTe DSL](programming/cute-dsl/b300-blockscaled-gemm.md#compile-target) | [PTX 文法和三目标编译](programming/ptx/b300-blockscaled-mma.md#build-target) · [同模块机器码](programming/sass/b300-blockscaled-mma.md#same-cubin) |
| 某个报告能决定先改哪一处？ | [内部 MXFP4，只核同窗计时](profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) 或 [公开 BF16，配对 tile 的时间与字节](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot) | [同址 PTX、SASS 与源行](programming/sass/b300-blockscaled-mma.md#report-source) · [缺少动态 PC 时](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#hotspots) |

## 按实际算子查合同

- GEMM 的分组、掩码与 scale。[分组与量化 GEMM](programming/cuda-cpp/grouped-and-quantized-gemm.md)
- 注意力中的稀疏索引、页表、量化与 LSE。[注意力与 KV cache](programming/cuda-cpp/attention-cache-contracts.md)
- token 路由到专家后怎样回写以及 recurrent 算子的最终 state。[MoE](programming/cuda-cpp/moe-routing-and-combine.md) · [GDN 与 KDA](programming/cuda-cpp/recurrent-state-contracts.md)
- 四题包的 baseline、selected 与 production 入口。[FA4、QSA 和 GDN](programming/cute-dsl/operator-entry-points.md)

## 按实现问题查栈

| 栈 | 有材料的技术页 |
|---|---|
| CUDA C++ | [数据、启动与验收](programming/cuda-cpp/launch-and-data-movement.md) · [实际库分发](programming/cuda-cpp/target-selection.md) · [根据症状选改动](programming/cuda-cpp/kernel-optimization.md) · [已有旧卡工况](programming/cuda-cpp/historical-techniques.md) |
| CuTe C++ | [张量视图与流水](programming/cute-cpp/layout-and-pipelines.md) · [SM103 blockscaled 的 atom 和 scale](programming/cute-cpp/b300-blockscaled-gemm-layout.md) |
| CuTe DSL | [Python 视图、参与者和后端](programming/cute-dsl/layout-and-pipelines.md) · [SM103 发行版本与产物](programming/cute-dsl/b300-blockscaled-gemm.md) · [已有旧卡工况](programming/cute-dsl/historical-techniques.md) |
| PTX | [操作数与同步](programming/ptx/operand-and-synchronization-contracts.md) · [CCCL wrapper 与 guard](programming/ptx/instruction-wrappers.md) · [SM103 ISA 与实编](programming/ptx/b300-blockscaled-mma.md) · [既有架构迁移经验](programming/ptx/historical-techniques.md) |
| SASS | [同构建函数、同报告地址与缺失的行表](programming/sass/b300-blockscaled-mma.md) |

按工具或旧卡查报告时，H100 PCIe 的原件在采集版 2025.1.1.0，SM120、Orin 和其他工具的现有资料在同页作具名方法简注；CycleScope 的 500 个摘要在公开 B300 报告页作独立窗口对照。[H100 PCIe](profile/nsight-compute/nvidia-sm90/2025.1.1.0/h100-pcie-throughput.md#same-launch) · [CycleScope](profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#active-cycles)
