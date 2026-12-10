# E10024 Tesla P100 的板级资源与计算峰值

<a id="tesla-p100"></a>

## 16 GB SXM 的带宽和非 Tensor 算力是多少？

后出的 A100 白皮书表 4 将此配置标为 SXM，HBM2 的时钟为 703 MHz DDR。703×2×4096÷8≈719,872 MB/s，表列 720 GB/s。较早的 Volta 白皮书 PDF 第 26 页在介绍 P100 时称最大带宽 732 GB/s，未给出与 720 的差异来源。表 4 的普通 FP16 峰值为 21.2 TFLOP/s。

NVIDIA《Tesla V100 GPU Architecture》v1.1 表 1（PDF 第 15 页）的单 GPU 列按 Boost 给额定峰值。NA 是原表对 Tensor Core 项的标记。

| 规格项 | Tesla P100 |
| --- | --- |
| 架构、芯片 | Pascal GP100 |
| SM / TPC，每卡 | 56 / 28 |
| FP32 核，每 SM / 每卡 | 64 / 3584 |
| FP64 核，每 SM / 每卡 | 32 / 1792 |
| Tensor Core，每 SM / 每卡 | NA / NA |
| GPU Boost（MHz） | 1480 |
| FP32 / FP64 / Tensor 峰值（TFLOP/s） | 10.6 / 5.3 / NA |
| 显存接口、单卡容量 | 4096-bit HBM2，16 GB |
| L2 / 卡 | 4096 KB |
| shared / SM | 64 KB |
| 寄存器文件 / SM | 256 KB |
| 板级 TDP | 300 W |

<a id="dgx-1"></a>

## DGX-1 的八卡与系统功率

Volta 白皮书表 3（PDF 第 43 页）的 P100 系统配 8 张 16 GB 卡，GPU FP16 合计约 170 TFLOP/s（8×21.2≈169.6）。另列 CPU FP32 3 TFLOP/s，整机最大功率 3,200 W。显存总计 128 GB，单卡的板级 TDP 为 300 W。

<a id="pascal-inference"></a>

## Tesla P40 与 P4 的 INT8 推理

同一白皮书的推理节（PDF 第 54 页）将高吞吐 INT8 产品点名为 Tesla P40，接近 48 TOPS；还列出 Tesla P4 支持 INT8，未给 P4 的绝对吞吐。这里的整数运算量与 P100 的 FP16 分属不同执行路径。

<a id="cub-reduce-device-rates"></a>

## P100 和 GTX Titan 的 CUB reduce 速度各对应多少输入？

CCCL 的 CUB 调度参数注释为 Tesla P100 记录了两种 reduce 输入：64M 个 4-byte 元素为 591 GB/s，256M 个 1-byte 元素为 583 GB/s。两种规模的输入字节数相同。与注释相邻的 Policy600 使用 256 threads/block、16 items/thread、每次向量化载入 4 项。P100 板型、原采集时钟和原始时长未随注释给出。

同一文件另为 **GeForce GTX Titan** 给出 48M 个 4-byte 元素 255.1 GB/s、192M 个 1-byte 元素 228.7 GB/s。相邻 Policy500 的参数为 256、20、4。设备名称取自作者的量注，不足以把 GTX Titan 归给后来另一张 Titan V，也不能由策略的编号倒推出测量的编译目标。注释没有说明 M 用十进制还是二进制。库的多个调度分支重复这些读数，只算一次。
