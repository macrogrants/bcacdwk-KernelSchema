# E10026 A100 SXM4 40 GB 的显存与精度峰值

<a id="sxm4-40gb"></a>

## 40 GB 版的带宽和 FP64 屋顶怎么选？

NVIDIA《A100 Tensor Core GPU Architecture》表 4（第 36–37 页）的 GA100 SXM4 列给出 108 SM、54 TPC，单卡 40 GB HBM2、5,120 bit、1,215 MHz DDR、TDP 400 W。理论带宽 1,215 MHz×2×5,120÷8=1,555.2 GB/s，厂表显示 1,555 GB/s。80 GB SXM 版本另有 2,039 GB/s 的条件。

| 每卡或每 SM 的资源 | 额定值 |
| --- | --- |
| 普通 FP32 / FP64 核，每 SM | 64 / 32（全卡 6,912 / 3,456） |
| Tensor Core | 4/SM，432/卡 |
| L2 / shared / 寄存器文件 | 40,960 KB/卡，shared 最高 164 KB/SM，寄存器 256 KB/SM |
| GPU Boost | 1,410 MHz |

| 计算路径（每卡） | dense | 符合 2:4 结构稀疏的有效峰值 |
| --- | --- | --- |
| 普通 FP64 / FP32 / FP16，TFLOP/s | 9.7 / 19.5 / 78 | — |
| Tensor FP64 输入及累加，TFLOP/s | 19.5 | — |
| Tensor FP16 或 BF16 输入、FP32 累加，TFLOP/s | 312 | 624 |
| Tensor TF32，TFLOP/s | 156 | 312 |
| Tensor INT8，TOPS | 624 | 1,248 |

NCCL 多设备单进程示例的 *Expected Output* 列出四个 A100-SXM4-40GB，CC 8.0、Memory 40.0 GB，rank 0–3。示例的打印代码用 CUDA totalGlobalMem 除以 1024³，虽标 GB，实际按 GiB 换算并显示一位小数。带宽与 TDP 取上面的厂表。

[同代 80 GB SXM 的带宽](E10003-a100-sxm-80gb-hardware-specifications.md#memory) · [同容量 PCIe 论文设备](E10030-a100-pcie-40gb-device-and-measurements.md#pcie-40gb) · [FP32 SGEMM 调参对照](E10028-rtx-a6000-ampere-device-and-measurements.md#sgemm)
