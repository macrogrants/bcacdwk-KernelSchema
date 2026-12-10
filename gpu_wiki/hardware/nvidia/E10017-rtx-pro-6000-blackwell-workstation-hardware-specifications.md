# E10017 RTX-PRO-6000-Blackwell-Workstation 的硬件规格与适用条件

RTX PRO 6000 Blackwell Workstation 的 FP32 为 126.0 TFLOP/s，FP8 Tensor Core（FP32 累加）为 1,007.6 TFLOP/s，2:4 稀疏时 2,015.2 TFLOP/s。该工作站版的带宽参考为 1.792 TB/s。

**工作站版 FP8 dense 和稀疏峰值各是多少？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| GB202 / SM120 | Compute Capability | Value = 12.0 (sm_120 / sm_120a) | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Blackwell client / GeForce lineup |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `sm120` | nvidia / blackwell-geforce / sm120 / sm_120 / 12.0 | — |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | Graphics Processing Clusters (GPCs) | Value = 12 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Texture Processing Clusters (TPCs) | Value = 94 (product-enabled value) | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Streaming Multiprocessors (SMs) | Value = 188 (product-enabled value，GB202 full chip has 192) | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | CUDA Cores | Value = 24,064 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Tensor Cores (5th gen) | Value = 752 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | RT Cores (4th gen) | Value = 188 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Texture Units | Value = 752 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | ROPs | Value = 192 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | GPU Boost Clock | Value = 2,617 MHz | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | CUDA Cores per SM | Value = 128 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Tensor Cores per SM | Value = 4 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | RT Cores per SM | Value = 1 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| GB202 / SM120 | Warp size | Value = 32 threads | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，32 threads per warp |
| GB202 / SM120 | CUDA Cores per SM | Value = 128 | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Basis for FP32/INT32/element-wise throughput |
| GB202 / SM120 | Tensor Cores per SM | Value = 4 (5th gen) | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Basis for FP16/BF16/TF32/FP8/FP4 matrix throughput |
| GB202 / SM120 | RT Cores per SM | Value = 1 (4th gen) | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Ray tracing / neural rendering |
| GB202 / SM120 | Max Registers per Thread | Value = 255 | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Register spill threshold |
| GB202 / SM120 | Registers | Size = 256 KB / SM, up to 255 regs/thread，Bandwidth/Latency = Fastest Bandwidth/Latency | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Memory Hierarchy，High register pressure rapidly reduces occupancy |
| GB202 / SM120 | Attention | FA / SM120 Path = Dedicated SM120 fast path | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Tensor Core / MMA Programming Tips，H100/B200 WGMMA/UMMA fast path is not applicable to SM120 |

适用范围：sm120，arch=blackwell-geforce，sm_arch=sm_120，cc=12.0

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| gpcs | 12 count |
| sm_count | 188 count |
| cuda_cores | 24064 count |
| tensor_cores | 752 count |
| rt_cores | 188 count |
| texture_units | 752 count |
| cuda_cores_per_sm | 128 /SM |
| tensor_cores_per_sm | 4 /SM |
| rt_cores_per_sm | 1 /SM |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.97 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，Program correctness / compatibility，not suitable for high-throughput FP64 (officially 1/64 of FP32) |
| FP32 (CUDA Core) | Peak TFLOPS / TOPS = 126.0 TFLOPS，With Sparsity = — | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，General-purpose compute, element-wise, reduction |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 251.9 TFLOPS，With Sparsity = 503.8 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，Training / inference matrix multiply |
| RTX-PRO-6000-Blackwell-Workstation | FP16 / BF16 (Tensor Core) | Peak TFLOPS / TOPS = 503.8 TFLOPS，With Sparsity = 1,007.6 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，Training / inference |
| RTX-PRO-6000-Blackwell-Workstation | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 1,007.6 TOPS，With Sparsity = 2,015.2 TOPS | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，Quantized inference |
| GB202 / SM120 | FP16 | BF16 GEMM / SM120 Path = mma.sync.aligned.m16n8k16 | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Tensor Core / MMA Programming Tips，warp-level MMA path |
| GB202 / SM120 | FP8 GEMM | SM120 Path = block-scaled / mixed-input MMA | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Tensor Core / MMA Programming Tips，Pay attention to scale layout and shared memory unpack |
| GB202 / SM120 | FP4 GEMM | SM120 Path = NVFP4 / MXFP4 block-scaled MMA | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Tensor Core / MMA Programming Tips，Requires handling e2m1 packed data with e4m3/e8m0 scale factors |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | VRAM | Value = 96 GB GDDR7 ECC | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
| RTX-PRO-6000-Blackwell-Workstation | Memory Interface | Value = 512-bit | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
| RTX-PRO-6000-Blackwell-Workstation | Memory Data Rate | Value = 28 Gbps | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
| RTX-PRO-6000-Blackwell-Workstation | Memory Bandwidth | Value = 1.792 TB/s | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
| GB202 / SM120 | GDDR7 | Size = 48-96 GB，Bandwidth/Latency = 1.344-1.792 TB/s | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Memory Hierarchy，Lower bandwidth compared to HBM，streaming kernels are typically bandwidth-bound |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| capacity_gb | 96 GB | sm120，arch=blackwell-geforce，sm_arch=sm_120，cc=12.0 |

