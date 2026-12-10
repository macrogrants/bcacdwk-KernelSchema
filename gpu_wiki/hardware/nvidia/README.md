# NVIDIA 硬件规格

[GPU Wiki](../../README.md) › [hardware](../README.md) › [nvidia](README.md)

先按具体型号和板型定位（如 H100 未注明板型 / PCIe / SXM、A100 80 GB / 40 GB、RTX PRO 6000 Max-Q / Workstation）。原记录别名（如任务名 `NVIDIA L20D`、跨卡图例名）与具名实机或厂规分栏查阅，不自动等同。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E10001 B300 SXM6 AC](E10001-b300-hardware-specifications.md) | 一个 block 的 shared 申请上限是多少，启用的 SM 有几个？ | 默认/opt-in/每 SM 预算、148 SM 实机、原名 L20D 边界 · [HGX 单卡与八卡 INT8](E10001-b300-hardware-specifications.md#hgx-int8) · [两种 FP4 整卡模型输入](E10001-b300-hardware-specifications.md#fp4-operand-peak) · [每 CTA 动态 shared 与驻留分界](../../microbench/nvidia/b300/scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#dynamic-shared-residency) |
| [E10002 B200](E10002-b200-hardware-specifications.md) | 引用 FP8 或 FP4 峰值时该取哪一列？ | SM100、dense 与 2:4 稀疏 · [4096³ FP16 整核](../../microbench/nvidia/b200/E21008-fp16-gemm-tile-and-consumer-timings.md#full-problem) |
| [E10003 A100 SXM 80 GB](E10003-a100-sxm-80gb-hardware-specifications.md) | 怎样从整卡 HBM 带宽折算每 SM 的字节数？ | 108 SM、1.41 GHz、shared 单独计 · [SXM 80 GB 的 W4A16](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-sxm-80gb) |
| [E10004 H100，板型未注明](E10004-h100-hardware-specifications.md) | 怎样用带宽与延迟估算每 SM 要有多少在途数据？ | 3 TB/s、500 ns、132 个等效活跃 SM（已知板型直达 E10005/E10006） |
| [E10005 H100 PCIe](E10005-h100-pcie-hardware-specifications.md) | 这块 GH100 的 HBM 与每 SM 的 FP32、FP64 资源是多少？ | PCIe 80 GB HBM2e、执行单元数 · [HBM DDR 时钟与寄存器总量](E10005-h100-pcie-hardware-specifications.md#physical-resource-totals) · [PCIe 80 GB 的 W4A16](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#h100-pcie) |
| [E10006 H100 SXM](E10006-h100-sxm-hardware-specifications.md) | 怎样由 dense BF16 与 HBM 带宽求屋顶线脊点？ | 989.4 TFLOP/s、3.35 TB/s · [HBM DDR 时钟与寄存器总量](E10006-h100-sxm-hardware-specifications.md#physical-resource-totals) |
| [E10007 H200](E10007-h200-hardware-specifications.md) | 哪些 Hopper 精度有额定值，怎样配 H200 的带宽？ | HBM3e、FP4/FP6 留空 · [约 1.7 ms 的同步属性查询与 device 0 缓存](E10007-h200-hardware-specifications.md#property-query-latency) · [H200 SXM 的 FFPA](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h200) |
| [E10008 H20](E10008-h20-hardware-specifications.md) | 这组 H20 配置的 BF16 计算与带宽在哪个强度交界？ | 78 SM、148 TFLOP/s、约 4 TB/s · [H20 的 BF16 attention](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h20) |
| [E10009 H800 SXM5](E10009-h800-sxm5-hardware-specifications.md) | 怎样计算 FlashMLA 每 token 的流量并选带宽分母？ | E4M3、FP32 scale、BF16 RoPE、656 B/token（同页另收仅标 SXM 的 chunk-scan） · [BF16 dense 两组发起者](../../programming/cute-cpp/E60018-blackwell-fmha-forward-and-backward.md#flashmla-dense-consumers) |
| [E10010 L20](E10010-l20-hardware-specifications.md) | HGEMM 的 FP16 利用率以哪个理论吞吐为分母？ | 119.5 TFLOP/s，具名 L20（与 SM103 任务名 L20D 区分） · [L20 的反向缓冲精度](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#l20) |
| [E10011 RTX 3080 Laptop](E10011-rtx-3080-laptop-hardware-specifications.md) | 这台移动卡的 HGEMM 对照确认了哪些板型与环境条件？ | WSL2、64×64 warp tile，时钟与功率未给 |
| [E10012 RTX 4090](E10012-rtx-4090-hardware-specifications.md) | HGEMM 如何同时与作者理论分母和实测 cuBLAS 比较？ | FP16 330 TFLOP/s，默认 Tensor Core |
| [E10013 RTX 5080](E10013-rtx-5080-hardware-specifications.md) | GB203 上有哪些执行单元和显存可用于解释微测？ | 16 GB GDDR7，每 SM 两个 FP64 单元 |
| [E10014 RTX 5090](E10014-rtx-5090-hardware-specifications.md) | 变换模型怎样从整卡和每 SM 资源给出带宽上限？ | 170 SM、2.41 GHz、shared 128 B/clk/SM · [RTX 5090 的 FFPA 头维](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#rtx-5090) |
| [E10015 RTX PRO 5000 Blackwell](E10015-rtx-pro-5000-blackwell-hardware-specifications.md) | 工作站资料如何区分容量选项、位宽和各精度峰值？ | 48/72 GB、512 bit，部分吞吐由相邻精度推导 |
| [E10016 RTX PRO 6000 Blackwell Max-Q](E10016-rtx-pro-6000-blackwell-max-q-hardware-specifications.md) | Max-Q 版的带宽及精度峰值怎样选？ | 96 GB GDDR7 ECC，Max-Q 功率与时钟 |
| [E10017 RTX PRO 6000 Blackwell Workstation](E10017-rtx-pro-6000-blackwell-workstation-hardware-specifications.md) | 工作站版 FP8 dense 和稀疏峰值各是多少？ | FP32 累加、2:4，与 SM100/103 的支持对照 |

<a id="by-measured-device"></a>

## 按设备、板型和实验图例查找

| 其余独立板档（E10022–E10030） | 可查的条件 |
| --- | --- |
| [Tesla K40](E10022-tesla-k40-hardware-specifications.md#tesla-k40) | 两档 Boost 和 GDDR5 ECC |
| [Tesla M40](E10023-tesla-m40-hardware-specifications.md#tesla-m40) | 96 个 FP64 核与 0.21 TFLOP/s |
| [Tesla P100 SXM](E10024-tesla-p100-hardware-specifications.md#tesla-p100) | 早期 732 与后表 720 GB/s、DGX-1 八卡 · [P100 与 GTX Titan 的 CUB 归约](E10024-tesla-p100-hardware-specifications.md#cub-reduce-device-rates) |
| [Tesla V100 SXM2](E10025-tesla-v100-hardware-specifications.md#tesla-v100) | 16/32 GB、单卡 125 与另一次 1.38 GHz 实验 · [FP16 残差、两次/四次 GEMM 与最大误差](E10025-tesla-v100-hardware-specifications.md#half-input-refinement) |
| [A100 SXM4 40 GB](E10026-a100-sxm4-40gb-hardware-specifications.md#sxm4-40gb) | 1,555 GB/s、FP64 普通与 Tensor |
| [GeForce RTX 2080 Ti](E10027-geforce-rtx-2080-ti-device-and-measurements.md#stream-overlap) | 两条 stream、45% 重叠 · [NCU 手册四图口径](E10027-geforce-rtx-2080-ti-device-and-measurements.md#profiler-memory-tables) |
| [RTX A6000（Ampere）](E10028-rtx-a6000-ampere-device-and-measurements.md#rtx-a6000) | 102,400 B shared/SM、FP32 SGEMM · [逐形状 cuBLAS trace 与第 21 页的设备标注](E10028-rtx-a6000-ampere-device-and-measurements.md#cublas-shape-trace) |
| [RTX A4500](E10029-rtx-a4500-device-attributes.md#reported-device) | 56 SM、NCU Target 2023.3.0.0 · [六份实际 NCU 报告](../../profile/nsight-compute/nvidia-sm86/2023.3.0.0/E40018-rtx-a4500-sobel-transpose-and-double3-actions.md#samples) |
| [A100 PCIe 40 GB](E10030-a100-pcie-40gb-device-and-measurements.md#pcie-40gb) | 40 GB HBM2、W4A16 论文实验 · [该板型的十二对 W4A16](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-pcie-40gb) |

| 实验图例或附注索引 | 可查内容与比较对象 |
| --- | --- |
| [A2](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a2) | 2.8 SGEMM NT，约 81–82% |
| [A40](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a40) | 3.0 SGEMM NT，约 85% |
| [L40](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#l40) | 3.0 SGEMM NT，约 86% |
| [Titan V（TitanV）](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#titan-v) | 2.8 与 2.2，含未画 TF32 柱 |
| [RTX 2080 Ti](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#rtx-2080-ti) | 两个版本各自的 cuBLAS |
| [A100（图例）](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#a100-release) | 布局 GEMM、ResNet-50 各方向 cuDNN |
| [H100（图例）](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-release) | 3.0 SGEMM，板型未注明 |
| [H100 SXM5 700 W](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-sxm5-700w) | 软件组合、K 与 FP8 累加 |
| [Blackwell SM100（SKU 未给）](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#sm100-at-power) | 理论 @ power 分母 |
| [H800 PCIe](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h800-pcie) | 8K 图标与 BF16 技术报告 |
| [NVIDIA H20-3e](../../programming/cuda-cpp/E50010-attention-timing-windows.md#kda-decode-fla-layouts) | CUDA 12.8 的 KDA decode 包装调用，按 batch、头数与布局查 FLA 基线和两种 cuLA 时间；GB200 另列 |
| [H20Z（8K 图题）](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h20z) | 路径与 16K 图题冲突另记 |
| [Tesla T4](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#t4) | 五种长度、dropout 与 mask |
| [Tesla P40 / P4](E10024-tesla-p100-hardware-specifications.md#pascal-inference) | Pascal INT8 原厂说明 |
| [GeForce GTX Titan](E10024-tesla-p100-hardware-specifications.md#cub-reduce-device-rates) | CUB reduce 的两种输入宽度和有效 GB/s |
| [GeForce RTX 5060 8 GB](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/E40003-range-replay-and-kernel-filters.md#rtx5060-rms-pingpong) | BF16 RMS epilogue 的 event 热窗 |

- **仅有软件目标预设或工具默认分母的型号：** 查 [TVM 目标预设](E10003-a100-sxm-80gb-hardware-specifications.md#software-target-presets-arch)。SSU 工具给 H100 NVL、B100、L40/L40S、A10 的默认 FP32 SIMT 分母分别为 67、60、36.6、31.2 TFLOP/s，用户 override 优先；带宽另取设备查询。
- **H800 按板型分流：** [SXM5 的 FlashMLA 带宽与计算预算](E10009-h800-sxm5-hardware-specifications.md#mla-task-length) · [仅标 SXM 的 chunk-scan 六个长度](E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan) · [仅标 SXM 的 FP16/FP8 GEMM 七个 K](../../microbench/nvidia/cross-card/E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm) · [PCIe 的 attention](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h800-pcie)。
