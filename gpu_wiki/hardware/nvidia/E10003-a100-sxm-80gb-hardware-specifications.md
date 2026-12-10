# E10003 A100-SXM-80GB 的硬件规格与适用条件

80 GB SXM 的 A100 属于 SM80。一个全卡带宽模型取 108 SM、1.41 GHz、2.039 TB/s，于是每周期每 SM 约 13.39 B。模型中的 128 B/clk/SM 是 shared 路径的屋顶，按实际交换轮数计算片上工作量。

**怎样从整卡 HBM 带宽折算每 SM 的字节数？**

<a id="identity"></a>

## 型号、设备与板型

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| A100-SXM-80GB | Compute capability | Value = 8.0 (sm_80) | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |

**架构说明与指令支持范围**

| 具名对象 | 原声明的供应商、架构或产品 | 准入条件 |
| --- | --- | --- |
| `ampere` | nvidia / ampere / sm_80 / 8.0 | 原记录未给 product |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

设备、方法及输入：A100 80GB SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测。

**实验设置与作者报告**

| 对象或问题 | 数值或结论 |
| --- | --- |
| SMs | 108 SM count |
| clock | 1.41 GHz |
| GMEM BW | 2.039 TB/s |
| GMEM B/clk/SM | 13.39 B/clk/SM |

**历史规格表**

本表的比较列为 **A100-SXM-80GB**。

| 参数 | 值与单位 |
| --- | --- |
| Streaming Multiprocessors | Value = 108 |
| CUDA cores | Value = 6,912 |
| Third-generation Tensor Cores | Value = 432 |

适用范围：ampere，arch=ampere，sm_arch=sm_80，cc=8.0

**历史技术参数**

| 属性或实验项 | 值与单位 |
| --- | --- |
| summary | This page uses NVIDIA's published A100 80 GB SXM figures. Values in the "With sparsity" column assume NVIDIA's documented structured sparsity mode，use the dense column for ordinary kernels. |
| usage_notes | utilization = 实测 throughput / the peak that matches the kernel's dominant compute type. |

<a id="compute"></a>

## 计算吞吐与精度

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| FP64 (CUDA Core) | Dense peak = 9.7 TFLOPS，With sparsity = — | NVIDIA A100 SXM 80 GB (Ampere / sm_80) |
| FP64 (Tensor Core) | Dense peak = 19.5 TFLOPS，With sparsity = — | NVIDIA A100 SXM 80 GB (Ampere / sm_80) |

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| fp64 dense | 9.7 TFLOPS | ampere，arch=ampere，sm_arch=sm_80，cc=8.0，dtype=fp64，历史架构表的分类，具体执行路径以对应指令为准 |
| fp64 dense | 19.5 TFLOPS | ampere，arch=ampere，sm_arch=sm_80，cc=8.0，dtype=fp64，历史架构表的矩阵分类 |

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

**历史规格表**

本表的比较列为 **A100-SXM-80GB**。

| 参数 | 值与单位 |
| --- | --- |
| TF32 (Tensor Core) | Dense peak = 156 TFLOPS，With sparsity = 312 TFLOPS |
| FP16 / BF16 (Tensor Core) | Dense peak = 312 TFLOPS，With sparsity = 624 TFLOPS |
| INT8 (Tensor Core) | Dense peak = 624 TOPS，With sparsity = 1,248 TOPS |

ampere，arch=ampere，sm_arch=sm_80，cc=8.0

**历史技术参数**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| tf32 dense | 156 TFLOPS | dtype=tf32，历史架构表的矩阵分类 |
| tf32 sparse_2to4 | 312 TFLOPS | dtype=tf32，历史架构表的矩阵分类 |
| bf16 dense | 312 TFLOPS | dtype=bf16，历史架构表的矩阵分类 |
| bf16 sparse_2to4 | 624 TFLOPS | dtype=bf16，历史架构表的矩阵分类 |
| int8 dense | 624 TOPS | dtype=int8，历史架构表的矩阵分类 |
| int8 sparse_2to4 | 1248 TOPS | dtype=int8，历史架构表的矩阵分类 |

<a id="memory"></a>

## 显存、带宽与缓存

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| VRAM | Value = 80 GB HBM2e | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |
| Memory bandwidth | Value = 2,039 GB/s | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |

