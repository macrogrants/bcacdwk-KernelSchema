# NVIDIA 跨卡算子实验

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [nvidia](../README.md) › cross-card

按实验主题进入正文或同目录 TSV 原值表；引用具体型号时须保留原图的设备名、板型、软件版本与基线分母。

| 按问题选实验 | 同目录附表与常用段落 |
| --- | --- |
| [E21701 CUTLASS GEMM、卷积与不同分母](E21701-cutlass-release-gemm-and-convolution-comparisons.md) | [布局百分比（TSV）](E21701-layout-ratios.tsv) · [软件、卷积和功率分母（TSV）](E21701-release-baselines.tsv) |
| [E21702 Attention 的方向、精度和后端](E21702-attention-directions-and-precision-by-device.md) | [旧图柱标（TSV）](E21702-attention-windows.tsv) · [论文工况（TSV）](E21702-report-conditions.tsv) · [80 个工况的倍率标签（TSV）](E21702-figure-speedups.tsv) · [十张速度图的方向、缺格与演示数据边界](E21702-attention-directions-and-precision-by-device.md#figure-speedups) |
| [E21703 W4A16 分 K 与数据并行](E21703-w4a16-split-k-and-data-parallel-gemm.md) | [36 对形状与 TFLOP/s（TSV）](E21703-paired-tflops.tsv) · [拆分因子与 A100 单次采样的 13 个观察量](E21703-w4a16-split-k-and-data-parallel-gemm.md#split-factor-and-profile) |

**按型号直达：**

- **GEMM 图例与软件组合：** [A2](E21701-cutlass-release-gemm-and-convolution-comparisons.md#a2) · [A40](E21701-cutlass-release-gemm-and-convolution-comparisons.md#a40) · [L40](E21701-cutlass-release-gemm-and-convolution-comparisons.md#l40) · [Titan V（TitanV）](E21701-cutlass-release-gemm-and-convolution-comparisons.md#titan-v) · [RTX 2080 Ti](E21701-cutlass-release-gemm-and-convolution-comparisons.md#rtx-2080-ti) · [A100（图例）](E21701-cutlass-release-gemm-and-convolution-comparisons.md#a100-release) · [H100（图例）](E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-release) · [H100 SXM5 700 W](E21701-cutlass-release-gemm-and-convolution-comparisons.md#h100-sxm5-700w) · [Blackwell SM100（SKU 未给）](E21701-cutlass-release-gemm-and-convolution-comparisons.md#sm100-at-power)。
- **H800 SXM：** [FP16/FP8 GEMM（固定 M=N=8192、七个 K 的原值与单位复算）](E21701-cutlass-release-gemm-and-convolution-comparisons.md#h800-sxm-gemm)；同型号标签的 Mamba2 chunk-scan 见[硬件页的六个序列长度工况](../../../hardware/nvidia/E10009-h800-sxm5-hardware-specifications.md#h800-sxm-chunk-scan)。
- **Attention：** [H800 PCIe](E21702-attention-directions-and-precision-by-device.md#h800-pcie) · [H20Z（8K 图题）](E21702-attention-directions-and-precision-by-device.md#h20z) · [Tesla T4](E21702-attention-directions-and-precision-by-device.md#t4) · [H20](E21702-attention-directions-and-precision-by-device.md#h20) · [H200 SXM](E21702-attention-directions-and-precision-by-device.md#h200) · [L20](E21702-attention-directions-and-precision-by-device.md#l20) · [RTX 5090](E21702-attention-directions-and-precision-by-device.md#rtx-5090)。
- **W4A16 分 K：** [A100 PCIe 40 GB](E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-pcie-40gb) · [A100 SXM 80 GB](E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-sxm-80gb) · [H100 PCIe](E21703-w4a16-split-k-and-data-parallel-gemm.md#h100-pcie)。
