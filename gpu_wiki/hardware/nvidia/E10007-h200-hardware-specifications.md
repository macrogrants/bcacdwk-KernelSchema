# E10007 H200 的硬件规格与适用条件

H200 的 Hopper 规格表列 FP32 CUDA Core 67.0 TFLOPS；相同的执行目标仍需选择 H200 自己的 HBM3e 带宽来求脊点。无硬件数据的 FP4、FP6 行保留为空。

**哪些 Hopper 精度有额定值，怎样配 H200 的带宽？**

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| Streaming Multiprocessors (SMs) | Value = 132 | NVIDIA H200 (sm_90, Hopper) / Compute Units |
| All other parameters same as H100 | Value = — | NVIDIA H200 (sm_90, Hopper) / Compute Units |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H200 | FP32 (CUDA Core) | Peak TFLOPS = 67.0 TFLOPS | NVIDIA H200 (sm_90, Hopper)，Same as H100 |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP16 / BF16 (Tensor Core) | Peak TFLOPS = 989.4 TFLOPS | NVIDIA H200 (sm_90, Hopper)，Same as H100 |
| FP8 (Tensor Core) | Peak TFLOPS = 1,978.9 TFLOPS | NVIDIA H200 (sm_90, Hopper)，Same as H100 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| VRAM | Value = 141 GB HBM3e | NVIDIA H200 (sm_90, Hopper) / Memory Specifications |
| Memory Bandwidth | Value = 4.8 TB/s | NVIDIA H200 (sm_90, Hopper) / Memory Specifications |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| H200 | Precision = FP16/BF16，Ridge Point (FLOPs/Byte) = 989.4 / 4.8 ≈ 206 | Roofline Analysis Aid / Identify Bottleneck |
| H200 | Precision = FP8，Ridge Point (FLOPs/Byte) = 1978.9 / 4.8 ≈ 412 | Roofline Analysis Aid / Identify Bottleneck |

<a id="specifications"></a>

## 规格与适用边界

估算 H200 时保留 Hopper 精度、封装、容量和各自的来源。 论文的执行时延另按其方法和目标读。

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| H200 | TDP | Value = 700 W | NVIDIA H200 (sm_90, Hopper) / Memory Specifications |

<a id="roofline-model"></a>

## 软件模型采用的计算与带宽峰值

适用范围：NVIDIA H200 (sm_90, Hopper, HBM3e)（库或项目条件），工具内置 roofline 假设，对应版本、精度和稀疏条件须核。

表中是该软件模型的峰值参数。浮点按 TFLOPS，INT8 按每秒万亿次整数运算（TOPS）。模型未单列稠密与稀疏两种配置。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 |
| --- | --- |
| fp64_tensor | 33.5 TFLOPS |
| fp32_cuda | 67.0 TFLOPS |
| tf32 | 494.7 TFLOPS |
| fp16 | 989.4 TFLOPS |
| bf16 | 989.4 TFLOPS |
| fp8 | 1978.9 TFLOPS |
| int8 | 1978.9 TOPS |
| memory_bandwidth_tb_s | 4.8 TB/s |
| num_units | 132 SM |
| unit_type | SM |
| description | NVIDIA H200 (sm_90, Hopper, HBM3e) |

<a id="software-device-assumptions"></a>

## 库使用的容量与编译目标

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| shared memory | 228 KB | H100,H200,sm_90（库或项目条件），H100,H200,sm_90 |

<a id="property-query-latency"></a>

## 什么情况下每次 attention 调用会多一段宿主设备查询？

FlashInfer 的 FMHA v2 作者注释记录，H200 上每次同步调用 `cudaGetDeviceProperties` 约 1.7 ms。旧路径在每次构造 CudaDevice 时查询，可能使每次 forward 的主机调用都付这项开销；该记载未附单次日志或驱动版本。现实现以 C++ 函数局部静态变量保存 device ordinal **0** 的属性，首次成功初始化后，后续构造复制该缓存，并由 major×10+minor 计算 SM 编号。若当前设备已换到另一种卡，读取到的仍是 0 号卡属性。这一历史量描述宿主查询，不是 attention kernel 的 GPU 执行时长。[设备编号与 launch 准入](../../programming/cuda-cpp/E50012-occupancy-and-launch-geometry.md#green-partition)

## 相关实验与规格

[H200 逐精度张量吞吐](../../microbench/nvidia/h200/E21201-tensor-throughput-and-unsupported-dtypes.md) · [H200 的 FFPA 前向与反向](../../microbench/nvidia/h200/E21202-ffpa-attention-forward-and-backward.md) · [H200 SXM 的 BF16、不同 D 和 Triton 基线](../../microbench/nvidia/cross-card/E21702-attention-directions-and-precision-by-device.md#h200)