<a id="on-chip-memory"></a>

## 片上存储

**实验设置与作者报告**

| 对象或问题 | 数值或结论 | 设备、方法与输入 |
| --- | --- | --- |
| aggregate SMEM BW | 19.49 TB/s | A100 80GB SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |
| SMEM / GMEM | 9.56× | A100 80GB SXM · 作者 roofline 模型，decimal bandwidth，SMEM 局部 roof=128 B/clk/SM · 模型输入或推算，非本表实测 |

**历史规格表**

| 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- |
| L2 cache | Value = 40 MB | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |
| Configurable shared memory per SM | Value = Up to 164 KB | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |

<a id="roofline"></a>

## 运算强度与屋顶线

**历史规格表**

本表的比较列为 **A100-SXM-80GB**。

| 参数 | 值与单位 |
| --- | --- |
| FP16 | BF16 Tensor / Calculation = 312 / 2.039，BF16 Tensor / Ridge point = ~153 FLOPs/Byte FLOPs, Byte |
| TF32 Tensor | Calculation = 156 / 2.039，Ridge point = ~77 FLOPs/Byte FLOPs, Byte |
| FP64 Tensor | Calculation = 19.5 / 2.039，Ridge point = ~9.6 FLOPs/Byte FLOPs, Byte |
| FP64 CUDA | Calculation = 9.7 / 2.039，Ridge point = ~4.8 FLOPs/Byte FLOPs, Byte |

<a id="specifications"></a>

## 规格与适用边界

先选 80 GB SXM 的设备列，再查看精度、Tensor Core 稀疏性和带宽。 调度器为其他 target tag 设置的共享内存、线程数和寄存器只对该软件版本生效。

dense payload 选 dense 峰值，只有满足指定结构稀疏和相应指令才用 sparsity 列。 原 A100 是 SM80，warp 级 MMA 与 cp.async 可作相应实现路径，SM90 的 WGMMA/TMA 和 SM100 的 tcgen05/TMEM 要回各自目标核。

<a id="library-capacity"></a>

## 库按计算能力选用的容量

CUTLASS `SharedMemPerCC` 的 CC 选型表。 CUTLASS 或内嵌库选型表，相应版本的可用量。 逐行是否扣除 driver 预留以源码注释为准。

**软件实现或预算条件**

| CC | 库中可用量 |
| --- | --- |
| 70 | 96 KB as documented |
| 72 | 96 KB as documented |
| 75 | 64 KB as documented |
| 80 | 163 KB as documented |
| 86 | 99 KB as documented |
| 87 | 163 KB as documented |
| 89 | 99 KB as documented |
| 80 | 160 KB as documented |
| 86 | 100 KB as documented |
| 87 | 160 KB as documented |
| 89 | 100 KB as documented |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

**历史规格表**

| 板型或原架构 | 参数 | 规格或量值 | 设备与适用条件 |
| --- | --- | --- | --- |
| A100-SXM-80GB | SXM TDP | Value = 400 W | NVIDIA A100 SXM 80 GB (Ampere / sm_80) / Memory and execution resources |

<a id="software-target-presets-arch"></a>

## 软件目标预设的 arch

TVM 的目标标签规定编译器默认资源。A100 的目标是 sm_80，L2 预算 41,943,040 B，默认 shared 为 49,152 B/block。

