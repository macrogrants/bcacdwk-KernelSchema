# E10023 Tesla M40 的板级资源与计算峰值

<a id="tesla-m40"></a>

## 为什么 FP64 峰值约为 FP32 的 1/32？

每个 SM 有 128 个 FP32 核和 4 个 FP64 核。两者都按每周期一次 FMA 计，24×4×2×1.114≈214 GFLOP/s，24×128×2×1.114≈6.84 TFLOP/s。对照表分别显示 0.21 和 6.8 TFLOP/s。

NVIDIA《Tesla V100 GPU Architecture》v1.1 表 1（PDF 第 15 页）的单 GPU 列按 Boost 给额定峰值。NA 是原表对 Tensor Core 项的标记。

| 规格项 | Tesla M40 |
| --- | --- |
| 架构、芯片 | Maxwell GM200 |
| SM / TPC，每卡 | 24 / 24 |
| FP32 核，每 SM / 每卡 | 128 / 3072 |
| FP64 核，每 SM / 每卡 | 4 / 96 |
| Tensor Core，每 SM / 每卡 | NA / NA |
| GPU Boost（MHz） | 1114 |
| FP32 / FP64 / Tensor 峰值（TFLOP/s） | 6.8 / 0.21 / NA |
| 显存接口、单卡容量 | 384-bit GDDR5，最高24 GB |
| L2 / 卡 | 3072 KB |
| shared / SM | 96 KB |
| 寄存器文件 / SM | 256 KB |
| 板级 TDP | 250 W |
