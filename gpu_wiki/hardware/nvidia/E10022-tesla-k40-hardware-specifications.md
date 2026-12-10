# E10022 Tesla K40 的板级资源与计算峰值

<a id="tesla-k40"></a>

## 哪档 Boost 对应约 5 TFLOP/s？

峰值列按 GPU Boost 计。用较高的 875 MHz 算，2,880 个 FP32 核每周期各做一次 FMA，得到 2,880×2×0.875=5,040 GFLOP/s，与表中取整的 5 TFLOP/s 一致。810 MHz 是另一档 Boost。GDDR5 开启 ECC 时，厂方说明其校验位占用 6.25% 容量。

NVIDIA《Tesla V100 GPU Architecture》v1.1 表 1（PDF 第 15 页）的单 GPU 列按 Boost 给额定峰值。NA 是原表对 Tensor Core 项的标记。

| 规格项 | Tesla K40 |
| --- | --- |
| 架构、芯片 | Kepler GK180 |
| SM / TPC，每卡 | 15 / 15 |
| FP32 核，每 SM / 每卡 | 192 / 2880 |
| FP64 核，每 SM / 每卡 | 64 / 960 |
| Tensor Core，每 SM / 每卡 | NA / NA |
| GPU Boost（MHz） | 810/875 |
| FP32 / FP64 / Tensor 峰值（TFLOP/s） | 5 / 1.7 / NA |
| 显存接口、单卡容量 | 384-bit GDDR5，最高12 GB |
| L2 / 卡 | 1536 KB |
| shared / SM | 16/32/48 KB |
| 寄存器文件 / SM | 256 KB |
| 板级 TDP | 235 W |