| 同版 target tag | 具名字段和原值 | 适用代码与修订 |
| --- | --- | --- |
| nvidia/nvidia-a100 | arch = sm_80，l2_cache_size_bytes = 41943040 bytes，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/nvidia-h100 | arch = sm_90a，l2_cache_size_bytes = 52428800 bytes，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/nvidia-b100 | arch = sm_100a，l2_cache_size_bytes = 52428800 bytes，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-rtx-3060、nvidia/geforce-rtx-3070、nvidia/geforce-rtx-3070-ti、nvidia/geforce-rtx-3080、nvidia/geforce-rtx-3080-ti、nvidia/geforce-rtx-3090、nvidia/geforce-rtx-3090-ti、nvidia/nvidia-a10、nvidia/nvidia-a10g、nvidia/nvidia-a16、nvidia/nvidia-a2、nvidia/nvidia-a40、nvidia/rtx-a6000 | arch = sm_86，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/nvidia-a30 | arch = sm_80，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-rtx-2060、nvidia/geforce-rtx-2070、nvidia/geforce-rtx-2080、nvidia/geforce-rtx-2080-ti、nvidia/nvidia-t4、nvidia/nvidia-titan-rtx、nvidia/quadro-rtx-4000、nvidia/quadro-rtx-5000、nvidia/quadro-rtx-6000、nvidia/quadro-rtx-8000、nvidia/rtx-3000、nvidia/rtx-4000、nvidia/rtx-5000、nvidia/t1000、nvidia/t2000 | arch = sm_75，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/nvidia-titan-v、nvidia/nvidia-v100、nvidia/quadro-gv100 | arch = sm_70，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/quadro-gp100、nvidia/tesla-p100 | arch = sm_60，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-gtx-1050、nvidia/geforce-gtx-1060、nvidia/geforce-gtx-1070、nvidia/geforce-gtx-1070-ti、nvidia/geforce-gtx-1080、nvidia/geforce-gtx-1080-ti、nvidia/nvidia-titan-x、nvidia/nvidia-titan-xp、nvidia/p520、nvidia/p620、nvidia/quadro-p1000、nvidia/quadro-p2000、nvidia/quadro-p2200、nvidia/quadro-p3000、nvidia/quadro-p3200、nvidia/quadro-p400、nvidia/quadro-p4000、nvidia/quadro-p4200、nvidia/quadro-p500、nvidia/quadro-p5000、nvidia/quadro-p5200、nvidia/quadro-p600、nvidia/quadro-p6000、nvidia/quadro-p620、nvidia/tesla-p4、nvidia/tesla-p40 | arch = sm_61，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-910m、nvidia/geforce-gtx-950、nvidia/geforce-gtx-960、nvidia/geforce-gtx-965m、nvidia/geforce-gtx-970、nvidia/geforce-gtx-970m、nvidia/geforce-gtx-980、nvidia/geforce-gtx-980-ti、nvidia/geforce-gtx-980m、nvidia/geforce-gtx-titan-x、nvidia/quadro-m2000、nvidia/quadro-m2200、nvidia/quadro-m4000、nvidia/quadro-m5000、nvidia/quadro-m5500m、nvidia/quadro-m6000、nvidia/quadro-m6000-24gb、nvidia/quadro-m620、nvidia/tesla-m40、nvidia/tesla-m60 | arch = sm_52，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/tesla-k80 | arch = sm_37，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-920m、nvidia/geforce-gt-640-gddr5、nvidia/geforce-gt-705、nvidia/geforce-gt-720、nvidia/geforce-gt-730、nvidia/geforce-gtx-780、nvidia/geforce-gtx-780-ti、nvidia/geforce-gtx-titan、nvidia/geforce-gtx-titan-black、nvidia/geforce-gtx-titan-z、nvidia/quadro-k510m、nvidia/quadro-k5200、nvidia/quadro-k6000、nvidia/quadro-k610m、nvidia/tesla-k20、nvidia/tesla-k40 | arch = sm_35，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-gt-640m、nvidia/geforce-gt-640m-le、nvidia/geforce-gt-645m、nvidia/geforce-gt-650m、nvidia/geforce-gt-730m、nvidia/geforce-gt-735m、nvidia/geforce-gt-740、nvidia/geforce-gt-740m、nvidia/geforce-gt-745m、nvidia/geforce-gt-750m、nvidia/geforce-gt-755m、nvidia/geforce-gtx-650、nvidia/geforce-gtx-650-ti、nvidia/geforce-gtx-650-ti-boost、nvidia/geforce-gtx-660、nvidia/geforce-gtx-660-ti、nvidia/geforce-gtx-660m、nvidia/geforce-gtx-670、nvidia/geforce-gtx-670mx、nvidia/geforce-gtx-675mx、nvidia/geforce-gtx-680、nvidia/geforce-gtx-680m、nvidia/geforce-gtx-680mx、nvidia/geforce-gtx-690、nvidia/geforce-gtx-760、nvidia/geforce-gtx-760m、nvidia/geforce-gtx-765m、nvidia/geforce-gtx-770、nvidia/geforce-gtx-770m、nvidia/geforce-gtx-780m、nvidia/geforce-gtx-860m-sm-30、nvidia/geforce-gtx-870m、nvidia/geforce-gtx-880m、nvidia/nvidia-nvs-510、nvidia/quadro-410、nvidia/quadro-k1100m、nvidia/quadro-k2000、nvidia/quadro-k2000d、nvidia/quadro-k2100m、nvidia/quadro-k2200m、nvidia/quadro-k3100m、nvidia/quadro-k4000、nvidia/quadro-k4100m、nvidia/quadro-k420、nvidia/quadro-k4200、nvidia/quadro-k4200m、nvidia/quadro-k5000、nvidia/quadro-k500m、nvidia/quadro-k5100m、nvidia/quadro-k5200m、nvidia/quadro-k600、nvidia/quadro-k6000m、nvidia/tesla-k10 | arch = sm_30，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-gtx-465、nvidia/geforce-gtx-470、nvidia/geforce-gtx-480、nvidia/geforce-gtx-480m、nvidia/geforce-gtx-570、nvidia/geforce-gtx-580、nvidia/geforce-gtx-590、nvidia/quadro-plex-7000、nvidia/tesla-c2050、nvidia/tesla-c2070、nvidia/tesla-c2075 | arch = sm_20，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 32768 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-830m、nvidia/geforce-840m、nvidia/geforce-930m、nvidia/geforce-940m、nvidia/geforce-gtx-750、nvidia/geforce-gtx-750-ti、nvidia/geforce-gtx-850m、nvidia/geforce-gtx-860m-sm-50、nvidia/geforce-gtx-950m、nvidia/geforce-gtx-960m、nvidia/nvidia-nvs-810、nvidia/quadro-k1200、nvidia/quadro-k2200、nvidia/quadro-k620、nvidia/quadro-k620m、nvidia/quadro-m1000m、nvidia/quadro-m1200、nvidia/quadro-m2000m、nvidia/quadro-m3000m、nvidia/quadro-m4000m、nvidia/quadro-m5000m、nvidia/quadro-m500m、nvidia/quadro-m520、nvidia/quadro-m600m | arch = sm_50，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-410m、nvidia/geforce-610m、nvidia/geforce-705m、nvidia/geforce-710m、nvidia/geforce-800m、nvidia/geforce-820m、nvidia/geforce-gt-415m、nvidia/geforce-gt-420m、nvidia/geforce-gt-430、nvidia/geforce-gt-435m、nvidia/geforce-gt-440、nvidia/geforce-gt-445m、nvidia/geforce-gt-520、nvidia/geforce-gt-520m、nvidia/geforce-gt-520mx、nvidia/geforce-gt-525m、nvidia/geforce-gt-540m、nvidia/geforce-gt-550m、nvidia/geforce-gt-555m、nvidia/geforce-gt-610、nvidia/geforce-gt-620、nvidia/geforce-gt-620m、nvidia/geforce-gt-625m、nvidia/geforce-gt-630、nvidia/geforce-gt-630m、nvidia/geforce-gt-635m、nvidia/geforce-gt-640-gddr3、nvidia/geforce-gt-720m、nvidia/geforce-gt-730-ddr3,128bit、nvidia/geforce-gts-450、nvidia/geforce-gtx-460、nvidia/geforce-gtx-460m、nvidia/geforce-gtx-470m、nvidia/geforce-gtx-485m、nvidia/geforce-gtx-550-ti、nvidia/geforce-gtx-560-ti、nvidia/geforce-gtx-560m、nvidia/geforce-gtx-570m、nvidia/geforce-gtx-580m、nvidia/geforce-gtx-670m、nvidia/geforce-gtx-675m、nvidia/nvidia-nvs-310、nvidia/nvidia-nvs-315、nvidia/nvs-4200m、nvidia/nvs-5200m、nvidia/nvs-5400m | arch = sm_21，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 32768 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-rtx-5060-ti | arch = sm_120，l2_cache_size_bytes = 33554432 bytes，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/geforce-rtx-4090 | arch = sm_89，l2_cache_size_bytes = 75497472 bytes，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/jetson-nano、nvidia/jetson-tx1、nvidia/tegra-x1 | arch = sm_53，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 32768 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/jetson-tx2 | arch = sm_62，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 32768 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/jetson-agx-xavier | arch = sm_72，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |
| nvidia/jetson-agx-orin-32gb、nvidia/jetson-agx-orin-64gb、nvidia/jetson-orin-nano | arch = sm_87，max_shared_memory_per_block = 49152 B/block，max_threads_per_block = 1024 threads/block，registers_per_block = 65536 个 32-bit 寄存器/block，thread_warp_size = 32 threads/warp | TVM CUDA tag registry。 软件目标注册表/预设值，预设值依目标标签而定，实际资源还受设备与函数配置影响。 |