<a id="on-chip-memory"></a>

## 片上存储

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | L2 Cache | Value = 128 MB | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
| RTX-PRO-6000-Blackwell-Workstation | Register File per SM | Value = 256 KB | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | L1 Data Cache | Shared Memory per SM / Value = 128 KB physical pool | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Total L1 Data Cache | Shared Memory / Value = 24,064 KB | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| RTX-PRO-6000-Blackwell-Workstation | Total Register File | Value = 48,128 KB | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Compute Units |
| GB202 / SM120 | Register File per SM | Value = 256 KB | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Core constraint for register pressure and occupancy |
| GB202 / SM120 | L1 | Shared Memory per SM / Value = 128 KB physical pool | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，L1 and shared memory share physical SRAM |
| GB202 / SM120 | Dynamic Shared Memory Limit | Value = 99 KB / block | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Execution Units，Direct constraint for large-tile / multi-stage pipelines |
| GB202 / SM120 | Shared Memory | Size = 128 KB L1/SMEM physical pool, dynamic cap 99 KB/block，Bandwidth/Latency = High throughput Bandwidth/Latency | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Memory Hierarchy，Bank conflicts and shared loads affect L1/TEX stat interpretation |
| GB202 / SM120 | L1/TEX Cache | Size = Shares physical SRAM with Shared Memory，Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Memory Hierarchy，sm_120 Some NCU L1/TEX hit rates are polluted by shared loads |
| GB202 / SM120 | L2 Cache | Size = 128 MB（RTX PRO 6000），Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Memory Hierarchy，Large L2 benefits tile locality / rasterization locality |

适用范围：sm120，arch=blackwell-geforce，sm_arch=sm_120，cc=12.0

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| l2_cache_mb | 128 MB |
| register_file_kb_per_sm | 256 KB/SM |
| shared_memory_kb_per_sm | 128 KB/SM |
| register_file_kb_total | 48128 KB |

<a id="interconnect"></a>

## 互联与传输方向

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | PCIe | Value = Gen 5 | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

本表的比较列为 **RTX-PRO-6000-Blackwell-Workstation**。

| 参数 | 值与单位 |
| --- | --- |
| RTX PRO 6000 Workstation | Precision = FP16/BF16 Tensor，Ridge Point (FLOPs/Byte) = 503.8 / 1.792 ≈ 281 |
| RTX PRO 6000 Workstation | Precision = FP8 Tensor，Ridge Point (FLOPs/Byte) = 1007.6 / 1.792 ≈ 562 |
| RTX PRO 6000 Workstation | Precision = FP4 Tensor，Ridge Point (FLOPs/Byte) = 2015.2 / 1.792 ≈ 1125 |
| RTX PRO 6000 Workstation | Precision = FP32 CUDA，Ridge Point (FLOPs/Byte) = 126.0 / 1.792 ≈ 70 |

<a id="specifications"></a>

## 规格与适用边界

计算预算仅取 Workstation 版原列；涉及其他型号的架构比较保留原型号与列标题。同代 SM120 其他工作站卡另见 [E10016 RTX PRO 6000 Max-Q](E10016-rtx-pro-6000-blackwell-max-q-hardware-specifications.md) 与 [E10015 RTX PRO 5000](E10015-rtx-pro-5000-blackwell-hardware-specifications.md)。

<a id="architecture-comparison"></a>

## 架构资源与支持的指令

**历史规格表**

本表的比较列为 **SM100 / SM103 (B200 / B300)**。

| 参数 | 值与单位 |
| --- | --- |
| Tensor Core Instruction Route | tcgen05.mma / UMMA |
| TMEM | Supported |
| TMA | Supported |
| cp.async | Supported |
| FP4 / FP6 | Supported |

<a id="comparison"></a>

## 跨架构规格对照

**历史规格表**

本表的比较列为 **Blackwell GeForce / RTX PRO Architecture Key Parameters (sm_120) / Key Differences from SM100 Data Center Blackwell**。

| 参数 | 值与单位 |
| --- | --- |
| Tensor Core Instruction Route | Optimization Implication = Do not copy SM100 UMMA kernels directly |
| TMEM | Optimization Implication = Accumulators stay in registers |
| TMA | Optimization Implication = Usable for bulk global-to-shared memory transfers |
| cp.async | Optimization Implication = Suitable for hand-rolled multi-stage G2S pipelines |
| FP4 / FP6 | Optimization Implication = SM120 supports NVFP4 / MXFP4 block-scaled MMA |

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP8 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 1,007.6 TFLOPS，With Sparsity = 2,015.2 TFLOPS | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，Inference / low-precision training |
| FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 2,015.2 TOPS，With Sparsity = 4,030.4 TOPS | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120)，NVFP4 / MXFP4 quantized inference |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| RTX-PRO-6000-Blackwell-Workstation | TGP | Value = 600 W | NVIDIA RTX PRO 6000 Blackwell Workstation Edition (GB202 / sm_120) / Memory Specifications |
