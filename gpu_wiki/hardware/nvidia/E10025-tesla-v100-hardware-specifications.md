# E10025 Tesla V100 的板级资源与计算峰值

<a id="tesla-v100"></a>

## 单卡的 125 Tensor TFLOP/s 用的是哪组资源？

GV100 完整芯片最多有 84 个 SM；Tesla V100 产品启用下表的 80 个 SM。后出的 A100 白皮书表 4 将产品形态标为 SXM2，改列 16 或 32 GB HBM2，877.5 MHz DDR、900 GB/s。普通 FP16 为 31.4 TFLOP/s，FP16 输入、FP32 累加的 Tensor 路径为 125 TFLOP/s。

NVIDIA《Tesla V100 GPU Architecture》v1.1 表 1（PDF 第 15 页）的单 GPU 列按 Boost 给额定峰值。该版表 1 对应 16 GB。

| 规格项 | Tesla V100 |
| --- | --- |
| 架构、芯片 | Volta GV100 |
| SM / TPC，每卡 | 80 / 40 |
| FP32 核，每 SM / 每卡 | 64 / 5120 |
| FP64 核，每 SM / 每卡 | 32 / 2560 |
| Tensor Core，每 SM / 每卡 | 8 / 640 |
| GPU Boost（MHz） | 1530 |
| FP32 / FP64 / Tensor 峰值（TFLOP/s） | 15.7 / 7.8 / 125 |
| 显存接口、单卡容量 | 4096-bit HBM2，16 GB |
| L2 / 卡 | 6144 KB |
| shared / SM | 最高96 KB |
| 寄存器文件 / SM | 256 KB |
| 板级 TDP | 300 W |

<a id="mixed-gemm"></a>

## 实际 1.38 GHz 的 GEMM 用哪个峰值？

《NVIDIA Tensor Core Programmability, Performance & Precision》第 VI–VII 节的 V100 实验机未标主机接口。使用 CUDA 9.0、CC 7.0、CentOS 7.4，Boost 为 1.38 GHz。方阵 C=AB+C 的 A、B 先由 FP32 转 FP16，CUDA event 排除转换，测试 5–100 次，对 FLOP/s 取调和平均。N=8192 时 cuBLAS 的 83 TFLOP/s 除以本机理论 112.7 TFLOP/s，得 73.65%。

把 262,144 个 16×16 小 GEMM 分给 warp 的另一实验，每个 512-thread block 处理 16 个矩阵，作者的 WMMA 路径只达到 4 TFLOP/s。DGX-1 的八卡 Tensor 额定为 8×125=1,000 TFLOP/s，系统另配 3 TFLOP/s 的 CPU FP32，8×16 GB GPU 显存，整机最大 3,200 W。

[P100 版的 DGX-1 功率与 FP16 合计](E10024-tesla-p100-hardware-specifications.md#dgx-1)

<a id="half-input-refinement"></a>

## V100 的 FP16 输入舍入误差能降多少？

Markidis 等在《NVIDIA Tensor Core Programmability, Performance & Precision》式 1–3、图 5、8、9 用 FP32 GEMM 作参考，观察每格绝对误差的最大值。把 FP32 输入 A 拆成半精度主项 Aₕ 和半精度残差 Rₐ（由原输入减去主项，再存入 FP16），B 同理。只补 A 时作 AₕBₕ 和 RₐBₕ 两次 GEMM；同时补两边再加 AₕRᵦ、RₐRᵦ，共四次 GEMM，额外存两份残差。该原型用四次 cuBLAS 调用串接。

在 N=4096、输入随机取自 [−16,16] 的实验中，未补偿的最大差为 8.32，两边补偿为 0.24，约小 34.7 倍。换成 [−1,1]、N=8192 时，论文报告仅补 A 的误差约下降 30%，同时补两边约降至十分之一。结果依输入幅度、舍入以及中间结果精度而变。实验使用 CUDA 9.0；当时所缺的 Tensor batched 接口随后在 cuBLAS 9.1.128 发布（论文脚注 1）。
