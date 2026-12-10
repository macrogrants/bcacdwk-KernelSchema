# NVIDIA B300（Blackwell Ultra）

选择 CTA 大小时先看单个 block 和每 SM 的资源预算。估算吞吐时先选定 HGX 单 GPU、八卡基板或具名实机，再选精度与操作数来源。本页所引 Moral 实机为 NVIDIA B300 SXM6 AC。历史 MXFP4 实例的原显示名为 NVIDIA L20D，OEM 板号仍待部署方核实。ATH 选读数值面向原授权读者；厂商规格和 Moral 的公开实验可分别回到原发布物。[资源与启动](#execution-limits) · [计算与精度](#tensor-core) · [原案例的输入](../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [Wiki 入口](../../README.md)

<a id="identity"></a>

## 1. 芯片与 SM

| 参数 | 值 | 适用对象与出处 |
|---|---|---|
| 芯片与计算能力 | GB110，CC 10.3 | MIG 620 的 B300 行。CUDA 产品表同列 B300、GB300，区分板型还需设备标识。[MIG 产品行][mig] · [CUDA 产品列][cc] |
| 组成与启用 SM | 两个 die，NV-HBI 10 TB/s。系列最多 160 SM | 芯片内部连接和系列上限。Moral 的设备属性与 gpu004 的设备快照各报 **148 SM**。[芯片图与规格][chip] · [Moral 设备字段](#moral-source) · [gpu004 快照][nap] |
| 公开实机 PCI 标识 | Device **3182** / Subsystem Vendor **10DE** / Subsystem Device **20E6**（十六进制） | Moral 回显的名称和完整三元组均对应 B300 SXM6 AC。采集驱动 610.43.02。Linux 参考驱动支持表也有这块板的精确行。[报告原列](#moral-source) · [驱动板型行][pci] |
| 任务检索名 L20D | 原名 NVIDIA L20D，设备 CC 10.3，构建环境记 10.3a | 三项分别来自原部署的名称、设备属性和构建记录。同驱动的公开 SKU 对照不能将全部原字段配成一个 B300 型号。原授权读者按报告页的固定提交、case 0 CSV 表头和五次 capture 复核，字段名见附表。[原案例 launch](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) |

<a id="toolchain"></a>

用 CC 选择可运行的函数时还要检查构建目标。原案例的驱动 580.105.08、nvcc 13.1.115、NCU 2025.4.1.0 与 Moral 的采集环境分别登记。实际选 `sm_103`、`sm_103f` 或 `sm_103a` 时，要查看具体指令、操作数和该版工具的接受条件。[PTX 目标及编译结果](../../programming/ptx/b300-blockscaled-mma.md#build-target) · [公开 BF16 报告](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot)

<a id="execution-limits"></a>

## 2. 线程、Warp、CTA 与 Cluster

| 参数 | 值 | 作用域与出处 |
|---|---|---|
| Warp、CTA 与常驻上限 | 32 threads/warp，1,024 threads/block，至多 32 blocks、64 warps、2,048 threads/SM | CC 10.3 的资源上限。实际驻留 CTA 数还取决于函数请求。[CUDA 13.2 CC 表][limits] |
| 寄存器 | 65,536 个 32-bit 寄存器/SM（256 KiB/SM），每 block 最多 65,536 个，每 thread 最多 255 个 | 给定函数的寄存器需按 warp 取整。138 regs/thread 的两个失败实例见[DFMA 准入算例](../../microbench/nvidia/B300/instructions.md#dfma-launch-gate)。[CUDA 资源表][memorycaps] · [Moral 属性](#moral-source) |
| SMEM 默认、opt-in、每 SM | **49,152 B/block**（48 KiB），**232,448 B/block**（227 KiB），**233,472 B/SM**（228 KiB） | Moral 原机另报 **1,024 B/block** 驱动预留。大于默认动态 SMEM 的请求需对该函数设置 opt-in，再核静态和动态用量。[原 CSV 四列](#moral-source) · [CUDA 共享内存表][sharedcaps] |

<a id="synchronization"></a>

同一 cluster 的 CTA 协同驻留于同一 GPC。可移植上限为 8 CTA，ATH 实例登记非可移植上限为 16，单次 launch 应用其形状、实例资源和函数的 cluster 配置核对。CTA 间读取 peer 的分布式共享内存时，要让对方 CTA 已进入运行，并在它退出前完成远端访问。Group 2 的 TMEM 申请和释放各需成对 CTA 中各一个完整 warp 参与，MMA 发起另有自己的参与者。[CUDA thread block clusters][clusters] · [PTX 9.2 TMEM 管理][tmemops] · [ATH 两条原键](#ath-lookup)

<a id="compute"></a>
<a id="tensor-core"></a>

## 3. 计算吞吐、数据格式与精度

下表选用 NVIDIA 4169750（Oct25）第 5 页的 **Individual Blackwell Ultra GPU Specifications → HGX B300**。相邻的 GB300 NVL72 单 GPU 栏为 FP4 20 sparse/15 dense PFLOPS；本页取右侧 HGX B300 栏的 18/14。BF16 的 dense 由稀疏脚注换算。Moral 的实际运行是 BF16 输入、FP32 累加、148 SM 的全设备 UMMA，用整个 kernel 的 CUDA event 算 TFLOP/s。[厂商表第 5 页及脚注][hgxpdf] · [Moral 测法第 III 项][moralmethod]

| 精度 | 实测 dense | 官方 dense（HGX，TDP 至 1,100 W） | 官方 sparse | 同口径标称值的比例 |
|---|---:|---:|---:|---|
| FP32 | — | 75 TFLOPS | — | 单 GPU 明列；八卡另列 600 TFLOPS。[HGX 单卡][hgxpdf] · [平台表][hgx] |
| BF16 Tensor Core | 2,108.574292 / 2,102.743555 TFLOP/s | 2.25 PFLOPS | 4.5 PFLOPS | 分别 93.71% / 93.46%，各自以 2,250 TFLOPS 为分母。对应 148 个单 SM work unit / 74 个双 SM work unit。单 GPU 原表印作「4.5 PLFOPS」，按平台 36 PFLOPS、八卡及脚注 2 校读。[原表][hgxpdf] · [event 汇总行 3、5](#moral-source) |
| FP4 Tensor Core | — | **14 PFLOPS** | **18 PFLOPS** | 产品表显示到整数。八卡 dense 原列 108 PFLOPS，均摊为 **13.5 PFLOPS/GPU**。[厂商脚注 1][hgxpdf] |
| FP8/FP6 Tensor Core | — | 4.5 PFLOPS | 9 PFLOPS | dense 按脚注 2 取半，精度标签沿用原合列。[厂商脚注 2][hgxpdf] |

选择 FP4 分母要先看指令的 kind 和缩放方式。ATH 的模型取 **148 SM、张量时钟 1.902 GHz**。两个原记录的 `get` 都未单列 unit，`derive` 在 `per_precision.fp4.unit` 给 TFLOPS；原记录的字段族名也为 `throughput_tflops_per_precision`。

| 原记录与操作数 | 对应峰值 | 何时采用 |
|---|---:|---|
| <a id="fp4-blockscale-model"></a>`fp4_nvfp4_mxf4_blockscale`，来源实例为 `.kind::mxf4.block_scale.block32`、K64、idesc `0x08a00480` | 9,164 TFLOPS | `derive --precision fp4` 的 raw/SS 基数与此键相符。A/B 均从 shared 供数时，选择 SS；若 A 从 TMEM 读、B 从 shared 读且需 `tcgen05.cp` 供 A，模型以 64.4 cyc/tile-MMA、约 72 cyc/cp 折成 **8,196.7 TFLOPS**。 |
| <a id="fp4-e2m1-model"></a>`fp4_e2m1_dense`，来源为 `.kind::f8f6f4` 的 E2M1 dense、K32 | **4,582 TFLOPS** | 这是同一返回 `cross_check.stored` 的另一具名记录。选它要看到该 kind 与数据路径；9,164 的 SS/TS 选择针对上一行的 block-scaled 模型。 |

同一接口对 BF16 返回 SS/TS **2,290.0/2,048.3 TFLOPS**。这些数值有设备规模、时钟和供数假设；本节 HGX 额定表与 Moral 全核 event 另有自己的分母。[两条原键与四次模型请求](#ath-lookup) · [真实算子的输入和 scale](../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [实测 MMA 窗口](../../microbench/nvidia/B300/instructions.md#mma-issue)

<a id="numeric-behavior"></a>

同为 E2M1 输入的 FP4 核可以有不同 scale。历史 MXFP4 候选按每 32 元素一份二次幂 scale 解释输入，例 89 的默认 NVFP4 为 UE4M3/16。比较精度时还需固定 unpack 顺序、累加和最后一次转换。PTX 的非 block-scaled `.kind::f8f6f4` 允许 descriptor 选择 F16 或 F32 的 D 表示；判断一次具体计算的舍入行为，需要同一操作数、D 位及读回值。[MXFP4 输入合同](../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [CuTe C++ 例 89](../../programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [PTX descriptor 原表][dformat]

算寄存器或内存中紧凑 payload 的逻辑流量时，ATH 的 reference-derived 字段按每元素字节计。对 32 个值，FP4 为 16 B、FP6 为 24 B、FP32 为 128 B、FP64 为 256 B。scale、padding、实际容器宽度和缓存事务另计。原键都能用本页 `ath get` 回查。

| 数值格式 | 逻辑宽度 | 授权键 |
|---|---:|---|
| <a id="payload-fp4"></a>FP4 | 0.5 B/elem | `get q:code/facts.bytes_per_elem.fp4` |
| <a id="payload-fp6"></a>FP6 | 0.75 B/elem | `get q:code/facts.bytes_per_elem.fp6` |
| <a id="payload-fp32"></a>FP32 | 4.0 B/elem | `get q:code/facts.bytes_per_elem.fp32` |
| <a id="payload-fp64"></a>FP64 | 8.0 B/elem | `get q:code/facts.bytes_per_elem.fp64` |

<a id="memory"></a>

## 4. 显存（HBM3E）与访问模式

| 参数 | 值 | 范围与出处 |
|---|---|---|
| HGX 单 GPU 显存 / 带宽 | 270 GB / 7.7 TB/s | 额定，十进制单位。[HGX 单 GPU][hgxpdf] |
| 软件可见显存 | Moral 与 gpu004 各报 287,416,123,392 B（约 267.677 GiB） | Moral 的 `device__attribute_total_memory` 与 gpu004 的 `memory_bytes`。[设备字段](#moral-source) · [gpu004 原 JSON][nap] |
| 另一份软件可见显存 | CycleScope C02 报 287,428,640,768 B（约 267.689 GiB） | 与上一值相差 12,517,376 B，即 11.9375 MiB。现有记录未配对控制 ECC、MIG、驱动保留量或 SKU，差额原因未知。[C02 原设备文件][cycledev] |
| MIG | B300 288 GB 产品支持 `7g.269gb` | 此 profile 在 MIG 表的 memory、SM、L2 三列为 Full，最多一个实例。名称与软件可见字节各有定义。[MIG 620 的 B300 表][profiles] |

| 访问模式 | 实测 | 效率（以 7.7 TB/s 额定值为参照） |
|---|---:|---:|
| Moral 全卡 global→shared，LDGSTS，4 stages、64 KiB 在途/SM | 7,024.05 GB/s | 91.22%，分子为逻辑载荷/整核 event 时长。 |
| 同一配置的单播 2D TMA | 6,961.02 GB/s | 90.40%，同一逻辑载荷口径。 |

这两行各先取每个 campaign 的中位，再平均三个中位。若要判断实际 DRAM 流量，改用同一个 NCU 报告的读写计数和时长，分别读出入方向，再与额定带宽比较。[实测表、原文件和参数](../../microbench/nvidia/B300/memory.md#ldgsts-tma) · [单 launch 计数](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-async-copy.md#traffic-window)

<a id="on-chip-memory"></a>

## 5. 片上存储层级

| 层级 | 容量 | 实测带宽 | 实测延迟 |
|---|---|---|---|
| 寄存器文件 | 256 KiB/SM，按 reg32 计 | — | 依赖算术请按指令、操作数和测窗查表。[指令延迟](../../microbench/nvidia/B300/instructions.md#timing-windows) |
| 共享内存 / 统一缓存池 | CC 10.x 表中统一池 256 KB，SMEM 至多 228 KB/SM，32 banks | QuACK B300 单测 read 约 128、write 约 112 B/clk/SM，conflict-free | 读写带宽来自每线程 `uint4` 路径。依赖 load 的延迟需另一计时窗。[资源原表][sharedcaps] · [QuACK 同机实测][paired] |
| TMEM | 128 行 × 512 列，每格 32 bits，共 256 KiB/SM | — | 预算按列。128×256 FP32 累加器占 256 列，两份用完 512 列，其他 TMEM 操作数需另留空间。[PTX TMEM 组织][tmem] · [ATH 容量键](#ath-lookup) |
| L2 | Moral 为 132,644,864 B（126.5 MiB），最大 persisting L2 属性 82,903,040 B | — | ATH 在其 64 MiB 工作集、单线程随机依赖链测得 293.30 cyc/load。判断命中级别还须看原机及缓存策略。[Moral 第 74、92 列](#moral-source) · [三档指针链](../../microbench/nvidia/B300/memory.md#pointer-chase) |

<a id="roofline"></a>

## 6. Roofline 脊点

把同一 HGX 单 GPU 的 dense 峰值除以 **7.7 TB/s**，用十进制 SI，得到下列规格推算。以 BF16 为例，2,250 TFLOPS ÷ 7.7 TB/s = 292.21 FLOP/Byte。放到 roofline 上的实测点，还应以该 kernel 的 FLOP 和同一计时窗所访问的 HBM 字节求算术强度。[单 GPU 原值][hgxpdf] · [BF16 GEMM 的同窗字节与时长](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot)

| 精度 | 峰值算力 | 脊点算术强度（FLOP/Byte） |
|---|---:|---:|
| FP32 | 75 TFLOPS | 9.74 |
| BF16 | 2.25 PFLOPS | 292.21 |
| FP4 | 14 PFLOPS | 1,818.18 |

<a id="interconnect"></a>

## 7. 互联

| 参数 | 值 | 方向与分母 |
|---|---|---|
| NVLink 5 | 18 links/GPU × 100 GB/s = **1.8 TB/s** | 每链与总数均为双向合计。对称时折合 900 GB/s 单向。[NVLink 5 原厂规格][nvlink] |
| PCIe Gen6 ×16 | 256 GB/s | 额定双向合计；按对称折 128 GB/s 单向。实际路径还受主机及拓扑约束。[host connectivity][pcie] |
| gpu004 两卡 CE read | GPU0 发起、GPU1 → GPU0，764.161 GB/s | 512 MiB，逐格独立运行，CUDA events、七次中位。对端请求和数据方向各自记录。[双卡矩阵及对照](../../microbench/nvidia/B300/memory.md#p2p) |

<a id="power-thermal"></a>

## 8. 功耗与散热

HGX 的 TDP 可配置至 **1,100 W**。Moral 这台 SXM6 AC 的上限也设为 1,100 W。下列是 10 s 预热和至少 30 s 稳态采样下的三组 campaign 汇总，用同一遥测表的持续算力除以板功耗可求能效。[HGX TDP][hgxpdf] · [功耗原方法][power]

| 负载（全设备） | 板功耗（W） | SM 时钟（MHz） | 温度（°C） | 持续算力（TFLOP/s） | 能效（TFLOPS/W，推算） |
|---|---:|---:|---:|---:|---:|
| BF16 UMMA，单 SM work unit | 1,095.545416 | 1,901.768066 | 66.632512 | 2,102.002628 | 1.919 |
| BF16 UMMA，双 SM work unit | 1,091.374057 | 1,919.279685 | 64.119933 | 2,100.580827 | 1.925 |

功耗表中的 `mean_sustained_tflops` 与 §3 CUDA-event 的 `mean_tflops` 来自独立采样。散热规划看整机，DGX B300 标准系统为 10 RU 风冷，供电表给 14.5 kW（busbar）或 15.1 kW（PSU）。[遥测源行 2–3](#moral-source) · [DGX 技术简介第 13–14 页][brief] · [DGX 数据表第 3 页][dgxpdf]

<a id="eight-gpu"></a>

## 9. 8-GPU 基板与整机

| 指标 | 单卡 | 8 卡合计 |
|---|---:|---:|
| HGX FP32 | 75 TFLOPS | 600 TFLOPS；平台表及单卡表各有原列。[HGX 平台][hgx] · [单 GPU][hgxpdf] |
| HGX FP4 sparse / dense | 18 / 14 PFLOPS | 144 / 108 PFLOPS。两列各保留原显示精度。[同页上、下两张表][hgxpdf] |
| HGX HBM 容量 / 带宽 | 270 GB / 7.7 TB/s | 厂商列 2.1 TB / 62 TB/s。[HGX 平台原表][hgxpdf] |
| DGX GPU 内存 | 指南列 288 GB | 指南列 8×288 GB、2.3 TB；另一版 DGX 数据表列 2.1 TB。两份来源未给差异原因。[DGX 指南][dgxguide] · [DGX 数据表][dgxpdf] |
| NVLink | 双向 1.8 TB/s | HGX 平台 14.4 TB/s。单对 peer 所达到的载荷速率取决于实际路由和方向。[HGX 平台原表][hgxpdf] · [访问矩阵](../../microbench/nvidia/B300/memory.md#p2p) |

<a id="moral-source"></a>

### 附表 · 定位 Moral 公开实机记录

Antonio Moral 的发布提交为 `b6d72b970142dbed778212e25b1e73cb0abf3a38`，采集工程提交为 `5f6902c536a2d35183d2d2cbe0ec2561364f4884`。以下成员均以发布包内的 `runs/study-20261021T202311Z/` 为前缀。CSV 列号从 1 计。设备字段所用原报告 `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep` 的 SHA-256 为 `43c79fe885c083ff00763403f845e0b6ec32ff630418217768baf81c7176616f`，对应本报告 ID 0、context 1、stream 7。[固定发布包][moral] · [作者方法][moralmethod]

| 所查问题 | 原成员与精确定位 |
|---|---|
| 卡名、CC、PCI、SM | `campaign-1/ncu/00_ldgsts_s2_bif16.csv` 行 1 字段名、2 单位、3 读数。依次查 CC 第 28、29 列、名称第 40 列、PCI 第 53、54、62 列、SM 数第 152 列。十进制 packed device 与 subsystem 的高 16 位给 device ID，低 16 位给 vendor ID。 |
| 历史 L20D 另行核验（需原授权） | KernelSchema 提交 `448ab852500e244b07dff024418c27e6d097f320`，`kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/0.csv`，行 4 为表头、6–10 为五次 capture。以 `device__attribute_gpu_pci_device_id`、`device__attribute_gpu_pci_ext_device_id`、`device__attribute_gpu_pci_sub_system_id` 分别做 packed/extended 与 subsystem 的对照。[该机驱动表][pci] |
| SMEM、寄存器、L2、HBM | 同一 CSV，reg32 第 94–96 列，SMEM 第 97–99、164 列，L2 第 74、92 列，`device__attribute_total_memory` 第 175 列。 |
| 全卡计算、功耗 | `analysis/umma_device_scaling.csv` 行 3、5 的 `active_sms,work_units,mean_tflops`，隔离 1/2 SM 的对照在行 2、4。`analysis/umma_power.csv` 行 2、3 的 `mean_power_w,mean_sustained_tflops,mean_sm_clock_mhz,mean_temperature_c`。 |
| 传输 | `analysis/memory_paths.csv` 行 12、13 的 `method,stages,bytes_in_flight_kib,mean_gbps`。[访存测法](../../microbench/nvidia/B300/memory.md#ldgsts-tma) |

<a id="ath-lookup"></a>

### 附表 · 授权接口回查

在原授权 ATH 检出 `4b36474c3b9525e96d13427d5a241792c306bb60` 中定义下列函数。每个 `get` 对应一个出处，`derive` 同时给公式、输入和引用。

```bash
ath() { bash "$HOME/athanor/b300kb/tools/query.sh" "$@"; }
ath get q:arch/chip_scale.sm_count
ath get q:l2/gpu.gpc.max_cluster_size_portable
ath get q:l2/gpu.gpc.max_cluster_size
ath get q:arch/capacity.tmem.total
ath get 'q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp4_nvfp4_mxf4_blockscale'
ath get 'q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Ethroughput_tflops_per_precision%2Efp4_e2m1_dense'
ath derive peak_tflops --precision fp4 --operand-form ss
ath derive peak_tflops --precision fp4 --operand-form ts
ath derive peak_tflops --precision bf16 --operand-form ss
ath derive peak_tflops --precision bf16 --operand-form ts
```

[mig]: https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-gpus.html#supported-gpus
[cc]: https://developer.nvidia.com/cuda/gpus#ieiyg5
[pci]: https://download.nvidia.com/XFree86/Linux-x86_64/580.105.08/README/supportedchips.html#devid3182_10DE_20E6
[chip]: https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#dual-reticle_design_one_gpu
[limits]: https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability
[memorycaps]: https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-memory-information-per-compute-capability
[sharedcaps]: https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-shared-memory-capacity-per-compute-capability
[clusters]: https://docs.nvidia.com/cuda/archive/12.9.1/cuda-c-programming-guide/index.html#thread-block-clusters
[tmemops]: https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit
[tmem]: https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tensor-memory
[dformat]: https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instuction-desc-kind-tf32-f16-f8f6f4
[paired]: https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/gpu_pipe_microbench_notes.md#L104-L118
[nap]: https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json#L2-L10
[cycledev]: https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json
[hgxpdf]: https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5
[hgx]: https://www.nvidia.com/en-us/data-center/hgx/#specifications
[profiles]: https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-mig-profiles.html#b300-mig-profiles
[nvlink]: https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#nvlink_5_specifications
[pcie]: https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#host_connectivity
[brief]: https://dam-cdn.nvd.orangelogic.com/AssetLink/reof7qjn8r1ht44ud4qc1gt7twrs6x1w.pdf#page=13
[dgxpdf]: https://dam-cdn.nvd.orangelogic.com/AssetLink/625w0j7hnw6f07ui7fo63211mti2v08o.pdf#page=3
[dgxguide]: https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html#dgx-b300-feature-summary
[moral]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz
[moralmethod]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#timing-and-effective-clock
[power]: https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#sustained-operating-power