<a id="software-target-presets-l2-cache-size-bytes"></a>

## 软件目标预设的 l2_cache_size_bytes

A100 的 L2 预设为 41,943,040 B。[同一版本中各 target 的完整参数](#software-target-presets-arch)

<a id="software-target-presets-max-shared-memory-per-block"></a>

## 软件目标预设的 max_shared_memory_per_block

A100 每 block 默认 shared 预设为 49,152 B。[同一版本中各 target 的完整参数](#software-target-presets-arch)

<a id="software-target-presets-max-threads-per-block"></a>

## 软件目标预设的 max_threads_per_block

A100 每 block 线程上限预设为 1,024。[同一版本中各 target 的完整参数](#software-target-presets-arch)

<a id="software-target-presets-registers-per-block"></a>

## 软件目标预设的 registers_per_block

A100 每 block 的寄存器预算为 65,536 个 32 位寄存器。[同一版本中各 target 的完整参数](#software-target-presets-arch)

<a id="software-target-presets-thread-warp-size"></a>

## 软件目标预设的 thread_warp_size

A100 每 warp 有 32 threads。[同一版本中各 target 的完整参数](#software-target-presets-arch)

<a id="software-target-presets-warp-size-32"></a>

## 软件目标预设的 warp_size_32

TVM 的通用注册函数和 Jetson 注册函数都用 32 threads/warp；下表区分两类软件默认。

**软件实现或预算条件**

| 属性或实验项 | 值与单位 | 适用范围 |
| --- | --- | --- |
| warp_size": 32 | TVM 的 通用 GPU 注册函数为 thread_warp_size 填 32，单项 tag 的值另列。 thread | TVM 目标注册函数 |
| warp_size": 32 | TVM 的 Jetson 注册函数为 thread_warp_size 填 32，单项 tag 的值另列。 thread | TVM 目标注册函数 |

<a id="quack-hadamard-roof"></a>

## Hadamard 屋顶随最后一次 shared 交换怎样变化？

作者对 `N=2ᴸ` 每行计 `N×L` 次加减，BF16 输入输出共搬 `4N B`，假定 SM-local 屋顶 128 B/clk/SM。每次 staged shared 交换需 `8N B`（8K/16K 尾部直接写回使 `S=2`，32K 下 `S=3`），旧 shuffle-heavy 路径需 `48N B`；各点预测取 GMEM 与 SM-local 等上界的最小值（括号标签为限制资源）。

模型对 A100 80GB SXM 取 108 SM、1.41 GHz、GMEM 2.039 TB/s（13.39 B/clk/SM），全设备 SMEM 估计 19.49 TB/s（`SMEM/GMEM = 9.56x`）：

- **staged-SMEM（N=8K / 16K / 32K）：** `43.5 (GMEM)` / `46.9 (GMEM)` / `50.2 (GMEM)` op/clk/SM；
- **旧 shuffle-heavy（N=8K / 16K / 32K）：** `34.7 (SM-local)` / `37.3 (SM-local)` / `40.0 (SM-local)` op/clk/SM；
- **预测速度比：** `1.26x` / `1.26x` / `1.26x`。

以上为模型推算，实际耗时还受驻留、依赖与末段可行性影响。

[SXM4 40 GB 的 1,555 GB/s 与 400 W](E10026-a100-sxm4-40gb-hardware-specifications.md#sxm4-40gb) · [SXM 80 GB 的 W4A16 形状对照](../../microbench/nvidia/cross-card/E21703-w4a16-split-k-and-data-parallel-gemm.md#a100-sxm-80gb)
