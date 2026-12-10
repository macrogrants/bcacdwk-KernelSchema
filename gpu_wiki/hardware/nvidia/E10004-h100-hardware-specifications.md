# E10004 H100 未注明板型时的 shared 容量与在途预算

本页收录仅标作 H100 / SM90、未注明板型的片上存储与在途预算（已知板型直接查 [E10005 H100 PCIe](E10005-h100-pcie-hardware-specifications.md#hopper-peak-domains) 或 [E10006 H100 SXM](E10006-h100-sxm-hardware-specifications.md#compute)）。未指明板型的 H100 记录给出每 SM 最多 228 KB 可配置 shared；按 3 TB/s、500 ns、132 个等效活跃 SM 的工作假设，维持该带宽约需 11.4 kB/SM 在途，实际是否适用取决于具体 SKU、实测延迟与活跃 SM 数。

**怎样用带宽与延迟估算每 SM 要有多少在途数据？**

<a id="on-chip-memory"></a>

## 片上存储

**区分具名卡档与教材范围：** FlyDSL 教材列的 NVIDIA/AMD SMEM、LDS 与寄存器范围未给具体型号，QuACK 的 Hopper 示意写 192–256 KB，而 H100 卡档按 SM 记可配置 shared 至 228 KB。教材中的存储延迟/带宽仅为说明性范围，不能当作单 CTA 可申请上限或特定探针的实测值。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| shared memory, SMEM, Shared Memory | 192-256 KB | H100,Hopper,h100,hopper（库或项目条件），H100,Hopper,h100,hopper |
| shared memory, DRAM, SMEM, HBM3, memory hierarchy | ~10-20 ns，~150-200 ns，~400ns，>100 TB/s，~20-30 TB/s，~5-10 TB/s，3.35 TB/s | A100,H100,h100（库或项目条件），A100,H100,h100 |

将一块 32 行的 float tile 的行距从 32 加到 33，容量增加 128 B/CTA。在 H100 的 32-bank 标量读模型里，这能把一列的 32 个不同字分散到各 bank。估驻留时须将新 tile 计入每 CTA 的申请量。[shared 广播、列读和 padding](../../microbench/nvidia/h100/E21101-warp-address-sectors-and-shared-memory-banks.md#shared-bank-padding)

<a id="specifications"></a>

## 规格与适用边界

此处资料的作者只标 H100 或 SM90。 共享内存、warp 数据交换和教材假设按各自实验机读。

<a id="software-device-assumptions"></a>

## 库使用的容量与编译目标

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| SMEM | 228 KB，~3 KB，224 KB | Backward only, custom tile choices / Hardware Constraints (H100)（库或项目条件），Backward only, custom tile choices / Hardware Constraints (H100) |
| smem | 96KB | H100（库或项目条件），H100 |

<a id="inflight-bandwidth-estimate"></a>

## 带宽目标应怎样换算成每 SM 未完成字节数？

用目标字节/秒乘加载延迟秒可得全卡需在途字节，再除实际参与的 SM 数，例如 3 TB/s、500 ns、132 个等效 SM，得到约 11.4 kB/SM。 技术说明的约 90% 峰值估计另给 H100 32 KB/SM、H200/B200 64 KB/SM，缺该表每项的独立实测条件，应用时按实测延迟、有效带宽和活跃 SM 重算。

## 相关实验与规格

[H100 的地址、sector 与 shared bank](../../microbench/nvidia/h100/E21101-warp-address-sectors-and-shared-memory-banks.md) · [H100 shared 与 SHFL 混合归约](../../microbench/nvidia/h100/E21102-shuffle-shared-memory-and-mixed-reduction.md) · [H100 带宽口径、spill 与主机拷贝](../../microbench/nvidia/h100/E21103-bandwidth-accounting-spills-and-host-transfer.md)

[H100 PCIe，114 SM，普通 FP64 25.6、Tensor 51.2 TFLOP/s](E10005-h100-pcie-hardware-specifications.md#hopper-peak-domains) · [H100 SXM5，132 SM，普通 FP64 33.5、Tensor 66.9 TFLOP/s](E10006-h100-sxm-hardware-specifications.md#compute)
