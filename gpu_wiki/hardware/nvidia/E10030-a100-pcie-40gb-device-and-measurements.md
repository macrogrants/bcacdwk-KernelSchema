# E10030 A100 PCIe 40 GB 的 W4A16 实验设备

<a id="pcie-40gb"></a>

## 同为 40 GB，哪个实验用的是 PCIe 卡？

《Accelerating a Triton Fused Kernel for W4A16 Quantized Inference with SplitK Work Decomposition》§3.1 点名 A100 40GB PCIe。表 9 将架构标作 Ampere，并给以下环境说明，数值保留原表的单位与显示精度。

| 作者列出的资源 | A100 PCIe |
| --- | --- |
| 显存 / 带宽 | 40 GB HBM2 / 1.5 TB/s |
| SM / L2 | 108 SM / 40 MB |
| L1 Cache/SM（原表头） | 192 KB/SM |
| FP16 Tensor Core | 312 TFLOP/s，未标稠密或稀疏、累加类型及 Boost |

表 1、4 的 W4A16 融合核在 M=1、16，各对六组 N=K 给出 split-K 与 data-parallel 吞吐。例 M=1、N=K=512，分别为 0.01、0.07 TFLOP/s；M=16 的相同 N、K 为 0.3、0.1 TFLOP/s。

[PCIe 40 GB 的十二个配对形状](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-pcie-40gb) · [同容量 SXM4 的厂规](E10026-a100-sxm4-40gb-hardware-specifications.md#sxm4-40gb)
