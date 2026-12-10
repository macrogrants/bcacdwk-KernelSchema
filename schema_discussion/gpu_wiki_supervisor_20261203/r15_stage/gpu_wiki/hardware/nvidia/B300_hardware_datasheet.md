# NVIDIA B300（Blackwell Ultra）

选择 CTA 大小时先看单个 block 和每 SM 的资源预算。估算吞吐时先选定 HGX 单 GPU、八卡基板或具名实机，再选精度与操作数来源。本页所引 Moral 实机为 NVIDIA B300 SXM6 AC。历史 MXFP4 实例的原显示名为 NVIDIA L20D，OEM 板号仍待部署方核实。ATH 选读数值面向原授权读者；厂商规格和 Moral 的公开实验可分别回到原发布物。[资源与启动](#execution-limits) · [计算与精度](#tensor-core) · [原案例的输入](../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [Wiki 入口](../../README.md)

<a id="identity"></a>

[查看此题的其他工况与出处](#details-identity)

## 1. 芯片与 SM

| 参数 | 值 | 适用对象与出处 |
|---|---|---|
| 芯片与计算能力 | GB110，CC 10.3 | MIG 620 的 B300 行。CUDA 产品表同列 B300、GB300，区分板型还需设备标识。[MIG 产品行][mig] · [CUDA 产品列][cc] |
| 组成与启用 SM | 两个 die，NV-HBI 10 TB/s。系列最多 160 SM | 芯片内部连接和系列上限。Moral 的设备属性与 gpu004 的设备快照各报 **148 SM**。[芯片图与规格][chip] · [Moral 设备字段](#moral-source) · [gpu004 快照][nap] |
| 公开实机 PCI 标识 | Device **3182** / Subsystem Vendor **10DE** / Subsystem Device **20E6**（十六进制） | Moral 回显的名称和完整三元组均对应 B300 SXM6 AC。采集驱动 610.43.02。Linux 参考驱动支持表也有这块板的精确行。[报告原列](#moral-source) · [驱动板型行][pci] |
| 任务检索名 L20D | 原名 NVIDIA L20D，设备 CC 10.3，构建环境记 10.3a | 三项分别来自原部署的名称、设备属性和构建记录。同驱动的公开 SKU 对照不能将全部原字段配成一个 B300 型号。原授权读者按报告页的固定提交、case 0 CSV 表头和五次 capture 复核，字段名见附表。[原案例 launch](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) |

<a id="toolchain"></a>

[查看此题的其他工况与出处](#details-toolchain)

用 CC 选择可运行的函数时还要检查构建目标。原案例的驱动 580.105.08、nvcc 13.1.115、NCU 2025.4.1.0 与 Moral 的采集环境分别登记。实际选 `sm_103`、`sm_103f` 或 `sm_103a` 时，要查看具体指令、操作数和该版工具的接受条件。[PTX 目标及编译结果](../../programming/ptx/b300-blockscaled-mma.md#build-target) · [公开 BF16 报告](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot)

<a id="execution-limits"></a>

[查看此题的其他工况与出处](#details-execution-limits)

## 2. 线程、Warp、CTA 与 Cluster

| 参数 | 值 | 作用域与出处 |
|---|---|---|
| Warp、CTA 与常驻上限 | 32 threads/warp，1,024 threads/block，至多 32 blocks、64 warps、2,048 threads/SM | CC 10.3 的资源上限。实际驻留 CTA 数还取决于函数请求。[CUDA 13.2 CC 表][limits] |
| 寄存器 | 65,536 个 32-bit 寄存器/SM（256 KiB/SM），每 block 最多 65,536 个，每 thread 最多 255 个 | 给定函数的寄存器需按 warp 取整。138 regs/thread 的两个失败实例见[DFMA 准入算例](../../microbench/nvidia/B300/instructions.md#dfma-launch-gate)。[CUDA 资源表][memorycaps] · [Moral 属性](#moral-source) |
| SMEM 默认、opt-in、每 SM | **49,152 B/block**（48 KiB），**232,448 B/block**（227 KiB），**233,472 B/SM**（228 KiB） | Moral 原机另报 **1,024 B/block** 驱动预留。大于默认动态 SMEM 的请求需对该函数设置 opt-in，再核静态和动态用量。[原 CSV 四列](#moral-source) · [CUDA 共享内存表][sharedcaps] |

<a id="synchronization"></a>

[查看此题的其他工况与出处](#details-synchronization)

同一 cluster 的 CTA 协同驻留于同一 GPC。可移植上限为 8 CTA，ATH 实例登记非可移植上限为 16，单次 launch 应用其形状、实例资源和函数的 cluster 配置核对。CTA 间读取 peer 的分布式共享内存时，要让对方 CTA 已进入运行，并在它退出前完成远端访问。Group 2 的 TMEM 申请和释放各需成对 CTA 中各一个完整 warp 参与，MMA 发起另有自己的参与者。[CUDA thread block clusters][clusters] · [PTX 9.2 TMEM 管理][tmemops] · [ATH 两条原键](#ath-lookup)

<a id="compute"></a>

[查看此题的其他工况与出处](#details-compute)

HGX B300 的 FP32 CUDA 峰值为 75 TFLOPS；矩阵运算需另选输入精度、稀疏条件与操作数来源。[单 GPU 原列][hgxpdf]

<a id="tensor-core"></a>

[查看此题的其他工况与出处](#details-tensor-core)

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

[查看此题的其他工况与出处](#details-numeric-behavior)

同为 E2M1 输入的 FP4 核可以有不同 scale。历史 MXFP4 候选按每 32 元素一份二次幂 scale 解释输入，例 89 的默认 NVFP4 为 UE4M3/16。比较精度时还需固定 unpack 顺序、累加和最后一次转换。PTX 的非 block-scaled `.kind::f8f6f4` 允许 descriptor 选择 F16 或 F32 的 D 表示；判断一次具体计算的舍入行为，需要同一操作数、D 位及读回值。[MXFP4 输入合同](../../programming/cuda-cpp/b300-mxfp4-gemm.md#input-contract) · [CuTe C++ 例 89](../../programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89) · [PTX descriptor 原表][dformat]

算寄存器或内存中紧凑 payload 的逻辑流量时，ATH 的 reference-derived 字段按每元素字节计。对 32 个值，FP4 为 16 B、FP6 为 24 B、FP32 为 128 B、FP64 为 256 B。scale、padding、实际容器宽度和缓存事务另计。原键都能用本页 `ath get` 回查。

| 数值格式 | 逻辑宽度 | 授权键 |
|---|---:|---|
| <a id="payload-fp4"></a>FP4 | 0.5 B/elem | `get q:code/facts.bytes_per_elem.fp4` |
| <a id="payload-fp6"></a>FP6 | 0.75 B/elem | `get q:code/facts.bytes_per_elem.fp6` |
| <a id="payload-fp32"></a>FP32 | 4.0 B/elem | `get q:code/facts.bytes_per_elem.fp32` |
| <a id="payload-fp64"></a>FP64 | 8.0 B/elem | `get q:code/facts.bytes_per_elem.fp64` |

<a id="memory"></a>

[查看此题的其他工况与出处](#details-memory)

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

[查看此题的其他工况与出处](#details-on-chip-memory)

## 5. 片上存储层级

| 层级 | 容量 | 实测带宽 | 实测延迟 |
|---|---|---|---|
| 寄存器文件 | 256 KiB/SM，按 reg32 计 | — | 依赖算术请按指令、操作数和测窗查表。[指令延迟](../../microbench/nvidia/B300/instructions.md#timing-windows) |
| 共享内存 / 统一缓存池 | CC 10.x 表中统一池 256 KB，SMEM 至多 228 KB/SM，32 banks | QuACK B300 单测 read 约 128、write 约 112 B/clk/SM，conflict-free | 读写带宽来自每线程 `uint4` 路径。依赖 load 的延迟需另一计时窗。[资源原表][sharedcaps] · [QuACK 同机实测][paired] |
| TMEM | 128 行 × 512 列，每格 32 bits，共 256 KiB/SM | — | 预算按列。128×256 FP32 累加器占 256 列，两份用完 512 列，其他 TMEM 操作数需另留空间。[PTX TMEM 组织][tmem] · [ATH 容量键](#ath-lookup) |
| L2 | Moral 为 132,644,864 B（126.5 MiB），最大 persisting L2 属性 82,903,040 B | — | ATH 在其 64 MiB 工作集、单线程随机依赖链测得 293.30 cyc/load。判断命中级别还须看原机及缓存策略。[Moral 第 74、92 列](#moral-source) · [三档指针链](../../microbench/nvidia/B300/memory.md#pointer-chase) |

<a id="roofline"></a>

[查看此题的其他工况与出处](#details-roofline)

## 6. Roofline 脊点

把同一 HGX 单 GPU 的 dense 峰值除以 **7.7 TB/s**，用十进制 SI，得到下列规格推算。以 BF16 为例，2,250 TFLOPS ÷ 7.7 TB/s = 292.21 FLOP/Byte。放到 roofline 上的实测点，还应以该 kernel 的 FLOP 和同一计时窗所访问的 HBM 字节求算术强度。[单 GPU 原值][hgxpdf] · [BF16 GEMM 的同窗字节与时长](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot)

| 精度 | 峰值算力 | 脊点算术强度（FLOP/Byte） |
|---|---:|---:|
| FP32 | 75 TFLOPS | 9.74 |
| BF16 | 2.25 PFLOPS | 292.21 |
| FP4 | 14 PFLOPS | 1,818.18 |

<a id="interconnect"></a>

[查看此题的其他工况与出处](#details-interconnect)

## 7. 互联

| 参数 | 值 | 方向与分母 |
|---|---|---|
| NVLink 5 | 18 links/GPU × 100 GB/s = **1.8 TB/s** | 每链与总数均为双向合计。对称时折合 900 GB/s 单向。[NVLink 5 原厂规格][nvlink] |
| PCIe Gen6 ×16 | 256 GB/s | 额定双向合计；按对称折 128 GB/s 单向。实际路径还受主机及拓扑约束。[host connectivity][pcie] |
| gpu004 两卡 CE read | GPU0 发起、GPU1 → GPU0，764.161 GB/s | 512 MiB，逐格独立运行，CUDA events、七次中位。对端请求和数据方向各自记录。[双卡矩阵及对照](../../microbench/nvidia/B300/memory.md#p2p) |

<a id="power-thermal"></a>

[查看此题的其他工况与出处](#details-power-thermal)

## 8. 功耗与散热

HGX 的 TDP 可配置至 **1,100 W**。Moral 这台 SXM6 AC 的上限也设为 1,100 W。下列是 10 s 预热和至少 30 s 稳态采样下的三组 campaign 汇总，用同一遥测表的持续算力除以板功耗可求能效。[HGX TDP][hgxpdf] · [功耗原方法][power]

| 负载（全设备） | 板功耗（W） | SM 时钟（MHz） | 温度（°C） | 持续算力（TFLOP/s） | 能效（TFLOPS/W，推算） |
|---|---:|---:|---:|---:|---:|
| BF16 UMMA，单 SM work unit | 1,095.545416 | 1,901.768066 | 66.632512 | 2,102.002628 | 1.919 |
| BF16 UMMA，双 SM work unit | 1,091.374057 | 1,919.279685 | 64.119933 | 2,100.580827 | 1.925 |

功耗表中的 `mean_sustained_tflops` 与 §3 CUDA-event 的 `mean_tflops` 来自独立采样。散热规划看整机，DGX B300 标准系统为 10 RU 风冷，供电表给 14.5 kW（busbar）或 15.1 kW（PSU）。[遥测源行 2–3](#moral-source) · [DGX 技术简介第 13–14 页][brief] · [DGX 数据表第 3 页][dgxpdf]

<a id="eight-gpu"></a>

[查看此题的其他工况与出处](#details-eight-gpu)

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
ath() { bash "${ATHANOR_ROOT:?请设为获准的 athanor 工作树}/b300kb/tools/query.sh" "$@"; }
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


<a id="array-limits"></a>

### 数组与纹理资源上限



<details>
<summary>采集实例或工作负载（40 组）</summary>

适用范围：Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 · [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz)

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-dbbaf80da5fc"></a>device__attribute_maximum_surface1d_layered_layers | 2048.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 104` |
| <a id="v-6db32b826eed"></a>device__attribute_maximum_surface1d_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 105` |
| <a id="v-084dc9599455"></a>device__attribute_maximum_surface1d_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 106` |
| <a id="v-d91887e0cb2d"></a>device__attribute_maximum_surface2d_height | 65536.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 107` |
| <a id="v-37457c281151"></a>device__attribute_maximum_surface2d_layered_height | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 108` |
| <a id="v-010b03e24638"></a>device__attribute_maximum_surface2d_layered_layers | 2048.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 109` |
| <a id="v-1930a10b2ffe"></a>device__attribute_maximum_surface2d_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 110` |
| <a id="v-dc0d73d89c57"></a>device__attribute_maximum_surface2d_width | 131072.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 111` |
| <a id="v-2731b1448293"></a>device__attribute_maximum_surface3d_depth | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 112` |
| <a id="v-3deabf562392"></a>device__attribute_maximum_surface3d_height | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 113` |
| <a id="v-bcef49fbb655"></a>device__attribute_maximum_surface3d_width | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 114` |
| <a id="v-dea995157c04"></a>device__attribute_maximum_surfacecubemap_layered_layers | 2046.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 115` |
| <a id="v-523974ef2f51"></a>device__attribute_maximum_surfacecubemap_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 116` |
| <a id="v-f5810d5063b8"></a>device__attribute_maximum_surfacecubemap_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 117` |
| <a id="v-15a15ca4137a"></a>device__attribute_maximum_texture1d_layered_layers | 2048.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 118` |
| <a id="v-3f57dbfd2d83"></a>device__attribute_maximum_texture1d_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 119` |
| <a id="v-555a0b8dd0da"></a>device__attribute_maximum_texture1d_linear_width | 268435456.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 120` |
| <a id="v-2507caeb959b"></a>device__attribute_maximum_texture1d_mipmapped_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 121` |
| <a id="v-80604bf7febb"></a>device__attribute_maximum_texture1d_width | 131072.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 122` |
| <a id="v-b22a2eeacf51"></a>device__attribute_maximum_texture2d_gather_height | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 123` |
| <a id="v-0b2af5d464be"></a>device__attribute_maximum_texture2d_gather_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 124` |
| <a id="v-b9522b1afa70"></a>device__attribute_maximum_texture2d_height | 65536.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 125` |
| <a id="v-1110a23786fc"></a>device__attribute_maximum_texture2d_layered_height | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 126` |
| <a id="v-d2879cc1b49b"></a>device__attribute_maximum_texture2d_layered_layers | 2048.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 127` |
| <a id="v-002c214f5345"></a>device__attribute_maximum_texture2d_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 128` |
| <a id="v-b95ed491f750"></a>device__attribute_maximum_texture2d_linear_height | 65000.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 129` |
| <a id="v-919a00c627c1"></a>device__attribute_maximum_texture2d_linear_pitch | 2097120.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 130` |
| <a id="v-3222b3e45a0b"></a>device__attribute_maximum_texture2d_linear_width | 131072.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 131` |
| <a id="v-ab943a353207"></a>device__attribute_maximum_texture2d_mipmapped_height | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 132` |
| <a id="v-40dd4b414651"></a>device__attribute_maximum_texture2d_mipmapped_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 133` |
| <a id="v-aa02ce3dc71b"></a>device__attribute_maximum_texture2d_width | 131072.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 134` |
| <a id="v-776a25dd4ed5"></a>device__attribute_maximum_texture3d_depth | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 135` |
| <a id="v-810fd7a608ee"></a>device__attribute_maximum_texture3d_depth_alternate | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 136` |
| <a id="v-2ccaa1128f00"></a>device__attribute_maximum_texture3d_height | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 137` |
| <a id="v-45b98a7dd929"></a>device__attribute_maximum_texture3d_height_alternate | 8192.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 138` |
| <a id="v-7e8b8e8b300e"></a>device__attribute_maximum_texture3d_width | 16384.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 139` |
| <a id="v-3f6aa3d316d7"></a>device__attribute_maximum_texture3d_width_alternate | 8192.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 140` |
| <a id="v-5e59d8433f92"></a>device__attribute_maximum_texturecubemap_layered_layers | 2046.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 141` |
| <a id="v-6df6f0d31404"></a>device__attribute_maximum_texturecubemap_layered_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 142` |
| <a id="v-f8ba9f2674aa"></a>device__attribute_maximum_texturecubemap_width | 32768.00 CSV 单位行为空 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 143` |

</details>



<a id="clock-power"></a>

### 时钟与功耗工况



<details>
<summary>测量工况（45 组）</summary>

本表各工况的共同条件：contaminated=False；GPU=[GPU2]；probe=steady_thermal_probe。

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-b4112218f90e"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.904 GHz；power_w=596.0 W；temp_c=45.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/0003f084` |
| <a id="v-d51bcf98226d"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=241.7 W；temp_c=35.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/1956b684` |
| <a id="v-e078ca6acb73"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty090；tensor_duty=1.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=597.8 W；temp_c=47.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/1adaa40e` |
| <a id="v-cf6f81b94bf7"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9012 GHz；power_w=249.4 W；temp_c=34.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/1b31413b` |
| <a id="v-75336c1fad63"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty015；tensor_duty=0.03；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=243.5 W；temp_c=36.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/2304e197` |
| <a id="v-254b457f3e80"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty030；tensor_duty=0.18；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9047 GHz；power_w=444.4 W；temp_c=42.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/24e408ae` |
| <a id="v-c6f24f07a944"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mem_pure；tensor_duty=0.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0324 GHz；power_w=295.4 W；temp_c=38.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/253c5d8b` |
| <a id="v-c11f3cb99e06"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=300.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=599.4 W；temp_c=48.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/28b9a2dc` |
| <a id="v-acdac04e8640"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty090；tensor_duty=1.0；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=598.7 W；temp_c=48.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/31c26ce3` |
| <a id="v-431d6c7621c3"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty015；tensor_duty=0.03；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=429.5 W；temp_c=42.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/34b1188f` |
| <a id="v-035aa3dc8d6a"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty030；tensor_duty=0.18；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9043 GHz；power_w=243.5 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/350581eb` |
| <a id="v-3040c6885252"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9016 GHz；power_w=602.2 W；temp_c=46.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/35f036ef` |
| <a id="v-d5077c94cfc6"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=mem_pure；tensor_duty=0.0；time_s=steady；dur_s=60.5 | f_eff_steady_ghz=2.0324 GHz；f_eff_short_ghz=2.0322 GHz；temp_steady_c=36.9 °C；power_steady_w=289.6 W | `get c:steady_thermal/3b748968` · [未报告字段](#missing-553d25377ef3) |
| <a id="v-995efc5531ae"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=599.2 W；temp_c=47.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/4878ef2c` |
| <a id="v-f17152fbdf59"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mem_pure；tensor_duty=0.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0324 GHz；power_w=263.3 W；temp_c=38.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/4a39231a` |
| <a id="v-0446d53a84d6"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty060；tensor_duty=0.699；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9047 GHz；power_w=529.5 W；temp_c=45.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/57460927` |
| <a id="v-f8ddb3dfe5a3"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty030；tensor_duty=0.18；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=243.5 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/5b3ad80e` |
| <a id="v-d872ebb484c3"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0309 GHz；power_w=242.7 W；temp_c=35.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/6b2f5dba` |
| <a id="v-f9c051268652"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=fma_pure；tensor_duty=0.0；time_s=steady；dur_s=120.1 | f_eff_steady_ghz=2.0309 GHz；f_eff_short_ghz=2.0309 GHz；temp_steady_c=42.6 °C；power_steady_w=437.8 W；tau_thermal_s=18.3 s | `get c:steady_thermal/70144b41` |
| <a id="v-dc068d2ccab7"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty015；tensor_duty=0.03；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=243.5 W；temp_c=36.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/7b0a7fb4` |
| <a id="v-400ee0bb451b"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty060；tensor_duty=0.699；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9046 GHz；power_w=243.5 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/85ef129f` |
| <a id="v-872eb7ad44ab"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=duty015；tensor_duty=0.03；time_s=steady；dur_s=60.4 | f_eff_steady_ghz=1.9049 GHz；f_eff_short_ghz=1.9048 GHz；temp_steady_c=41.4 °C；power_steady_w=415.8 W；tau_thermal_s=5.2 s | `get c:steady_thermal/865ec8b8` |
| <a id="v-4e1d24c8f979"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty060；tensor_duty=0.699；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=310.2 W；temp_c=41.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/869dcf21` |
| <a id="v-27a69ed0d215"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=300.2 W；temp_c=40.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/87a7081f` |
| <a id="v-297fa77f84cf"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mem_pure；tensor_duty=0.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0322 GHz；power_w=244.8 W；temp_c=38.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/8a23b220` |
| <a id="v-7f6e9afc1402"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0309 GHz；power_w=449.2 W；temp_c=43.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/8df923b9` |
| <a id="v-875625e9c65d"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty015；tensor_duty=0.03；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=434.6 W；temp_c=42.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/9717452c` |
| <a id="v-117aa777548b"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty060；tensor_duty=0.699；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9044 GHz；power_w=532.5 W；temp_c=45.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/9759061f` |
| <a id="v-eb743f422132"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=duty090；tensor_duty=1.0；time_s=steady；dur_s=60.2 | f_eff_steady_ghz=1.9049 GHz；f_eff_short_ghz=1.9048 GHz；temp_steady_c=47.0 °C；power_steady_w=564.3 W；tau_thermal_s=28.8 s | `get c:steady_thermal/a03052a5` |
| <a id="v-b41baaaf2522"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mem_pure；tensor_duty=0.0；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0324 GHz；power_w=294.5 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/a54c8c6d` |
| <a id="v-fe1bdf816675"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=mma_pure；tensor_duty=1.0；time_s=steady；dur_s=60.1 | f_eff_steady_ghz=1.9016 GHz；f_eff_short_ghz=1.9012 GHz；temp_steady_c=44.9 °C；power_steady_w=568.0 W；tau_thermal_s=20.1 s | `get c:steady_thermal/ad38a851` |
| <a id="v-c9fcde3a84f4"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=duty060；tensor_duty=0.699；time_s=steady；dur_s=60.3 | f_eff_steady_ghz=1.9045 GHz；f_eff_short_ghz=1.9046 GHz；temp_steady_c=44.3 °C；power_steady_w=499.1 W；tau_thermal_s=17.4 s | `get c:steady_thermal/b5303c6f` |
| <a id="v-aa33d7dc3361"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=fma_pure；tensor_duty=0.0；time_s=steady；dur_s=30.0 | f_eff_steady_ghz=2.0236 GHz；f_eff_short_ghz=2.0236 GHz；temp_steady_c=38.9 °C；power_steady_w=424.2 W；tau_thermal_s=11.3 s | `get c:steady_thermal/b7f94f2a` |
| <a id="v-821d6c695d9c"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9009 GHz；power_w=312.6 W；temp_c=39.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/bad36b73` |
| <a id="v-a9245d99acf9"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=duty030；tensor_duty=0.18；time_s=steady；dur_s=60.1 | f_eff_steady_ghz=1.9048 GHz；f_eff_short_ghz=1.9043 GHz；temp_steady_c=41.7 °C；power_steady_w=420.2 W；tau_thermal_s=17.1 s | `get c:steady_thermal/c0bb81da` |
| <a id="v-a7cf603aa86b"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty030；tensor_duty=0.18；time_s=60.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=442.5 W；temp_c=43.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/c6b8e204` |
| <a id="v-693a6d4a420d"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0309 GHz；power_w=447.6 W；temp_c=42.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/cdd1997a` |
| <a id="v-438e60723320"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=mma_pure；tensor_duty=1.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9016 GHz；power_w=600.0 W；temp_c=44.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/e4f8773a` |
| <a id="v-ce5b927b4a9d"></a>steady_thermal<br>源格未单列计时窗；measured | cell=steady；load=mma_pure；tensor_duty=1.0；time_s=steady；dur_s=300.2 | f_eff_steady_ghz=1.9047 GHz；f_eff_short_ghz=1.9048 GHz；temp_steady_c=47.5 °C；power_steady_w=583.1 W；tau_thermal_s=39.4 s | `get c:steady_thermal/ebfa80f7` |
| <a id="v-782dd04f1904"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty090；tensor_duty=1.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9048 GHz；power_w=243.8 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/ec20b75c` |
| <a id="v-05f753b275b9"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0308 GHz；power_w=242.8 W；temp_c=35.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/ec4d6aec` |
| <a id="v-3e5047932833"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0236 GHz；power_w=354.3 W；temp_c=37.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/ed89d91e` |
| <a id="v-d870049e29cf"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=0.1；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0236 GHz；power_w=248.3 W；temp_c=32.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/ee6b2c94` |
| <a id="v-8e6e4dbeda29"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=fma_pure；tensor_duty=0.0；time_s=10.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=2.0237 GHz；power_w=455.6 W；temp_c=39.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/f81a21ad` |
| <a id="v-42effd2e1d72"></a>steady_thermal<br>["clock64/cudaEvent","smi -lms200"]；measured | cell=T1xT2；load=duty090；tensor_duty=1.0；time_s=1.0；clock=[clock64/cudaEvent, smi -lms200] | f_eff_ghz=1.9049 GHz；power_w=365.6 W；temp_c=44.0 °C；clk_sm_smi_mhz=2032.0 MHz | `get c:steady_thermal/ff96e020` |

</details>



**哪些字段在所选工况缺测**

| 受影响的操作 | 原格显式为空的字段 | 读法 |
| --- | --- | --- |
| <a id="missing-553d25377ef3"></a>steady_thermal | tau_thermal_s 均为 null | 适用于在本页回引此行的 1 个具体工况；其余测量按各工况的原键和计时窗读取。 |



<a id="comparison"></a>

### 原架构对照



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（20 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-7627c9730f92"></a>B300 vs B200 Key Differences | VRAM | Delta = +60% | B300 vs B200 Key Differences · [hardware_specs_b300.md L70](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L70) |
| <a id="v-1c8d132c0376"></a>B300 vs B200 Key Differences | FP4 Peak (dense) | Delta = +50% | B300 vs B200 Key Differences · [hardware_specs_b300.md L71](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L71) |
| <a id="v-ba5d97e27d2e"></a>B300 vs B200 Key Differences | FP4 Peak (sparse) | Delta = Same | B300 vs B200 Key Differences · [hardware_specs_b300.md L72](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L72) |
| <a id="v-36b555ae1b65"></a>B300 vs B200 Key Differences | FP16/BF16 Tensor | Delta = Same | B300 vs B200 Key Differences · [hardware_specs_b300.md L73](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L73) |
| <a id="v-42e456a7dc7f"></a>B300 vs B200 Key Differences | FP8 Tensor | Delta = Same | B300 vs B200 Key Differences · [hardware_specs_b300.md L74](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L74) |
| <a id="v-de518d1b1a7a"></a>B300 vs B200 Key Differences | INT8 Tensor | Delta = −95.8%; Blackwell Ultra prioritizes FP4 rather than INT8 | B300 vs B200 Key Differences · [hardware_specs_b300.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L75) |
| <a id="v-bdbd8a6dc599"></a>B300 vs B200 Key Differences | FP32 CUDA | Delta = Same | B300 vs B200 Key Differences · [hardware_specs_b300.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L76) |
| <a id="v-5de89876a1a3"></a>B300 vs B200 Key Differences | FP64 CUDA | Delta = −96.6% (inference-optimized) | B300 vs B200 Key Differences · [hardware_specs_b300.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L77) |
| <a id="v-0b8ba94da6af"></a>B300 vs B200 Key Differences | PCIe | Delta = Verify against the deployed platform documentation | B300 vs B200 Key Differences · [hardware_specs_b300.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L78) |
| <a id="v-7c395d5c13d2"></a>B300 vs B200 Key Differences | TDP | Delta = Power limits are platform-specific | B300 vs B200 Key Differences · [hardware_specs_b300.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L79) |
| <a id="v-0870c9adecd9"></a>B300 vs B200 Key Differences | Cooling | Delta = Mandatory liquid cooling | B300 vs B200 Key Differences；原比较行对液冷作了普遍化推断；DGX 标准系统资料明确风冷。 · [hardware_specs_b300.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L80) |
| <a id="v-2a49fc69c9ff"></a>B300 vs B200 Key Differences | Compute Capability | Delta = Minor arch revision | B300 vs B200 Key Differences · [hardware_specs_b300.md L81](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L81) |
| <a id="v-960038c3c00b"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP4 Tensor throughput | Optimization Implication = B300 has +50% FP4 dense throughput | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L109](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L109) |
| <a id="v-dcd2f37f9135"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP64 CUDA throughput | Optimization Implication = B300 NOT suitable for FP64 HPC | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L110](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L110) |
| <a id="v-4a1a55677682"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | FP32 CUDA throughput | Optimization Implication = Same | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L111](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L111) |
| <a id="v-dffa0689277a"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | Memory capacity | Optimization Implication = B300 fits larger models without sharding | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L112](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L112) |
| <a id="v-0873ec8bdfad"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | PCIe generation | Optimization Implication = Verify the host interface exposed by the deployed platform | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L113](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L113) |
| <a id="v-2056e0f74b2a"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | tcgen05.mma | UMMA / Optimization Implication = Same Tensor Core instruction path | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L114](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L114) |
| <a id="v-6e41a979a195"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | TMEM | Optimization Implication = Accumulators in Tensor Memory | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L115](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L115) |
| <a id="v-b1a16e41063b"></a>Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) | TMA | Optimization Implication = Bulk global-to-shared memory transfers | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L116](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L116) |

</details>



<a id="details-compute"></a>

### 执行单元与算术精度 · [正文](#compute)


<a id="reading-fp32-fp64"></a>

HGX B300 单 GPU 的 FP32 为 75 TFLOPS，八卡 600÷8 得到同值。该列的 FP64/FP64 Tensor Core 合列为 1.2 TFLOPS，旧档的 FP64 项为 1.25。GB300 NVL72 相邻单 GPU 列是 FP32 80、FP64 合列 1.3 TFLOPS。 CC 表的 64∶1 限非 Tensor FP32∶FP64。合列不足以认定专门 FP64 Tensor 管线。

<a id="result-fp32"></a>

单卡 75 TFLOPS；八卡 600 TFLOPS；旧稿 600÷8=75 FP32 CUDA 峰值。单卡原表；八卡厂商总量；旧档均摊。单卡主引 H06，H05 与 H1 保留推导链；持续时钟/单指令速度另证


**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-38293c858431"></a>B300 | FP64 (CUDA Core) | Peak TFLOPS / TOPS = 1.25 TFLOPS；With 2:4 Sparsity = 原列 — | NVIDIA B300 Data Center GPU (GB300 / sm_103)；历史整机均摊 1.25，HGX 单卡原表合列 FP64/FP64 Tensor Core 1.2 TFLOPS。 规格或系统对照见 H12。；Compatibility only; inference-optimized design minimizes FP64 · [hardware_specs_b300.md L25](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L25) |
| <a id="v-5467b852615e"></a>B300 | FP32 (CUDA Core) | Peak TFLOPS / TOPS = 75 TFLOPS；With 2:4 Sparsity = 原列 — | NVIDIA B300 Data Center GPU (GB300 / sm_103)；600÷8 的历史均摊；HGX 单 GPU 另有 75 TFLOPS。 规格或系统对照见 H06。；Official HGX B300 total (600 TFLOPS / 8 GPUs) · [hardware_specs_b300.md L26](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L26) |
| <a id="v-c50307f1212b"></a>B300 | FP32 CUDA | B300 (GB300 / sm_103) = 75 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L76](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L76) |
| <a id="v-a8ffc555939e"></a>B300 | FP64 CUDA | B300 (GB300 / sm_103) = 1.25 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L77](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L77) |
| <a id="v-6252e4f10e08"></a>B300 | FP64 CUDA throughput | SM103 (B300 Blackwell Ultra) = 1.25 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L110](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L110) |
| <a id="v-709ae19abaed"></a>B300 | FP32 CUDA throughput | SM103 (B300 Blackwell Ultra) = 75 TFLOPS | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L111](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L111) |



**原厂单 GPU 规格**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="gpu-7136ac7dd183"></a>Individual Blackwell Ultra GPU Specifications / HGX B300 | FP32 75 TFLOPS；此行未列 Tensor 或 sparsity 脚注。 TFLOPS | Individual Blackwell Ultra GPU Specifications / HGX B300；原厂单 GPU 规格；#page=5；Individual Blackwell Ultra GPU Specifications / FP32 / HGX B300 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-1ac7bfd83128"></a>fp64 dense | 1.25 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp64; raw engine=cuda-core; provenance=architecture-analysis; Compatibility only; inference-optimized design minimizes FP64 | [b300.json L20](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L20-L20) |
| <a id="v-b501a2124dde"></a>fp32 dense | 75 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp32; raw engine=cuda-core; provenance=architecture-analysis; Official HGX B300 total (600 TFLOPS / 8 GPUs) | [b300.json L28](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L28-L28) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-83ef72542b3a"></a>FP32 75 TFLOPS；此行未列 Tensor 或 sparsity 脚注。 | 归于该表的 HGX B300 单 GPU。未给基频、boost、持续功耗和实机时钟；勿用额定峰值回算具体 SM 数。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) #page=5；Individual Blackwell Ultra GPU Specifications / FP32 / HGX B300 |



**SFU 吞吐的归一分母**

| 测量对象 | 原定量字段 | 原实验给出的分母与用途 | 正式查询 |
| --- | --- | --- | --- |
| <a id="sfu-throughput-per-sm"></a>SFU，近饱和测量 | throughput_per_cycle = 16，get 未另列 unit | 2026-07-09 的 compute_throughput_fp32_fp64_int_sfu 来源给 achieved **15.84/cyc/SM**，约为 **16/cyc/SM**。SFU 的组件路径经过 subpartition，原实测按每个完整 SM 归一。估算整机时采用实际活跃 SM 数；单条 MUFU 的依赖延迟须另按指令查。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.sfu%2Ethroughput_per_cycle` |



<a id="cross-architecture-peaks"></a>

### cross architecture peaks



**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-65d7d968e2d7"></a>sm_100/tensor_peak_tflops.bf16 | 2250.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.bf16` |
| <a id="v-7e9ed239dd59"></a>sm_100/tensor_peak_tflops.fp16 | 2250.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.fp16` |
| <a id="v-f19faa743e2f"></a>sm_100/tensor_peak_tflops.fp4 | 9000.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.fp4` |
| <a id="v-3f5663a3e7bb"></a>sm_100/tensor_peak_tflops.fp8 | 4500.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.fp8` |
| <a id="v-87f90ee05db6"></a>sm_100/tensor_peak_tflops.nvfp4 | 9000.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.nvfp4` |
| <a id="v-17aef0b75c15"></a>sm_100/tensor_peak_tflops.tf32 | 1125.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_100/tensor_peak_tflops.tf32` |



**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-2f6c2d13169e"></a>sm_80/tensor_peak_tflops.bf16 | 312.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_80/tensor_peak_tflops.bf16` |
| <a id="v-fb18b1285c49"></a>sm_80/tensor_peak_tflops.fp16 | 312.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_80/tensor_peak_tflops.fp16` |
| <a id="v-ed561ea984bd"></a>sm_80/tensor_peak_tflops.tf32 | 156.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_80/tensor_peak_tflops.tf32` |



**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-0cb595179a2e"></a>sm_89/tensor_peak_tflops.bf16 | 366.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_89/tensor_peak_tflops.bf16` |
| <a id="v-9a1dbd6e0c8d"></a>sm_89/tensor_peak_tflops.fp16 | 366.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_89/tensor_peak_tflops.fp16` |
| <a id="v-2eb359aaf5ee"></a>sm_89/tensor_peak_tflops.fp8 | 733.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_89/tensor_peak_tflops.fp8` |
| <a id="v-5076854ccfd9"></a>sm_89/tensor_peak_tflops.tf32 | 183.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_89/tensor_peak_tflops.tf32` |



**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-8a706155bcf4"></a>sm_90/tensor_peak_tflops.bf16 | 989.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_90/tensor_peak_tflops.bf16` |
| <a id="v-3bd2796e5db8"></a>sm_90/tensor_peak_tflops.fp16 | 989.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_90/tensor_peak_tflops.fp16` |
| <a id="v-bd1f06142315"></a>sm_90/tensor_peak_tflops.fp8 | 1979.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_90/tensor_peak_tflops.fp8` |
| <a id="v-07ce74849fc3"></a>sm_90/tensor_peak_tflops.tf32 | 495.0 TFLOPS vendor-spec &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_90/tensor_peak_tflops.tf32` |



<a id="effective-clock"></a>

### effective clock



<details>
<summary>设备规模与持续工作（42 组）</summary>

[Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz)

| 对象与配置 | 原统计量及值 | 计时、分母及证据 | 原件 |
| --- | --- | --- | --- |
| <a id="v-0080c7403877"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_temperature_c 48.214815 °C | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-dfdee03256a5"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_tflops 15.501544 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-ab25be04af90"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_kernel_time_ms 17.316709 ms | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-5a5fa55d9d56"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_effective_sm_clock_mhz 1916.987440 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-7c40f23bcd1c"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_tflops_per_sm 15.501544 TFLOPS/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-2c76d1cfa218"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | smi_mean_sm_clock_mhz 2032.000000 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-ffd80352ad0f"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_loop_flops_per_cycle_sm 8098.076596 FLOP/cycle/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-d4dfdf3fc83e"></a>umma_1sm · active_sms=1，work_units=1，scale=isolated | mean_loop_total_tflops 15.523911 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:2` |
| <a id="v-c654ddccda90"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_temperature_c 65.909091 °C | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-ce567a25ff7b"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_tflops 2108.574292 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-ac106956e3e7"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_kernel_time_ms 18.841419 ms | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-ae5332b26fc0"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_effective_sm_clock_mhz 1766.893242 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-1c3de4869d54"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_tflops_per_sm 14.247124 TFLOPS/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-64dedb3a5992"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | smi_mean_sm_clock_mhz 1906.765152 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-be38a13aecc0"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_loop_flops_per_cycle_sm 8097.756112 FLOP/cycle/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-fe56bd47d5a2"></a>umma_1sm · active_sms=148，work_units=148，scale=device_scale | mean_loop_total_tflops 2112.024414 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:3` |
| <a id="v-3aa23bd67915"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_temperature_c 48.939394 °C | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-1ff877bda7da"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_tflops 30.747125 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-58aab011be9f"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_kernel_time_ms 17.460869 ms | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-b2e35ecc8a2c"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_effective_sm_clock_mhz 1916.912615 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-2bac4621a29a"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_tflops_per_sm 15.373562 TFLOPS/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-3bc39952cde8"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | smi_mean_sm_clock_mhz 2032.000000 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-e86c516467e0"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_loop_flops_per_cycle_sm 8032.136030 FLOP/cycle/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-aeacdc5ac7ea"></a>umma_2sm · active_sms=2，work_units=1，scale=isolated | mean_loop_total_tflops 30.793806 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:4` |
| <a id="v-4e89b785a5ac"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_temperature_c 66.618687 °C | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-8484c513be7e"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_tflops 2102.743555 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-7660d21e9643"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_kernel_time_ms 18.893626 ms | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-d0bd7398f063"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_effective_sm_clock_mhz 1776.411565 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-fd90658ac1c7"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_tflops_per_sm 14.207727 TFLOPS/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-f13473225ba9"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | smi_mean_sm_clock_mhz 1920.646465 MHz | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-24c98f7bcd47"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_loop_flops_per_cycle_sm 8028.442856 FLOP/cycle/SM | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-14dbc2ca0d26"></a>umma_2sm · active_sms=148，work_units=74，scale=device_scale | mean_loop_total_tflops 2105.987075 TFLOPS | 作者全设备/隔离 event；loop 与 SM 采样时钟分列 · 传感器窗或 event | `analysis/umma_device_scaling.csv:5` |
| <a id="v-cc8fa494d023"></a>umma_1sm | mean_power_w 1095.545416 W | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:2` |
| <a id="v-357f17c6e6a1"></a>umma_1sm | mean_sustained_tflops 2102.002628 TFLOPS | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:2` |
| <a id="v-2762c0ffb858"></a>umma_1sm | mean_sm_clock_mhz 1901.768066 MHz | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:2` |
| <a id="v-0aaafe4b5de2"></a>umma_1sm | mean_temperature_c 66.632512 °C | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:2` |
| <a id="v-cca8abcf784f"></a>umma_1sm | minimum_gpu_duty_fraction 0.999515 fraction | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:2` |
| <a id="v-cdeb5561dfb5"></a>umma_2sm | mean_power_w 1091.374057 W | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:3` |
| <a id="v-737c4c1e80f5"></a>umma_2sm | mean_sustained_tflops 2100.580827 TFLOPS | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:3` |
| <a id="v-c760a412dc2b"></a>umma_2sm | mean_sm_clock_mhz 1919.279685 MHz | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:3` |
| <a id="v-089ced016cb4"></a>umma_2sm | mean_temperature_c 64.119933 °C | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:3` |
| <a id="v-183b6b19dfb0"></a>umma_2sm | minimum_gpu_duty_fraction 0.999508 fraction | 10 s 预热，约 30 s 传感器窗；单独功耗 campaign · warmup_ms=10000，duration_ms=30000 · 传感器窗或 event | `analysis/umma_power.csv:3` |

</details>



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-2b3b2986fcd1"></a>mean_sm_clock_mhz 1901.768066 MHz | umma_1sm，三组板功耗遥测窗，10 s warm-up + 30 s; observed average board 1095.545416 W, 66.632512 °C; limit 1100 W &#124; 同实验板功率与 SM clock；访存探针没有热稳态匹配 | [发布者原件](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) runs/study-20261021T202311Z/analysis/umma_power.csv L2 mean_sm_clock_mhz |
| <a id="v-a96a52cafa68"></a>mean_sm_clock_mhz 1919.279685 MHz | umma_2sm，三组板功耗遥测窗，10 s warm-up + 30 s; observed average board 1091.374057 W, 64.119933 °C; limit 1100 W &#124; 同实验板功率与 SM clock；访存探针没有热稳态匹配 | [发布者原件](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) runs/study-20261021T202311Z/analysis/umma_power.csv L3 mean_sm_clock_mhz |



<a id="details-eight-gpu"></a>

### 八卡系统 · [正文](#eight-gpu)


<a id="reading-sys-mem"></a>

DGX B300 指南列八卡各 288 GB、合计 2.3 TB。DGX 数据表列整机 2.1 TB、62 TB/s。HGX B300 平台表也列 2.1 TB、62 TB/s。八卡按单卡显示容量乘得 2,160 或 2,304 GB，均须标为算术值。 资料未说明两份 DGX 文件的差异。显示精度、卡型细分、实际可用量的因果待系统厂商定义。


**原厂平台规格**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-587d06ebed88"></a>HGX B300 | 8 个 Blackwell Ultra GPU、0 个 Grace CPU（平台表列）；总快速内存 2.1 TB，总内存带宽 62 TB/s，总 NVLink Switch 14.4 TB/s。 GPU；TB；TB/s | HGX B300；原厂平台规格；#page=5；Technical Specifications 上半 / HGX B300 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |
| <a id="v-669e3294d018"></a>HGX B300 / 8x NVIDIA Blackwell Ultra SXM | 八卡 SXM；FP32 600 TFLOPS。 GPU；TFLOPS | HGX B300 / 8x NVIDIA Blackwell Ultra SXM；原厂平台规格；#specifications；HGX B300 / Form Factor, FP32 | [厂商原列](https://www.nvidia.com/en-us/data-center/hgx/#specifications) |
| <a id="v-e863c88952ef"></a>HGX B300 | 总 FP4 为 144 PFLOPS sparse、108 PFLOPS dense；总 FP8/FP6 为 72 PFLOPS sparse（按脚注 dense 为一半）。 PFLOPS | HGX B300；原厂平台规格；#page=5；上半 Total FP4 Tensor Core¹、Total FP8/FP6 Tensor Core²；脚注 1、2 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |
| <a id="v-7fad07d8efd1"></a>HGX B300 | 整板 sparse：FP16/BF16 36 PFLOPS，TF32 18 PFLOPS，INT8 3 POPS；该表以半数换算 dense。 PFLOPS；POPS | HGX B300；原厂平台规格；#specifications；HGX B300 / FP16/BF16、TF32、INT8 Tensor Core；脚注 2 | [厂商原列](https://www.nvidia.com/en-us/data-center/hgx/#specifications) |



**原厂 DGX 用户指南**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="dgx-cf0747656036"></a>DGX B300；8 x NVIDIA B300 Blackwell Ultra GPUs | 8 × 288 GB，表标 2.3 TB total；2 个第 5 代 NVLink 互联条目。 GB；TB；switch 数 | DGX B300；8 x NVIDIA B300 Blackwell Ultra GPUs；原厂 DGX 用户指南；#dgx-b300-feature-summary；GPU/GPU memory/NVSwitch | [厂商原列](https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html#dgx-b300-feature-summary) |



**原厂 DGX 数据表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="dgx-1b8dd7bb9ea8"></a>DGX B300 | 8×Blackwell Ultra SXM；整机总 GPU 内存 2.1 TB、62 TB/s；2 个 NVLink Switch；14.4 TB/s 汇总。系统供电 14.5 kW（busbar）、15.1 kW（PSU）。 TB；TB/s；kW | DGX B300；原厂 DGX 数据表；#page=3；DGX B300 Technical Specifications / GPU、Total GPU Memory、NVLink、System Power | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/625w0j7hnw6f07ui7fo63211mti2v08o.pdf#page=3) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-b76772973af1"></a>八卡 SXM；FP32 600 TFLOPS。 | 如沿用旧推导给 75，仍署为作者折算。H06 提供独立单卡证据。 | [厂商原列](https://www.nvidia.com/en-us/data-center/hgx/#specifications) #specifications；HGX B300 / Form Factor, FP32 |
| <a id="v-d120e0ec5f10"></a>整板 sparse：FP16/BF16 36 PFLOPS，TF32 18 PFLOPS，INT8 3 POPS；该表以半数换算 dense。 | 表中展示精度低。INT8 3 POPS 不据以改写 H12 的单卡 307 TOPS。 | [厂商原列](https://www.nvidia.com/en-us/data-center/hgx/#specifications) #specifications；HGX B300 / FP16/BF16、TF32、INT8 Tensor Core；脚注 2 |
| <a id="v-3e459321365e"></a>8 × 288 GB，表标 2.3 TB total；2 个第 5 代 NVLink 互联条目。 | 指南列整机和其组件。不得从 288 推称授权 case 上可见字节数。 | [厂商原列](https://docs.nvidia.com/dgx/dgxb300-user-guide/introduction-to-dgxb300.html#dgx-b300-feature-summary) #dgx-b300-feature-summary；GPU/GPU memory/NVSwitch |
| <a id="v-c20227ebec06"></a>8 个 Blackwell Ultra GPU、0 个 Grace CPU（平台表列）；总快速内存 2.1 TB，总内存带宽 62 TB/s，总 NVLink Switch 14.4 TB/s。 | 宿主 OEM CPU 另列；八卡平台汇总。实体机采集拓扑须另核。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) #page=5；Technical Specifications 上半 / HGX B300 |
| <a id="v-f5f4a06cceb1"></a>总 FP4 为 144 PFLOPS sparse、108 PFLOPS dense；总 FP8/FP6 为 72 PFLOPS sparse（按脚注 dense 为一半）。 | 108÷8=13.5 PFLOPS 是整机均摊。单卡原文保留 14；不能把两行读成逐卡实测。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) #page=5；上半 Total FP4 Tensor Core¹、Total FP8/FP6 Tensor Core²；脚注 1、2 |
| <a id="v-560f2be2af4c"></a>8×Blackwell Ultra SXM；整机总 GPU 内存 2.1 TB、62 TB/s；2 个 NVLink Switch；14.4 TB/s 汇总。系统供电 14.5 kW（busbar）、15.1 kW（PSU）。 | 本表与 H14 的 2.3 TB 读数并列。页内未说明容量差异来源，供电数是系统规格。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/625w0j7hnw6f07ui7fo63211mti2v08o.pdf#page=3) #page=3；DGX B300 Technical Specifications / GPU、Total GPU Memory、NVLink、System Power |



<a id="details-execution-limits"></a>

### 执行资源与启动上限 · [正文](#execution-limits)


<a id="reading-sm-count"></a>

Blackwell Ultra 系列最多 160 SM。Moral、gpu004 具名设备及 ATH 各报 148。ATH 另报 8 GPC、18,944 CUDA 核。旧档的 20,480 是 160×128 的上限模型。 公开 Moral 返回 74 TPC、4 schedulers/SM。具名机的完整 smid→GPC 映射与 L20D 启用 GPC 未取得。

<a id="reading-reg-smem"></a>

Moral 实验机的默认共享内存 49,152 B/block，opt-in 上限 232,448 B/block，全 SM 233,472 B。每 CTA 预留 1,024 B。CC 10.x 每 SM 与每 block 的寄存器上限各为 65,536 个 32-bit 寄存器。 函数寄存器、静态/动态 SMEM、carveout 与分配粒度共同限制驻留。FlashKDA 的 2/6 CTA/SM 是另一对特定函数的 occupancy API 结果。

<a id="result-sm"></a>

系列最多 160 SM；Moral 和 gpu004 各报 148 SM；ATH 原键报 148 SM、8 GPC 启用 SM 和 GPC。架构规格、原机设备查询；34 个 report 来自同一研究机。8 GPC 是 ATH 自报；外部卡 GPC、私有 L20D 的商品 SKU 对应仍缺；单实例重复查询合引

[实例资源与函数请求的条件](../../programming/cuda-cpp/launch-and-data-movement.md#resources) · [设备与模型的适用范围](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#occupancy)


**固定测量或模型曲线的逐点值**

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-0425828a63d4"></a>`clock_model.prologue.kernel_launch_us.variants` | 0→0.97，1→1.89 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/clock_model.prologue.kernel_launch_us.variants[0]` · `q:arch/clock_model.prologue.kernel_launch_us.variants` + 表内方括号下标 |



**固定测量或模型曲线的逐点值**

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-779ea58edd34"></a>`droop_model.curve.curve` | 0→2.0171，1→1.8927，2→1.8916，3→1.8952，4→1.8978 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/droop_model.curve.curve[0]` · `q:arch/droop_model.curve.curve` + 表内方括号下标 |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-1a7aaa23df36"></a>clock_model.prologue.kernel_launch_us | 0.97 us measured | — | `get q:arch/clock_model.prologue.kernel_launch_us` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-114978980df2"></a>derivations.total_register_per_chip_kb | 无单标量；unknown | `get q:arch/derivations.total_register_per_chip_kb` |
| <a id="v-de2652c0bc60"></a>derivations.total_smem_per_chip_kb | 37888 reference-derived | `get q:arch/derivations.total_smem_per_chip_kb` |
| <a id="v-14f1d5905468"></a>derivations.total_tmem_per_chip_kb | 37888 reference-derived | `get q:arch/derivations.total_tmem_per_chip_kb` |



**参数选择**

原条件与窗口：[clock64, cudaEvent, 148 CTA, NREP=8000, cc10.3]

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-415e8c224db7"></a>droop_model.active_state_ghz | 1.892 measured | `get q:arch/droop_model.active_state_ghz` |
| <a id="v-13ec4abc5716"></a>droop_model.curve | GHz 无单标量；measured | `get q:arch/droop_model.curve` |
| <a id="v-7e21b1d95ede"></a>droop_model.form | "step_on_tensor_activity" measured | `get q:arch/droop_model.form` |
| <a id="v-b943936a722d"></a>droop_model.idle_state_ghz | 2.0171 measured | `get q:arch/droop_model.idle_state_ghz` |
| <a id="v-6a9128bd0ee6"></a>droop_model.transition_unresolved_range | [0.0, 0.155] measured | `get q:arch/droop_model.transition_unresolved_range` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-535a44fd87b1"></a>identity.die_layout | "dual-die" measured | — | `get q:arch/identity.die_layout` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-9ee86c238fcf"></a>prologue.kernel_launch_us | us 无单标量；unknown | `get q:arch/prologue.kernel_launch_us` |
| <a id="v-1e9de199fa97"></a>prologue.mma_cold_latency_cyc | 733 measured | `get q:arch/prologue.mma_cold_latency_cyc` |
| <a id="v-1bcde483e85c"></a>prologue.tcgen05_launch_overhead_cyc | 507 measured | `get q:arch/prologue.tcgen05_launch_overhead_cyc` |
| <a id="v-a2cf41fb635a"></a>prologue.tma_cold_latency_cyc | 1550 measured | `get q:arch/prologue.tma_cold_latency_cyc` |
| <a id="v-531634bbc37b"></a>prologue.tmem_alloc_cyc | 298 measured | `get q:arch/prologue.tmem_alloc_cyc` |



<details>
<summary>参数选择（20 组）</summary>

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-afd4773f87e3"></a>facts.ArchFacts.lat_l2_cyc | 293 cyc measured；代码/跨架构表 | `get q:code/facts.ArchFacts.lat_l2_cyc` |
| <a id="v-0f29dc7ee12d"></a>facts._build_b300.capacity.registers.alloc_unit | 256 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Eregisters%2Ealloc_unit` |
| <a id="v-27b5cbcace32"></a>facts._build_b300.capacity.registers.total | 65536 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Eregisters%2Etotal` |
| <a id="v-6c6ac8bf31b8"></a>facts._build_b300.capacity.smem.granularity_bytes | 128 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Esmem%2Egranularity_bytes` |
| <a id="v-99c2f3ee9440"></a>facts._build_b300.capacity.smem.optin_max_per_block | 232448 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Esmem%2Eoptin_max_per_block` |
| <a id="v-136e58a8d51a"></a>facts._build_b300.capacity.smem.reserved_per_block_bytes | 1024 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Esmem%2Ereserved_per_block_bytes` |
| <a id="v-e27b77c2c433"></a>facts._build_b300.capacity.smem.total | 233472 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Esmem%2Etotal` |
| <a id="v-dfa417d69502"></a>facts._build_b300.capacity.tmem.total | 512 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Etmem%2Etotal` |
| <a id="v-9d2a3cac04d8"></a>facts._build_b300.capacity.warps.max_blocks_per_sm | 32 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Ewarps%2Emax_blocks_per_sm` |
| <a id="v-d9006ee96b04"></a>facts._build_b300.capacity.warps.total | 64 unknown；代码/跨架构表 | `get q:code/facts._build_b300.capacity%2Ewarps%2Etotal` |
| <a id="v-ff97d9dcb03d"></a>facts._build_b300.cc | sm_103 measured &#124; 程序/模型引用；代码/跨架构表 | `get q:code/facts._build_b300.cc` |
| <a id="v-357952f07116"></a>facts._build_b300.cluster_nonportable_max | 16 CTA reference-derived；代码/跨架构表 | `get q:code/facts._build_b300.cluster_nonportable_max` |
| <a id="v-06463d75b2c8"></a>facts._build_b300.cluster_portable_max | 8 CTA reference-derived；代码/跨架构表 | `get q:code/facts._build_b300.cluster_portable_max` |
| <a id="v-187df62534a8"></a>facts._build_b300.max_threads_per_sm | 2048 thread/SM derived；代码/跨架构表 | `get q:code/facts._build_b300.max_threads_per_sm` |
| <a id="v-832cceb1b1c3"></a>facts._build_b300.memory_system.l2.partitions | 4 unknown；代码/跨架构表 | `get q:code/facts._build_b300.memory_system%2El2%2Epartitions` |
| <a id="v-92701559c261"></a>facts._build_b300.memory_system.l2.total_capacity_mb | 126.5 unknown；代码/跨架构表 | `get q:code/facts._build_b300.memory_system%2El2%2Etotal_capacity_mb` |
| <a id="v-d119df490ac5"></a>facts._build_b300.memory_system.nvlink.total_bw_gbps_per_dir | 956.25 unknown；代码/跨架构表 | `get q:code/facts._build_b300.memory_system%2Envlink%2Etotal_bw_gbps_per_dir` |
| <a id="v-accceec3e4d3"></a>facts._build_b300.name | "B300" measured；代码/跨架构表 | `get q:code/facts._build_b300.name` |
| <a id="v-29cfcef371aa"></a>facts._build_b300.sm_per_gpc | [16, 18, 18, 18, 18, 20, 20, 20] SM/GPC measured；代码/跨架构表 | `get q:code/facts._build_b300.sm_per_gpc` |
| <a id="v-9aad3af50154"></a>facts._build_b300.warp_alloc_gran | 4 warp reference-derived；代码/跨架构表 | `get q:code/facts._build_b300.warp_alloc_gran` |

</details>



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-7b20876c1f3e"></a>hwinfo.FP32_FMA_PER_CYC_SM | 128.0 FMA/cyc/SM reference-derived；代码/跨架构表 | — | `get q:code/hwinfo.FP32_FMA_PER_CYC_SM` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-4373790c0937"></a>gpu.pcie.bw_gbps_per_dir | 57 measured | `get q:l2/gpu.pcie%2Ebw_gbps_per_dir` |
| <a id="v-e384d2f51455"></a>gpu.pcie.gen | 5 measured | `get q:l2/gpu.pcie%2Egen` |
| <a id="v-16ad091d239e"></a>gpu.pcie.lanes | 16 measured | `get q:l2/gpu.pcie%2Elanes` |
| <a id="v-ac9e0cd22220"></a>gpu.pcie.note | 该项以 copy engine 的 H2D/D2H 拷贝作为主机 PCIe 路径的间接测量，具体速率须取相同缓冲类型和传输方向。 unknown | `get q:l2/gpu.pcie%2Enote` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-78b91549abba"></a>sm_100/hbm_copy_tb_s | 7.6 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_100/hbm_copy_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-937c68b72fad"></a>sm_100/hbm_read_tb_s | 8.0 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_100/hbm_read_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-004f18d8ec29"></a>sm_103/hbm_copy_tb_s | 6.59 TB/s measured；代码/跨架构表 | — | `get q:xarch/sm_103/hbm_copy_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-be1b3dac08cd"></a>sm_103/hbm_read_tb_s | 6.92 TB/s measured；代码/跨架构表 | — | `get q:xarch/sm_103/hbm_read_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-ea17fa15a273"></a>sm_103/name | "B300 / GB110 (Blackwell Ultra, sm_103)" measured；代码/跨架构表 | — | `get q:xarch/sm_103/name` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-496208e883b1"></a>sm_80/hbm_copy_tb_s | 1.9 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_80/hbm_copy_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-0e592bb96872"></a>sm_80/hbm_read_tb_s | 2.0 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_80/hbm_read_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-9975a0dfc363"></a>sm_89/hbm_copy_tb_s | 0.82 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_89/hbm_copy_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-5cca079b1304"></a>sm_89/hbm_read_tb_s | 0.864 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_89/hbm_read_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-184fef627a8f"></a>sm_90/hbm_copy_tb_s | 3.2 TB/s vendor-spec；代码/跨架构表 | — | `get q:xarch/sm_90/hbm_copy_tb_s` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-f3a8b7a6054d"></a>arch/droop_model.form · /also_measured/superseded/0 | "linear_in_tensor_duty" 旧模型假设 | — | `get q:arch/droop_model.form` |



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（17 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-6981fcb25093"></a>B300 | Graphics Processing Clusters (GPCs) | Value = 8 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L51](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L51) |
| <a id="v-66f4b892d56b"></a>B300 | Streaming Multiprocessors (SMs) | Value = 160 (consistent with 20,480 CUDA cores at 128 cores/SM) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units；160 是整系列最高值；Moral 及 gpu004 报 148。 规格或系统对照见 H17。 · [hardware_specs_b300.md L52](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L52) |
| <a id="v-14c5f7f92992"></a>B300 | CUDA Cores | Value = 20,480 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units；按 160×128 的上限模型；ATH 记录 18944，具体启用卡据设备。 · [hardware_specs_b300.md L53](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L53) |
| <a id="v-7b0a72fad975"></a>B300 | Tensor Cores (5th gen) | Value = 640 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L54](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L54) |
| <a id="v-852d601ecbcd"></a>B300 | RT Cores (4th gen) | Value = 160 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L55](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L55) |
| <a id="v-f4b40c398439"></a>B300 | Texture Units | Value = 640 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L56](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L56) |
| <a id="v-e6853d087ba6"></a>B300 | CUDA Cores per SM | Value = 128 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L57](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L57) |
| <a id="v-d1b6af055687"></a>B300 | Tensor Cores per SM | Value = 4 (5th gen) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L58](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L58) |
| <a id="v-77a1a5b53b94"></a>B300 | RT Cores per SM | Value = 1 | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L59](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L59) |
| <a id="v-b967ec65a957"></a>Blackwell Ultra / SM103 | Warp size | Value = 32 threads | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；32 threads per warp · [hardware_specs_b300.md L96](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L96) |
| <a id="v-05dc0d157317"></a>Blackwell Ultra / SM103 | CUDA Cores per SM | Value = 128 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Basis for FP32/INT32/element-wise throughput · [hardware_specs_b300.md L97](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L97) |
| <a id="v-7e492b44e468"></a>Blackwell Ultra / SM103 | Tensor Cores per SM | Value = 4 (5th gen, enhanced FP4) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Enhanced FP4 throughput vs sm_100 · [hardware_specs_b300.md L98](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L98) |
| <a id="v-d57680954937"></a>Blackwell Ultra / SM103 | RT Cores per SM | Value = 1 (4th gen) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Ray tracing acceleration · [hardware_specs_b300.md L99](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L99) |
| <a id="v-808a695e3511"></a>Blackwell Ultra / SM103 | Warp Schedulers per SM | Value = 4 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Supports concurrent warp execution · [hardware_specs_b300.md L103](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L103) |
| <a id="v-47b95e6feb2e"></a>B300 | TMA | SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L116](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L116) |
| <a id="v-30731200ab17"></a>Blackwell Ultra / SM103 | Registers | Size = 256 KB / SM, up to 255 regs/thread；Bandwidth/Latency = Fastest Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy；High register pressure rapidly reduces occupancy · [hardware_specs_b300.md L124](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L124) |
| <a id="v-3039b2f8a684"></a>Blackwell Ultra / SM103 | Attention | FA / SM103 Path = Dedicated SM103 UMMA fast path | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips；Leverage TMEM for persistent accumulators · [hardware_specs_b300.md L138](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L138) |

</details>



<details>
<summary>这台设备模型中的组件负责什么（30 组）</summary>

| 模型内标识 | 组件的技术作用与取证边界 | 正式原键 |
| --- | --- | --- |
| <a id="v-e6affdf8d4fb"></a>`gpu` | 设备模型从 GPC 的执行组织、L2/HBM 的存储路径、互联及功耗管理解释同一 launch。顶层组件列表和数量记录需各自回设备或探针。 | `get n:gpu` |
| <a id="v-c2126f327274"></a>`gpu.cluster_cga` | 同一 cluster 的 CTA 共同驻留后启动，可用 DSMEM、cluster.sync 和 rank。可移植 cluster 上限 8 CTA，ATH 此机的非可移植配置到 16。用目标配置的 occupancy 检查准入。 | `get n:gpu.cluster_cga` |
| <a id="v-5e3c0a080182"></a>`gpu.cluster_cga.dsmem_network` | mapa 将本 CTA 的共享地址映射到同 cluster 的目标 rank。文中 30–50 cycle 的来源是 Hopper，B300 该路径单独计时。 | `get n:gpu.cluster_cga.dsmem_network` |
| <a id="v-19e59ac1177e"></a>`gpu.cluster_launch_control` | 持久 CTA 可尝试取消尚未派发的 CTA 工作并查询结果，再接受下一 tile。一次请求不保证获取成功。 | `get n:gpu.cluster_launch_control` |
| <a id="v-d19ea7192541"></a>`gpu.gigathread_engine` | 全局调度为 grid 分发 CTA；启动与迁移角色来自组件模型，程序指定线程块与集群形状，具体 SM 放置由硬件决定。 | `get n:gpu.gigathread_engine` |
| <a id="v-1918091caf81"></a>`gpu.gpc` | CTA 整体驻同一 SM；cluster 以一个 GPC 为界同时准入。ATH 机报 8 GPC，SM 数落入 16/18/20；满尺寸 cluster 受最小 GPC 限制，空闲 SM 可被碎片化。其 size-16 cluster 所见 smid 跨 2–109，连续编号不足以判断归属。完整 smid→GPC 尚缺。作者 occupancy 模型对 CUDA API 校 17/17。 | `get n:gpu.gpc` |
| <a id="v-2d685e4c514a"></a>`gpu.gpc.tpc` | ATH 每 TPC 模型为双 SM；smid 曾成对出现。知识页把双 CTA 配对描述为同 TPC，GPC 章仍标放置亲和是推测；硬件路由、共享哪侧以及实际增益待同机验证。 | `get n:gpu.gpc.tpc` |
| <a id="v-69b7956822c2"></a>`gpu.gpc.tpc.intra_tpc_network` | 双 SM 操作数共享是 ATH TPC 模型中的路径；物理协议、带宽或周期未由该图测得。 | `get n:gpu.gpc.tpc.intra_tpc_network` |
| <a id="v-4e95000b04e7"></a>`gpu.gpc.tpc.sm` | SM 由四个子分区发射 warp，驻留需要寄存器、共享内存和线程等同时容纳。Moral 的逐 SM 设备字段可对照。 | `get n:gpu.gpc.tpc.sm` |
| <a id="v-a0de4e1dc056"></a>`gpu.gpc.tpc.sm.collector_buffer` | 作者用 fill/use/lastuse/discard 描述 .ws 路径对 B 操作数的复用；该页未确定片上物理位置和容量。 | `get n:gpu.gpc.tpc.sm.collector_buffer` |
| <a id="v-280666f379f2"></a>`gpu.gpc.tpc.sm.decompression_engine` | ATH 汇报 nvCOMP 5.1 九种格式，ANS 数据通路约 747 GB/s。输入压缩和输出解压字节不同；文中实验标识与 B200 论文应分别引用。 | `get n:gpu.gpc.tpc.sm.decompression_engine` |
| <a id="v-b33a05f6b631"></a>`gpu.gpc.tpc.sm.mbarrier_hw` | mbarrier 的到达数、事务字节及 phase/parity 分别参与完成判断；TMA 生产者和等待者必须遵守同一阶段的协议。 | `get n:gpu.gpc.tpc.sm.mbarrier_hw` |
| <a id="v-4d77bb4ed90a"></a>`gpu.gpc.tpc.sm.smem` | 矩阵共享内存描述符以 64 bit 编码基址、步长、布局版本和 swizzle。源示意的 32/64/128 B 模式须回具体类型和编码合同；共享 SRAM 池、每 SM 及每 block 限额分列。 | `get n:gpu.gpc.tpc.sm.smem` |
| <a id="v-bc7b5f8cadca"></a>`gpu.gpc.tpc.sm.subpartition` | 模型把一个 SM 划为四个 issue 子分区，各有 warp 选择和寄存器路径；整 SM 与单调度器的并发和速率口径分开。 | `get n:gpu.gpc.tpc.sm.subpartition` |
| <a id="v-82adf657c87f"></a>`gpu.gpc.tpc.sm.subpartition.fp32_pipe` | FFMA、FADD 和 FMUL 走单精度运算；频率用同一加载窗口的 SM 实钟。 | `get n:gpu.gpc.tpc.sm.subpartition.fp32_pipe` |
| <a id="v-dc15fb79767a"></a>`gpu.gpc.tpc.sm.subpartition.ibuffer` | 作者把指令缓冲挂在子分区。队列或 fetch/decode 宽度须凭另一个参数或实验定量。 | `get n:gpu.gpc.tpc.sm.subpartition.ibuffer` |
| <a id="v-861009f7214c"></a>`gpu.gpc.tpc.sm.subpartition.int_pipe` | 按 opcode 查实际管线。ATH 的特定 IMAD 观察归 fmaheavy，不能用一条早期 INT/FP32 lane 比覆盖整数指令。 | `get n:gpu.gpc.tpc.sm.subpartition.int_pipe` |
| <a id="v-314a235192b8"></a>`gpu.gpc.tpc.sm.subpartition.l0i_cache` | 组件模型将第一级指令缓存及相关预取归子分区；代码工作集与数据缓存分开判断。 | `get n:gpu.gpc.tpc.sm.subpartition.l0i_cache` |
| <a id="v-acba8b02d830"></a>`gpu.gpc.tpc.sm.subpartition.ldst_unit` | global/shared/constant load-store 和 atomic 对应多种后端，字节和事务必须按具体地址空间、缓存和操作分母读。 | `get n:gpu.gpc.tpc.sm.subpartition.ldst_unit` |
| <a id="v-e414731d372b"></a>`gpu.gpc.tpc.sm.subpartition.register_file` | 设备报告 65536 个 32-bit reg/SM；作者 FFMA 三源与 FADD/FMUL 双源均约 107.8 ops/cyc/SM，只能说明该工作负载未见额外读惩罚。物理 bank / 读口数被 collector/reuse 遮蔽。 | `get n:gpu.gpc.tpc.sm.subpartition.register_file` |
| <a id="v-c235ea746ca2"></a>`gpu.gpc.tpc.sm.subpartition.rf_cache` | operand-reuse 行为可作寄存器读压力的候选解释，B300 上独立物理 RF cache 仍待确认。 | `get n:gpu.gpc.tpc.sm.subpartition.rf_cache` |
| <a id="v-554b8511f7af"></a>`gpu.gpc.tpc.sm.subpartition.tensor_core` | idesc 用于选 MMA 形状与数据类型；NVFP4 用 E4M3 block scale、MX 用 E8M0。SS/TS 从不同路径供给 A。旧 UTC/Q/O 简写须经同版反汇编核对。旧独立 TC 时钟说法已由 H-003 更正。 | `get n:gpu.gpc.tpc.sm.subpartition.tensor_core` |
| <a id="v-c031a165170f"></a>`gpu.gpc.tpc.sm.subpartition.uniform_pipe` | warp 内读取一致数值时可出现 uniform datapath；实际选择以编译目标和 SASS 为准。 | `get n:gpu.gpc.tpc.sm.subpartition.uniform_pipe` |
| <a id="v-0b790a0c9557"></a>`gpu.gpc.tpc.sm.subpartition.warp_scheduler` | ready warp 能否 issue 还取决于依赖、执行管线和 barrier 等。stall/yield、读写 barrier index、wait mask、reuse 是来源的编码分类，具体位域和代际须另核。 | `get n:gpu.gpc.tpc.sm.subpartition.warp_scheduler` |
| <a id="v-32ffafc051df"></a>`gpu.gpc.tpc.sm.tma_engine` | TMA 把 tensor map 描述的全局 tile 异步搬至共享内存，可用事务 mbarrier 等待。前史猜测直接进 TMEM 需另证。 | `get n:gpu.gpc.tpc.sm.tma_engine` |
| <a id="v-4c3fde748bce"></a>`gpu.gpc.tpc.sm.tmem` | 作者 TMEM 资源为 512 列、256 KB/SM。tcgen05.ld 的约 6.56 TB/s 与 TC↔TMEM 的内部读写模型 16/8 TB/s 属不同路径。M=128 与另一 layout 的 lane permutation 为模型，地址映射仍待读回。 | `get n:gpu.gpc.tpc.sm.tmem` |
| <a id="v-b3135bda4707"></a>`gpu.gsp` | 组件图把片上微控制器列入调度辅助；B300 的具体职责来自推测，缺独立验证。 | `get n:gpu.gsp` |
| <a id="v-75e6b02d6f1a"></a>`gpu.pmu` | APIs 的功率限制、采样板功耗及 DVFS 下实际 SM 时钟各有采样边界。 | `get n:gpu.pmu` |
| <a id="v-db2df2075658"></a>`gpu.sm_clock_domain` | 整数、FP32、LD/ST 等运行时钟按实际负载求得；不能用设备最大频率替持续时钟。 | `get n:gpu.sm_clock_domain` |
| <a id="v-6a7add61bdd2"></a>`gpu.tc_clock_domain` | H-003 更正：该 ATH 测试 FMA 负载 SM 约 2.028 GHz，MMA 时 SM 约 1.902 GHz，反算有效张量约 1.894 GHz。用同载荷实钟，不能据两种数断言两个独立物理时钟。 | `get n:gpu.tc_clock_domain` |

</details>



<details>
<summary>组件之间传递什么或同步什么（29 组）</summary>

| 起点 | 关系和全部具名端点 | 正式原键 |
| --- | --- | --- |
| <a id="v-7a160484443d"></a>`gpu.cluster_cga` | 包含 gpu.cluster_cga.dsmem_network。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.cluster_cga~contains~gpu.cluster_cga.dsmem_network` |
| <a id="v-2fcd8a79f35d"></a>`gpu.cluster_launch_control` | 控制 gpu.cluster_cga。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.cluster_launch_control~controls~gpu.cluster_cga` · `get n:gpu.cluster_launch_control~controls~gpu.cluster_cga#1` |
| <a id="v-d4e7e311ae11"></a>`gpu.gigathread_engine` | 控制 gpu.gpc.tpc.sm。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gigathread_engine~controls~gpu.gpc.tpc.sm` |
| <a id="v-e83c5db2fe76"></a>`gpu.gpc.tpc.sm.decompression_engine` | 数据流向 gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tmem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.decompression_engine~flows_to~gpu.gpc.tpc.sm.smem` · `get n:gpu.gpc.tpc.sm.decompression_engine~flows_to~gpu.gpc.tpc.sm.tmem` |
| <a id="v-84635445abe7"></a>`gpu.gpc.tpc.sm.mbarrier_hw` | 与对方同步 gpu.gpc.tpc.sm.subpartition.ldst_unit、gpu.gpc.tpc.sm.subpartition.tensor_core、gpu.gpc.tpc.sm.tma_engine。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.mbarrier_hw~synchronizes_with~gpu.gpc.tpc.sm.subpartition.ldst_unit` · `get n:gpu.gpc.tpc.sm.mbarrier_hw~synchronizes_with~gpu.gpc.tpc.sm.subpartition.tensor_core` · `get n:gpu.gpc.tpc.sm.mbarrier_hw~synchronizes_with~gpu.gpc.tpc.sm.tma_engine` |
| <a id="v-accc02c9e38f"></a>`gpu.gpc.tpc.sm.subpartition.ibuffer` | 数据流向 gpu.gpc.tpc.sm.subpartition.warp_scheduler。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.ibuffer~flows_to~gpu.gpc.tpc.sm.subpartition.warp_scheduler` |
| <a id="v-6cf7bca843ca"></a>`gpu.gpc.tpc.sm.subpartition.l0i_cache` | 数据流向 gpu.gpc.tpc.sm.subpartition.ibuffer。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.l0i_cache~flows_to~gpu.gpc.tpc.sm.subpartition.ibuffer` |
| <a id="v-7a8bf9b489a6"></a>`gpu.gpc.tpc.sm.subpartition.ldst_unit` | 与对方双向连接 gpu.gpc.tpc.sm.smem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.ldst_unit~bidi~gpu.gpc.tpc.sm.smem` |
| <a id="v-15aa91e60cca"></a>`gpu.gpc.tpc.sm.subpartition.ldst_unit` | 读取其描述符 gpu.mmu。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.ldst_unit~reads_descriptor_for~gpu.mmu` · `get n:gpu.gpc.tpc.sm.subpartition.ldst_unit~reads_descriptor_for~gpu.mmu#1` |
| <a id="v-f9e12f3504dc"></a>`gpu.gpc.tpc.sm.subpartition.register_file` | 与对方双向连接 fp64_pipe、gpu.gpc.tpc.sm.subpartition.fp32_pipe、gpu.gpc.tpc.sm.subpartition.int_pipe、gpu.gpc.tpc.sm.subpartition.ldst_unit、sfu。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.register_file~bidi~fp64_pipe` · `get n:gpu.gpc.tpc.sm.subpartition.register_file~bidi~gpu.gpc.tpc.sm.subpartition.fp32_pipe` · `get n:gpu.gpc.tpc.sm.subpartition.register_file~bidi~gpu.gpc.tpc.sm.subpartition.int_pipe` · `get n:gpu.gpc.tpc.sm.subpartition.register_file~bidi~gpu.gpc.tpc.sm.subpartition.ldst_unit` · `get n:gpu.gpc.tpc.sm.subpartition.register_file~bidi~sfu` |
| <a id="v-b4b57e468fc6"></a>`gpu.gpc.tpc.sm.subpartition.register_file` | 数据流向 gpu.gpc.tpc.sm.subpartition.tensor_core。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.register_file~flows_to~gpu.gpc.tpc.sm.subpartition.tensor_core` |
| <a id="v-fac923395d85"></a>`gpu.gpc.tpc.sm.subpartition.tensor_core` | 与对方双向连接 gpu.gpc.tpc.sm.tmem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.tensor_core~bidi~gpu.gpc.tpc.sm.tmem` |
| <a id="v-7a1795a3bb56"></a>`gpu.gpc.tpc.sm.subpartition.tensor_core` | 数据流向 gpu.gpc.tpc.sm.collector_buffer、gpu.gpc.tpc.sm.smem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition.tensor_core~flows_to~gpu.gpc.tpc.sm.collector_buffer` · `get n:gpu.gpc.tpc.sm.subpartition.tensor_core~flows_to~gpu.gpc.tpc.sm.smem` |
| <a id="v-034ae158833d"></a>`gpu.gpc.tpc.sm.subpartition` | 将对方作为组件参数 fp64_pipe、l1_constant_cache、sfu。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition~contains_as_param~fp64_pipe` · `get n:gpu.gpc.tpc.sm.subpartition~contains_as_param~l1_constant_cache` · `get n:gpu.gpc.tpc.sm.subpartition~contains_as_param~sfu` |
| <a id="v-f9b5c69d00bd"></a>`gpu.gpc.tpc.sm.subpartition` | 包含 gpu.gpc.tpc.sm.subpartition.fp32_pipe、gpu.gpc.tpc.sm.subpartition.ibuffer、gpu.gpc.tpc.sm.subpartition.int_pipe、gpu.gpc.tpc.sm.subpartition.l0i_cache、gpu.gpc.tpc.sm.subpartition.ldst_unit、gpu.gpc.tpc.sm.subpartition.register_file、gpu.gpc.tpc.sm.subpartition.rf_cache、gpu.gpc.tpc.sm.subpartition.tensor_core、gpu.gpc.tpc.sm.subpartition.uniform_pipe、gpu.gpc.tpc.sm.subpartition.warp_scheduler。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.fp32_pipe` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.ibuffer` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.int_pipe` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.l0i_cache` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.ldst_unit` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.register_file` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.rf_cache` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.tensor_core` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.uniform_pipe` · `get n:gpu.gpc.tpc.sm.subpartition~contains~gpu.gpc.tpc.sm.subpartition.warp_scheduler` |
| <a id="v-d419da546a4e"></a>`gpu.gpc.tpc.sm.tma_engine` | 数据流向 gpu.cluster_cga、gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tma_engine、gpu.gpc.tpc.sm.tmem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.tma_engine~flows_to~gpu.cluster_cga` · `get n:gpu.gpc.tpc.sm.tma_engine~flows_to~gpu.gpc.tpc.sm.smem` · `get n:gpu.gpc.tpc.sm.tma_engine~flows_to~gpu.gpc.tpc.sm.tma_engine` · `get n:gpu.gpc.tpc.sm.tma_engine~flows_to~gpu.gpc.tpc.sm.tmem` |
| <a id="v-8e0ac66805bb"></a>`gpu.gpc.tpc.sm.tma_engine` | 读取其描述符 gpu.l2_cache、gpu.mmu。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm.tma_engine~reads_descriptor_for~gpu.l2_cache` · `get n:gpu.gpc.tpc.sm.tma_engine~reads_descriptor_for~gpu.mmu` · `get n:gpu.gpc.tpc.sm.tma_engine~reads_descriptor_for~gpu.mmu#1` |
| <a id="v-93f29f5468cb"></a>`gpu.gpc.tpc.sm` | 将对方作为组件参数 l1_texture_cache。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm~contains_as_param~l1_texture_cache` |
| <a id="v-15a0fe4fc7a4"></a>`gpu.gpc.tpc.sm` | 包含 gpu.gpc.tpc.sm.collector_buffer、gpu.gpc.tpc.sm.decompression_engine、gpu.gpc.tpc.sm.mbarrier_hw、gpu.gpc.tpc.sm.smem、gpu.gpc.tpc.sm.tma_engine、gpu.gpc.tpc.sm.tmem。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.collector_buffer` · `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.decompression_engine` · `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.mbarrier_hw` · `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.smem` · `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.tma_engine` · `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.tmem` |
| <a id="v-573f70a84a82"></a>`gpu.gpc.tpc.sm` | 包含 gpu.gpc.tpc.sm.subpartition。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm~contains~gpu.gpc.tpc.sm.subpartition` |
| <a id="v-021c84252105"></a>`gpu.gpc.tpc.sm` | 与对方协作 gpu.gpc.tpc.sm。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm~cooperates_with~gpu.gpc.tpc.sm` · `get n:gpu.gpc.tpc.sm~cooperates_with~gpu.gpc.tpc.sm#1` |
| <a id="v-1af7dcf09a87"></a>`gpu.gpc.tpc.sm` | 共享地址空间 gpu.gpc.tpc.sm。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc.sm~shares_address_space_with~gpu.gpc.tpc.sm` · `get n:gpu.gpc.tpc.sm~shares_address_space_with~gpu.gpc.tpc.sm#1` |
| <a id="v-4b6475953551"></a>`gpu.gpc.tpc` | 包含 gpu.gpc.tpc.intra_tpc_network。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc~contains~gpu.gpc.tpc.intra_tpc_network` |
| <a id="v-38a4672e3764"></a>`gpu.gpc.tpc` | 包含 gpu.gpc.tpc.sm。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gpc.tpc~contains~gpu.gpc.tpc.sm` |
| <a id="v-73bdee625f52"></a>`gpu.gsp` | 控制 gpu.cluster_launch_control、gpu.gigathread_engine。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.gsp~controls~gpu.cluster_launch_control` · `get n:gpu.gsp~controls~gpu.gigathread_engine` |
| <a id="v-78738ef5309d"></a>`gpu.pmu` | 控制 gpu.sm_clock_domain、gpu.tc_clock_domain。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.pmu~controls~gpu.sm_clock_domain` · `get n:gpu.pmu~controls~gpu.tc_clock_domain` |
| <a id="v-dc8de463f53f"></a>`gpu` | 将对方作为组件参数 pcie。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu~contains_as_param~pcie` |
| <a id="v-56490bfa3b35"></a>`gpu` | 包含 gpu.cluster_cga、gpu.cluster_launch_control、gpu.gigathread_engine、gpu.gsp、gpu.pmu、gpu.sm_clock_domain、gpu.tc_clock_domain。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu~contains~gpu.cluster_cga` · `get n:gpu~contains~gpu.cluster_launch_control` · `get n:gpu~contains~gpu.gigathread_engine` · `get n:gpu~contains~gpu.gsp` · `get n:gpu~contains~gpu.pmu` · `get n:gpu~contains~gpu.sm_clock_domain` · `get n:gpu~contains~gpu.tc_clock_domain` |
| <a id="v-2905036fc0fe"></a>`gpu` | 包含 gpu.gpc。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu~contains~gpu.gpc` |

</details>



<details>
<summary>元件说明中已经有原证的结论（49 组）</summary>

| 具名元件 | 原说明的技术结论与限制 | 对应的公开查询入口 |
| --- | --- | --- |
| <a id="v-7a97299c24f2"></a>`gpu` · README.md | 设备模型从 GPC 的执行组织、L2/HBM 的存储路径、互联及功耗管理解释同一 launch。顶层组件列表和数量记录需各自回设备或探针。 | `get p:data/arch/layer2_components/gpu/README.md` |
| <a id="v-653033178cbf"></a>`gpu/cluster_cga` · README.md、knowledge.md | 同一 cluster 的 CTA 共同驻留后启动，可用 DSMEM、cluster.sync 和 rank。可移植 cluster 上限 8 CTA，ATH 此机的非可移植配置到 16。用目标配置的 occupancy 检查准入。 | `get p:data/arch/layer2_components/gpu/cluster_cga/README.md` · `get p:data/arch/layer2_components/gpu/cluster_cga/knowledge.md` |
| <a id="v-2d3db896ca86"></a>`gpu/cluster_cga/dsmem_network` · README.md | mapa 将本 CTA 的共享地址映射到同 cluster 的目标 rank。文中 30–50 cycle 的来源是 Hopper，B300 该路径单独计时。 | `get p:data/arch/layer2_components/gpu/cluster_cga/dsmem_network/README.md` |
| <a id="v-1e11ab1bfe2c"></a>`gpu/cluster_cga` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/cluster_cga/link.md` |
| <a id="v-a6ef10027c36"></a>`gpu/cluster_launch_control` · README.md | 持久 CTA 可尝试取消尚未派发的 CTA 工作并查询结果，再接受下一 tile。一次请求不保证获取成功。 | `get p:data/arch/layer2_components/gpu/cluster_launch_control/README.md` |
| <a id="v-3d44e93c2cb9"></a>`gpu/copy_engine` · README.md | DMA 路径承担 host/device 和 peer 拷贝。旧文约 775 GB/s 属特定 P2P 拷贝，选行还需核 CE/SM、方向和载荷。 | `get p:data/arch/layer2_components/gpu/copy_engine/README.md` |
| <a id="v-0312ec81d999"></a>`gpu/gigathread_engine` · README.md | 全局调度为 grid 分发 CTA；启动与迁移角色来自组件模型，程序指定线程块与集群形状，具体 SM 放置由硬件决定。 | `get p:data/arch/layer2_components/gpu/gigathread_engine/README.md` |
| <a id="v-a2638b53c674"></a>`gpu/gpc` · README.md、knowledge.md | CTA 整体驻同一 SM；cluster 以一个 GPC 为界同时准入。ATH 机报 8 GPC，SM 数落入 16/18/20；满尺寸 cluster 受最小 GPC 限制，空闲 SM 可被碎片化。其 size-16 cluster 所见 smid 跨 2–109，连续编号不足以判断归属。完整 smid→GPC 尚缺。作者 occupancy 模型对 CUDA API 校 17/17。 | `get p:data/arch/layer2_components/gpu/gpc/README.md` · `get p:data/arch/layer2_components/gpu/gpc/knowledge.md` |
| <a id="v-e01c5ffca8cb"></a>`gpu/gpc` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/gpc/link.md` |
| <a id="v-e9249bc21741"></a>`gpu/gpc/tpc` · README.md、knowledge.md | ATH 每 TPC 模型为双 SM；smid 曾成对出现。知识页把双 CTA 配对描述为同 TPC，GPC 章仍标放置亲和是推测；硬件路由、共享哪侧以及实际增益待同机验证。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/README.md` · `get p:data/arch/layer2_components/gpu/gpc/tpc/knowledge.md` |
| <a id="v-a9876b4ddfe6"></a>`gpu/gpc/tpc/intra_tpc_network` · README.md | 双 SM 操作数共享是 ATH TPC 模型中的路径；物理协议、带宽或周期未由该图测得。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/intra_tpc_network/README.md` |
| <a id="v-499a19486ef2"></a>`gpu/gpc/tpc` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/link.md` |
| <a id="v-d0fe65082ed8"></a>`gpu/gpc/tpc/sm` · README.md | SM 由四个子分区发射 warp，驻留需要寄存器、共享内存和线程等同时容纳。Moral 的逐 SM 设备字段可对照。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/README.md` |
| <a id="v-d5cb5a22c6c1"></a>`gpu/gpc/tpc/sm/collector_buffer` · README.md | 作者用 fill/use/lastuse/discard 描述 .ws 路径对 B 操作数的复用；该页未确定片上物理位置和容量。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/collector_buffer/README.md` |
| <a id="v-f6a36ad4a3de"></a>`gpu/gpc/tpc/sm/decompression_engine` · README.md | ATH 汇报 nvCOMP 5.1 九种格式，ANS 数据通路约 747 GB/s。输入压缩和输出解压字节不同；文中实验标识与 B200 论文应分别引用。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/decompression_engine/README.md` |
| <a id="v-3f5073c5a82b"></a>`gpu/gpc/tpc/sm` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/link.md` |
| <a id="v-8c35aa25251b"></a>`gpu/gpc/tpc/sm/mbarrier_hw` · README.md | mbarrier 的到达数、事务字节及 phase/parity 分别参与完成判断；TMA 生产者和等待者必须遵守同一阶段的协议。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/mbarrier_hw/README.md` |
| <a id="v-3a7c72671e3a"></a>`gpu/gpc/tpc/sm/smem` · README.md、knowledge.md | 矩阵共享内存描述符以 64 bit 编码基址、步长、布局版本和 swizzle。源示意的 32/64/128 B 模式须回具体类型和编码合同；共享 SRAM 池、每 SM 及每 block 限额分列。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/smem/README.md` · `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/smem/knowledge.md` |
| <a id="v-66d5ee153d33"></a>`gpu/gpc/tpc/sm/subpartition` · README.md | 模型把一个 SM 划为四个 issue 子分区，各有 warp 选择和寄存器路径；整 SM 与单调度器的并发和速率口径分开。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/README.md` |
| <a id="v-a6d16a018a62"></a>`gpu/gpc/tpc/sm/subpartition/fp32_pipe` · README.md | FFMA、FADD 和 FMUL 走单精度运算；频率用同一加载窗口的 SM 实钟。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/fp32_pipe/README.md` |
| <a id="v-98fe0fe00ffa"></a>`gpu/gpc/tpc/sm/subpartition/ibuffer` · README.md | 作者把指令缓冲挂在子分区。队列或 fetch/decode 宽度须凭另一个参数或实验定量。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/ibuffer/README.md` |
| <a id="v-af163b9d5ddc"></a>`gpu/gpc/tpc/sm/subpartition/int_pipe` · README.md | 按 opcode 查实际管线。ATH 的特定 IMAD 观察归 fmaheavy，不能用一条早期 INT/FP32 lane 比覆盖整数指令。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/int_pipe/README.md` |
| <a id="v-d9a4a6b829fb"></a>`gpu/gpc/tpc/sm/subpartition/l0i_cache` · README.md | 组件模型将第一级指令缓存及相关预取归子分区；代码工作集与数据缓存分开判断。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/l0i_cache/README.md` |
| <a id="v-1d13abbdb55a"></a>`gpu/gpc/tpc/sm/subpartition/ldst_unit` · README.md | global/shared/constant load-store 和 atomic 对应多种后端，字节和事务必须按具体地址空间、缓存和操作分母读。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/ldst_unit/README.md` |
| <a id="v-e34935af4865"></a>`gpu/gpc/tpc/sm/subpartition` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/link.md` |
| <a id="v-d06d45a78e1f"></a>`gpu/gpc/tpc/sm/subpartition/register_file` · README.md | 设备报告 65536 个 32-bit reg/SM；作者 FFMA 三源与 FADD/FMUL 双源均约 107.8 ops/cyc/SM，只能说明该工作负载未见额外读惩罚。物理 bank / 读口数被 collector/reuse 遮蔽。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/register_file/README.md` |
| <a id="v-5446d4d7160b"></a>`gpu/gpc/tpc/sm/subpartition/rf_cache` · README.md | operand-reuse 行为可作寄存器读压力的候选解释，B300 上独立物理 RF cache 仍待确认。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/rf_cache/README.md` |
| <a id="v-03e0bf5f6155"></a>`gpu/gpc/tpc/sm/subpartition/tensor_core` · README.md、knowledge.md | idesc 用于选 MMA 形状与数据类型；NVFP4 用 E4M3 block scale、MX 用 E8M0。SS/TS 从不同路径供给 A。旧 UTC/Q/O 简写须经同版反汇编核对。旧独立 TC 时钟说法已由 H-003 更正。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/tensor_core/README.md` · `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/tensor_core/knowledge.md` |
| <a id="v-3c1ade4cfcef"></a>`gpu/gpc/tpc/sm/subpartition/uniform_pipe` · README.md | warp 内读取一致数值时可出现 uniform datapath；实际选择以编译目标和 SASS 为准。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/uniform_pipe/README.md` |
| <a id="v-12067b8e14c2"></a>`gpu/gpc/tpc/sm/subpartition/warp_scheduler` · README.md、knowledge.md | ready warp 能否 issue 还取决于依赖、执行管线和 barrier 等。stall/yield、读写 barrier index、wait mask、reuse 是来源的编码分类，具体位域和代际须另核。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/warp_scheduler/README.md` · `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/subpartition/warp_scheduler/knowledge.md` |
| <a id="v-4f370725d989"></a>`gpu/gpc/tpc/sm/tma_engine` · README.md | TMA 把 tensor map 描述的全局 tile 异步搬至共享内存，可用事务 mbarrier 等待。前史猜测直接进 TMEM 需另证。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/tma_engine/README.md` |
| <a id="v-b51cc9c602a5"></a>`gpu/gpc/tpc/sm/tmem` · README.md、knowledge.md | 作者 TMEM 资源为 512 列、256 KB/SM。tcgen05.ld 的约 6.56 TB/s 与 TC↔TMEM 的内部读写模型 16/8 TB/s 属不同路径。M=128 与另一 layout 的 lane permutation 为模型，地址映射仍待读回。 | `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/tmem/README.md` · `get p:data/arch/layer2_components/gpu/gpc/tpc/sm/tmem/knowledge.md` |
| <a id="v-df8195e67674"></a>`gpu/gsp` · README.md | 组件图把片上微控制器列入调度辅助；B300 的具体职责来自推测，缺独立验证。 | `get p:data/arch/layer2_components/gpu/gsp/README.md` |
| <a id="v-3345724a753b"></a>`gpu/hbm_controller` · README.md | HBM 访问经过控制器，具体 channel 地址映射及启用堆栈数在该拓扑中待核。 | `get p:data/arch/layer2_components/gpu/hbm_controller/README.md` |
| <a id="v-23e1480ea20f"></a>`gpu/hbm_controller/hbm_stack` · README.md | ATH 以 287 GB 报告容量，按 7680 bit×3996 MHz×2÷8 推出约 7.67 TB/s，持续读探针约 6.78 TB/s。保留观测、计算与产品额定 7.7 TB/s 三种条件。 | `get p:data/arch/layer2_components/gpu/hbm_controller/hbm_stack/README.md` |
| <a id="v-0737abf4df2a"></a>`gpu/hbm_controller` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/hbm_controller/link.md` |
| <a id="v-a47d347e9c85"></a>`gpu/l2_cache` · README.md、knowledge.md | L2 全 GPU 可见。A100/H100 dual 对照与 B300 四分区模型按代际署名；B300 该页把四分区明标暂定。 | `get p:data/arch/layer2_components/gpu/l2_cache/README.md` · `get p:data/arch/layer2_components/gpu/l2_cache/knowledge.md` |
| <a id="v-4c71fe3dba67"></a>`gpu/l2_cache/l2_partition` · README.md | ATH 模型暂列四个 L2 分区、跨区惩罚估计约 150–250 cycle；归属和时钟条件须用探针确认。设备的 slice 数不等同于这四个逻辑分区。 | `get p:data/arch/layer2_components/gpu/l2_cache/l2_partition/README.md` |
| <a id="v-cebc1cb71609"></a>`gpu/l2_cache` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/l2_cache/link.md` |
| <a id="v-9286fe4b8950"></a>`gpu/l2_residency_controller` · README.md | access policy window 与 cache policy 可提高数据保留优先级；驻留受并发工作集和设备可用空间约束。 | `get p:data/arch/layer2_components/gpu/l2_residency_controller/README.md` |
| <a id="v-9540e89bdb6a"></a>`gpu` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/link.md` |
| <a id="v-0466256616a8"></a>`gpu/mmu` · README.md | 地址转换由 MMU/TLB 模型承担，普通 load 与 TMA 的虚址行为应按各自访问模式量。 | `get p:data/arch/layer2_components/gpu/mmu/README.md` |
| <a id="v-03def97da40b"></a>`gpu/mmu` · link.md | 绝大部分关系已拆为实名 component；保留源图层级、端点和对应逐边结论。 | `get p:data/arch/layer2_components/gpu/mmu/link.md` |
| <a id="v-d6196cde7c05"></a>`gpu/mmu/tlb` · README.md | 普通地址和 TMA 地址均涉及翻译。前代 A100 的 14 组及约 2 GB 线索不直接填入 B300 容量。 | `get p:data/arch/layer2_components/gpu/mmu/tlb/README.md` |
| <a id="v-9671b4124dbc"></a>`gpu/nvlink_controller` · README.md、knowledge.md | 原作者以 18×53.125 推出单向 956.25 GB/s；原厂架构按 18×100 GB/s 双向标称。CE、peer TMA 与 LD/ST 的有效载荷和并发各异，实际吞吐各归相应格。 | `get p:data/arch/layer2_components/gpu/nvlink_controller/README.md` · `get p:data/arch/layer2_components/gpu/nvlink_controller/knowledge.md` |
| <a id="v-5754ddb5250a"></a>`gpu/pmu` · README.md | APIs 的功率限制、采样板功耗及 DVFS 下实际 SM 时钟各有采样边界。 | `get p:data/arch/layer2_components/gpu/pmu/README.md` |
| <a id="v-6d548c57308a"></a>`gpu/sm_clock_domain` · README.md | 整数、FP32、LD/ST 等运行时钟按实际负载求得；不能用设备最大频率替持续时钟。 | `get p:data/arch/layer2_components/gpu/sm_clock_domain/README.md` |
| <a id="v-85addb0d6aa8"></a>`gpu/tc_clock_domain` · README.md | H-003 更正：该 ATH 测试 FMA 负载 SM 约 2.028 GHz，MMA 时 SM 约 1.902 GHz，反算有效张量约 1.894 GHz。用同载荷实钟，不能据两种数断言两个独立物理时钟。 | `get p:data/arch/layer2_components/gpu/tc_clock_domain/README.md` |
| <a id="v-1b3c5149ef08"></a>`gpu/xbar` · README.md | 组件模型用 SM↔L2 的互连解释远近惩罚；四分区和 150–250 cycle 数依原模型/计时核实。 | `get p:data/arch/layer2_components/gpu/xbar/README.md` |

</details>



**原厂架构级上限**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-ae9b46968574"></a>Blackwell Ultra GPU | 2 dies，208B transistors（TSMC 4NP），NV-HBI 带宽 10 TB/s；系列可达 160 SM 和 288 GB，原脚注称启用 SM 和 HBM 容量随 SKU 而异。 dies；billion transistors；TB/s；SM；GB | Blackwell Ultra GPU；原厂架构级上限；#dual-reticle_design_one_gpu；Fig 1 脚注；#nvidia_gpu_chip_summary_comparison / 表 2 | [厂商原列](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#nvidia_gpu_chip_summary_comparison) |



**原厂架构可用上限**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-866593e127fe"></a>CC 10.3 | warp 32，最多 1024 threads/block；最多 32 blocks、64 warps、2048 threads/SM；标量 FP32:FP64 吞吐比表列 64:1（脚注 2 指 Non-Tensor Core throughputs）。 threads/block；blocks/SM；warps/SM；threads/SM；ratio | CC 10.3；原厂架构可用上限；#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability；10.3 列 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability) |



**原厂工具静态模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2815b5cc0250"></a>sm_103 / GB11x | Nsight Compute 2025.4.1 模型给 registers_per_sm=65536、reg_allocation_unit_size=256、reg_allocation_granularity=warp、warps_allocation_granularity=4。 reg32；warp | sm_103 / GB11x；原厂工具静态模型；实际调用 get_gpu_data(10,3)；模型实现见 occ_so；方法见 occup#ncu_occupancy.get_gpu_data | `Nsight Compute 2025.4.1 / extras/python/ncu_occupancy.py` |



**此处离线计算，无真机运行**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-3c21d317accf"></a>sm_103 | 138 regs/thread，416/448 线程的模型 registers/block 分别 59904/64512，模型均分配 0 CTA。将同形状改成 128 regs 时各 1 CTA；138 regs、384 线程也是 1 CTA。 regs/thread；threads；regs/block；CTA/SM | sm_103；此处离线计算，无真机运行；此处 原版本记录 /（6 条）；occup#ncu_occupancy.OccupancyCalculator.get_resource_utilization | `Nsight Compute 2025.4.1 / extras/python/_ncu_occupancy.so` |



**原厂准入算法＋代入推导**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-a3d20f3615ad"></a>CC 10.x；本例代入 10.3 资源 | 每 warp 的寄存器按 256 向上取整。138×32=4416，实际每 warp 算 4608。416/448 线程给 13/14 warp，分配记账分别 59904/64512；硬件准入检查对 warp 数按 4 个子分区向上取整，两者各算 16×4608=73728&gt;65536。该分支会把 CTA 上限置零。 reg32/warp；reg32/CTA | CC 10.x；本例代入 10.3 资源；原厂准入算法＋代入推导；include/cuda_occupancy.h:675–732、1523–1546；cudaOccMaxBlocksPerSMRegsLimit | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_cudart/linux-x86_64/cuda_cudart-linux-x86_64-13.1.80-archive.tar.xz) |



<details>
<summary>采集实例或工作负载（60 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-b420da50f94c"></a>device__attribute_can_use_host_pointer_for_registered_mem | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 21` |
| <a id="v-27682aaabc0c"></a>device__attribute_cluster_launch | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 27` |
| <a id="v-13ba6d5e4dff"></a>device__attribute_cooperative_launch | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 35` |
| <a id="v-98f488bf3a01"></a>device__attribute_cooperative_multi_device_launch | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 36` |
| <a id="v-9858d8c9b052"></a>device__attribute_host_register_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 69` |
| <a id="v-ebc4cb034791"></a>device__attribute_limits_max_cta_per_sm | 32.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 76` |
| <a id="v-7a7a56132c2c"></a>device__attribute_max_block_dim_x | 1024.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 81` |
| <a id="v-f7728a696d70"></a>device__attribute_max_block_dim_y | 1024.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 82` |
| <a id="v-bf7b849bf860"></a>device__attribute_max_block_dim_z | 64.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 83` |
| <a id="v-c891ae296790"></a>device__attribute_max_blocks_per_multiprocessor | 32.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 84` |
| <a id="v-60373a6281ff"></a>device__attribute_max_grid_dim_x | 2147483647.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 86` |
| <a id="v-506c7a5335f1"></a>device__attribute_max_grid_dim_y | 65535.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 87` |
| <a id="v-1ed69025879d"></a>device__attribute_max_grid_dim_z | 65535.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 88` |
| <a id="v-e483501ddfbb"></a>device__attribute_max_ipc_per_multiprocessor | 4.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 89` |
| <a id="v-b8e12dfac370"></a>device__attribute_max_ipc_per_scheduler | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 90` |
| <a id="v-c82b8ac495ce"></a>device__attribute_max_registers_per_block | 65536.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 94` |
| <a id="v-aa8c833be457"></a>device__attribute_max_registers_per_multiprocessor | 65536.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 95` |
| <a id="v-c112fda27005"></a>device__attribute_max_registers_per_thread | 255.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 96` |
| <a id="v-d7275926abc1"></a>device__attribute_max_shared_memory_per_block | 49152.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 97` |
| <a id="v-48ea34f81b32"></a>device__attribute_max_shared_memory_per_block_optin | 232448.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 98` |
| <a id="v-1b641e9514fe"></a>device__attribute_max_shared_memory_per_multiprocessor | 233472.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 99` |
| <a id="v-27942b237f95"></a>device__attribute_max_threads_per_block | 1024.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 100` |
| <a id="v-cbce76350903"></a>device__attribute_max_threads_per_multiprocessor | 2048.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 101` |
| <a id="v-34e2aedb462e"></a>device__attribute_max_warps_per_multiprocessor | 64.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 102` |
| <a id="v-704adff6419b"></a>device__attribute_max_warps_per_scheduler | 16.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 103` |
| <a id="v-6c18527689ce"></a>device__attribute_multiprocessor_count | 148.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 152` |
| <a id="v-96a24cd4ab90"></a>device__attribute_num_schedulers_per_multiprocessor | 4.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 154` |
| <a id="v-923a6f5ae121"></a>device__attribute_num_tex_per_multiprocessor | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 155` |
| <a id="v-8fcb1f975472"></a>device__attribute_reserved_shared_memory_per_block | 1024.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 164` |
| <a id="v-d65d60ccc598"></a>device__attribute_warp_size | 32.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 179` |
| <a id="v-990fa547707c"></a>ctas_per_sm | 2 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/ctas_per_sm` |
| <a id="v-1d9aecb7f3f7"></a>dynamic_smem | 0 byte（字段口径） | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/dynamic_smem` |
| <a id="v-52afc25f7dad"></a>label | "api" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/label` |
| <a id="v-d6f26d4a56e1"></a>name | "cfbi::rows_kernel" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/name` |
| <a id="v-ef17e7c7592d"></a>registers | 128 reg32/thread | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/registers` |
| <a id="v-385ebb7593c4"></a>static_smem | 8192 byte（字段口径） | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/static_smem` |
| <a id="v-6eee13455638"></a>threads | 256 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0/threads` |
| <a id="v-6c11145390be"></a>ctas_per_sm | 6 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/ctas_per_sm` |
| <a id="v-8e8677e2edab"></a>dynamic_smem | 0 byte（字段口径） | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/dynamic_smem` |
| <a id="v-601f1ccf4447"></a>label | "api" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/label` |
| <a id="v-44ba7295cb44"></a>name | "cfbi::ref::rows_kernel" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/name` |
| <a id="v-830d7d17a943"></a>registers | 40 reg32/thread | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/registers` |
| <a id="v-c5a80acd0087"></a>static_smem | 8192 byte（字段口径） | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/static_smem` |
| <a id="v-0815fdea58d1"></a>threads | 256 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1/threads` |
| <a id="v-dc5c6bb07775"></a>kernel | "cfbi::rows_kernel" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/carveout/b300/kernel` |
| <a id="v-5ad29c80ceba"></a>label | "measured" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/carveout/b300/label` |
| <a id="v-fc1fd07b8611"></a>reports | 6 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/carveout/b300/reports` |
| <a id="v-617e9e6c23e2"></a>shared_mem_config_bytes | 65536 byte（字段口径） | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/carveout/b300/shared_mem_config_bytes` |
| <a id="v-6e2b9b96b304"></a>commit | "800250b" 原键计数或标签 | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/commit` |
| <a id="v-f8d71579670b"></a>device | "b300" 原键计数或标签 | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/device` |
| <a id="v-a4da3a3bdf09"></a>label | "api" 原键计数或标签 | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/label` |
| <a id="v-b630b73b703f"></a>registers_per_sm | 65536 regs/SM | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/registers_per_sm` |
| <a id="v-96446447c8d1"></a>reserve_per_cta | 1024 byte（字段口径） | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/reserve_per_cta` |
| <a id="v-3796860c9fe5"></a>shared_per_sm | 233472 byte（字段口径） | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/shared_per_sm` |
| <a id="v-7ab96af54ec9"></a>sm_count | 148 原键计数或标签 | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/sm_count` |
| <a id="v-8a34fc2def80"></a>threads_per_sm | 2048 原键计数或标签 | B300 (sm_103a compiler values are static)；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | [作者记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/devices/sm_103a/threads_per_sm` |
| <a id="v-6a9c6a88877b"></a>cc | "10.3" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | `ea8683469a7a:docs/cfbi-single-launch-table.json#/meta/devices/b300/cc` |
| <a id="v-67e21a682339"></a>gating | true 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | `ea8683469a7a:docs/cfbi-single-launch-table.json#/meta/devices/b300/gating` |
| <a id="v-84afb7fed975"></a>gpu | "NVIDIA B300 SXM6 AC" 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | `ea8683469a7a:docs/cfbi-single-launch-table.json#/meta/devices/b300/gpu` |
| <a id="v-2b509227e9d8"></a>sm_count | 148 原键计数或标签 | B300；kernel 配置见同一 api_instances index；0 为 rows_kernel、1 为 ref::rows_kernel。 | `ea8683469a7a:docs/cfbi-single-launch-table.json#/meta/devices/b300/sm_count` |

</details>



<details>
<summary>固定历史资料的原卡与字段（12 组）</summary>

适用范围：b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-29d2eff9cffd"></a>summary | NVIDIA B300 GPU Hardware Compute Specification Table (Blackwell Ultra) | [b300.json L14](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L14-L14) |
| <a id="v-1f3e9bb6ac5f"></a>gpcs | 8 count | [b300.json L84](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L84-L84) |
| <a id="v-547a72f654a3"></a>sm_count | 160 count | [b300.json L85](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L85-L85) |
| <a id="v-0b9bf21b7dbe"></a>cuda_cores | 20480 count | [b300.json L86](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L86-L86) |
| <a id="v-7224a7175915"></a>tensor_cores | 640 count | [b300.json L87](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L87-L87) |
| <a id="v-5e8480567ba3"></a>rt_cores | 160 count | [b300.json L88](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L88-L88) |
| <a id="v-c453093992af"></a>texture_units | 640 count | [b300.json L89](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L89-L89) |
| <a id="v-0c334948c3bb"></a>cuda_cores_per_sm | 128 /SM | [b300.json L90](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L90-L90) |
| <a id="v-e8fb5e786ed1"></a>tensor_cores_per_sm | 4 /SM | [b300.json L91](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L91-L91) |
| <a id="v-c0200326c01a"></a>rt_cores_per_sm | 1 /SM | [b300.json L92](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L92-L92) |
| <a id="v-7027455a9b0c"></a>usage_notes | utilization = measured throughput / the peak that matches the kernel's dominant compute type. | [b300.json L102](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L102-L102) |
| <a id="v-82219f8862f2"></a>usage_notes | Values are architecture-analysis: verify against cudaDeviceProp or the vendor tool on the deployed GPU before hard-coding launch geometry. | [b300.json L103](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L103-L103) |

</details>



<details>
<summary>ATH 原授权实例与模型（25 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-c9f45ce74c5b"></a>README.md | 方法、探针或资料导航；原数字按关联探针键核。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–9, 10–22, 23–28, 29–33 | `get p:data/knowledge/README.md` |
| <a id="ath-5ba47a8f2437"></a>b300-needs-reprobe.md | 列出前代参数切换到 B300 时待重测的时钟、资源或机制，前代值不作新卡观测。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–9, 10–14, 15–21, 22–35, 36–48, 49–57, 58–68, 69–77, 78–88 | `get p:data/knowledge/b300-needs-reprobe.md` |
| <a id="ath-f9246f3eac8c"></a>cost-model-hardware-params-schema.md | 成本模型 schema 和字段定义，供参数溯源；该页不构成设备采样。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–11, 12–15, 16–18, 19–24, 25–31, 32–38, 39–49, 50–58, 59–64, 65–73, 74–84, 85–112, 113–119, 120–127, 128–133, 134–137, 138–142, 143–143, 144–145, 146–156, 157–163, 164–168, 169–178, 179–185, 186–208, 209–214 | `get p:data/knowledge/cost-model-hardware-params-schema.md` |
| <a id="ath-71c1347a6b68"></a>README.md | 原资料为数据或模型使用导航；synthetic 示例是校验工具的构造数据。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–2, 3–19, 20–31, 32–56, 57–73, 74–84, 85–87, 88–90, 91–93, 94–96, 97–99 | `get p:data/model/datasets/README.md` |
| <a id="ath-0117059e5f16"></a>pipeline_deepening_notes.md | 流水加深设计笔记；量值需回各 probe 或同机工况。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–4, 5–6, 7–12, 13–30, 31–34, 35–44, 45–51, 52–60, 61–71, 72–74, 75–86, 87–92, 93–106, 107–121, 122–128, 129–131, 132–138, 139–153, 154–162, 163–179, 180–187, 188–194, 195–200, 201–204, 205–208, 209–214, 215–219, 220–222, 223–232, 233–236, 237–243, 244–250, 251–257, 258–259, 260–273, 274–283, 284–298, 299–302 | `get p:docs/pipeline_deepening_notes.md` |
| <a id="ath-0fac0d83526f"></a>stage1_dependency_analysis.md | 工具依赖图和 SSA 分析接口，属实现/方法；不形成板卡测量。 | ATH B300 / sm_103 系列；ATH B300 / sm_103 系列 · 1–11, 12–23, 24–36, 37–63, 64–86, 87–105, 106–110, 111–120, 121–133, 134–141, 142–156, 157–170, 171–191 | `get p:docs/stage1_dependency_analysis.md` |
| <a id="ath-b77602d68484"></a>derivations.total_register_per_chip_kb | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:arch/derivations.total_register_per_chip_kb` |
| <a id="ath-d82f023d7c76"></a>droop_model.curve | 未给单标量 GHz | ATH B300 / sm_103 系列；["clock64","cudaEvent","148 CTA","NREP=8000","cc10.3"] ["clock64","cudaEvent","148 CTA","NREP=8000","cc10.3"] | `get q:arch/droop_model.curve` |
| <a id="ath-029166e4d2ec"></a>prologue.kernel_launch_us | 未给单标量 us | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:arch/prologue.kernel_launch_us` |
| <a id="ath-1b57bd236296"></a>facts._build_b300.capacity.registers.alloc_unit | 256 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Eregisters%2Ealloc_unit` |
| <a id="ath-f2836add00cb"></a>facts._build_b300.capacity.registers.total | 65536 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Eregisters%2Etotal` |
| <a id="ath-5de3d9812fe0"></a>facts._build_b300.capacity.smem.granularity_bytes | 128 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Esmem%2Egranularity_bytes` |
| <a id="ath-7454fe77069e"></a>facts._build_b300.capacity.smem.optin_max_per_block | 232448 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Esmem%2Eoptin_max_per_block` |
| <a id="ath-b83e5b624fa4"></a>facts._build_b300.capacity.smem.reserved_per_block_bytes | 1024 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Esmem%2Ereserved_per_block_bytes` |
| <a id="ath-29377475106f"></a>facts._build_b300.capacity.smem.total | 233472 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Esmem%2Etotal` |
| <a id="ath-8ec72a433c2e"></a>facts._build_b300.capacity.tmem.total | 512 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Etmem%2Etotal` |
| <a id="ath-36cb338a060e"></a>facts._build_b300.capacity.warps.max_blocks_per_sm | 32 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Ewarps%2Emax_blocks_per_sm` |
| <a id="ath-157c05d6e612"></a>facts._build_b300.capacity.warps.total | 64 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.capacity%2Ewarps%2Etotal` |
| <a id="ath-06cc62a39406"></a>facts._build_b300.memory_system.l2.partitions | 4 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.memory_system%2El2%2Epartitions` |
| <a id="ath-5b59c3fcf45c"></a>facts._build_b300.memory_system.l2.total_capacity_mb | 126.5 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.memory_system%2El2%2Etotal_capacity_mb` |
| <a id="ath-2ae8d3d58147"></a>facts._build_b300.memory_system.nvlink.total_bw_gbps_per_dir | 956.25 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.memory_system%2Envlink%2Etotal_bw_gbps_per_dir` |
| <a id="ath-b0067efbf1ba"></a>gpu.pcie.bw_gbps_per_dir | 57 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.pcie%2Ebw_gbps_per_dir` |
| <a id="ath-acdf79ba83d7"></a>gpu.pcie.gen | 5 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.pcie%2Egen` |
| <a id="ath-8e04aa128513"></a>gpu.pcie.lanes | 16 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.pcie%2Elanes` |
| <a id="ath-e5914c0d675a"></a>gpu.pcie.note | text_chars=54 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.pcie%2Enote` |

</details>



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-fc172cd522cb"></a>2 dies，208B transistors（TSMC 4NP），NV-HBI 带宽 10 TB/s；系列可达 160 SM 和 288 GB，原脚注称启用 SM 和 HBM 容量随 SKU 而异。 | 160 是架构上限。未取得单 GPU 额定 148、实际 148 所属板卡的公开映射，也未取到 GPC 启用数。 | [厂商原列](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#nvidia_gpu_chip_summary_comparison) #dual-reticle_design_one_gpu；Fig 1 脚注；#nvidia_gpu_chip_summary_comparison / 表 2 |
| <a id="v-e914ba8940a2"></a>warp 32，最多 1024 threads/block；最多 32 blocks、64 warps、2048 threads/SM；标量 FP32:FP64 吞吐比表列 64:1（脚注 2 指 Non-Tensor Core throughputs）。 | 具名 kernel 的 resident blocks、选择的线程数与 SKU 使用率仍须查询或单测。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability) #compute-capabilities-table-device-and-streaming-multiprocessor-sm-information-per-compute-capability；10.3 列 |
| <a id="v-54d79e8244bd"></a>Nsight Compute 2025.4.1 模型给 registers_per_sm=65536、reg_allocation_unit_size=256、reg_allocation_granularity=warp、warps_allocation_granularity=4。 | GB11x 是该模型的家族标签；参数源为离线模型。实际资源错误码未提供。 | `Nsight Compute 2025.4.1 / extras/python/ncu_occupancy.py` 实际调用 get_gpu_data(10,3)；模型实现见 occ_so；方法见 occup#ncu_occupancy.get_gpu_data |
| <a id="v-36a15172810d"></a>138 regs/thread，416/448 线程的模型 registers/block 分别 59904/64512，模型均分配 0 CTA。将同形状改成 128 regs 时各 1 CTA；138 regs、384 线程也是 1 CTA。 | 控制 SMEM 配置 233472 B、申请 SMEM 0 B、1 个 barrier。模型在零占用时列四种 limiter；该结果进一步支持资源门禁假设，不能还原原 launch error。 | `Nsight Compute 2025.4.1 / extras/python/_ncu_occupancy.so` 本轮 r07_a_occupancy.py / 原字段复核（6 条）；occup#ncu_occupancy.OccupancyCalculator.get_resource_utilization |
| <a id="v-90cbd07dd912"></a>每 warp 的寄存器按 256 向上取整。138×32=4416，实际每 warp 算 4608。416/448 线程给 13/14 warp，分配记账分别 59904/64512；硬件准入检查对 warp 数按 4 个子分区向上取整，两者各算 16×4608=73728&gt;65536。该分支会把 CTA 上限置零。 | 这是明确可复算的失败条件。原运行的属性、CUDA 错误码和实测 launch 未重取，仍需证实触发了这一分支。 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_cudart/linux-x86_64/cuda_cudart-linux-x86_64-13.1.80-archive.tar.xz) include/cuda_occupancy.h:675–732、1523–1546；cudaOccMaxBlocksPerSMRegsLimit |



<a id="gpu-gates"></a>

### 采集环境和同机干扰



<details>
<summary>测量工况（32 组）</summary>

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-5d32820c38c7"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/036bfb51` |
| <a id="v-c6f8c5c9e2c9"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/08924f95` |
| <a id="v-783d95fc6ed3"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/0b120721` |
| <a id="v-30d88776810f"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/0d5bbccf` |
| <a id="v-ded4d9e8a42f"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/0edc50ba` |
| <a id="v-1bfde14b0c69"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/1121bcba` |
| <a id="v-5ffcd88f4aa9"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/12b77489` |
| <a id="v-b099c9abc5cf"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/13a41f7e` |
| <a id="v-662ed432f85f"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/168f23f3` |
| <a id="v-aea2b65bf6cc"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/1823fa6f` |
| <a id="v-ad313ed4932c"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/18c221e9` |
| <a id="v-752219dba409"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/19abba14` |
| <a id="v-b9b2f2b9c924"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/19f56007` |
| <a id="v-5e9123231705"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/1a342fbe` |
| <a id="v-9463e40f2775"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/1e124474` |
| <a id="v-7cb19abcb02f"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/23dcd2ce` |
| <a id="v-0776339c8a37"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/251d59c4` |
| <a id="v-f82a7cdb3421"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=False。只判断本次采集环境。 | environment_gate=idx=2，clean=False | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/28732149` |
| <a id="v-bb16df318933"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/28d2b6cd` |
| <a id="v-cbea03b9dcd5"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/2a09abb4` |
| <a id="v-6ce8248af2bd"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/2a7ce1c1` |
| <a id="v-81d726df6bcf"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/333c55e5` |
| <a id="v-c9f6d2a4d959"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/4e172681` |
| <a id="v-2e77173618b3"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/62a407d0` |
| <a id="v-d5fd763d930a"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/a60e6d20` |
| <a id="v-6dc77d0c7821"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/a923aa6f` |
| <a id="v-f0c93c13754e"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/ac80a674` |
| <a id="v-61cd1d17dcbf"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/be556de7` |
| <a id="v-834d8b2a9615"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/bfa6969c` |
| <a id="v-363aa67f57fa"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/dbc559fc` |
| <a id="v-38234fab3046"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/e940e0e5` |
| <a id="v-5f643b50747d"></a>async_occupancy_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=True。只判断本次采集环境。 | environment_gate=idx=2，clean=True | 源格只有状态、执行旁证或探针返回量 | `get c:async_occupancy_gpu_log/f6c408dc` |

</details>



<details>
<summary>测量工况（12 组）</summary>

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-13845b0c58b4"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=transition，verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/1f52b868` |
| <a id="v-57b8504046c7"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | event=transition；verdict=CLEAN；note=他人进程退出 | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/7a461484` |
| <a id="v-98392fd5217a"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=gate，verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/7a63cd03` |
| <a id="v-1d69e625f34f"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | event=transition；verdict=CLEAN | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/7b1c2dc5` |
| <a id="v-2c6389b2eca5"></a>sched256k+carveout<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | event=gate_abort；probe=sched256k+carveout；verdict=PRE-BUSY；action=aborted | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/7b581c21` |
| <a id="v-0d2dfad0cd8c"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=session_start，verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/8489107f` |
| <a id="v-b526a43019e3"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=gate，verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/88738bb8` |
| <a id="v-cc8053b6543f"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=run，verdict=KEEP | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/9ba3be69` |
| <a id="v-8c25f16238f9"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | event=transition；verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/e4c03af7` |
| <a id="v-0232345ec210"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=run，verdict=DISCARD | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/e9938924` |
| <a id="v-42925e9433b5"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | environment_gate=event=transition，verdict=BUSY | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/ec0d260b` |
| <a id="v-7a8d72ff4340"></a>sched5_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | event=transition；verdict=CLEAN | 源格只有状态、执行旁证或探针返回量 | `get c:sched5_gpu_log/f35b7f20` |

</details>



<details>
<summary>测量工况（10 组）</summary>

| 原操作、窗口与状态 | 操作数、并发及工作集 | 所测量与读数 | 授权查询 |
| --- | --- | --- | --- |
| <a id="v-6bf76f5881d2"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=duty060，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/0de603c1` |
| <a id="v-403ab541e502"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=duty015，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/114d7f95` |
| <a id="v-881ab2d6fbb9"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=fma_pure，contaminated=False，n_gate_polls=4 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/737a3091` |
| <a id="v-d55bdd6b17db"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=mem_pure，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/79650fa7` |
| <a id="v-fd4644c5e864"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=duty090，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/a38de922` |
| <a id="v-c245025f9596"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=mma_pure，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/a79b4270` |
| <a id="v-b38c0e8b592e"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=mma_pure，contaminated=False，n_gate_polls=37 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/d4524bdc` |
| <a id="v-59257c3aa7ff"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=duty030，contaminated=False，n_gate_polls=8 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/d4dbecb0` |
| <a id="v-4629e972961d"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=False；environment_gate=cfg=fma_pure，contaminated=False，n_gate_polls=15 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/e8a51f78` |
| <a id="v-674e92ab0a06"></a>steady_thermal_gpu_log<br>源格未单列计时窗；环境门禁日志，仅回引；采集 clean=原格未给。只判断本次采集环境。 | contaminated=True；environment_gate=cfg=mma_pure，contaminated=True，n_gate_polls=37 | 源格只有状态、执行旁证或探针返回量 | `get c:steady_thermal_gpu_log/ec013d33` |

</details>



<a id="details-identity"></a>

### 芯片与实例身份 · [正文](#identity)


<a id="reading-sku-names"></a>

NVIDIA 的 MIG 620 将 B300 列为 GB110、CC 10.3。CUDA 产品表中的 B300 和 GB300 都列在 10.3。HGX、DGX 表示系统，SXM6 AC 是具体产品行。L20D 用作本任务历史检索名。 字段分存产品、原设备名、CC、编译目标和系统。8 卡 HGX 与 NVL72 在规格表有不同的列。

<a id="reading-sku-case"></a>

原案 NCU 五次均报 NVIDIA L20D、CC 10.3。对同驱动及参考驱动的公开支持表作就地核验，公开产品行不足以确定原板的 OEM SKU。 受众限原授权范围。实际报告缺部署方的 OEM 对照；公开 Moral 实例三项均匹配 SXM6 AC。

<a id="result-sku"></a>

GB110；3182/10DE/20E6 是一个 SXM6 AC 支持项 按产品列和 PCI Device/Subsystem Vendor/Subsystem Device。发布支持表。产品身份主行；查具体部署需该部署同批标识

[一次部署的原设备字段](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/b300-mxfp4-gemm.md#launch) · [同一公开设备回显](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#one-launch)


**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-ab7c6908170d"></a>chip_scale.cuda_core_count | 18944 measured | — | `get q:arch/chip_scale.cuda_core_count` |
| <a id="v-cbe44b254157"></a>chip_scale.gpc_count | 8 measured | [B300] | `get q:arch/chip_scale.gpc_count` |
| <a id="v-db8cdaaea958"></a>chip_scale.sm_count | 148 SM measured | — | `get q:arch/chip_scale.sm_count` |
| <a id="v-d9251b8b5905"></a>chip_scale.tdp_w | 1100 measured | [B300] | `get q:arch/chip_scale.tdp_w` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-decdd94ca419"></a>facts._build_b300.chip_scale.gpc_count | 8 unknown；代码/跨架构表 | — | `get q:code/facts._build_b300.chip_scale%2Egpc_count` |
| <a id="v-5c87def553f8"></a>facts._build_b300.chip_scale.sm_count | 148 unknown；代码/跨架构表 | — | `get q:code/facts._build_b300.chip_scale%2Esm_count` |



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-f159475a6a0a"></a>B300 | Form Factor | Value = SXM (revision depends on the deployed HGX/DGX platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications · [hardware_specs_b300.md L42](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L42) |
| <a id="v-ecdf9d061bb0"></a>B300 | Compute Capability | B300 (GB300 / sm_103) = 10.3 (sm_103) | B300 vs B200 Key Differences · [hardware_specs_b300.md L81](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L81) |
| <a id="v-264d58fe1f76"></a>Blackwell Ultra / SM103 | Compute Capability | Value = 10.3 (sm_103) | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Blackwell Ultra data center / inference-optimized · [hardware_specs_b300.md L95](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L95) |



**历史记录的架构与指令适用范围**

| 具名对象 | 原声明的供应商、架构或产品 | 适用键与约束 | 来源 |
| --- | --- | --- | --- |
| <a id="v-e4536ff34302"></a>`b300` | nvidia / blackwell-ultra / b300 / sm_103 / 10.3 | — | [b300.json L7](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L7-L7) |



**原厂产品支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-34dde89de85d"></a>B300 / Blackwell / GB110 | Compute Capability 10.3；Memory Size 288GB；最多 7 个 MIG 实例。 GB；实例数；CC | B300 / Blackwell / GB110；原厂产品支持表；#supported-gpus；表 Product=B300 | [厂商原列](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-gpus.html#supported-gpus) |
| <a id="v-317ec5fd7955"></a>NVIDIA B300；NVIDIA GB300 | 两个产品均被列在 10.3。 CC | NVIDIA B300；NVIDIA GB300；原厂产品支持表；#ieiyg5；Data Center / 10.3 / NVIDIA B300 | [厂商原列](https://developer.nvidia.com/cuda/gpus#ieiyg5) |



**原厂驱动支持表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-46c35272c867"></a>NVIDIA B300 SXM6 AC | 3182 / 10DE / 20E6 分别是十六进制 Device、Subsystem Vendor、Subsystem Device ID。 十六进制 ID | NVIDIA B300 SXM6 AC；原厂驱动支持表；#devid3182_10DE_20E6；Appendix A / Device PCI ID 脚注 | [厂商原列](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/supportedchips.html#devid3182_10DE_20E6) |



**跨源标识匹配**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-06dc85c81bd4"></a>PCI 产品三元组 | 3182 / 10DE / 20E6 hex；Device / Subsystem Vendor / Subsystem Device | NVIDIA B300 SXM6 AC；ext_device_id 12674=0x3182；830607582=0x318210de；551948510=0x20e610de。按高低 16 位复算。 | `34 个报告同场，Linux 580.95.05 Appendix A 同产品行` |



**既有报告的非识别性字段比较**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-e95cf60cc0e9"></a>三个 PCI 字段与 H03 的一致性 | 原案 NCU 五次均报 NVIDIA L20D、CC 10.3。对同驱动及参考驱动的公开支持表作就地核验，公开产品行不足以确定原板的 OEM SKU。 原受众的三态见 内部附注仅供原授权受众。私有 packed device 与子系统组合命中公开 NVIDIA L20 行，ext device 单字段命中 B300 SXM6 AC，ext 加原子系统无完整匹配。缺同窗板卡 SKU、驱动枚举语义及部署方对照。Moral 三字段另有完整 SXM6 AC 匹配。 | NVIDIA L20D；原案例五次 capture；PCI 产品映射仅回授权原包核对 | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/0.csv:4,5,6–10` |



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-adf50cf7b7e1"></a>facts._build_b300.chip_scale.gpc_count | 8 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.chip_scale%2Egpc_count` |
| <a id="ath-f7d9c7919c8a"></a>facts._build_b300.chip_scale.sm_count | 148 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:code/facts._build_b300.chip_scale%2Esm_count` |



<details>
<summary>原件的适用条件（10 组）</summary>

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-66d7563b6363"></a>两个产品均被列在 10.3。 | 只凭 major/minor 无法分辨这两个产品。 | [厂商原列](https://developer.nvidia.com/cuda/gpus#ieiyg5) #ieiyg5；Data Center / 10.3 / NVIDIA B300 |
| <a id="v-39159583ac05"></a>Compute Capability 10.3；Memory Size 288GB；最多 7 个 MIG 实例。 | 该命名不含 L20D；公开表没有把案件设备字符串绑定到 PCI SKU。 | [厂商原列](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-gpus.html#supported-gpus) #supported-gpus；表 Product=B300 |
| <a id="v-a31f958ac7cf"></a>3182 / 10DE / 20E6 分别是十六进制 Device、Subsystem Vendor、Subsystem Device ID。 | 单行识别该 subsystem；不能把 CUDA PCI 总线设备位址当作这组三 ID。 | [厂商原列](https://download.nvidia.com/XFree86/Linux-x86_64/580.95.05/README/supportedchips.html#devid3182_10DE_20E6) #devid3182_10DE_20E6；Appendix A / Device PCI ID 脚注 |
| <a id="v-6e5dcd4c02ee"></a>name NVIDIA B300 SXM6 AC text | 同一采集指纹；2026-10-21；build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 &#124; 独立 SKU 条件；不将 NVIDIA L20D 映射到此 SKU | [发布者原件](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) runs/study-20261021T202311Z/gemm-profile-hot/metadata.json gpu.name |
| <a id="v-39e4f7a4f67e"></a>power_limit 1100.00 W | 同一采集指纹；2026-10-21；build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 &#124; 独立 SKU 条件；不将 NVIDIA L20D 映射到此 SKU | [发布者原件](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) runs/study-20261021T202311Z/gemm-profile-hot/metadata.json gpu.power_limit |
| <a id="v-13a629300e69"></a>driver_version 610.43.02 version | 同一采集指纹；2026-10-21；build nvcc 13.1.80，环境和 session 的 CUDA 各自引用 &#124; 独立 SKU 条件；不将 NVIDIA L20D 映射到此 SKU | [发布者原件](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) runs/study-20261021T202311Z/gemm-profile-hot/metadata.json gpu.driver_version |
| <a id="v-cdbcb0768e89"></a>sm_count 148 SM | 2×SXM6 AC, 2026-10-12T22:50:21Z; driver 610.57.04, CUDA 12.9; root fields; gemm_shapes has a different driver &#124; 独立软件可见配置；同名 148 SM H1/H2 按各自设备 | [发布者原件](https://github.com/gpu004/napkin-math-gpu/tree/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7) $.sm_count |
| <a id="v-6a82f734ec61"></a>memory_bytes 287416123392 byte | 2×SXM6 AC, 2026-10-12T22:50:21Z; driver 610.57.04, CUDA 12.9; root fields; gemm_shapes has a different driver &#124; 独立软件可见配置；同名 148 SM H1/H2 按各自设备 | [发布者原件](https://github.com/gpu004/napkin-math-gpu/tree/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7) $.memory_bytes |
| <a id="v-3b70041992c3"></a>compute_capability 10.3 CC | 2×SXM6 AC, 2026-10-12T22:50:21Z; driver 610.57.04, CUDA 12.9; root fields; gemm_shapes has a different driver &#124; 独立软件可见配置；同名 148 SM H1/H2 按各自设备 | [发布者原件](https://github.com/gpu004/napkin-math-gpu/tree/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7) $.compute_capability |
| <a id="v-4a8f9dea98e6"></a>device_name NVIDIA B300 SXM6 AC text | 2×SXM6 AC, 2026-10-12T22:50:21Z; driver 610.57.04, CUDA 12.9; root fields; gemm_shapes has a different driver &#124; 独立软件可见配置；同名 148 SM H1/H2 按各自设备 | [发布者原件](https://github.com/gpu004/napkin-math-gpu/tree/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7) $.device_name |

</details>




### 拷贝方向和 CE 启动开销：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-copy-engine-d2d-bandwidth-gbps"></a>d2d bandwidth gbps · <a id="v-9d95898be588"></a>gpu.copy_engine.d2d_bandwidth_gbps | 3286 GB/s measured | — | `get q:l2/gpu.copy_engine.d2d_bandwidth_gbps` |
| <a id="instance-copy-engine-d2h-bandwidth-gbps"></a>d2h bandwidth gbps · <a id="v-264a652e32f2"></a>gpu.copy_engine.d2h_bandwidth_gbps | 57.4 GB/s measured | — | `get q:l2/gpu.copy_engine.d2h_bandwidth_gbps` |
| <a id="instance-copy-engine-h2d-bandwidth-gbps"></a>h2d bandwidth gbps · <a id="v-ceca6de39bb5"></a>gpu.copy_engine.h2d_bandwidth_gbps | 55.8 GB/s measured | dimensions=[64GB] | `get q:l2/gpu.copy_engine.h2d_bandwidth_gbps` |
| <a id="instance-copy-engine-host-interconnect"></a>host interconnect · <a id="v-2fa5e853785d"></a>gpu.copy_engine.host_interconnect | PCIe5 x16 measured | dimensions=[56GB, 450GB] | `get q:l2/gpu.copy_engine.host_interconnect` |
| <a id="instance-copy-engine-tau-memcpy-h2d-pinned-us"></a>tau memcpy h2d pinned us · <a id="v-0d527de2a669"></a>gpu.copy_engine.tau_memcpy_h2d_pinned_us | 10.33 µs measured | dimensions=[64B, 1KB] | `get q:l2/gpu.copy_engine.tau_memcpy_h2d_pinned_us` |
| <a id="instance-copy-engine-tau-memcpy-us"></a>tau memcpy us · <a id="v-c6c9a122d531"></a>gpu.copy_engine.tau_memcpy_us | 2.93 µs measured | dimensions=[1MB] | `get q:l2/gpu.copy_engine.tau_memcpy_us` |
| <a id="instance-copy-engine-tau-sync-us"></a>tau sync us · <a id="v-8f1ad9cf94a1"></a>gpu.copy_engine.tau_sync_us | 1.5 µs measured | — | `get q:l2/gpu.copy_engine.tau_sync_us` |


### GPC 放置和 cluster 上限：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-gpc-cluster-gang-scheduled"></a>cluster gang scheduled · <a id="v-bfad04879d72"></a>gpu.gpc.cluster_gang_scheduled | true measured | [16 CTA] | `get q:l2/gpu.gpc.cluster_gang_scheduled` |
| <a id="instance-gpc-count-per-gpu"></a>count per gpu · <a id="v-98f4d61d717c"></a>gpu.gpc.count_per_gpu | 8 measured | [B300] | `get q:l2/gpu.gpc.count_per_gpu` |
| <a id="instance-gpc-is-cluster-scope-boundary"></a>is cluster scope boundary · <a id="v-4309b896b609"></a>gpu.gpc.is_cluster_scope_boundary | true measured | — | `get q:l2/gpu.gpc.is_cluster_scope_boundary` |
| <a id="instance-gpc-max-cluster-size"></a>max cluster size · <a id="v-5c69fded767e"></a>gpu.gpc.max_cluster_size | 16 measured | [B300] | `get q:l2/gpu.gpc.max_cluster_size` |
| <a id="instance-gpc-max-cluster-size-portable"></a>max cluster size portable · <a id="v-970cfc5dbd0c"></a>gpu.gpc.max_cluster_size_portable | 8 measured | — | `get q:l2/gpu.gpc.max_cluster_size_portable` |
| <a id="instance-gpc-sm-per-gpc-distribution"></a>sm per gpc distribution · <a id="v-bea57dee16a6"></a>gpu.gpc.sm_per_gpc_distribution | [16, 18, 18, 18, 18, 20, 20, 20] measured | [B300] | `get q:l2/gpu.gpc.sm_per_gpc_distribution` |

<a id="instance-gpc-tpc"></a>

### 实例 / gpc tpc



<details>
<summary>参数选择（163 组）</summary>

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-62cf719ad705"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.compute_ceiling_2sm_51pct_REFUTED | true measured | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Ecompute_ceiling_2sm_51pct_REFUTED` |
| <a id="v-229a8fc7e759"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.compute_ceiling_2sm_vs_1sm_ratio | 无单标量；unknown | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Ecompute_ceiling_2sm_vs_1sm_ratio` |
| <a id="v-a573f706cf9a"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.h007_net_gemm_speedup_verdict | "CONFIRMED" measured | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Eh007_net_gemm_speedup_verdict` |
| <a id="v-ce134c205d7f"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.measured_speedup_b300 | 1.18 measured | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Emeasured_speedup_b300` |
| <a id="v-8ffb3ac1e8e9"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.supported | true reference-derived | [b300] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Esupported` |
| <a id="v-acf87fc08f85"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_l2read_ratio_2sm_over_1sm | 0.78 measured | [NCU] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_l2read_ratio_2sm_over_1sm` |
| <a id="v-242cafcfd00e"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_reduction_factor_square | 1.33 reference-derived | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_reduction_factor_square` |
| <a id="v-d925207362e0"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_sharing_mechanism_real | true measured | [NCU] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_sharing_mechanism_real` |
| <a id="v-a542f09a74d7"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.two_sm_atom_layout | 该两 SM atom 对 A 的 M 和 B 的 N 各分半；两侧都持有本侧 C 的全 N，C 采用 tmem_frg_2sm。与按 N 剥半的其他 kernel 配置分列。 reference-derived | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etwo_sm_atom_layout` |
| <a id="v-40363633e04f"></a>gpu.gpc.tpc.intra_tpc_network.operand_share_bw_bytes_per_cycle | 11 measured | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.operand_share_bw_bytes_per_cycle` |
| <a id="v-db822d1baf1b"></a>gpu.gpc.tpc.intra_tpc_network.operand_share_latency_cycles | 223 measured | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.operand_share_latency_cycles` |
| <a id="v-6f21ad477bc1"></a>gpu.gpc.tpc.intra_tpc_network.protocol | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.intra_tpc_network.protocol` |
| <a id="v-4efb4644a9b6"></a>gpu.gpc.tpc.sm.collector_buffer.capacity | 无单标量；blocked | [SASS] | `get q:l2/gpu.gpc.tpc.sm.collector_buffer.capacity` |
| <a id="v-38679268d5e0"></a>gpu.gpc.tpc.sm.collector_buffer.present | true reference-derived | [SASS] | `get q:l2/gpu.gpc.tpc.sm.collector_buffer.present` |
| <a id="v-f075d6e4f387"></a>gpu.gpc.tpc.sm.collector_buffer.role | 作者把 collector 描述为缓冲 MMA 源操作数的结构。是否提高吞吐应查 M077–M084 及带 B 复用的具体探针。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.collector_buffer.role` |
| <a id="v-6921d4901bda"></a>gpu.gpc.tpc.sm.decompression_engine.highest_throughput_format | "ans" unknown | — | `get q:l2/gpu.gpc.tpc.sm.decompression_engine.highest_throughput_format` |
| <a id="v-9bdcae874ffc"></a>gpu.gpc.tpc.sm.decompression_engine.highest_throughput_gbps | 747 measured | — | `get q:l2/gpu.gpc.tpc.sm.decompression_engine.highest_throughput_gbps` |
| <a id="v-2704aaada98c"></a>gpu.gpc.tpc.sm.decompression_engine.lowest_latency_format_100mb_ms | 0.187 measured | — | `get q:l2/gpu.gpc.tpc.sm.decompression_engine.lowest_latency_format_100mb_ms` |
| <a id="v-e841dbe08f99"></a>gpu.gpc.tpc.sm.decompression_engine.output_bandwidth_bound | true reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.decompression_engine.output_bandwidth_bound` |
| <a id="v-afc7aed95f91"></a>gpu.gpc.tpc.sm.decompression_engine.supported_formats | [lz4, snappy, zstd, gzip, cascaded, bitcomp, ans, deflate, gdeflate] measured | — | `get q:l2/gpu.gpc.tpc.sm.decompression_engine.supported_formats` |
| <a id="v-599c35fabd03"></a>gpu.gpc.tpc.sm.fence_proxy.alias_cycles | 2515 measured | — | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Ealias_cycles` |
| <a id="v-13a2e2ca061f"></a>gpu.gpc.tpc.sm.fence_proxy.async_cycles | 168 measured | — | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Easync_cycles` |
| <a id="v-954473c5af4f"></a>gpu.gpc.tpc.sm.fence_proxy.tcgen05_fence_cycles | 21 measured | — | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Etcgen05_fence_cycles` |
| <a id="v-5d4d3a15ef97"></a>gpu.gpc.tpc.sm.l1_texture_cache.capacity_kb | 256 measured | — | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Ecapacity_kb` |
| <a id="v-edbbf3c77eb1"></a>gpu.gpc.tpc.sm.l1_texture_cache.latency_cycles | 38 measured | — | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Elatency_cycles` |
| <a id="v-61932c0d378f"></a>gpu.gpc.tpc.sm.l1_texture_cache.note | 这条组件记录把 L1 数据/纹理缓存与共享存储放在同一 256 KB 池中。可用 L1 的阶梯和实测转折另见 carveout 曲线。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Enote` |
| <a id="v-0fee5a31c05e"></a>gpu.gpc.tpc.sm.max_resident_warps_per_sm | 64 measured | — | `get q:l2/gpu.gpc.tpc.sm.max_resident_warps_per_sm` |
| <a id="v-a6775c9f53b4"></a>gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode.available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode%2Eavailable` |
| <a id="v-d224e1ff3139"></a>gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode.block_barrier_cycles_by_nthreads | n1024=299，n128=110，n256=136，n32=101，n512=187，n64=101 measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode%2Eblock_barrier_cycles_by_nthreads` |
| <a id="v-2ddf49f4dc9a"></a>gpu.gpc.tpc.sm.mbarrier_hw.commit_latency_cycles | 56 measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.commit_latency_cycles` |
| <a id="v-fc8ed1fe6da0"></a>gpu.gpc.tpc.sm.mbarrier_hw.mbar_arrive_wait_roundtrip_cycles | 56 measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.mbar_arrive_wait_roundtrip_cycles` |
| <a id="v-2e1e7fb20267"></a>gpu.gpc.tpc.sm.mbarrier_hw.mbar_latency_cycles | 26 measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.mbar_latency_cycles` |
| <a id="v-e50c503062f1"></a>gpu.gpc.tpc.sm.mbarrier_hw.modes | [arrive_count, transaction_count, phase_parity] unknown | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.modes` |
| <a id="v-6df1e00005da"></a>gpu.gpc.tpc.sm.mbarrier_hw.tcgen05_fence_latency_cycles | 21 measured | — | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.tcgen05_fence_latency_cycles` |
| <a id="v-ec840716547f"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.available | true measured | [2 CTA] | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Eavailable` |
| <a id="v-00a08f8e09f7"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.bandwidth_gbps | 42 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Ebandwidth_gbps` |
| <a id="v-d334a6821c0f"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.issue_latency_cycles | 48 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Eissue_latency_cycles` |
| <a id="v-8aed862e7deb"></a>gpu.gpc.tpc.sm.smem.bank_stride_bytes | 4 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.bank_stride_bytes` |
| <a id="v-c932c7d8be45"></a>gpu.gpc.tpc.sm.smem.banks | 32 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.banks` |
| <a id="v-674e4cf6368e"></a>gpu.gpc.tpc.sm.smem.capacity_kb_per_sm | 256 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.capacity_kb_per_sm` |
| <a id="v-d7921b79eb0e"></a>gpu.gpc.tpc.sm.smem.encoding.LBO | "主维步长" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2ELBO` |
| <a id="v-9108cf1cb3c1"></a>gpu.gpc.tpc.sm.smem.encoding.SBO | "次维步长" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2ESBO` |
| <a id="v-697b2e5244a2"></a>gpu.gpc.tpc.sm.smem.encoding.base | "SMEM 基址（编码后的）" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Ebase` |
| <a id="v-71f21bd2b2ab"></a>gpu.gpc.tpc.sm.smem.encoding.swizzle | 列出的 swizzle 选择为无、32 B、64 B、128 B。能否用于具体张量与布局需查描述符和对应操作的合同。 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Eswizzle` |
| <a id="v-c0dccd7b1b6d"></a>gpu.gpc.tpc.sm.smem.encoding.version | "descriptor 版本" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Eversion` |
| <a id="v-cc01fc02ae99"></a>gpu.gpc.tpc.sm.smem.l1_latency_cycles | 29 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.l1_latency_cycles` |
| <a id="v-8a1ea4517512"></a>gpu.gpc.tpc.sm.smem.smem_read_bw_bytes_per_cycle_per_sm | 90.7 measured | — | `get q:l2/gpu.gpc.tpc.sm.smem.smem_read_bw_bytes_per_cycle_per_sm` |
| <a id="v-13d0718d2b48"></a>gpu.gpc.tpc.sm.smem.static_default_kb | 48 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.smem.static_default_kb` |
| <a id="v-909cd1e7746e"></a>gpu.gpc.tpc.sm.subpartition.fp32_pipe.ffma_per_cycle_per_sm_achieved | 87.28 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp32_pipe.ffma_per_cycle_per_sm_achieved` |
| <a id="v-043450922655"></a>gpu.gpc.tpc.sm.subpartition.fp32_pipe.lanes_per_sm | 128 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp32_pipe.lanes_per_sm` |
| <a id="v-7801000d4c11"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.count | 2 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Ecount` |
| <a id="v-7f0b56fb476a"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.note | 向量 FP64 管线运行 DFMA，Tensor Core 的 DMMA 是另一条路径。吞吐与 FLOP 分母沿各自探针。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Enote` |
| <a id="v-2f14d0e89967"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.ops | [fp64 add/mul/fma (CUDA core)] unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Eops` |
| <a id="v-10ad8c99f0c7"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.throughput_per_cycle | 1.68 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Ethroughput_per_cycle` |
| <a id="v-4c313d55fb43"></a>gpu.gpc.tpc.sm.subpartition.ibuffer.depth_instructions | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ibuffer.depth_instructions` |
| <a id="v-4044f9237278"></a>gpu.gpc.tpc.sm.subpartition.ibuffer.per_warp | true reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ibuffer.per_warp` |
| <a id="v-b9f09b134ece"></a>gpu.gpc.tpc.sm.subpartition.int_pipe.imad_per_cycle_per_sm_achieved | 63.18 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.int_pipe.imad_per_cycle_per_sm_achieved` |
| <a id="v-51f204792048"></a>gpu.gpc.tpc.sm.subpartition.int_pipe.int32_units_per_sm | 64 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.int_pipe.int32_units_per_sm` |
| <a id="v-1c38280e0707"></a>gpu.gpc.tpc.sm.subpartition.int_pipe.note | 早期组件表用 64 对 128 lane 描述 INT/FP32 发射关系。B300 指令实测在 gap_spec_v2 的 U-1 把 IMAD 归入 fmaheavy；不要把该旧描述推广至全部整数 opcode。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.int_pipe.note` |
| <a id="v-da715dc3e341"></a>gpu.gpc.tpc.sm.subpartition.l0i_cache.capacity_kb_effective | 32 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.l0i_cache.capacity_kb_effective` |
| <a id="v-d1fcb39e4111"></a>gpu.gpc.tpc.sm.subpartition.l0i_cache.icache_miss_penalty_ratio | 2.1 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.l0i_cache.icache_miss_penalty_ratio` |
| <a id="v-0ecbd97547fb"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.capacity_kb | 2 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Ecapacity_kb` |
| <a id="v-2dc3736eff05"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.latency_cycles | 34 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Elatency_cycles` |
| <a id="v-a1afa78d8889"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.note | "L0/L1 常量 cache(L0C)，per-subpartition" unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Enote` |
| <a id="v-3c9e0e94398f"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.contended_throughput_gatomics_s | 1.57 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Econtended_throughput_gatomics_s` |
| <a id="v-00a1dfcab0a3"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.contention_penalty_x | 485 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Econtention_penalty_x` |
| <a id="v-709176778d03"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.global_atomicadd_serial_latency_cycles | 791 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_atomicadd_serial_latency_cycles` |
| <a id="v-e0bc8e6c3813"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.global_curve_gatomics_per_s_by_contention | C1=912，C1024=35，C128=256，C16=574，C2=853，C256=140，C32=517，C4=735，C4096=14，C512=69，C64=461，C8=601，Call=1.48 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_curve_gatomics_per_s_by_contention` |
| <a id="v-ac2432747465"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.independent_throughput_gatomics_s | 759.5 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eindependent_throughput_gatomics_s` |
| <a id="v-f6c12ed988ff"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.shared_atomic_gatomics_per_s | 9200 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eshared_atomic_gatomics_per_s` |
| <a id="v-3380163e8425"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.coalesced_stride1_gbps | 2334 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ecoalesced_stride1_gbps` |
| <a id="v-c826ce470245"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.stride32_efficiency | 0.088 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Estride32_efficiency` |
| <a id="v-199eb6b9ea5e"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s1 | 2334 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-804010b21d61"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s16 | 411 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-0f861f5c960d"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s2 | 1583 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-da5a5317fbe6"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s32 | 206 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-11a950007a9a"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s4 | 1313 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-49829349a311"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps · /value/s8 | 805 GB/s measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="v-b9cd6161643d"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.cp_async_available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.cp_async_available` |
| <a id="v-ea620c263bca"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.cp_async_commit_wait_roundtrip_cycles | 54.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.cp_async_commit_wait_roundtrip_cycles` |
| <a id="v-741ed4f933c6"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.l1_read_bw_lower_bound_bytes_per_cyc_per_sm | 745 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.l1_read_bw_lower_bound_bytes_per_cyc_per_sm` |
| <a id="v-e088cd9ac4cb"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.ldmatrix_available | true measured | [m8n8] | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.ldmatrix_available` |
| <a id="v-0c0502c4d42c"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.ldmatrix_x4_latency_cycles | 37.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.ldmatrix_x4_latency_cycles` |
| <a id="v-ffb623a06a6d"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.lsu_request_throughput_req_per_cyc_per_sm | 45 measured | [16 warp] | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.lsu_request_throughput_req_per_cyc_per_sm` |
| <a id="v-a51ff650243d"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.lsu_throughput_req_per_cycle_per_sm_prior_achieved | 18.2 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.lsu_throughput_req_per_cycle_per_sm_prior_achieved` |
| <a id="v-37f7bca31327"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.smem_ld_throughput_bytes_per_cycle_per_sm | 90.7 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.smem_ld_throughput_bytes_per_cycle_per_sm` |
| <a id="v-c7d9c7c7c2d0"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.stmatrix_available | true measured | [m8n8, ptxas] | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.stmatrix_available` |
| <a id="v-41028fa9169d"></a>gpu.gpc.tpc.sm.subpartition.register_file.banks | 无单标量；blocked | [SASS] | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.banks` |
| <a id="v-5dfa15dbc9f1"></a>gpu.gpc.tpc.sm.subpartition.register_file.ffma_readport_penalty | false measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.ffma_readport_penalty` |
| <a id="v-92f37451e445"></a>gpu.gpc.tpc.sm.subpartition.register_file.read_ports_per_bank | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.read_ports_per_bank` |
| <a id="v-5fb5a9fbb2cf"></a>gpu.gpc.tpc.sm.subpartition.register_file.regs_per_sm | 65536 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.regs_per_sm` |
| <a id="v-6ea24b2aadbb"></a>gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg.available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg%2Eavailable` |
| <a id="v-ba3c78168a44"></a>gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg.dec_inc_pair_cycles | 104 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg%2Edec_inc_pair_cycles` |
| <a id="v-ac7c403a1f85"></a>gpu.gpc.tpc.sm.subpartition.register_file.size_per_sm_kb | 256 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.size_per_sm_kb` |
| <a id="v-4280935f450c"></a>gpu.gpc.tpc.sm.subpartition.register_file.write_ports_per_bank | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.write_ports_per_bank` |
| <a id="v-313cc7565ccb"></a>gpu.gpc.tpc.sm.subpartition.rf_cache.capacity | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.rf_cache.capacity` |
| <a id="v-e323487b0410"></a>gpu.gpc.tpc.sm.subpartition.rf_cache.present | true measured | [SASS] | `get q:l2/gpu.gpc.tpc.sm.subpartition.rf_cache.present` |
| <a id="v-b01e2efbaa8c"></a>gpu.gpc.tpc.sm.subpartition.rf_cache.role | 操作数复用缓存是解释 RF 读取及 bank 冲突的模型。该组件页对 B300 实物是否存在仍标需复测。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.rf_cache.role` |
| <a id="v-994113f746e9"></a>gpu.gpc.tpc.sm.subpartition.sfu.ops | [rcp, rsqrt, sin, cos, ex2, lg2] unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.sfu%2Eops` |
| <a id="v-3d6e8fd60104"></a>gpu.gpc.tpc.sm.subpartition.shfl_sync.available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Eavailable` |
| <a id="v-4eb24cf5f867"></a>gpu.gpc.tpc.sm.subpartition.shfl_sync.bfly_dep_chain_latency_cycles | 26.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Ebfly_dep_chain_latency_cycles` |
| <a id="v-0a41236d5f28"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.covers_all_prior_uncommitted_mma | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Ecovers_all_prior_uncommitted_mma` |
| <a id="v-862f05f462c3"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.queue_depth_limit_upto_n32 | false measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Equeue_depth_limit_upto_n32` |
| <a id="v-23304c2314d4"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.single_commit_fixed_overhead_cycles | 342 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Esingle_commit_fixed_overhead_cycles` |
| <a id="v-27054724d448"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.IMMA | "整数 MMA" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2EIMMA` |
| <a id="v-911827f55afb"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.OMMA | "8-bit（octal）" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2EOMMA` |
| <a id="v-36754974ab41"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.m_dim_/_n_dim | "MMA tile 的 M、N 维" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2Em_dim_%2F_n_dim` |
| <a id="v-3264691ccd77"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sp_ampere_sparse_2of4.available | true measured | [m16n8k32] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sp_ampere_sparse_2of4%2Eavailable` |
| <a id="v-9a80fb366668"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sp_ampere_sparse_2of4.effective_speedup_vs_dense | 1.87 measured | [m16n8k16, m16n8k32] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sp_ampere_sparse_2of4%2Eeffective_speedup_vs_dense` |
| <a id="v-eaa071f7e04f"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sync_volta_warp_mma.available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sync_volta_warp_mma%2Eavailable` |
| <a id="v-6f9bb6abfcbb"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sync_volta_warp_mma.cyc_per_mma_m16n8k16_bf16 | 11.25 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sync_volta_warp_mma%2Ecyc_per_mma_m16n8k16_bf16` |
| <a id="v-c1b015ecd3ff"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.wgmma_hopper_warpgroup_mma.available | false measured | [ptxas, sm_103a] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Ewgmma_hopper_warpgroup_mma%2Eavailable` |
| <a id="v-83044e31ca6c"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.accumulator_halving_on_b300 | false measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Eaccumulator_halving_on_b300` |
| <a id="v-c1a51cfe20bc"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N128 | 64.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N128` |
| <a id="v-8604dc235839"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N16 | 45.5 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N16` |
| <a id="v-fe1a69c63c4c"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N256 | 128.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N256` |
| <a id="v-3298287c30bb"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N64 | 48.0 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N64` |
| <a id="v-ddf35a521182"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.note | 旧模型给小 N 约 45、N128 约 64、N256 约 128 个周期，并标 N128 吞吐饱和。与 E1 的 issue 与 pipe、带 commit/wait 的真正依赖实验分别对照后引用；该字段名自身不足以确定测量窗口。 unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2Enote` |
| <a id="v-ecbd0485ee63"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.within_sm_no_pipeline | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2Ewithin_sm_no_pipeline` |
| <a id="v-2a72afc532a2"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma_sp.cyc_per_mma_m128n128_k32logical | 96 measured | [clock64] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma_sp%2Ecyc_per_mma_m128n128_k32logical` |
| <a id="v-c68e3a6bade6"></a>gpu.gpc.tpc.sm.subpartition.uniform_pipe.ops | [uniform int add/mul, uniform compare/branch, address calc] unknown | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.uniform_pipe.ops` |
| <a id="v-3cbff721076f"></a>gpu.gpc.tpc.sm.subpartition.uniform_pipe.present | true reference-derived | [SASS] | `get q:l2/gpu.gpc.tpc.sm.subpartition.uniform_pipe.present` |
| <a id="v-9e176e914924"></a>gpu.gpc.tpc.sm.subpartition.uniform_pipe.throughput_per_cycle_per_sm | 1.66 measured | [32warp] | `get q:l2/gpu.gpc.tpc.sm.subpartition.uniform_pipe.throughput_per_cycle_per_sm` |
| <a id="v-e900a0ca95da"></a>gpu.gpc.tpc.sm.subpartition.uniform_pipe.uniform_op_latency_cyc | 11.5 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.uniform_pipe.uniform_op_latency_cyc` |
| <a id="v-327c990a8a5b"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.dual_issue | false measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.dual_issue` |
| <a id="v-8a4bf0da0008"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.elect_sync_cost | "≈free" measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.elect_sync_cost` |
| <a id="v-903f22906a04"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.read/write_barrier_index | "记分牌屏障号" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Eread%2Fwrite_barrier_index` |
| <a id="v-ed6581fa7e3f"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.reuse | "操作数复用缓存标志（配合 rf_cache）" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Ereuse` |
| <a id="v-1857db764696"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.stall_count | "固定停顿周期数" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Estall_count` |
| <a id="v-865dcc25f0ad"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.wait_barrier_mask | "等待哪些屏障" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Ewait_barrier_mask` |
| <a id="v-9dfcfd15be3a"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.yield | "让出发射槽标志" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Eyield` |
| <a id="v-84c45730d5bb"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.issue_width_per_cycle | 1 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.issue_width_per_cycle` |
| <a id="v-548dd5ca0038"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.max_warps_per_scheduler | 16 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.max_warps_per_scheduler` |
| <a id="v-f50afcbd4bea"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.predicate_extra_latency_cycles | 2 measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.predicate_extra_latency_cycles` |
| <a id="v-37b18e62f504"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.schedulers_per_sm | 4 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.schedulers_per_sm` |
| <a id="v-2c72e4711acd"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.default_dependency_mechanism | "scoreboard" measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Edefault_dependency_mechanism` |
| <a id="v-81c6f0da60af"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.depbar_only_for_async | true measured | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Edepbar_only_for_async` |
| <a id="v-4bfdc94509bf"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.stall_count_yield_exact_bits | 无单标量；blocked | — | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Estall_count_yield_exact_bits` |
| <a id="v-0703ffe16d07"></a>gpu.gpc.tpc.sm.tensor_cores_per_sm | 4 reference-derived | [b300] | `get q:l2/gpu.gpc.tpc.sm.tensor_cores_per_sm` |
| <a id="v-bb7a18053289"></a>gpu.gpc.tpc.sm.tma_engine.descriptor_size_bytes | 128 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.descriptor_size_bytes` |
| <a id="v-7e74043d0e51"></a>gpu.gpc.tpc.sm.tma_engine.latency_cycles | 878 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.latency_cycles` |
| <a id="v-6ecaf1c0a379"></a>gpu.gpc.tpc.sm.tma_engine.launch_latency_cycles | 51 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.launch_latency_cycles` |
| <a id="v-f9f00290607c"></a>gpu.gpc.tpc.sm.tma_engine.multicast.available | true measured | [2 CTA] | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast%2Eavailable` |
| <a id="v-c486897ae411"></a>gpu.gpc.tpc.sm.tma_engine.multicast.delivers_to_all_masked_ctas | true measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast%2Edelivers_to_all_masked_ctas` |
| <a id="v-91e2412277db"></a>gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics.is_silent_wrong | false measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics%2Eis_silent_wrong` |
| <a id="v-e9ad86e0ccfe"></a>gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics.partial_mask_uncovered_cta_receives | false measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics%2Epartial_mask_uncovered_cta_receives` |
| <a id="v-71d6e889d7f2"></a>gpu.gpc.tpc.sm.tma_engine.peak_bw_per_call_gbps | 151.7 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.peak_bw_per_call_gbps` |
| <a id="v-bcdce8d1e39f"></a>gpu.gpc.tpc.sm.tma_engine.prefetch_tensor_issue_latency_cycles | 116 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.prefetch_tensor_issue_latency_cycles` |
| <a id="v-b0f77df1e3b5"></a>gpu.gpc.tpc.sm.tma_engine.tensormap_host_encode_us | 0.053 measured | — | `get q:l2/gpu.gpc.tpc.sm.tma_engine.tensormap_host_encode_us` |
| <a id="v-4dc8dbde9d60"></a>gpu.gpc.tpc.sm.tma_engine.tensormap_setup_cycles | 无单标量；reference-derived | [B300] | `get q:l2/gpu.gpc.tpc.sm.tma_engine.tensormap_setup_cycles` |
| <a id="v-795e61e16ace"></a>gpu.gpc.tpc.sm.tmem.capacity_kb_per_sm | 256 measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.capacity_kb_per_sm` |
| <a id="v-e29149d51360"></a>gpu.gpc.tpc.sm.tmem.memory_interface_bits | 1024 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.memory_interface_bits` |
| <a id="v-50a0e78fe5fa"></a>gpu.gpc.tpc.sm.tmem.multi_phase_threshold_tile_shape | "128x128" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.multi_phase_threshold_tile_shape` |
| <a id="v-b60fcc8ab6c1"></a>gpu.gpc.tpc.sm.tmem.optimal_tile_shape | "64x64" reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.optimal_tile_shape` |
| <a id="v-21e2622ff9b1"></a>gpu.gpc.tpc.sm.tmem.read_bw_tb_per_s_per_sm | 16.0 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.read_bw_tb_per_s_per_sm` |
| <a id="v-e9695ad3b67c"></a>gpu.gpc.tpc.sm.tmem.subpartitions | 4 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.subpartitions` |
| <a id="v-e21e73e5d4d7"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.available | true measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Eavailable` |
| <a id="v-7e230d2eb803"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.bandwidth_gbps | 115.6 measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Ebandwidth_gbps` |
| <a id="v-e06dc6797ae0"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.cyc_per_cp | 72 cyc/cp measured | timing=[clock64]，dimensions=[128x256, 4KB] | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Ecyc_per_cp` |
| <a id="v-947ff69464aa"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.shape | "128x256b" measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Eshape` |
| <a id="v-88778621e65f"></a>gpu.gpc.tpc.sm.tmem.tcgen05_ld_read_bw_tb_per_s_per_sm | 6.56 measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_ld_read_bw_tb_per_s_per_sm` |
| <a id="v-3e7eded5cb0a"></a>gpu.gpc.tpc.sm.tmem.tcgen05_st_write_bw_tb_per_s_per_sm | 1.79 measured | — | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_st_write_bw_tb_per_s_per_sm` |
| <a id="v-291d299bd96f"></a>gpu.gpc.tpc.sm.tmem.write_bw_tb_per_s_per_sm | 8.0 reference-derived | — | `get q:l2/gpu.gpc.tpc.sm.tmem.write_bw_tb_per_s_per_sm` |

</details>



<details>
<summary>ATH 原授权实例与模型（97 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-b226a7506bb2"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.compute_ceiling_2sm_51pct_REFUTED | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Ecompute_ceiling_2sm_51pct_REFUTED` |
| <a id="ath-59d7280bda29"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.compute_ceiling_2sm_vs_1sm_ratio | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Ecompute_ceiling_2sm_vs_1sm_ratio` |
| <a id="ath-f416c21631b4"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.h007_net_gemm_speedup_verdict | "CONFIRMED" | ATH B300 / sm_103 系列；[B300] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Eh007_net_gemm_speedup_verdict` |
| <a id="ath-8fe982e269ed"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.measured_speedup_b300 | 1.18 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Emeasured_speedup_b300` |
| <a id="ath-4eec3143fdcc"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.supported | true | ATH B300 / sm_103 系列；["b300"] ["b300"] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Esupported` |
| <a id="ath-c13918ea53b5"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_l2read_ratio_2sm_over_1sm | 0.78 | ATH B300 / sm_103 系列；["NCU"] ["NCU"] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_l2read_ratio_2sm_over_1sm` |
| <a id="ath-5b721c2000bf"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_reduction_factor_square | 1.33 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_reduction_factor_square` |
| <a id="ath-7d6f355a82a5"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.traffic_sharing_mechanism_real | true | ATH B300 / sm_103 系列；["NCU"] ["NCU"] | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etraffic_sharing_mechanism_real` |
| <a id="ath-13d12285bd62"></a>gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm.two_sm_atom_layout | text_chars=101 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.cta_pair_2sm%2Etwo_sm_atom_layout` |
| <a id="ath-a6318cc6f47c"></a>gpu.gpc.tpc.intra_tpc_network.protocol | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.intra_tpc_network.protocol` |
| <a id="ath-d2e3a463bbb1"></a>gpu.gpc.tpc.sm.collector_buffer.capacity | 未给单标量 | ATH B300 / sm_103 系列；["SASS"] ["SASS"] | `get q:l2/gpu.gpc.tpc.sm.collector_buffer.capacity` |
| <a id="ath-c9098348bdae"></a>gpu.gpc.tpc.sm.collector_buffer.role | text_chars=57 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.collector_buffer.role` |
| <a id="ath-4b9e02d02247"></a>gpu.gpc.tpc.sm.fence_proxy.alias_cycles | 2515 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Ealias_cycles` |
| <a id="ath-0b4a1828f8cc"></a>gpu.gpc.tpc.sm.fence_proxy.async_cycles | 168 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Easync_cycles` |
| <a id="ath-5d94a6cf7a02"></a>gpu.gpc.tpc.sm.fence_proxy.tcgen05_fence_cycles | 21 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.fence_proxy%2Etcgen05_fence_cycles` |
| <a id="ath-10b1bc7e0960"></a>gpu.gpc.tpc.sm.l1_texture_cache.capacity_kb | 256 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Ecapacity_kb` |
| <a id="ath-1670f1db8108"></a>gpu.gpc.tpc.sm.l1_texture_cache.latency_cycles | 38 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Elatency_cycles` |
| <a id="ath-e9415dd2e23c"></a>gpu.gpc.tpc.sm.l1_texture_cache.note | text_chars=62 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.l1_texture_cache%2Enote` |
| <a id="ath-2ef10380e5dc"></a>gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode.available | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode%2Eavailable` |
| <a id="ath-88ef24d9ef5b"></a>gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode.block_barrier_cycles_by_nthreads | n1024=299，n128=110，n256=136，n32=101，n512=187，n64=101 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.mbarrier_hw.arrive_count_mode%2Eblock_barrier_cycles_by_nthreads` |
| <a id="ath-dfc65a0d2f3a"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.available | true | ATH B300 / sm_103 系列；["2 CTA"] ["2 CTA"] | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Eavailable` |
| <a id="ath-8d6c00a94866"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.bandwidth_gbps | 42 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Ebandwidth_gbps` |
| <a id="ath-8837390dbd91"></a>gpu.gpc.tpc.sm.smem.async_bulk_dsmem.issue_latency_cycles | 48 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.async_bulk_dsmem%2Eissue_latency_cycles` |
| <a id="ath-2ebc0696c556"></a>gpu.gpc.tpc.sm.smem.encoding.LBO | "主维步长" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2ELBO` |
| <a id="ath-ea755b27ec53"></a>gpu.gpc.tpc.sm.smem.encoding.SBO | "次维步长" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2ESBO` |
| <a id="ath-9836d3a12e86"></a>gpu.gpc.tpc.sm.smem.encoding.base | "SMEM 基址（编码后的）" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Ebase` |
| <a id="ath-a3dc27936b3d"></a>gpu.gpc.tpc.sm.smem.encoding.swizzle | text_chars=37 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Eswizzle` |
| <a id="ath-49834cf49378"></a>gpu.gpc.tpc.sm.smem.encoding.version | "descriptor 版本" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.smem.encoding%2Eversion` |
| <a id="ath-fd717a0d2a3a"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.count | 2 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Ecount` |
| <a id="ath-11cb74d15dc1"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.note | text_chars=71 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Enote` |
| <a id="ath-dfffba34335d"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.ops | [fp64 add/mul/fma (CUDA core)] | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Eops` |
| <a id="ath-a904e0f12565"></a>gpu.gpc.tpc.sm.subpartition.fp64_pipe.throughput_per_cycle | 1.68 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.fp64_pipe%2Ethroughput_per_cycle` |
| <a id="ath-a6ae8bc6d38e"></a>gpu.gpc.tpc.sm.subpartition.ibuffer.depth_instructions | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ibuffer.depth_instructions` |
| <a id="ath-b7ac6171184d"></a>gpu.gpc.tpc.sm.subpartition.int_pipe.note | text_chars=62 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.int_pipe.note` |
| <a id="ath-8ef8d8b0863e"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.capacity_kb | 2 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Ecapacity_kb` |
| <a id="ath-4448b15dcf6f"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.latency_cycles | 34 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Elatency_cycles` |
| <a id="ath-fa786f2899a7"></a>gpu.gpc.tpc.sm.subpartition.l1_constant_cache.note | "L0/L1 常量 cache(L0C)，per-subpartition" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.l1_constant_cache%2Enote` |
| <a id="ath-a7757f91fc85"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.contended_throughput_gatomics_s | 1.57 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Econtended_throughput_gatomics_s` |
| <a id="ath-7c6096de38c9"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.contention_penalty_x | 485 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Econtention_penalty_x` |
| <a id="ath-e7215ac4156f"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.global_atomicadd_serial_latency_cycles | 791 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_atomicadd_serial_latency_cycles` |
| <a id="ath-baf5e2f0f8b4"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.global_curve_gatomics_per_s_by_contention | C1=912，C1024=35，C128=256，C16=574，C2=853，C256=140，C32=517，C4=735，C4096=14，C512=69，C64=461，C8=601，Call=1.48 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eglobal_curve_gatomics_per_s_by_contention` |
| <a id="ath-6ceb6ce3234c"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.independent_throughput_gatomics_s | 759.5 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eindependent_throughput_gatomics_s` |
| <a id="ath-2be8c9a11fa9"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic.shared_atomic_gatomics_per_s | 9200 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.atomic%2Eshared_atomic_gatomics_per_s` |
| <a id="ath-e350e281c021"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.coalesced_stride1_gbps | 2334 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ecoalesced_stride1_gbps` |
| <a id="ath-6f409816df01"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.stride32_efficiency | 0.088 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Estride32_efficiency` |
| <a id="ath-73e1ad466276"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s1 | 2334 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-903f736169c5"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s16 | 411 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-f302ab637f6c"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s2 | 1583 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-64a2efe2547a"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s32 | 206 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-7336e430ddd4"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s4 | 1313 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-64831db9c9eb"></a>gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing.throughput_by_stride_gbps /value/s8 | 805 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.ldst_unit.coalescing%2Ethroughput_by_stride_gbps` |
| <a id="ath-33eb8ba3538d"></a>gpu.gpc.tpc.sm.subpartition.register_file.banks | 未给单标量 | ATH B300 / sm_103 系列；["SASS"] ["SASS"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.banks` |
| <a id="ath-667a07eed674"></a>gpu.gpc.tpc.sm.subpartition.register_file.read_ports_per_bank | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.read_ports_per_bank` |
| <a id="ath-89e60a059577"></a>gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg.available | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg%2Eavailable` |
| <a id="ath-f0f73fd47526"></a>gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg.dec_inc_pair_cycles | 104 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.setmaxnreg%2Edec_inc_pair_cycles` |
| <a id="ath-39f3b80e84c7"></a>gpu.gpc.tpc.sm.subpartition.register_file.write_ports_per_bank | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.register_file.write_ports_per_bank` |
| <a id="ath-59d23673280a"></a>gpu.gpc.tpc.sm.subpartition.rf_cache.capacity | 未给单标量 | ATH B300 / sm_103 系列；[SASS] | `get q:l2/gpu.gpc.tpc.sm.subpartition.rf_cache.capacity` |
| <a id="ath-875f138c1945"></a>gpu.gpc.tpc.sm.subpartition.rf_cache.role | text_chars=60 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.rf_cache.role` |
| <a id="ath-6a5d77e3d7f4"></a>gpu.gpc.tpc.sm.subpartition.sfu.ops | [rcp, rsqrt, sin, cos, ex2, lg2] | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.sfu%2Eops` |
| <a id="ath-e999595e74d8"></a>gpu.gpc.tpc.sm.subpartition.shfl_sync.available | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Eavailable` |
| <a id="ath-ce065b38c2a8"></a>gpu.gpc.tpc.sm.subpartition.shfl_sync.bfly_dep_chain_latency_cycles | 26.0 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.shfl_sync%2Ebfly_dep_chain_latency_cycles` |
| <a id="ath-9d8197723a20"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.covers_all_prior_uncommitted_mma | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Ecovers_all_prior_uncommitted_mma` |
| <a id="ath-2bf6ea14a010"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.queue_depth_limit_upto_n32 | false | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Equeue_depth_limit_upto_n32` |
| <a id="ath-c27ef4783b88"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope.single_commit_fixed_overhead_cycles | 342 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.commit_scope%2Esingle_commit_fixed_overhead_cycles` |
| <a id="ath-c1ec32560ba6"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.IMMA | "整数 MMA" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2EIMMA` |
| <a id="ath-6e1f6b40ee51"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.OMMA | "8-bit（octal）" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2EOMMA` |
| <a id="ath-cff4469b4b40"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.encoding.m_dim_/_n_dim | "MMA tile 的 M、N 维" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.encoding%2Em_dim_%2F_n_dim` |
| <a id="ath-8302c97aaaff"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sp_ampere_sparse_2of4.available | true | ATH B300 / sm_103 系列；["m16n8k32"] ["m16n8k32"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sp_ampere_sparse_2of4%2Eavailable` |
| <a id="ath-841ee705d43a"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sp_ampere_sparse_2of4.effective_speedup_vs_dense | 1.87 | ATH B300 / sm_103 系列；["m16n8k16","m16n8k32"] ["m16n8k16","m16n8k32"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sp_ampere_sparse_2of4%2Eeffective_speedup_vs_dense` |
| <a id="ath-0b411a00e9a7"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sync_volta_warp_mma.available | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sync_volta_warp_mma%2Eavailable` |
| <a id="ath-a33403286c85"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.mma_sync_volta_warp_mma.cyc_per_mma_m16n8k16_bf16 | 11.25 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Emma_sync_volta_warp_mma%2Ecyc_per_mma_m16n8k16_bf16` |
| <a id="ath-f2f138264c2e"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103.wgmma_hopper_warpgroup_mma.available | false | ATH B300 / sm_103 系列；["ptxas","sm_103a","B300"] ["ptxas","sm_103a"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.legacy_isa_on_sm103%2Ewgmma_hopper_warpgroup_mma%2Eavailable` |
| <a id="ath-888f43c68c82"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.accumulator_halving_on_b300 | false | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Eaccumulator_halving_on_b300` |
| <a id="ath-55a4b9769a20"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N128 | 64.0 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N128` |
| <a id="ath-26f84a3910ea"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N16 | 45.5 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N16` |
| <a id="ath-bad8cf12092d"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N256 | 128.0 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N256` |
| <a id="ath-05cb9fbb883e"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.M128_N64 | 48.0 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2EM128_N64` |
| <a id="ath-60dbcbb4f86f"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.note | text_chars=97 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2Enote` |
| <a id="ath-21f9643c0a78"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma.mma_latency_cycles_measured_by_N.within_sm_no_pipeline | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma%2Emma_latency_cycles_measured_by_N%2Ewithin_sm_no_pipeline` |
| <a id="ath-0c087b870417"></a>gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma_sp.cyc_per_mma_m128n128_k32logical | 96 | ATH B300 / sm_103 系列；["clock64"] ["clock64"] | `get q:l2/gpu.gpc.tpc.sm.subpartition.tensor_core.tcgen05_mma_sp%2Ecyc_per_mma_m128n128_k32logical` |
| <a id="ath-50b8ce6a1d4d"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.read/write_barrier_index | "记分牌屏障号" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Eread%2Fwrite_barrier_index` |
| <a id="ath-4076bd329dde"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.reuse | "操作数复用缓存标志（配合 rf_cache）" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Ereuse` |
| <a id="ath-a42865866d6e"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.stall_count | "固定停顿周期数" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Estall_count` |
| <a id="ath-a4cc5358d353"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.wait_barrier_mask | "等待哪些屏障" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Ewait_barrier_mask` |
| <a id="ath-93b8283293f8"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding.yield | "让出发射槽标志" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.encoding%2Eyield` |
| <a id="ath-c63e1672f682"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.default_dependency_mechanism | "scoreboard" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Edefault_dependency_mechanism` |
| <a id="ath-80f687c1be61"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.depbar_only_for_async | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Edepbar_only_for_async` |
| <a id="ath-9d1266fe3981"></a>gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control.stall_count_yield_exact_bits | 未给单标量 | ATH B300 / sm_103 系列；[CUDA 13.2] | `get q:l2/gpu.gpc.tpc.sm.subpartition.warp_scheduler.scheduling_control%2Estall_count_yield_exact_bits` |
| <a id="ath-d390e46872a5"></a>gpu.gpc.tpc.sm.tma_engine.multicast.available | true | ATH B300 / sm_103 系列；["2 CTA"] ["2 CTA"] | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast%2Eavailable` |
| <a id="ath-c49b46e452f6"></a>gpu.gpc.tpc.sm.tma_engine.multicast.delivers_to_all_masked_ctas | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast%2Edelivers_to_all_masked_ctas` |
| <a id="ath-bd0f0c7620b0"></a>gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics.is_silent_wrong | false | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics%2Eis_silent_wrong` |
| <a id="ath-cc981be47f78"></a>gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics.partial_mask_uncovered_cta_receives | false | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tma_engine.multicast_mask_semantics%2Epartial_mask_uncovered_cta_receives` |
| <a id="ath-fbc49f39b0ed"></a>gpu.gpc.tpc.sm.tma_engine.tensormap_setup_cycles | 未给单标量 | ATH B300 / sm_103 系列；["B300"] ["B300"] | `get q:l2/gpu.gpc.tpc.sm.tma_engine.tensormap_setup_cycles` |
| <a id="ath-835dcd8da819"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.available | true | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Eavailable` |
| <a id="ath-f59de1ca2006"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.bandwidth_gbps | 115.6 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Ebandwidth_gbps` |
| <a id="ath-eefb65ad9aa2"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.cyc_per_cp /value | 72 cyc/cp | ATH B300 / sm_103 系列；timing=[clock64]，dimensions=[128x256, 4KB] | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Ecyc_per_cp` |
| <a id="ath-4ad01edcb41e"></a>gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t.shape | "128x256b" | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.gpc.tpc.sm.tmem.tcgen05_cp_s2t%2Eshape` |

</details>




### HBM 控制器、容量与流量：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-hbm-controller-channel-count"></a>channel count · <a id="v-9877a705fa5c"></a>gpu.hbm_controller.channel_count | 无单标量；blocked | — | `get q:l2/gpu.hbm_controller.channel_count` |
| <a id="ath-743b02a9f8d1"></a>gpu.hbm_controller.channel_count /value | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.hbm_controller.channel_count` |
| <a id="instance-hbm-controller-hbm-read-latency-cycles"></a>hbm read latency cycles · <a id="v-2dfac70e8ef9"></a>gpu.hbm_controller.hbm_read_latency_cycles | 746 cyc measured | dimensions=[256MB] | `get q:l2/gpu.hbm_controller.hbm_read_latency_cycles` |
| <a id="instance-hbm-controller-memory-bus-width-bits"></a>memory bus width bits · <a id="v-fcf97493aa38"></a>gpu.hbm_controller.memory_bus_width_bits | 7680 bit measured | — | `get q:l2/gpu.hbm_controller.memory_bus_width_bits` |
| <a id="instance-hbm-controller-memory-clock-mhz"></a>memory clock mhz · <a id="v-d211f48fd858"></a>gpu.hbm_controller.memory_clock_mhz | 3996 MHz measured | — | `get q:l2/gpu.hbm_controller.memory_clock_mhz` |
| <a id="instance-hbm-controller-sustained-copy-bw-gbps"></a>sustained copy bw gbps · <a id="v-16cb72732579"></a>gpu.hbm_controller.sustained_copy_bw_gbps | 6446 GB/s measured | — | `get q:l2/gpu.hbm_controller.sustained_copy_bw_gbps` |
| <a id="instance-hbm-controller-sustained-read-bw-gbps"></a>sustained read bw gbps · <a id="v-b4bfcc7a3281"></a>gpu.hbm_controller.sustained_read_bw_gbps | 6784 GB/s measured | dimensions=[4GB] | `get q:l2/gpu.hbm_controller.sustained_read_bw_gbps` |
| <a id="instance-hbm-controller-theoretical-peak-bw-tbps"></a>theoretical peak bw tbps · <a id="v-71b4c49e92ab"></a>gpu.hbm_controller.theoretical_peak_bw_tbps | 7.67 TB/s measured | — | `get q:l2/gpu.hbm_controller.theoretical_peak_bw_tbps` |
| <a id="instance-hbm-controller-total-hbm-gb"></a>total hbm gb · <a id="v-5d6a97496451"></a>gpu.hbm_controller.total_hbm_gb | 287 GB measured | dimensions=[287428771840 B, 267.7 GiB, 287 GB] | `get q:l2/gpu.hbm_controller.total_hbm_gb` |

<a id="instance-hbm-controller-hbm-stack"></a>

### 实例 / hbm controller hbm stack



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-bc824f64cd64"></a>gpu.hbm_controller.hbm_stack.note | HBM 参数页给出理论 7.67、实测读 6.78 TB/s，位宽 7680 bit、内存时钟 3996 MHz。 unknown | `get q:l2/gpu.hbm_controller.hbm_stack.note` |
| <a id="v-d0add155b347"></a>gpu.hbm_controller.hbm_stack.stack_count | 无单标量；blocked | `get q:l2/gpu.hbm_controller.hbm_stack.stack_count` |
| <a id="v-75af6ce4ab20"></a>gpu.hbm_controller.hbm_stack.total_capacity_gb | 287 GB measured | `get q:l2/gpu.hbm_controller.hbm_stack.total_capacity_gb` |
| <a id="v-1425c31a795f"></a>gpu.hbm_controller.hbm_stack.type | HBM3e reference-derived | `get q:l2/gpu.hbm_controller.hbm_stack.type` |



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-3fc50a16f79f"></a>gpu.hbm_controller.hbm_stack.stack_count /value | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.hbm_controller.hbm_stack.stack_count` |




### L2 容量、分区与延迟：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-l2-cache-hbm-latency-cycles"></a>hbm latency cycles · <a id="v-34aa89cc7648"></a>gpu.l2_cache.hbm_latency_cycles | 746 cyc measured | dimensions=[256MB] | `get q:l2/gpu.l2_cache.hbm_latency_cycles` |
| <a id="instance-l2-cache-llc-latency-cycles"></a>llc latency cycles · <a id="v-9b57fcdc7ca7"></a>gpu.l2_cache.llc_latency_cycles | 309 cyc measured | dimensions=[64KB, 4MB] | `get q:l2/gpu.l2_cache.llc_latency_cycles` |
| <a id="instance-l2-cache-partitions"></a>partitions · <a id="v-043e119afd45"></a>gpu.l2_cache.partitions | 4 count reference-derived | — | `get q:l2/gpu.l2_cache.partitions` |
| <a id="instance-l2-cache-total-capacity-mb"></a>total capacity mb · <a id="v-4c930311d4e4"></a>gpu.l2_cache.total_capacity_mb | 126.5 MB measured | dimensions=[132644864 B, 126.5MB] | `get q:l2/gpu.l2_cache.total_capacity_mb` |

<a id="instance-l2-cache-l2-partition"></a>

### 实例 / l2 cache l2 partition



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-def5eacf654f"></a>gpu.l2_cache.l2_partition.count_per_l2 | 4 count reference-derived | `get q:l2/gpu.l2_cache.l2_partition.count_per_l2` |
| <a id="v-6db1a55817bf"></a>gpu.l2_cache.l2_partition.far_hit_latency_cycles | cyc 无单标量；blocked | `get q:l2/gpu.l2_cache.l2_partition.far_hit_latency_cycles` |
| <a id="v-4b2de22ea802"></a>gpu.l2_cache.l2_partition.far_miss_latency_cycles | cyc 无单标量；blocked | `get q:l2/gpu.l2_cache.l2_partition.far_miss_latency_cycles` |
| <a id="v-afd70ca3c122"></a>gpu.l2_cache.l2_partition.near_hit_latency_cycles | cyc 无单标量；blocked | `get q:l2/gpu.l2_cache.l2_partition.near_hit_latency_cycles` |
| <a id="v-18f759feee7b"></a>gpu.l2_cache.l2_partition.near_miss_latency_cycles | cyc 无单标量；blocked | `get q:l2/gpu.l2_cache.l2_partition.near_miss_latency_cycles` |



**ATH 原授权实例与模型**

适用范围：ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="ath-57da321b6df8"></a>gpu.l2_cache.l2_partition.far_hit_latency_cycles /value | 未给单标量 cyc | `get q:l2/gpu.l2_cache.l2_partition.far_hit_latency_cycles` |
| <a id="ath-2ffad1339c47"></a>gpu.l2_cache.l2_partition.far_miss_latency_cycles /value | 未给单标量 cyc | `get q:l2/gpu.l2_cache.l2_partition.far_miss_latency_cycles` |
| <a id="ath-3d0a47bc310e"></a>gpu.l2_cache.l2_partition.near_hit_latency_cycles /value | 未给单标量 cyc | `get q:l2/gpu.l2_cache.l2_partition.near_hit_latency_cycles` |
| <a id="ath-58fab589b85c"></a>gpu.l2_cache.l2_partition.near_miss_latency_cycles /value | 未给单标量 cyc | `get q:l2/gpu.l2_cache.l2_partition.near_miss_latency_cycles` |




### L2 访问策略和保留窗口：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-l2-residency-controller-createpolicy-available"></a>createpolicy available · <a id="v-7d8f8e4468ad"></a>gpu.l2_residency_controller.createpolicy_available | True measured | — | `get q:l2/gpu.l2_residency_controller.createpolicy_available` |
| <a id="instance-l2-residency-controller-max-access-policy-window-mb"></a>max access policy window mb · <a id="v-fa4c3d47576f"></a>gpu.l2_residency_controller.max_access_policy_window_mb | 128.0 MB measured | dimensions=[134217728B] | `get q:l2/gpu.l2_residency_controller.max_access_policy_window_mb` |
| <a id="instance-l2-residency-controller-max-persisting-l2-carveout-mb"></a>max persisting l2 carveout mb · <a id="v-ea5e01ab658e"></a>gpu.l2_residency_controller.max_persisting_l2_carveout_mb | 79.1 MB measured | dimensions=[82914304B] | `get q:l2/gpu.l2_residency_controller.max_persisting_l2_carveout_mb` |
| <a id="instance-l2-residency-controller-per-load-evict-last-hint-effect"></a>per load evict last hint effect · <a id="v-24f2b8e449c1"></a>gpu.l2_residency_controller.per_load_evict_last_hint_effect | none-measurable measured | dimensions=[256MB] | `get q:l2/gpu.l2_residency_controller.per_load_evict_last_hint_effect` |
| <a id="instance-l2-residency-controller-persistent-pinning-api"></a>persistent pinning api · <a id="v-e88b90947d56"></a>gpu.l2_residency_controller.persistent_pinning_api | cudaAccessPolicyWindow measured | — | `get q:l2/gpu.l2_residency_controller.persistent_pinning_api` |


### MMU 与页访问：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-mmu-page-size-probed"></a>page size probed · <a id="v-e88915888be6"></a>gpu.mmu.page_size_probed | 2MB reference-derived | — | `get q:l2/gpu.mmu.page_size_probed` |
| <a id="instance-mmu-tlb-pagewalk-penalty-cycles-at-16gb"></a>tlb pagewalk penalty cycles at 16gb · <a id="v-7436895737d3"></a>gpu.mmu.tlb_pagewalk_penalty_cycles_at_16gb | 54 cyc measured | — | `get q:l2/gpu.mmu.tlb_pagewalk_penalty_cycles_at_16gb` |
| <a id="instance-mmu-tlb-pressure-onset-pages"></a>tlb pressure onset pages · <a id="v-456c29a5f56d"></a>gpu.mmu.tlb_pressure_onset_pages | 512 pages measured | dimensions=[2GB, 2MB] | `get q:l2/gpu.mmu.tlb_pressure_onset_pages` |
| <a id="instance-mmu-tlb-sharp-cliff-within-16gb"></a>tlb sharp cliff within 16gb · <a id="v-223f4987d0e8"></a>gpu.mmu.tlb_sharp_cliff_within_16gb | False measured | dimensions=[2MB] | `get q:l2/gpu.mmu.tlb_sharp_cliff_within_16gb` |

<a id="instance-mmu-tlb"></a>

### 实例 / mmu tlb



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-193736874d39"></a>gpu.mmu.tlb.pagewalk_penalty_cycles_at_16gb | 54 cyc measured | — | `get q:l2/gpu.mmu.tlb.pagewalk_penalty_cycles_at_16gb` |
| <a id="v-5db24102d3c0"></a>gpu.mmu.tlb.post_cliff_throughput_gbps | 无单标量；blocked | — | `get q:l2/gpu.mmu.tlb.post_cliff_throughput_gbps` |
| <a id="v-b6188b91d39b"></a>gpu.mmu.tlb.pressure_onset_pages | 512 pages measured | — | `get q:l2/gpu.mmu.tlb.pressure_onset_pages` |
| <a id="v-70a98033b1a2"></a>gpu.mmu.tlb.reach_no_sharp_cliff_gb | 16 GB measured | dimensions=[2MB] | `get q:l2/gpu.mmu.tlb.reach_no_sharp_cliff_gb` |
| <a id="v-ad83c7f26523"></a>gpu.mmu.tlb.stable_throughput_gbps | 无单标量；blocked | — | `get q:l2/gpu.mmu.tlb.stable_throughput_gbps` |



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-02372cda1cb7"></a>gpu.mmu.tlb.post_cliff_throughput_gbps /value | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.mmu.tlb.post_cliff_throughput_gbps` |
| <a id="ath-5b8797257401"></a>gpu.mmu.tlb.stable_throughput_gbps /value | 未给单标量 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.mmu.tlb.stable_throughput_gbps` |




### NVLink 的端点和传输机制：这台实例给出了哪些值？

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2ecopy-engine"></a>bw per mechanism gbps 2ecopy engine · <a id="v-d6709d751131"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.copy_engine | 775 GB/s measured | gpu=[gpu0, gpu1] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Ecopy_engine` |
| <a id="ath-a6c72dd54aa5"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.copy_engine /value | 775 GB/s | ATH B300 / sm_103 系列；gpu=[gpu0, gpu1] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Ecopy_engine` |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2enote"></a>bw per mechanism gbps 2enote · <a id="v-fcaf74c6a518"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.note | 多请求饱和的 copy engine/寄存器访问约 775/759 GB/s，单发 TMA 受时延影响。 GB/s unknown | — | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Enote` |
| <a id="ath-6861a87fc62b"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.note /value | 多请求饱和的 copy engine/寄存器访问约 775/759 GB/s，单发 TMA 受时延影响。 GB/s | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Enote` |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2eregister-level"></a>bw per mechanism gbps 2eregister level · <a id="v-7143fc66ebc1"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.register_level | 759.2 GB/s measured | gpu=[GPU0, GPU1]，dimensions=[2GB] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Eregister_level` |
| <a id="ath-2c8aaa70701e"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.register_level /value | 759.2 GB/s | ATH B300 / sm_103 系列；gpu=[GPU0, GPU1]，dimensions=[2GB] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Eregister_level` |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2etma-available"></a>bw per mechanism gbps 2etma available · <a id="v-1ee0b440b1b2"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_available | True GB/s measured | gpu=[GPU0, GPU1]，workload=[tile 成功,] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_available` |
| <a id="ath-80fb59944c9f"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_available /value | True GB/s | ATH B300 / sm_103 系列；gpu=[GPU0, GPU1]，workload=[tile 成功,] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_available` |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2etma-per-call-gbps"></a>bw per mechanism gbps 2etma per call gbps · <a id="v-cdfccfacaaba"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_per_call_gbps | 26.0 GB/s measured | workload=[tile 防缓存] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_per_call_gbps` |
| <a id="ath-5d275e7f3df3"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_per_call_gbps /value | 26.0 GB/s | ATH B300 / sm_103 系列；workload=[tile 防缓存] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_per_call_gbps` |
| <a id="instance-nvlink-controller-bw-per-mechanism-gbps-2etma-sustained-gbps"></a>bw per mechanism gbps 2etma sustained gbps · <a id="v-d2b4a63886fe"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_sustained_gbps | 784 GB/s measured | dimensions=[4.3GB] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_sustained_gbps` |
| <a id="ath-0cbbb9f6f48d"></a>gpu.nvlink_controller.bw_per_mechanism_gbps.tma_sustained_gbps /value | 784 GB/s | ATH B300 / sm_103 系列；dimensions=[4.3GB] | `get q:l2/gpu.nvlink_controller.bw_per_mechanism_gbps%2Etma_sustained_gbps` |
| <a id="instance-nvlink-controller-encoding-2ecopy-engine"></a>encoding 2ecopy engine · <a id="v-4025a00e7dfc"></a>gpu.nvlink_controller.encoding.copy_engine | DMA 大块 P2P 可接近该测试的链路上限。 reference-derived | — | `get q:l2/gpu.nvlink_controller.encoding%2Ecopy_engine` |
| <a id="ath-5864ad804886"></a>gpu.nvlink_controller.encoding.copy_engine /value | DMA 大块 P2P 可接近该测试的链路上限。 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.nvlink_controller.encoding%2Ecopy_engine` |
| <a id="instance-nvlink-controller-encoding-2eregister-level"></a>encoding 2eregister level · <a id="v-08902344fae7"></a>gpu.nvlink_controller.encoding.register-level | 此项描述由发起线程执行的细粒度 peer 访存。 reference-derived | — | `get q:l2/gpu.nvlink_controller.encoding%2Eregister-level` |
| <a id="ath-86f3f7669223"></a>gpu.nvlink_controller.encoding.register-level /value | 此项描述由发起线程执行的细粒度 peer 访存。 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.nvlink_controller.encoding%2Eregister-level` |
| <a id="instance-nvlink-controller-encoding-2etma"></a>encoding 2etma · <a id="v-608b129add94"></a>gpu.nvlink_controller.encoding.TMA | 跨设备的张量搬运经 NVLink。 reference-derived | — | `get q:l2/gpu.nvlink_controller.encoding%2ETMA` |
| <a id="ath-bc20e1447835"></a>gpu.nvlink_controller.encoding.TMA /value | 跨设备的张量搬运经 NVLink。 | ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。 | `get q:l2/gpu.nvlink_controller.encoding%2ETMA` |
| <a id="instance-nvlink-controller-nccl-overhead-factor"></a>nccl overhead factor · <a id="v-9c0eaa00896f"></a>gpu.nvlink_controller.nccl_overhead_factor | 1.7 ratio reference-derived | — | `get q:l2/gpu.nvlink_controller.nccl_overhead_factor` |
| <a id="instance-nvlink-controller-nvshmem-overhead-factor"></a>nvshmem overhead factor · <a id="v-5658326061b4"></a>gpu.nvlink_controller.nvshmem_overhead_factor | 4.5 ratio reference-derived | — | `get q:l2/gpu.nvlink_controller.nvshmem_overhead_factor` |
| <a id="instance-nvlink-controller-p2p-available"></a>p2p available · <a id="v-2efa70f94622"></a>gpu.nvlink_controller.p2p_available | True measured | gpu=[gpu0, gpu1] | `get q:l2/gpu.nvlink_controller.p2p_available` |
| <a id="instance-nvlink-controller-p2p-copy-engine-bw-gbps"></a>p2p copy engine bw gbps · <a id="v-6b5b573c96a0"></a>gpu.nvlink_controller.p2p_copy_engine_bw_gbps | 775 GB/s measured | — | `get q:l2/gpu.nvlink_controller.p2p_copy_engine_bw_gbps` |
| <a id="instance-nvlink-controller-p2p-small-4kb-latency-us"></a>p2p small 4kb latency us · <a id="v-b0bbb8e639bb"></a>gpu.nvlink_controller.p2p_small_4kb_latency_us | 8.3 µs measured | dimensions=[4KB] | `get q:l2/gpu.nvlink_controller.p2p_small_4kb_latency_us` |
| <a id="instance-nvlink-controller-topology"></a>topology · <a id="v-0db815482a69"></a>gpu.nvlink_controller.topology | GPU 之间走 NVLink，主机使用 PCIe 5。 measured | dimensions=[775GB, 56GB] | `get q:l2/gpu.nvlink_controller.topology` |
| <a id="instance-nvlink-controller-version"></a>version · <a id="v-c5ce08809455"></a>gpu.nvlink_controller.version | NVLink5 unknown | — | `get q:l2/gpu.nvlink_controller.version` |

<a id="instance-query"></a>

### 实例设备查询



**原厂字段定义**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-7221ea868737"></a>cudaDeviceProp::totalGlobalMem；multiProcessorCount | CUDA 查询的 totalGlobalMem 以 bytes 给设备可用 global memory；multiProcessorCount 给设备 SM 数；l2CacheSize 以 bytes，uuid 是 16-byte 标识。 bytes；SM；bytes/UUID | cudaDeviceProp::totalGlobalMem；multiProcessorCount；原厂字段定义；#structcudaDeviceProp_1983c292e2078dd5a4240f49c41d647f3；multiProcessorCount、l2CacheSize、uuid 各具名成员 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-runtime-api/structcudaDeviceProp.html#structcudaDeviceProp_1983c292e2078dd5a4240f49c41d647f3) |



<details>
<summary>采集实例或工作负载（70 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-3919e15773e2"></a>device__attribute_architecture | 416.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 14` |
| <a id="v-604c06108749"></a>device__attribute_can_flush_remote_writes | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 16` |
| <a id="v-73dafbe32e42"></a>device__attribute_can_tex2d_gather | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 18` |
| <a id="v-ad56b12f5c13"></a>device__attribute_can_use_stream_wait_value_nor | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 23` |
| <a id="v-7d5f0b69aff4"></a>device__attribute_can_use_stream_wait_value_nor_v1 | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 24` |
| <a id="v-6dc3f5f10326"></a>device__attribute_chip | 419.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 25` |
| <a id="v-d5460f1ffa0d"></a>device__attribute_compute_capability_major | 10.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 28` |
| <a id="v-7222e77da1e7"></a>device__attribute_compute_capability_minor | 3.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 29` |
| <a id="v-a19908aeae19"></a>device__attribute_compute_mode | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 30` |
| <a id="v-e4db88ae0c23"></a>device__attribute_compute_preemption_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 31` |
| <a id="v-897d3c6fcae5"></a>device__attribute_concurrent_kernels | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 32` |
| <a id="v-f6a57553833c"></a>device__attribute_concurrent_managed_access | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 33` |
| <a id="v-acdce69106d1"></a>device__attribute_confidential_computing_mode | No-CC CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 34` |
| <a id="v-b3601455c830"></a>device__attribute_device_index | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 38` |
| <a id="v-fa2fb0a741df"></a>device__attribute_display_name | NVIDIA B300 SXM6 AC CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 40` |
| <a id="v-7cc4133f5563"></a>device__attribute_generic_compression_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 45` |
| <a id="v-bd9a25ab5ed5"></a>device__attribute_gpu_overlap | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 52` |
| <a id="v-9cdaca9be664"></a>device__attribute_handle_type_fabric_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 63` |
| <a id="v-3fdfd34347b2"></a>device__attribute_handle_type_posix_file_descriptor_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 64` |
| <a id="v-1f7a39add602"></a>device__attribute_handle_type_win32_handle_supported | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 65` |
| <a id="v-217f4c812a9f"></a>device__attribute_handle_type_win32_kmt_handle_supported | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 66` |
| <a id="v-2dfb0b30801a"></a>device__attribute_host_native_atomic_supported | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 67` |
| <a id="v-42c904653e82"></a>device__attribute_implementation | 419.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 70` |
| <a id="v-a149793df313"></a>device__attribute_integrated | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 71` |
| <a id="v-529619d0dd1a"></a>device__attribute_ipc_event_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 72` |
| <a id="v-89d6f8066f06"></a>device__attribute_kernel_exec_timeout | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 73` |
| <a id="v-57d4054f8a4b"></a>device__attribute_limits_num_tpcs | 74.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 77` |
| <a id="v-eb84904b23e1"></a>device__attribute_max_access_policy_window_size | 134217728.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 80` |
| <a id="v-fcfa8e84d3c3"></a>device__attribute_mempool_supported_handle_types | 9.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 147` |
| <a id="v-bc05a1eb660c"></a>device__attribute_mps_enabled | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 148` |
| <a id="v-3a39d02b3c88"></a>device__attribute_multi_gpu_board | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 149` |
| <a id="v-be8dfb942bd7"></a>device__attribute_multi_gpu_board_group_id | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 150` |
| <a id="v-d6f1a7caed98"></a>device__attribute_multicast_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 151` |
| <a id="v-ceeb2996f00c"></a>device__attribute_numa_config | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 156` |
| <a id="v-53f9a1bbe823"></a>device__attribute_ram_location | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 162` |
| <a id="v-79595ed02da5"></a>device__attribute_ram_type | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 163` |
| <a id="v-649390d50bc4"></a>device__attribute_sass_level | 10.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 165` |
| <a id="v-d17eceddfd8b"></a>device__attribute_single_to_double_precision_perf_ratio | 64.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 166` |
| <a id="v-24f56d7269fe"></a>device__attribute_stream_priorities_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 168` |
| <a id="v-3c18cdda78c2"></a>device__attribute_tcc_driver | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 170` |
| <a id="v-ebc789ad6172"></a>device__attribute_tensor_map_access_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 171` |
| <a id="v-97c88cdc0ce3"></a>device__attribute_unified_addressing | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 176` |
| <a id="v-6e71762df4bb"></a>device__attribute_unified_function_pointers | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 177` |
| <a id="v-36a9abf0e58a"></a>device__attribute_virtual_address_management_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 178` |
| <a id="v-5a632d65b0c4"></a>sm | 148 SM | NVIDIA B300 SXM6 AC；2026-10-12T22:50:21Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json) `/ (sm)` |
| <a id="v-4080fd125afd"></a>driver | 610.57.04 driver | NVIDIA B300 SXM6 AC；2026-10-12T22:50:21Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json) `/ (driver)` |
| <a id="v-4364c1ffa3b5"></a>cuda | 12.9 version | NVIDIA B300 SXM6 AC；2026-10-12T22:50:21Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json) `/ (cuda)` |
| <a id="v-891d26b2d8b0"></a>sm | 148 SM | NVIDIA B300 SXM6 AC；2026-11-05T23:44:00Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234400Z-ta-01M6Q1BPGET0ETMDBH4WR5Q56R.json) `/measured (sm)` |
| <a id="v-debcda3d6819"></a>driver | 610.57.04 driver | NVIDIA B300 SXM6 AC；2026-11-05T23:44:00Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234400Z-ta-01M6Q1BPGET0ETMDBH4WR5Q56R.json) `/measured (driver)` |
| <a id="v-7fff0c06606c"></a>cuda | 12.9 version | NVIDIA B300 SXM6 AC；2026-11-05T23:44:00Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234400Z-ta-01M6Q1BPGET0ETMDBH4WR5Q56R.json) `/measured (cuda)` |
| <a id="v-2d27cfcd7fc0"></a>sm | 148 SM | NVIDIA B300 SXM6 AC；2026-11-05T23:46:50Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json) `/measured (sm)` |
| <a id="v-1f4c2c1d0dce"></a>driver | 610.57.04 driver | NVIDIA B300 SXM6 AC；2026-11-05T23:46:50Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json) `/measured (driver)` |
| <a id="v-d00d6d5de8d0"></a>cuda | 12.9 version | NVIDIA B300 SXM6 AC；2026-11-05T23:46:50Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json) `/measured (cuda)` |
| <a id="v-b58152c48b21"></a>sm | 148 SM | NVIDIA B300 SXM6 AC；2026-11-05T23:46:52Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json) `/measured (sm)` |
| <a id="v-11efd6b7af87"></a>driver | 610.57.04 driver | NVIDIA B300 SXM6 AC；2026-11-05T23:46:52Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json) `/measured (driver)` |
| <a id="v-2e2333e30b17"></a>cuda | 12.9 version | NVIDIA B300 SXM6 AC；2026-11-05T23:46:52Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json) `/measured (cuda)` |
| <a id="v-b02ca6ded052"></a>name | NVIDIA B300 SXM6 AC 源字段字符串 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/name` |
| <a id="v-ac70c3c8031a"></a>sm_count | 148 原键计数 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/sm_count` |
| <a id="v-32ab82dc6ea3"></a>smem_per_sm_bytes | 233472 byte（字段定义） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/smem_per_sm_bytes` |
| <a id="v-a29ef60c228c"></a>smem_per_block_bytes | 49152 byte（字段定义） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/smem_per_block_bytes` |
| <a id="v-69fc589992a9"></a>smem_per_block_optin_bytes | 232448 byte（字段定义） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/smem_per_block_optin_bytes` |
| <a id="v-769a1eb9e143"></a>registers_per_sm | 65536 原键计数 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/registers_per_sm` |
| <a id="v-64cf49ceda78"></a>registers_per_block | 65536 原键计数 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/registers_per_block` |
| <a id="v-ba9b1a4add6f"></a>max_threads_per_sm | 2048 原键计数 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/max_threads_per_sm` |
| <a id="v-b4053e548be5"></a>max_threads_per_block | 1024 原键计数 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/max_threads_per_block` |
| <a id="v-e798515eeda0"></a>clock_rate_khz | 2032000 kHz（设备属性） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/clock_rate_khz` |
| <a id="v-ec233a1a5dbe"></a>memory_clock_rate_khz | 3996000 kHz（设备属性） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/memory_clock_rate_khz` |
| <a id="v-08d66e49df47"></a>memory_bus_width_bits | 7680 bit（设备属性） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/memory_bus_width_bits` |
| <a id="v-a39abae0a6cf"></a>driver_version | 13.2 源字段字符串 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/driver_version` |
| <a id="v-e7d0070c3b3c"></a>cuda_version | 13.2 源字段字符串 | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/cuda_version` |

</details>



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-aab02f18379c"></a>CUDA 查询的 totalGlobalMem 以 bytes 给设备可用 global memory；multiProcessorCount 给设备 SM 数；l2CacheSize 以 bytes，uuid 是 16-byte 标识。 | 前期资料 可在获准设备内本地核配置、单位和脱敏标识。未公开本例的返回值、映射关系或 UUID。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-runtime-api/structcudaDeviceProp.html#structcudaDeviceProp_1983c292e2078dd5a4240f49c41d647f3) #structcudaDeviceProp_1983c292e2078dd5a4240f49c41d647f3；multiProcessorCount、l2CacheSize、uuid 各具名成员 |



<a id="instance-xbar-observability"></a>

### 实例 / xbar observability



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-da7c59927f23"></a>gpu.xbar.observability | blocked | — | `get q:l2/gpu.xbar.observability` |



<a id="details-interconnect"></a>

### 互联与方向 · [正文](#interconnect)


<a id="reading-link"></a>

NVLink 5 单 GPU 双向额定 1.8 TB/s，18 链×100 GB/s。假设两向对称才折成 900 GB/s/方向。ATH 模型以每链每向 53.125 GB/s 得 956.25 GB/s。PCIe Gen6×16 额定双向 256 GB/s，HGX 八卡 NVLink 汇总 14.4 TB/s。 系统拓扑图解释标准 DGX。gpu004 的 topo -m 退出 255，实测端点可达不提供完整交换路由。

<a id="result-ports"></a>

单 GPU NVLink 1.8 TB/s 双向，PCIe Gen6 x16 双向 256 GB/s；DGX/HGX 8 GPU 的 14.4 TB/s；单向 900/128 GB/s 是对称折算 单卡 18 链、板级汇总、原机 peer status。标称与探测各按原报告。gpu004 topo -m exit 255，p2p n 双向 OK；完整原机交换图未知

[多卡通信的实现前提](../../programming/cuda-cpp/launch-and-data-movement.md#copy)


**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-757ea77afa66"></a>B300 | NVLink 5 | Value = 18 links × 100 GB/s = 1.8 TB/s (bidirectional) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications · [hardware_specs_b300.md L44](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L44) |
| <a id="v-eaab96a2b7f2"></a>B300 | PCIe | Value = Gen 6 (architecture-analysis value; verify the deployed platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications · [hardware_specs_b300.md L45](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L45) |
| <a id="v-d4618a8fb7c9"></a>B300 | PCIe | B300 (GB300 / sm_103) = Gen 6 (provisional) | B300 vs B200 Key Differences · [hardware_specs_b300.md L78](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L78) |
| <a id="v-2da5e6353c90"></a>B300 | PCIe generation | SM103 (B300 Blackwell Ultra) = Gen 6 (provisional) | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L113](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L113) |



**原厂架构互联口径**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-52dfe618af5c"></a>Blackwell Ultra GPU | 每 GPU NVLink 5 共 18 链 × 100 GB/s（双向），总 1.8 TB/s 双向；PCIe Gen6 ×16 报 256 GB/s 双向。 GB/s；TB/s；链／方向 | Blackwell Ultra GPU；原厂架构互联口径；#nvlink_5_specifications；#host_connectivity；表 1 | [厂商原列](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#host_connectivity) |



**原厂规格＋对称方向折算**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-61f9a5f7c27b"></a>Fifth-Generation NVLink；PCIe Gen6；HGX B300 | 单 GPU 标称 NVLink 1.8 TB/s、PCIe Gen6 256 GB/s；按 H18 的双向合计并假设两向相同，算术折合单向分别为 900 GB/s、128 GB/s。整 HGX 的 14.4 TB/s 单列。 TB/s；GB/s；双向→对称单向 | Fifth-Generation NVLink；PCIe Gen6；HGX B300；原厂规格＋对称方向折算；#page=5；单 GPU Interconnect / 平台 Total NVLink Switch Bandwidth | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



**原厂系统实现**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-795f64e5e7c7"></a>DGX B300 | 10 RU 风冷、8 个 GPU；GPU 到 ConnectX-8 直接走 PCIe Gen6，NIC 标称 800 Gb/s；8 GPU 经第 5 代 NVLink Switch，整机总 14.4 TB/s。 RU；Gb/s；TB/s | DGX B300；原厂系统实现；#page=13；GPU tray、ConnectX-8；#page=14 Conclusion | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/reof7qjn8r1ht44ud4qc1gt7twrs6x1w.pdf#page=14) |



**原厂拓扑图，自写观察**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-16d1018093c8"></a>DGX B300 System Topology | GPU0–3 一侧对应 CPU0，GPU4–7 对应 CPU1；图示每卡关联一个 ConnectX-8；八 GPU 各连接两颗 NVSwitch。 端口映射 | DGX B300 System Topology；原厂拓扑图，自写观察；源图（见 intro#dgx-b300-system-topology）；实读图例 PCIe Gen6/5 与两色 NVLink 连接 | [厂商原列](https://docs.nvidia.com/dgx/dgxb300-user-guide/_images/dgx-b300-system-topology.png) |



<details>
<summary>采集实例或工作负载（23 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-1fc659a7e45b"></a>device__attribute_async_engine_count | 4.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 15` |
| <a id="v-54f8857f0774"></a>device__attribute_dma_buf_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 41` |
| <a id="v-43840a4a0a6c"></a>device__attribute_gpu_direct_rdma_flush_writes_options | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 48` |
| <a id="v-6921053c0a0c"></a>device__attribute_gpu_direct_rdma_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 49` |
| <a id="v-80c1d54604d1"></a>device__attribute_gpu_direct_rdma_with_cuda_vmm_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 50` |
| <a id="v-5bc1eac1e153"></a>device__attribute_gpu_direct_rdma_writes_ordering | 100.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 51` |
| <a id="v-c6869fea5554"></a>device__attribute_gpu_pci_device_id | 830607582.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 53` |
| <a id="v-0def865ca4e1"></a>device__attribute_gpu_pci_ext_device_id | 12674.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 54` |
| <a id="v-ad1ece39c338"></a>device__attribute_gpu_pci_ext_downstream_link_rate | 16000.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 55` |
| <a id="v-b7516594ae22"></a>device__attribute_gpu_pci_ext_downstream_link_width | 32.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 56` |
| <a id="v-1f274bbd356d"></a>device__attribute_gpu_pci_ext_gen | 5.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 57` |
| <a id="v-0cb5f47edfdc"></a>device__attribute_gpu_pci_ext_gpu_gen | 5.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 58` |
| <a id="v-2f1532506762"></a>device__attribute_gpu_pci_ext_gpu_link_rate | 64000.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 59` |
| <a id="v-24b985168cdb"></a>device__attribute_gpu_pci_ext_gpu_link_width | 16.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 60` |
| <a id="v-a24d1f6c7532"></a>device__attribute_gpu_pci_revision_id | 161.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 61` |
| <a id="v-a452da7ffa8d"></a>device__attribute_gpu_pci_sub_system_id | 551948510.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 62` |
| <a id="v-72ce27e6ca8d"></a>device__attribute_host_numa_id | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 68` |
| <a id="v-8ccb4627afd3"></a>device__attribute_pci_bus_id | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 159` |
| <a id="v-c3c20eec70ac"></a>device__attribute_pci_device_id | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 160` |
| <a id="v-a86cdbd14a44"></a>device__attribute_pci_domain_id | 只保留字段定位 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 161` |
| <a id="v-825a5b796825"></a>host_pcie_gen_max | 5 PCIe generation | NVIDIA B300 SXM6 AC；2026-10-12T22:50:21Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json) `/ (host_pcie_gen_max)` |
| <a id="v-2684bc512d8d"></a>host_pcie_gen_max | 5 PCIe generation | NVIDIA B300 SXM6 AC；2026-11-05T23:46:50Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json) `/measured (host_pcie_gen_max)` |
| <a id="v-1ea93d86422f"></a>host_pcie_gen_max | 5 PCIe generation | NVIDIA B300 SXM6 AC；2026-11-05T23:46:52Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json) `/measured (host_pcie_gen_max)` |

</details>



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-98961932378f"></a>每 GPU NVLink 5 共 18 链 × 100 GB/s（双向），总 1.8 TB/s 双向；PCIe Gen6 ×16 报 256 GB/s 双向。 | HGX 单 GPU 1.8 TB/s 另见 H19；芯片端口能力不能直接填 peer-to-peer 有效 BW。 | [厂商原列](https://developer.nvidia.com/blog/inside-nvidia-blackwell-ultra-the-chip-powering-the-ai-factory-era/#host_connectivity) #nvlink_5_specifications；#host_connectivity；表 1 |
| <a id="v-b864a85c5e8d"></a>单 GPU 标称 NVLink 1.8 TB/s、PCIe Gen6 256 GB/s；按 H18 的双向合计并假设两向相同，算术折合单向分别为 900 GB/s、128 GB/s。整 HGX 的 14.4 TB/s 单列。 | 折算无 sender/receiver、工作集和拥塞保证；勿与 local TMA 138.71、remote TMA 30.24 GB/s 互代。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) #page=5；单 GPU Interconnect / 平台 Total NVLink Switch Bandwidth |
| <a id="v-5adcfa602a15"></a>10 RU 风冷、8 个 GPU；GPU 到 ConnectX-8 直接走 PCIe Gen6，NIC 标称 800 Gb/s；8 GPU 经第 5 代 NVLink Switch，整机总 14.4 TB/s。 | 800 Gb/s 是适配器网络速率，不能和 GPU NVLink、host DMA 速率混用。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/reof7qjn8r1ht44ud4qc1gt7twrs6x1w.pdf#page=14) #page=13；GPU tray、ConnectX-8；#page=14 Conclusion |
| <a id="v-f9fee29afc1f"></a>GPU0–3 一侧对应 CPU0，GPU4–7 对应 CPU1；图示每卡关联一个 ConnectX-8；八 GPU 各连接两颗 NVSwitch。 | 仅 DGX 标准配置。原机 GPU 编号、NUMA、PCIe 链路协商与 peer 路由须查同机。 | [厂商原列](https://docs.nvidia.com/dgx/dgxb300-user-guide/_images/dgx-b300-system-topology.png) 源图（见 intro#dgx-b300-system-topology）；实读图例 PCIe Gen6/5 与两色 NVLink 连接 |
| <a id="v-62575cd2efdc"></a>P2P status OK/OK status | GPU0→GPU1 和回程 OK, topo -m exit 255; 2×18 link status entries, 53.125 GB/s/link；状态不是复制实验的实传速率 &#124; 完整主机拓扑未知；本部署方向由矩阵给出 | [发布者原件](https://github.com/gpu004/napkin-math-gpu/tree/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7) nvidia-smi topo -m / topo -p2p n / nvlink -s |



<a id="details-memory"></a>

### 显存与带宽 · [正文](#memory)


<a id="reading-capacity"></a>

HGX B300 的单 GPU 资料列 270 GB HBM3E。同一表的 GB300 NVL72 单 GPU 列为 279 GB。MIG 620 的 B300 288 GB 产品与 DGX B300 用户指南的 8×288 GB 分列。Moral 与 gpu004 各报 287,416,123,392 B，CycleScope 五个同 blob 的示例报 287,428,640,768 B。 两可见值相差 12,517,376 B（11.9375 MiB），分别约 267.6771、267.6888 GiB。ATH 的 287 沿字段原单位 GB。7g.269gb 为 MIG profile 名。本批没有同板/同驱动 ECC、MIG、保留量与物理容量的配对定义。

<a id="reading-hbm-bw"></a>

HGX B300 单 GPU 标称 7.7 TB/s。同页 GB300 NVL72 为 8 TB/s。ATH 的接口频率推导约 7.67 TB/s，另有持续读字段 6,784 GB/s。H1 历史 B300 参考模型用 8.0 TB/s。 复制的有效字节、DRAM 读写计数、实际 kernel 用时与额定分母须分别保留。历史资料与另一产品数值相同不足以确认其来自该产品。

<a id="result-hbm"></a>

HGX 单卡 270 GB、7.7 TB/s；DGX 指南 8×288 GB、2.3 TB，DGX 数据表 2.1 TB；MIG 产品 288GB、7g.269gb；两公开实例各 287416123392 B 额定容量、profile 名和实际 device-visible 全局内存。发布表、device__attribute、napkin 元数据。可见 287.416123392 GB，267.677 GiB（约）；ATH 287 沿原单位。来源未给 270 与 288 间 ECC/MIG/SKU 转换因果

<a id="result-external-visible"></a>

五份 CycleScope 都给 287428640768 B、132644864 B L2、148 SM；Moral 与 gpu004 各报 287416123392 B。两值差 12517376 B 各 capture 的 total_mem_bytes，Moral report 的 device_visible_bytes，gpu004 主快照 memory_bytes。每例设备元数据或设备查询；5 个 case 不等于5台不同主机。这项差值仅描述报数，不推导 SKU/ECC/MIG；设备名相同也不能对齐私有 L20D。标称规格仍用 hbm

[额定与实取流量的比较](../../profile/nsight-compute/nvidia-sm103/2025.4.0.0/b300-bf16-gemm.md#gemm-hot)


**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-ea39ffe086a8"></a>B300 | VRAM | Value = 288 GB HBM3e (8 stacks, 12-high) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications · [hardware_specs_b300.md L37](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L37) |
| <a id="v-2cd65b682f56"></a>B300 | Memory Interface | Value = 4096-bit | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications；历史 4096-bit；Moral 公开实例 global_memory_bus_width 字段为 7680。 · [hardware_specs_b300.md L38](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L38) |
| <a id="v-f6ad35f91b5f"></a>B300 | Memory Bandwidth | Value = 8.0 TB/s | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications；历史模型用 8.0 TB/s；HGX 单 GPU 额定 7.7 TB/s。 规格或系统对照见 H13。 · [hardware_specs_b300.md L39](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L39) |
| <a id="v-a34e74b03caf"></a>B300 | VRAM | B300 (GB300 / sm_103) = 288 GB HBM3e | B300 vs B200 Key Differences · [hardware_specs_b300.md L70](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L70) |
| <a id="v-d44379cdc72d"></a>B300 | Memory capacity | SM103 (B300 Blackwell Ultra) = 288 GB | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L112](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L112) |
| <a id="v-1160c912989f"></a>Blackwell Ultra / SM103 | HBM3e | Size = 288 GB (8 stacks, 12-high)；Bandwidth/Latency = 8.0 TB/s | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy；50% more capacity than B200; same bandwidth · [hardware_specs_b300.md L128](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L128) |



<details>
<summary>这台设备模型中的组件负责什么（10 组）</summary>

| 模型内标识 | 组件的技术作用与取证边界 | 正式原键 |
| --- | --- | --- |
| <a id="v-e5f16a5b47ba"></a>`gpu.copy_engine` | DMA 路径承担 host/device 和 peer 拷贝。旧文约 775 GB/s 属特定 P2P 拷贝，选行还需核 CE/SM、方向和载荷。 | `get n:gpu.copy_engine` |
| <a id="v-d09593ffc581"></a>`gpu.hbm_controller` | HBM 访问经过控制器，具体 channel 地址映射及启用堆栈数在该拓扑中待核。 | `get n:gpu.hbm_controller` |
| <a id="v-6cdb2f94ac1f"></a>`gpu.hbm_controller.hbm_stack` | ATH 以 287 GB 报告容量，按 7680 bit×3996 MHz×2÷8 推出约 7.67 TB/s，持续读探针约 6.78 TB/s。保留观测、计算与产品额定 7.7 TB/s 三种条件。 | `get n:gpu.hbm_controller.hbm_stack` |
| <a id="v-6d6f5f5547ce"></a>`gpu.l2_cache` | L2 全 GPU 可见。A100/H100 dual 对照与 B300 四分区模型按代际署名；B300 该页把四分区明标暂定。 | `get n:gpu.l2_cache` |
| <a id="v-4022dbc13df2"></a>`gpu.l2_cache.l2_partition` | ATH 模型暂列四个 L2 分区、跨区惩罚估计约 150–250 cycle；归属和时钟条件须用探针确认。设备的 slice 数不等同于这四个逻辑分区。 | `get n:gpu.l2_cache.l2_partition` |
| <a id="v-9f45088d2540"></a>`gpu.l2_residency_controller` | access policy window 与 cache policy 可提高数据保留优先级；驻留受并发工作集和设备可用空间约束。 | `get n:gpu.l2_residency_controller` |
| <a id="v-50f9903a8785"></a>`gpu.mmu` | 地址转换由 MMU/TLB 模型承担，普通 load 与 TMA 的虚址行为应按各自访问模式量。 | `get n:gpu.mmu` |
| <a id="v-fcc6b0def5e7"></a>`gpu.mmu.tlb` | 普通地址和 TMA 地址均涉及翻译。前代 A100 的 14 组及约 2 GB 线索不直接填入 B300 容量。 | `get n:gpu.mmu.tlb` |
| <a id="v-8a28ba6216b9"></a>`gpu.nvlink_controller` | 原作者以 18×53.125 推出单向 956.25 GB/s；原厂架构按 18×100 GB/s 双向标称。CE、peer TMA 与 LD/ST 的有效载荷和并发各异，实际吞吐各归相应格。 | `get n:gpu.nvlink_controller` |
| <a id="v-2765396a6e8e"></a>`gpu.xbar` | 组件模型用 SM↔L2 的互连解释远近惩罚；四分区和 150–250 cycle 数依原模型/计时核实。 | `get n:gpu.xbar` |

</details>



<details>
<summary>组件之间传递什么或同步什么（11 组）</summary>

| 起点 | 关系和全部具名端点 | 正式原键 |
| --- | --- | --- |
| <a id="v-e7c45b7569ef"></a>`gpu.copy_engine` | 与对方双向连接 gpu.hbm_controller.hbm_stack、gpu.nvlink_controller、pcie。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.copy_engine~bidi~gpu.hbm_controller.hbm_stack` · `get n:gpu.copy_engine~bidi~gpu.hbm_controller.hbm_stack#1` · `get n:gpu.copy_engine~bidi~gpu.nvlink_controller` · `get n:gpu.copy_engine~bidi~pcie` |
| <a id="v-07c14aba7d3d"></a>`gpu.hbm_controller` | 与对方双向连接 gpu.hbm_controller.hbm_stack。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.hbm_controller~bidi~gpu.hbm_controller.hbm_stack` |
| <a id="v-5728b2e8326a"></a>`gpu.hbm_controller` | 包含 gpu.hbm_controller.hbm_stack。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.hbm_controller~contains~gpu.hbm_controller.hbm_stack` |
| <a id="v-29ea3b00e32a"></a>`gpu.l2_cache.l2_partition` | 与对方双向连接 gpu.hbm_controller。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.l2_cache.l2_partition~bidi~gpu.hbm_controller` · `get n:gpu.l2_cache.l2_partition~bidi~gpu.hbm_controller#1` |
| <a id="v-50ce521bd478"></a>`gpu.l2_cache` | 包含 gpu.l2_cache.l2_partition。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.l2_cache~contains~gpu.l2_cache.l2_partition` |
| <a id="v-85a77facc021"></a>`gpu.l2_residency_controller` | 控制 gpu.l2_cache。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.l2_residency_controller~controls~gpu.l2_cache` · `get n:gpu.l2_residency_controller~controls~gpu.l2_cache#1` |
| <a id="v-d12ba4e477c6"></a>`gpu.mmu` | 包含 gpu.mmu.tlb。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.mmu~contains~gpu.mmu.tlb` |
| <a id="v-b971ebeada77"></a>`gpu.nvlink_controller` | 与对方双向连接 gpu.l2_cache、pcie。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.nvlink_controller~bidi~gpu.l2_cache` · `get n:gpu.nvlink_controller~bidi~gpu.l2_cache#1` · `get n:gpu.nvlink_controller~bidi~pcie` |
| <a id="v-90387832cd05"></a>`gpu.xbar` | 与对方双向连接 gpu.l2_cache.l2_partition。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu.xbar~bidi~gpu.l2_cache.l2_partition` · `get n:gpu.xbar~bidi~gpu.l2_cache.l2_partition#1` |
| <a id="v-acfe06d64658"></a>`gpu` | 包含 gpu.copy_engine、gpu.hbm_controller、gpu.l2_cache、gpu.l2_residency_controller、gpu.mmu、gpu.nvlink_controller、gpu.xbar。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:gpu~contains~gpu.copy_engine` · `get n:gpu~contains~gpu.hbm_controller` · `get n:gpu~contains~gpu.l2_cache` · `get n:gpu~contains~gpu.l2_residency_controller` · `get n:gpu~contains~gpu.mmu` · `get n:gpu~contains~gpu.nvlink_controller` · `get n:gpu~contains~gpu.xbar` |
| <a id="v-c14c039a94fa"></a>`pcie` | 与对方双向连接 gpu.l2_cache。本条来自该版组件拓扑，带宽与延迟须回相应路径的计时工况。 | `get n:pcie~bidi~gpu.l2_cache` · `get n:pcie~bidi~gpu.l2_cache#1` |

</details>



**原厂单 GPU 规格**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="gpu-b973200808e3"></a>HGX B300，Individual Blackwell Ultra GPU Specifications | 270 GB HBM3E，7.7 TB/s；TDP 可配置至 1,100 W。 GB；TB/s；W | HGX B300，Individual Blackwell Ultra GPU Specifications；原厂单 GPU 规格；#page=5；单 GPU GPU Memory；Bandwidth、Max Thermal Design Power / HGX B300 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



<details>
<summary>采集实例或工作负载（27 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2ab304692f4b"></a>device__attribute_can_map_host_memory | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 17` |
| <a id="v-64ab84706f6f"></a>device__attribute_can_use_64_bit_stream_mem_ops | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 19` |
| <a id="v-9c8ba22ae526"></a>device__attribute_can_use_64_bit_stream_mem_ops_v1 | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 20` |
| <a id="v-efa3c54f94e7"></a>device__attribute_can_use_stream_mem_ops_v1 | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 22` |
| <a id="v-ac6fb6d57aac"></a>device__attribute_deferred_mapping_cuda_array_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 37` |
| <a id="v-48ac547290e8"></a>device__attribute_direct_managed_mem_access_from_host | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 39` |
| <a id="v-ee3440afecb1"></a>device__attribute_ecc_enabled | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 42` |
| <a id="v-2bc9fd8aa2dd"></a>device__attribute_fb_bus_width | 7680.00 CSV 单位行为空；bit（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 43` |
| <a id="v-3cc26ac62e20"></a>device__attribute_fbp_count | 16.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 44` |
| <a id="v-aeefba6f6671"></a>device__attribute_global_memory_bus_width | 7680.00 CSV 单位行为空；bit（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 47` |
| <a id="v-d258d71103d5"></a>device__attribute_managed_memory | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 79` |
| <a id="v-23631996cf69"></a>device__attribute_max_pitch | 2147483647.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 93` |
| <a id="v-3ce62f4b4742"></a>device__attribute_mem_sync_domain_count | 4.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 144` |
| <a id="v-7817cbd43072"></a>device__attribute_memory_pools_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 146` |
| <a id="v-9c88a8415887"></a>device__attribute_pageable_memory_access | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 157` |
| <a id="v-0dd638b09356"></a>device__attribute_pageable_memory_access_uses_host_page_tables | 0.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 158` |
| <a id="v-969a95629120"></a>device__attribute_sparse_cuda_array_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 167` |
| <a id="v-5c73c27ba14c"></a>device__attribute_surface_alignment | 512.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 169` |
| <a id="v-2cf221ce1b8b"></a>device__attribute_texture_alignment | 512.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 172` |
| <a id="v-18f4832716b8"></a>device__attribute_texture_pitch_alignment | 32.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 173` |
| <a id="v-72079c3e4c41"></a>device__attribute_total_constant_memory | 65536.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 174` |
| <a id="v-8a532c802ab2"></a>device__attribute_total_memory | 287416123392.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 175` |
| <a id="v-aa8d2d21eded"></a>visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC；2026-10-12T22:50:21Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/b300.measured.json) `/ (visible_bytes)` |
| <a id="v-798e81749403"></a>visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC；2026-11-05T23:44:00Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234400Z-ta-01M6Q1BPGET0ETMDBH4WR5Q56R.json) `/measured (visible_bytes)` |
| <a id="v-76e350042ecb"></a>visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC；2026-11-05T23:46:50Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234650Z-ta-01M6Q1HEMPAX3R3FWZM43NG4KR.json) `/measured (visible_bytes)` |
| <a id="v-c91abbaa2bf8"></a>visible_bytes | 287416123392 B | NVIDIA B300 SXM6 AC；2026-11-05T23:46:52Z；driver 610.57.04；CUDA 12.9 | [gpu004 原运行](https://github.com/gpu004/napkin-math-gpu/blob/f2b4f8fbb8ac1316f339a34f75c254aac5bd7bd7/profiles/repeats/b300/2026-11-05T234652Z-ta-01M6Q1HFDMYN52R84H4Y878ARR.json) `/measured (visible_bytes)` |
| <a id="v-6e694e399691"></a>total_mem_bytes | 287428640768 byte（字段定义） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/total_mem_bytes` |

</details>



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-6095c7f58ac1"></a>capacity_gb | 288 GB | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3 | [b300.json L79](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L79-L79) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-1b9e3c098dbb"></a>270 GB HBM3E，7.7 TB/s；TDP 可配置至 1,100 W。 | 发布表未说明 270 与 CUDA bytes 的换算，TDP 未给运行时电力和频率。 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) #page=5；单 GPU GPU Memory &#124; Bandwidth、Max Thermal Design Power / HGX B300 |



<a id="mig"></a>

### MIG 实例配置



**原厂 MIG profile 支持**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="mig-profile-374584b3d380"></a>B300 288 GB product | 1g.34gb 的 memory 1/8、SM 1/7，可 7 实例；7g.269gb 的 memory、SM、L2 标 Full，至多 1 实例。 profile 名；资源份额；实例数 | B300 288 GB product；原厂 MIG profile 支持；#b300-mig-profiles；Table 6 / MIG 1g.34gb，MIG 7g.269gb | [厂商原列](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-mig-profiles.html#b300-mig-profiles) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-0cb2debf0f5b"></a>1g.34gb 的 memory 1/8、SM 1/7，可 7 实例；7g.269gb 的 memory、SM、L2 标 Full，至多 1 实例。 | 269gb、34gb 是 profile 名。尚无证据显示 case 0 开启 MIG。 | [厂商原列](https://docs.nvidia.com/datacenter/tesla/mig-user-guide/620/supported-mig-profiles.html#b300-mig-profiles) #b300-mig-profiles；Table 6 / MIG 1g.34gb，MIG 7g.269gb |



<a id="details-numeric-behavior"></a>

### 精度、数值转换与输入宽度 · [正文](#numeric-behavior)



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-9c13e0895590"></a>B300 | FP4 (Tensor Core, FP32 Accumulate) | Peak TFLOPS / TOPS = 13,500 TOPS；With 2:4 Sparsity = 18,000 TOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)；原表本行用 TOPS；同一前史比较表改用 TFLOPS，厂商单卡列 18/14 PFLOPS，平台 dense 108÷8=13.5。 规格或系统对照见 H07。；Official DGX B300 system figures divided by 8 GPUs · [hardware_specs_b300.md L30](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L30) |



**原厂 Target ISA 变体界限**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="target-isa-2f08b0ab4e2e"></a>P07 | 8.8（ptx129 同锚）把 i8 排除在 family 兼容集合，仅列 sm_100a、sm_101a；9.2 保留该限制，另记 sm_101a 改名 sm_110a 并列 sm_110a。两版 i8 精确支持清单均未列 103a/f。 版本／格式／合同；数值及单位见原事实 | tcgen05.mma…kind::i8 / .ws | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma-ws) |



**原厂操作数合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-5688b83c5a55"></a>P08 | 基础 redux 7.0、要求 sm_80+；8.6 加 .f32、.abs/.NaN；f32 语法只有 min/max，8.8 起在 sm_100f 可用（P05）。相同 membermask、同助记符的 warp 内参与线程配合，有 NaN 选项时按具体条款。 版本／格式／合同；数值及单位见原事实 | redux.sync.{min,max}.f32 / redux.sync.add.{u32,s32} | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#changes-in-ptx-isa-8-8-family-specific-features) |



**原厂类型与目标**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-4d5b0333e873"></a>P09 | 四个 packed 操作从 ISA 8.6 起、目标 sm_100+。fma 语法需显式 rounding 修饰符（如 .rn），其余三个可选；max 条的语法为 f32/f64 等已列变体，无 max.f32x2。 版本／格式／合同；数值及单位见原事实 | {add,sub,mul,fma}.f32x2 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#floating-point-instructions-max) |



**原厂 base 浮点卷积语法**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="base-8ae1d3625021"></a>P10 | 不使用 block scale 的 f16、tf32、f8f6f4 可用 TMEM A 与 SMEM B；顺序为 .cta_group::1 或 ::2、.kind、.ashift、可选 A collector。M 只许 128/256；默认 discard，.ashift 与 A collector 的 use/fill 非法；按实际 kind 的合法 M/K。8.8 起 .ashift 随 sm_100f 家族（表 61）。 版本／格式／合同；数值及单位见原事实 | tcgen05.mma.cta_group.kind.ashift{.collector_usage} | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#changes-in-ptx-isa-8-8-family-specific-features) |



**原厂另一语法及独立指令**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-d3f662c3c436"></a>P11 | .ws 语法限定 .cta_group::1，B collector 是 b0–b3，语法没有 .ashift。独立 shift 支持 sm_103a，语法栏为 tcgen05.shift.cta_group.down，示例的 .down 位于 .cta_group 之前；每个 32-byte 单元向下一行，除末行外，taddr lane 对齐 32。 版本／格式／合同；数值及单位见原事实 | tcgen05.mma.ws；tcgen05.shift | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-shift) |



**原厂 blockscale 合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="blockscale-d34770eb2db7"></a>P16 | MXF4 E2M1×UE8M0 用 .block32；mxf4nvf4 的 UE8M0 可 block32 或 block16，UE4M3 用 block16。K=96 的 dense 形状在表 39 的非 .ws、group2、M=256 行，且限 sm_103a。 版本／格式／合同；数值及单位见原事实 | .kind::mxf4；.kind::mxf4nvf4 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) |



**原厂操作数形式**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-1a75511725a7"></a>P17 | SMEM A/B 的 .kind::mxf4 与 mxf4nvf4 以两个 4-bit 元素装一个字节，无填充；TMEM A 的 packing 亦为两个元素/byte。a-desc、b-desc 描述 SMEM，替换 A 为 a-tmem 指向 TMEM；scale-A/B-tmem 和 D 另给。 版本／格式／合同；数值及单位见原事实 | SS (a-desc,b-desc)；TS ([a-tmem],b-desc) | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) |



**原厂路径合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-c8040d7594d8"></a>P18 | global→shared::cta 或 shared::cluster 用 mbarrier::complete_tx::bytes，完成量为实际拷贝字节。反向 shared::cta→global 用 bulk_group。multicast 的 16-bit mask 以 cluster_ctarank 为位号，各目的 CTA 同一 dst 偏移。 版本／格式／合同；数值及单位见原事实 | cp.async.bulk.tensor；.mbarrier::complete_tx::bytes；.bulk_group | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor) |



**原厂 barrier 作用域**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="barrier-56e76f5b6d3d"></a>P19 | ::1 给各目的 CTA 相同 shared offset 的 mbarrier 发信号；::2 按源 mbar 所处分组的 CTA rank 奇偶，在目标与其 peer 之间选对应 parity 的 barrier。 版本／格式／合同；数值及单位见原事实 | .cta_group::1, .cta_group::2 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor) |



**原厂 store / phase 合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="store-phase-bd8da11c9051"></a>P20 | weak shared::cluster store 要求 destination 和 mbarrier 位于同 cluster 的同一 CTA，cluster 至少 2 CTA；完成按写入字节 complete-tx。阶段完成同时要求 pending arrivals=0 和 tx-count=0，之后进入下一 phase。 版本／格式／合同；数值及单位见原事实 | st.async.weak.shared::cluster；mbarrier phase | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-phase-completion) |



**原厂 CUDA Driver API 合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="cuda-driver--d87c558e9b3d"></a>P21 | CC≥9.0；tensorMap 对齐 64 B，rank 1–5（有 interleave 至少 3），base 通常 16 B 对齐、strides 为 16 B 倍数且 &lt;2^40。16U4_ALIGN16B 例外需 base/strides 各 32 B、globalDim[0] 为 128 倍数、boxDim[0]=128；16U4_ALIGN8B 要求 globalDim[0] 为 2 倍数。 版本／格式／合同；数值及单位见原事实 | cuTensorMapEncodeTiled | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-driver-api/group__CUDA__TENSOR__MEMORY.html#group__CUDA__TENSOR__MEMORY_1ga7c7d2aaac9e49294304e755e6f341d7) |



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-bcd0828c0533"></a>fp4 dense | 13500 TOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp4; raw engine=tensor-core; provenance=architecture-analysis; Official DGX B300 system figures divided by 8 GPUs | [b300.json L63](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L63-L63) |
| <a id="v-36ce3f7b571c"></a>fp4 sparse_2to4 | 18000 TOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp4; raw engine=tensor-core; provenance=architecture-analysis; Official DGX B300 system figures divided by 8 GPUs | [b300.json L65](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L65-L65) |



<details>
<summary>原件的适用条件（11 组）</summary>

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-7751e7fa2faa"></a>8.8（ptx129 同锚）把 i8 排除在 family 兼容集合，仅列 sm_100a、sm_101a；9.2 保留该限制，另记 sm_101a 改名 sm_110a 并列 sm_110a。两版 i8 精确支持清单均未列 103a/f。 | 广告单卡 INT8 TOPS 和 CC Tensor Core INT8 输入支持均无法给这一条 tcgen05 编译许可。静态汇编错误、原机实测要另立证据。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma-ws) #tcgen05-mma-instructions-mma；#tcgen05-mma-instructions-mma-ws；Target ISA Notes |
| <a id="v-aee4f488833f"></a>基础 redux 7.0、要求 sm_80+；8.6 加 .f32、.abs/.NaN；f32 语法只有 min/max，8.8 起在 sm_100f 可用（P05）。相同 membermask、同助记符的 warp 内参与线程配合，有 NaN 选项时按具体条款。 | 未列 redux.sync.add.f32；吞吐 1.70–1.71 和真依赖 31 cyc 保持原实测条件。PTX 不承诺 SASS 形态、时延或吞吐。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#changes-in-ptx-isa-8-8-family-specific-features) #parallel-synchronization-and-communication-instructions-redux-sync；#changes-in-ptx-isa-8-8-family-specific-features |
| <a id="v-9ff4ef90d720"></a>四个 packed 操作从 ISA 8.6 起、目标 sm_100+。fma 语法需显式 rounding 修饰符（如 .rn），其余三个可选；max 条的语法为 f32/f64 等已列变体，无 max.f32x2。 | 手册支持的 sub 另列；此处未反汇编。不能把类型支持换成 FFMA2 等一条 SASS 或任何实测速率。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#floating-point-instructions-max) #floating-point-instructions-add；#floating-point-instructions-sub；#floating-point-instructions-mul；#floating-point-instructions-fma；#floating-point-instructions-max |
| <a id="v-a20a8237e9df"></a>不使用 block scale 的 f16、tf32、f8f6f4 可用 TMEM A 与 SMEM B；顺序为 .cta_group::1 或 ::2、.kind、.ashift、可选 A collector。M 只许 128/256；默认 discard，.ashift 与 A collector 的 use/fill 非法；按实际 kind 的合法 M/K。8.8 起 .ashift 随 sm_100f 家族（表 61）。 | M128N128K16 对应的 kind 需回看。实际 PTX 拼写、是否正确移一次、SASS 对应 PC 各需同构建原件。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#changes-in-ptx-isa-8-8-family-specific-features) #tcgen05-mma-instructions-mma；卷积语法 3 和描述；#changes-in-ptx-isa-8-8-family-specific-features |
| <a id="v-96419902f893"></a>.ws 语法限定 .cta_group::1，B collector 是 b0–b3，语法没有 .ashift。独立 shift 支持 sm_103a，语法栏为 tcgen05.shift.cta_group.down，示例的 .down 位于 .cta_group 之前；每个 32-byte 单元向下一行，除末行外，taddr lane 对齐 32。 | 保留语法栏和例子的原顺序。H2 观测的 UTCSHIFT.DOWN 属其独立指令对象。融合的 PC/cubin 未给。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-instructions-tcgen05-shift) #tcgen05-mma-instructions-mma-ws；#tcgen05-instructions-tcgen05-shift |
| <a id="v-9a16ac48e70c"></a>MXF4 E2M1×UE8M0 用 .block32；mxf4nvf4 的 UE8M0 可 block32 或 block16，UE4M3 用 block16。K=96 的 dense 形状在表 39 的非 .ws、group2、M=256 行，且限 sm_103a。 | 按 K 与版本区分 .block32 与旧 .scale_vec::2X 的 target notes。D 为 f32 的 blockscaled 类型与 P14 的非 blockscaled 分开。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) #tcgen05-mma-scale-valid-comb-detail；#tcgen05-kind-shapes；#tcgen05-matrix-shape-target-isa-note |
| <a id="v-124d10a4918d"></a>SMEM A/B 的 .kind::mxf4 与 mxf4nvf4 以两个 4-bit 元素装一个字节，无填充；TMEM A 的 packing 亦为两个元素/byte。a-desc、b-desc 描述 SMEM，替换 A 为 a-tmem 指向 TMEM；scale-A/B-tmem 和 D 另给。 | SS/TS 为本文按操作数记法；无独立官方 SS/TS TFLOPS。吞吐、转置和布局跟具体 descriptor 及探针。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) #tcgen05-packing-formats-mxf4-smem；#tcgen05-packing-formats-mxf4-tmem；#tcgen05-mma-instructions-mma / operand description |
| <a id="v-f8ac954ae962"></a>global→shared::cta 或 shared::cluster 用 mbarrier::complete_tx::bytes，完成量为实际拷贝字节。反向 shared::cta→global 用 bulk_group。multicast 的 16-bit mask 以 cluster_ctarank 为位号，各目的 CTA 同一 dst 偏移。 | 描述功能上的送达集合，既未返回 DRAM 事务数，也不能把 mask 位数直接折为 HBM 读取节省。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor) #data-movement-and-conversion-instructions-cp-async-bulk-tensor；completion mechanism 表和 multicast 段 |
| <a id="v-5458394c6112"></a>::1 给各目的 CTA 相同 shared offset 的 mbarrier 发信号；::2 按源 mbar 所处分组的 CTA rank 奇偶，在目标与其 peer 之间选对应 parity 的 barrier。 | 需要核原例实际 .cta_group、mask、mbar 地址和源/目的 CTA。多播同一输入不能推出 L2 命中或全板速率。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#data-movement-and-conversion-instructions-cp-async-bulk-tensor) #data-movement-and-conversion-instructions-cp-async-bulk-tensor；.multicast::cluster 的 .cta_group::1/2 子项 |
| <a id="v-d6c8eb070fa9"></a>weak shared::cluster store 要求 destination 和 mbarrier 位于同 cluster 的同一 CTA，cluster 至少 2 CTA；完成按写入字节 complete-tx。阶段完成同时要求 pending arrivals=0 和 tx-count=0，之后进入下一 phase。 | 这条 store 可指向 peer；未授权把它的目的 CTA 条件当作所有 TMA load 变体的要求。H2 local/peer 的自相矛盾按 前期资料 更正。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#parallel-synchronization-and-communication-instructions-mbarrier-phase-completion) #data-movement-and-conversion-instructions-st-async；#parallel-synchronization-and-communication-instructions-mbarrier-phase-completion |
| <a id="v-de7cd3efe2b0"></a>CC≥9.0；tensorMap 对齐 64 B，rank 1–5（有 interleave 至少 3），base 通常 16 B 对齐、strides 为 16 B 倍数且 &lt;2^40。16U4_ALIGN16B 例外需 base/strides 各 32 B、globalDim[0] 为 128 倍数、boxDim[0]=128；16U4_ALIGN8B 要求 globalDim[0] 为 2 倍数。 | 这些是具名 TensorMap 枚举的要求。调用方选 packed-scalar 还是字节描述符应依其源码，不据类型名反推。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-driver-api/group__CUDA__TENSOR__MEMORY.html#group__CUDA__TENSOR__MEMORY_1ga7c7d2aaac9e49294304e755e6f341d7) #group__CUDA__TENSOR__MEMORY_1ga7c7d2aaac9e49294304e755e6f341d7；cuTensorMapEncodeTiled Parameters/Description |

</details>



**逻辑宽度**

| 输入 | 每元素载荷 | 来源和条件 |
| --- | --- | --- |
| <a id="payload-fp8"></a>`fp8` | 1.0 B/elem | `get q:code/facts.bytes_per_elem.fp8` · reference-derived，逻辑 payload，scale、对齐及内存事务各自计。 |
| <a id="payload-int8"></a>`int8` | 1.0 B/elem | `get q:code/facts.bytes_per_elem.int8` · reference-derived，逻辑 payload，scale、对齐及内存事务各自计。 |



<a id="occupancy"></a>

### 驻留与资源分配



**API 实例的启动资源**

| 配置或入口 | 实际字段、单位与限制 | 原件 |
| --- | --- | --- |
| <a id="api-adb6669a049e"></a>cfbi::rows_kernel | ctas_per_sm=2 CTA/SM；dynamic_smem=0 B；label=api；registers=128 regs/thread；static_smem=8192 B；threads=256 | [作者决策记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/0` |
| <a id="api-6075a444b1e3"></a>cfbi::ref::rows_kernel | ctas_per_sm=6 CTA/SM；dynamic_smem=0 B；label=api；registers=40 regs/thread；static_smem=8192 B；threads=256 | [作者决策记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json) `/budget_table/api_instances/b300/1` |



<details>
<summary>工作负载、架构或预算条件（14 组）</summary>

[作者决策记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json)

| 配置或入口 | 实际字段、单位与限制 | 原件 |
| --- | --- | --- |
| <a id="v-4336b4aa5569"></a>carveout/b300 | kernel=cfbi::rows_kernel；label=measured；reports=6；shared_mem_config_bytes=65536 | `/budget_table/carveout/b300` |
| <a id="v-48b12aa3a702"></a>launch/b300 | commit=800250b；dynamic_smem=0 B；label=source；path=csrc/cfbi/cfbi_launch.cu；threads=256 | `/budget_table/launch/b300` |
| <a id="v-d5e823e2e2e8"></a>production/b300 | arch=sm_103a | `/budget_table/production/b300` |
| <a id="v-64fefb5b8b79"></a>production/b300/base | label=compiler；registers=128 regs/thread；same_as_conda=True；spill_loads=8；spill_stores=12；stack=112；static_smem=8192 B | `/budget_table/production/b300/base` |
| <a id="v-ec090280b320"></a>production/b300/reference | label=compiler；registers=40 regs/thread；same_as_conda=False；spill_loads=0；spill_stores=0；stack=0；static_smem=8192 B | `/budget_table/production/b300/reference` |
| <a id="v-0a98ca5c8f56"></a>b300 | commit=800250b；label=api；registers_per_sm=65536；reserve_per_cta=1024；shared_per_sm=233472；sm_count=148；threads_per_sm=2048 | `/budget_table/devices/sm_103a` |
| <a id="v-591314c5cfea"></a>base | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=api；dynamic_bytes=0；formula=row_smem；l1_after_measured_carveout_bytes=196608；l1_after_measured_carveout_label=model；l1_label=arithmetic；l1_upper_bound_bytes=243712；label=compiler；per_cta_bytes=9216；slack_bytes=215040；static_bytes=8192；static_within_cap=True；two_ctas_bytes=18432；two_ctas_fit=True | `/budget_table/configurations/sm_103a/0` |
| <a id="v-cb2a0ab12e3e"></a>e_tile | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=67584；formula=row_smem + e_tile；l1_label=arithmetic；l1_upper_bound_bytes=108544；label=arithmetic；per_cta_bytes=76800；slack_bytes=79872；static_bytes=8192；static_within_cap=True；two_ctas_bytes=153600；two_ctas_fit=True | `/budget_table/configurations/sm_103a/1` |
| <a id="v-4598744b2b52"></a>kd_tile | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=0；formula=row_smem + kd_tile；l1_label=arithmetic；l1_upper_bound_bytes=178176；label=arithmetic；per_cta_bytes=41984；slack_bytes=149504；static_bytes=40960；static_within_cap=True；two_ctas_bytes=83968；two_ctas_fit=True | `/budget_table/configurations/sm_103a/2` |
| <a id="v-4081638266c8"></a>a_fragments | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=0；formula=row_smem + a_fragments；l1_label=arithmetic；l1_upper_bound_bytes=231424；label=arithmetic_with_plan_estimate；per_cta_bytes=15360；slack_bytes=202752；static_bytes=14336；static_within_cap=True；two_ctas_bytes=30720；two_ctas_fit=True | `/budget_table/configurations/sm_103a/3` |
| <a id="v-e88049925d37"></a>e_tile_a_fragments | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=67584；formula=row_smem + e_tile + a_fragments；l1_label=arithmetic；l1_upper_bound_bytes=96256；label=arithmetic_with_plan_estimate；per_cta_bytes=82944；slack_bytes=67584；static_bytes=14336；static_within_cap=True；two_ctas_bytes=165888；two_ctas_fit=True | `/budget_table/configurations/sm_103a/4` |
| <a id="v-c651e4e32aba"></a>e_tile_kd_tile_aliased_with_a_fragments | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=67584；formula=row_smem + e_tile + max(kd_tile, a_fragments)；l1_label=arithmetic；l1_upper_bound_bytes=43008；label=arithmetic_with_plan_estimate；per_cta_bytes=109568；slack_bytes=14336；static_bytes=40960；static_within_cap=True；two_ctas_bytes=219136；two_ctas_fit=True | `/budget_table/configurations/sm_103a/5` |
| <a id="v-4d7f39014b68"></a>e_tile_kd_tile_a_fragments_without_alias | ctas_per_sm=2 CTA/SM；ctas_per_sm_label=arithmetic_at_the_register_ceiling；dynamic_bytes=67584；formula=row_smem + e_tile + kd_tile + a_fragments；l1_label=arithmetic；l1_upper_bound_bytes=30720；label=arithmetic_with_plan_estimate；per_cta_bytes=115712；slack_bytes=2048；static_bytes=47104；static_within_cap=True；two_ctas_bytes=231424；two_ctas_fit=True | `/budget_table/configurations/sm_103a/6` |
| <a id="v-5b0a9cf73704"></a>/meta/devices/b300 | cc=10.3；gating=True；gpu=NVIDIA B300 SXM6 AC；sm_count=148 | `/meta/devices/b300` |

</details>



<details>
<summary>独立编译实例（13 组）</summary>

[作者决策记录](https://github.com/junyimei/FlashKDA/blob/ea8683469a7ab9a0f4241c8ecd8a1aab0cd28bb0/docs/cfbi-decode-decision-record.json)

| 配置 / 入口 | 寄存器与静态 SMEM | spill loads / stores / stack（原字段） | 适用条件和来源 |
| --- | --- | --- | --- |
| <a id="v-fa3d156a7033"></a>base / cfbi::rows_kernel | 128 regs/thread；static 8192 B | 8 / 12 / 112 | the optimised row engine of the base tree · compiler · `7ebb5892843b556342652c753343e66f2289f66e` ·  `/budget_table/compiled/sm_103a/0` |
| <a id="v-a86731f6f4a9"></a>trims / cfbi::rows_kernel | 128 regs/thread；static 8192 B | 24 / 32 / 24 | the trims prototype as committed · compiler · gate_excess/0=spill_loads；gate_excess/1=spill_stores；prototype=row-critical-path-re-pipelining；step=trims · `3362c169aad5c7e7afd7544846b93acf595a584f` ·  `/budget_table/compiled/sm_103a/1` |
| <a id="v-d93a207cf785"></a>e_tile_with_paired_m_loads / cfbi::rows_kernel | 128 regs/thread；static 8192 B | 232 / 428 / 336 | the staged E tile prototype as committed: it also carries the paired-column loads of the M tiles, which are not part of the tile step · compiler · gate_excess/0=stack；gate_excess/1=spill_loads；gate_excess/2=spill_stores；prototype=coalesced-state-access-path；step=e_tile · `3a3fdd50b7b99e7d19c22df0545935b01f99c930` ·  `/budget_table/compiled/sm_103a/2` |
| <a id="v-b15c2e1e8c5e"></a>kd_tile / cfbi::rows_kernel | 128 regs/thread；static 40960 B | 60 / 152 / 160 | the chunk-end KD tile prototype as committed · compiler · gate_excess/0=stack；gate_excess/1=spill_loads；gate_excess/2=spill_stores；prototype=chunk-end-row-offload；step=kd_tile · `a5a930aed45605fcb1f62986b70e8b58b8c45f94` ·  `/budget_table/compiled/sm_103a/3` |
| <a id="v-5ad0893b7f7f"></a>single_launch_off / cfbi::rows_kernel&lt;Lb0E&gt; | 128 regs/thread；static 8192 B | 8 / 12 / 112 | the single-launch prototype with the decode path compiled out · compiler · prototype=launch-chain-collapse；step=single_launch · `363c39bf8c5381ee3059d48c548d128b1b3b2b42` ·  `/budget_table/compiled/sm_103a/4` |
| <a id="v-aa7abf5f8e52"></a>single_launch_on / cfbi::rows_kernel&lt;Lb1E&gt; | 128 regs/thread；static 8192 B | 0 / 0 / 96 | the single-launch prototype with the decode path compiled in · compiler · prototype=launch-chain-collapse；step=single_launch · `363c39bf8c5381ee3059d48c548d128b1b3b2b42` ·  `/budget_table/compiled/sm_103a/5` |
| <a id="v-258de6f4acae"></a>operand_swap_off / cfbi::rows_kernel&lt;Lb0E&gt; | 128 regs/thread；static 8192 B | 8 / 12 / 112 | the operand-swap prototype with the swap compiled out · compiler · prototype=operand-swapped-mma-tiles；step=operand_swap · `a8820262da1c6f220e36630531cdb7f9ab167bfd` ·  `/budget_table/compiled/sm_103a/6` |
| <a id="v-16abcb6652e9"></a>operand_swap_on / cfbi::rows_kernel&lt;Lb1E&gt; | 128 regs/thread；static 8192 B | 16 / 20 / 48 | the operand-swap prototype with the swap compiled in · compiler · gate_excess/0=spill_loads；gate_excess/1=spill_stores；prototype=operand-swapped-mma-tiles；step=operand_swap · `a8820262da1c6f220e36630531cdb7f9ab167bfd` ·  `/budget_table/compiled/sm_103a/7` |
| <a id="v-323c47059cfb"></a>value_split_128 / cfbi::rows_kernel&lt;Li128E&gt; | 128 regs/thread；static 8192 B | 8 / 12 / 112 | the value-split prototype with one slice of 128 value columns · compiler · prototype=value-split-decode-ctas；step=value_split · `013d2d442d0751dec7aa71457fd3db7274a9f7dc` ·  `/budget_table/compiled/sm_103a/8` |
| <a id="v-7ec5c2d08830"></a>value_split_64 / cfbi::rows_kernel&lt;Li64E&gt; | 128 regs/thread；static 8192 B | 12 / 12 / 80 | the value-split prototype with slices of 64 value columns · compiler · gate_excess/0=spill_loads；prototype=value-split-decode-ctas；step=value_split · `013d2d442d0751dec7aa71457fd3db7274a9f7dc` ·  `/budget_table/compiled/sm_103a/9` |
| <a id="v-8ba4c51739b3"></a>value_split_32 / cfbi::rows_kernel&lt;Li32E&gt; | 128 regs/thread；static 8192 B | 12 / 12 / 80 | the value-split prototype with slices of 32 value columns · compiler · gate_excess/0=spill_loads；prototype=value-split-decode-ctas；step=value_split · `013d2d442d0751dec7aa71457fd3db7274a9f7dc` ·  `/budget_table/compiled/sm_103a/10` |
| <a id="v-6bebb35c078d"></a>value_split_16 / cfbi::rows_kernel&lt;Li16E&gt; | 128 regs/thread；static 8192 B | 24 / 32 / 96 | the value-split prototype with slices of 16 value columns · compiler · gate_excess/0=spill_loads；gate_excess/1=spill_stores；prototype=value-split-decode-ctas；step=value_split · `013d2d442d0751dec7aa71457fd3db7274a9f7dc` ·  `/budget_table/compiled/sm_103a/11` |
| <a id="v-e33a91126d6e"></a>reference / cfbi::ref::rows_kernel | 48 regs/thread；static 8192 B | 0 / 0 / 0 | the frozen reference row engine · compiler · `7ebb5892843b556342652c753343e66f2289f66e` ·  `/budget_table/compiled/sm_103a/12` |

</details>



<a id="details-on-chip-memory"></a>

### 片上存储 · [正文](#on-chip-memory)


<a id="reading-bus-l2"></a>

Moral 与 CycleScope 都给 7,680 bit 内存接口和 132,644,864 B L2，即 126.5 MiB。H1 旧档则写 4,096 bit、126 MB。 缺旧值的实物、精确 L2 口径或另一 SKU 证据。不据此重命名历史卡。


<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（11 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-291603109fc7"></a>B300 | L2 Cache | Value = 126 MB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications；旧 MB 与 132644864 B 的设备字段单位不同；后者为 126.5 MiB。 · [hardware_specs_b300.md L40](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L40) |
| <a id="v-cc0d7eb48281"></a>B300 | Register File per SM | Value = 256 KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L60](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L60) |
| <a id="v-dc1de6c97111"></a>B300 | L1 | Shared Memory per SM / Value = Not published on the cited DGX B300 product page; query the CUDA device attribute at runtime instead of reusing SM120's 128 KB value B, KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L61](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L61) |
| <a id="v-f5695707d6d3"></a>B300 | Total Register File | Value = 40,960 KB | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Compute Units · [hardware_specs_b300.md L62](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L62) |
| <a id="v-4df1e5b26a7d"></a>Blackwell Ultra / SM103 | Register File per SM | Value = 256 KB | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Core constraint for register pressure and occupancy · [hardware_specs_b300.md L100](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L100) |
| <a id="v-7084f4a613ce"></a>Blackwell Ultra / SM103 | Max Registers per Thread | Value = 255 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；Register spill threshold · [hardware_specs_b300.md L101](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L101) |
| <a id="v-ccc4a4e62f97"></a>Blackwell Ultra / SM103 | L1 | Shared Memory per SM / Value = Verify with the CUDA device attributes for the deployed B300 | Blackwell Ultra Architecture Key Parameters (sm_103) / Execution Units；The cited SM100 and SM120 limits must not be silently reused for SM103 · [hardware_specs_b300.md L102](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L102) |
| <a id="v-2666ffb89031"></a>B300 | TMEM | SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L115](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L115) |
| <a id="v-eb227d930a0c"></a>Blackwell Ultra / SM103 | Shared Memory | Size = Runtime-reported SM103 value；Bandwidth/Latency = High throughput Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy；Query capacity before selecting pipeline depth · [hardware_specs_b300.md L125](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L125) |
| <a id="v-01f6848966e1"></a>Blackwell Ultra / SM103 | L1/TEX Cache | Size = Shares physical SRAM with Shared Memory；Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy；Automatic caching of global loads · [hardware_specs_b300.md L126](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L126) |
| <a id="v-fd30082bb6a7"></a>Blackwell Ultra / SM103 | L2 Cache | Size = 126 MB；Bandwidth/Latency = Medium Bandwidth/Latency | Blackwell Ultra Architecture Key Parameters (sm_103) / Memory Hierarchy；Very large L2 benefits working set locality · [hardware_specs_b300.md L127](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L127) |

</details>



**原厂架构资源上限**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-030072f30820"></a>CC 10.x | 每 SM 与每 block 均最多 64 K × 32-bit 寄存器；每线程最多 255。SM 共享内存 228 KB，单 block 227 KB；bank 32；统一数据缓存 256 KB，可配置 SMEM carveout。 32-bit 寄存器；KB；bank 数 | CC 10.x；原厂架构资源上限；#compute-capabilities-table-memory-information-per-compute-capability；#compute-capabilities-table-shared-memory-capacity-per-compute-capability | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-shared-memory-capacity-per-compute-capability) |



**采集实例或工作负载**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-0b3709c4c0ba"></a>device__attribute_global_l1_cache_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 46` |
| <a id="v-24e1bf117c17"></a>device__attribute_l2_cache_size | 132644864.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 74` |
| <a id="v-0055897d3416"></a>device__attribute_l2s_count | 192.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 75` |
| <a id="v-4cbf95c72066"></a>device__attribute_local_l1_cache_supported | 1.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 78` |
| <a id="v-e077903234da"></a>device__attribute_max_persisting_l2_cache_size | 82903040.00 CSV 单位行为空；byte（字段定义） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 92` |
| <a id="v-0f72d389dce6"></a>device__attribute_num_l2s_per_fbp | 12.00 CSV 单位行为空 | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 153` |
| <a id="v-f4550d292b60"></a>l2_cache_bytes | 132644864 byte（字段定义） | NVIDIA B300 SXM6 AC；两版本字段 driver_version/cuda_version 均为 13.2，不能解读为 Linux 驱动分支。 | `8cc965b1593e5e050b178bb62fbbdc9be0d184e8:examples/captures/blackwell/CUF-DSL-DENSE-F16-2CTA-C02/device.json#/l2_cache_bytes` |



**固定历史资料的原卡与字段**

适用范围：b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-b6755a2825c3"></a>l2_cache_mb | 126 MB | [b300.json L80](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L80-L80) |
| <a id="v-6e2e7138ef2b"></a>register_file_kb_per_sm | 256 KB/SM | [b300.json L93](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L93-L93) |
| <a id="v-4e1305640304"></a>shared_memory_kb_per_sm | None KB/SM | [b300.json L94](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L94-L94) |
| <a id="v-619a882f3764"></a>register_file_kb_total | 40960 KB | [b300.json L95](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L95-L95) |
| <a id="v-28b7c7972c21"></a>shared_memory_kb_per_sm | 源缺；部署时查询设备属性 KB/SM | [b300.json L99](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L99-L99) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-885606b6c5a9"></a>每 SM 与每 block 均最多 64 K × 32-bit 寄存器；每线程最多 255。SM 共享内存 228 KB，单 block 227 KB；bank 32；统一数据缓存 256 KB，可配置 SMEM carveout。 | KB 按原表；脚注 3 要求超过 48 KB/block 时采用动态共享内存并显式 opt-in。上限不能直接替代 kernel 分配数。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-table-shared-memory-capacity-per-compute-capability) #compute-capabilities-table-memory-information-per-compute-capability；#compute-capabilities-table-shared-memory-capacity-per-compute-capability |



<a id="details-power-thermal"></a>

### 功耗、稳态和温度 · [正文](#power-thermal)


<a id="reading-power"></a>

HGX 的 1,100 W 为可配置单卡 TDP。Moral 同机两种 BF16 UMMA 工作负载在 10 s 预热后的 30 s 窗口报 1,095.545416 与 1,091.374057 W。其三个 campaign 各保留遥测窗口。DGX 系统额定供电为 14.5 kW（母排）或 15.1 kW（PSU），标准 10 RU 系统为风冷。 旧稿把液冷写成普遍要求，DGX 风冷构成反例。对特定 L20D 部署仍需现场交付规格。


**固定测量或模型曲线的逐点值**

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-4f37cb9c81ff"></a>`steady_thermal.by_load.duty015.items` | 0→1.9048，1→1.9048，2→1.9049，3→1.9049 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.duty015.items[0]` · `q:arch/steady_thermal.by_load.duty015.items` + 表内方括号下标 |
| <a id="v-2139e09f8733"></a>`steady_thermal.by_load.duty030.items` | 0→1.9043，1→1.9048，2→1.9047，3→1.9049 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.duty030.items[0]` · `q:arch/steady_thermal.by_load.duty030.items` + 表内方括号下标 |
| <a id="v-db6967befd05"></a>`steady_thermal.by_load.duty060.items` | 0→1.9046，1→1.9048，2→1.9047，3→1.9044 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.duty060.items[0]` · `q:arch/steady_thermal.by_load.duty060.items` + 表内方括号下标 |
| <a id="v-61eff26db990"></a>`steady_thermal.by_load.duty090.items` | 0→1.9048，1→1.9049，2→1.9048，3→1.9049 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.duty090.items[0]` · `q:arch/steady_thermal.by_load.duty090.items` + 表内方括号下标 |
| <a id="v-741c750fb471"></a>`steady_thermal.by_load.fma_pure.items` | 0→2.0309，1→2.0308，2→2.0309，3→2.0309 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.fma_pure.items[0]` · `q:arch/steady_thermal.by_load.fma_pure.items` + 表内方括号下标 |
| <a id="v-f41e9a7e7889"></a>`steady_thermal.by_load.mem_pure.items` | 0→2.0322，1→2.0324，2→2.0324，3→2.0324 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.mem_pure.items[0]` · `q:arch/steady_thermal.by_load.mem_pure.items` + 表内方括号下标 |
| <a id="v-8901bc52689c"></a>`steady_thermal.by_load.mma_pure.items` | 0→1.9048，1→1.9049，2→1.904，3→1.9048，4→1.9048 | 原 unit 未列；采用返回下标，物理轴需回原测具名工况 · unknown；须按原证据身份使用 | `get q:arch/steady_thermal.by_load.mma_pure.items[0]` · `q:arch/steady_thermal.by_load.mma_pure.items` + 表内方括号下标 |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-9e7b4b132caa"></a>clocks.cudacore_ghz | 2.028 GHz measured | dimensions=[2.028 GHz] | `get q:arch/clocks.cudacore_ghz` |
| <a id="v-191353ad4fbe"></a>clocks.nominal_ghz | 2.032 measured | — | `get q:arch/clocks.nominal_ghz` |
| <a id="v-998927a45b51"></a>clocks.tensor_ghz | 1.902 GHz measured | dimensions=[1.902 GHz] | `get q:arch/clocks.tensor_ghz` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-7786ca8e3053"></a>steady_thermal.cross_gpu.todo | [gpu0, gpu1, gpu3, gpu4, gpu6, gpu7] unknown | — | `get q:arch/steady_thermal.cross_gpu.todo` |



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-3d257c1f9f8e"></a>facts._build_b300.clocks.cudacore_ghz | 2.028 unknown；代码/跨架构表 | `get q:code/facts._build_b300.clocks%2Ecudacore_ghz` |
| <a id="v-189634220658"></a>facts._build_b300.clocks.nominal_ghz | 2.032 unknown；代码/跨架构表 | `get q:code/facts._build_b300.clocks%2Enominal_ghz` |
| <a id="v-6de28f6bcb3e"></a>facts._build_b300.clocks.tensor_ghz | 1.902 unknown；代码/跨架构表 | `get q:code/facts._build_b300.clocks%2Etensor_ghz` |



<details>
<summary>参数选择（9 组）</summary>

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-40e52eb5f41a"></a>gpu.sm_clock_domain.frequency_mhz | 2028 measured | [clock64] | `get q:l2/gpu.sm_clock_domain.frequency_mhz` |
| <a id="v-fa8f26c5d60e"></a>gpu.sm_clock_domain.nominal_max_boost_mhz | 2032 measured | — | `get q:l2/gpu.sm_clock_domain.nominal_max_boost_mhz` |
| <a id="v-111a5de1bfd6"></a>gpu.sm_clock_domain.scope | SM 的整数、FP32、LSU、SFU 和张量执行采用共享的 SM 时钟。负载会改变有效频率。 unknown | — | `get q:l2/gpu.sm_clock_domain.scope` |
| <a id="v-00632d9dcab5"></a>gpu.sm_clock_domain.sustained_under_fma_mhz | 2028 measured | — | `get q:l2/gpu.sm_clock_domain.sustained_under_fma_mhz` |
| <a id="v-9dd7d8aa9480"></a>gpu.sm_clock_domain.sustained_under_mma_mhz | 1902 measured | — | `get q:l2/gpu.sm_clock_domain.sustained_under_mma_mhz` |
| <a id="v-d6a617a1f356"></a>gpu.tc_clock_domain.frequency_mhz | 1902 measured | [clock64] | `get q:l2/gpu.tc_clock_domain.frequency_mhz` |
| <a id="v-3fca8b6ef243"></a>gpu.tc_clock_domain.nominal_max_boost_mhz | 2032 measured | — | `get q:l2/gpu.tc_clock_domain.nominal_max_boost_mhz` |
| <a id="v-7c673b3f587b"></a>gpu.tc_clock_domain.scope | 该条按 MMA 引起的 SM DVFS 降频解释张量有效时钟。时钟拓扑与不同负载下观察到的 GHz 分开写。 unknown | — | `get q:l2/gpu.tc_clock_domain.scope` |
| <a id="v-b6069db63d51"></a>gpu.tc_clock_domain.separate_from_sm_clock | false measured | — | `get q:l2/gpu.tc_clock_domain.separate_from_sm_clock` |

</details>



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-542bfe628751"></a>B300 | TDP | Value = Up to 1,100 W (architecture-analysis value; verify the deployed platform) | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications · [hardware_specs_b300.md L41](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L41) |
| <a id="v-9b71c437f21b"></a>B300 | Cooling | Value = Liquid-cooled | NVIDIA B300 Data Center GPU (GB300 / sm_103) / Memory Specifications；历史液冷断言遇到 DGX B300 的 10 RU 风冷系统，对应板型须另证。 规格或系统对照见 H20。 · [hardware_specs_b300.md L43](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L43) |
| <a id="v-2f52983b5da2"></a>B300 | TDP | B300 (GB300 / sm_103) = Up to 1,100 W (provisional) | B300 vs B200 Key Differences · [hardware_specs_b300.md L79](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L79) |
| <a id="v-d291e4478199"></a>B300 | Cooling | B300 (GB300 / sm_103) = Liquid-cooled | B300 vs B200 Key Differences · [hardware_specs_b300.md L80](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L80) |



<details>
<summary>采集实例或工作负载（14 组）</summary>

[Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz)

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-62503e14710a"></a>device__attribute_clock_rate | 2032000.00 CSV 单位行为空；kHz（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 26` |
| <a id="v-1d271c487ccd"></a>device__attribute_max_gpu_frequency_khz | 2032000.00 CSV 单位行为空；kHz（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 85` |
| <a id="v-3a2f5f477f92"></a>device__attribute_max_mem_frequency_khz | 3996000.00 CSV 单位行为空；kHz（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 91` |
| <a id="v-a36bd5e8406c"></a>device__attribute_memory_clock_rate | 3996000.00 CSV 单位行为空；kHz（设备属性） | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 34/34 同一研究机报告、原 CSV 与重导入一致；设备级字段 | `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep；同名作者 CSV row 3 col 145` |
| <a id="v-72661fda1fbd"></a>mean_power_w | 1095.545416 W | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_1sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:2#mean_power_w` |
| <a id="v-ca0ad469eae7"></a>mean_sm_clock_mhz | 1901.768066 MHz | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_1sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:2#mean_sm_clock_mhz` |
| <a id="v-fef60d6c880c"></a>mean_temperature_c | 66.632512 °C | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_1sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:2#mean_temperature_c` |
| <a id="v-2f6d51b9ece5"></a>mean_sustained_tflops | 2102.002628 TFLOP/s | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_1sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:2#mean_sustained_tflops` |
| <a id="v-de5cf6ade4d1"></a>minimum_gpu_duty_fraction | 0.999515 fraction | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_1sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:2#minimum_gpu_duty_fraction` |
| <a id="v-ae0eeb0db85e"></a>mean_power_w | 1091.374057 W | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_2sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:3#mean_power_w` |
| <a id="v-02368bee7800"></a>mean_sm_clock_mhz | 1919.279685 MHz | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_2sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:3#mean_sm_clock_mhz` |
| <a id="v-eb8a0d20f9e9"></a>mean_temperature_c | 64.119933 °C | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_2sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:3#mean_temperature_c` |
| <a id="v-974d5ba37a13"></a>mean_sustained_tflops | 2100.580827 TFLOP/s | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_2sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:3#mean_sustained_tflops` |
| <a id="v-31fca0615fc0"></a>minimum_gpu_duty_fraction | 0.999508 fraction | Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 umma_2sm；全卡 sustained；预热 10000 ms，采样 30000 ms，三 campaign，power limit 1100 W。 | `analysis/umma_power.csv:3#minimum_gpu_duty_fraction` |

</details>



**ATH 原授权实例与模型**

适用范围：ATH B300 / sm_103 系列；原机/编译版本只取该键明示内容。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="ath-1df945ffec99"></a>facts._build_b300.clocks.cudacore_ghz | 2.028 | `get q:code/facts._build_b300.clocks%2Ecudacore_ghz` |
| <a id="ath-16c5d742f1c9"></a>facts._build_b300.clocks.nominal_ghz | 2.032 | `get q:code/facts._build_b300.clocks%2Enominal_ghz` |
| <a id="ath-3b4c3745ff0f"></a>facts._build_b300.clocks.tensor_ghz | 1.902 | `get q:code/facts._build_b300.clocks%2Etensor_ghz` |
| <a id="ath-3edbf205a6ed"></a>gpu.sm_clock_domain.scope | text_chars=55 | `get q:l2/gpu.sm_clock_domain.scope` |
| <a id="ath-6c4f8dcce899"></a>gpu.tc_clock_domain.scope | text_chars=50 | `get q:l2/gpu.tc_clock_domain.scope` |



<a id="resource-registers"></a>

### resource registers



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-0df4a8bec95d"></a>capacity.registers.alloc_unit | 256 reg32/warp measured | workload=[warp 取整单元] | `get q:arch/capacity.registers.alloc_unit` |
| <a id="v-8db1eb998b15"></a>capacity.registers.budget_scope | per_sm measured | — | `get q:arch/capacity.registers.budget_scope` |
| <a id="v-e7d82a41e480"></a>capacity.registers.setmaxnreg_range · /value/0 | 24 reg32/thread measured | — | `get q:arch/capacity.registers.setmaxnreg_range` |
| <a id="v-3b782aad5c7f"></a>capacity.registers.setmaxnreg_range · /value/1 | 256 reg32/thread measured | — | `get q:arch/capacity.registers.setmaxnreg_range` |
| <a id="v-801b4911d7fe"></a>capacity.registers.total | 65536 reg32/SM measured | — | `get q:arch/capacity.registers.total` |



<a id="resource-smem"></a>

### resource smem



**固定测量或模型曲线的逐点值**

| 确切原字段 | 返回下标 → 原值 | 单位、证据与独立的测量轴 | 回查一个实见点 |
| --- | --- | --- | --- |
| <a id="v-757257ad9cae"></a>`capacity.smem.effective_l1_kb.curve.items` | 0→240，1→240，2→208，3→160，4→128，5→96 | 原单位 KB · unknown；须按原证据身份使用 | `get q:arch/capacity.smem.effective_l1_kb.curve.items[0]` · `q:arch/capacity.smem.effective_l1_kb.curve.items` + 表内方括号下标 |
| <a id="v-cf2680183c43"></a>`capacity.smem.effective_l1_kb.curve.items` | 6→56，7→24，8→24 | 原单位 KB · unknown；须按原证据身份使用 | `get q:arch/capacity.smem.effective_l1_kb.curve.items[6]` · `q:arch/capacity.smem.effective_l1_kb.curve.items` + 表内方括号下标 |



<details>
<summary>参数选择（12 组）</summary>

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-d11c1933882c"></a>capacity.smem.budget_scope | per_sm measured | — | `get q:arch/capacity.smem.budget_scope` |
| <a id="v-4651a8a645ca"></a>capacity.smem.carveout_step | 32 KB_of_L1_per_12.5pct_carveout measured | probe=[carveout_probe]，dimensions=[288 KB] | `get q:arch/capacity.smem.carveout_step` |
| <a id="v-8c4bd8d0bd7b"></a>capacity.smem.effective_l1_kb | KB 无单标量；measured | probe=[carveout_probe] | `get q:arch/capacity.smem.effective_l1_kb` |
| <a id="v-ad31589b2ce5"></a>capacity.smem.effective_l1_kb.derived_unified_l1_smem_kb | 256 KB measured | — | `get q:arch/capacity.smem.effective_l1_kb.derived_unified_l1_smem_kb` |
| <a id="v-1424e2db46e2"></a>capacity.smem.granularity_bytes | 128 B measured | — | `get q:arch/capacity.smem.granularity_bytes` |
| <a id="v-7a7eac018139"></a>capacity.smem.max_dynamic_smem_1cta_bytes | 232448 B measured | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] | `get q:arch/capacity.smem.max_dynamic_smem_1cta_bytes` |
| <a id="v-ec1854bb8604"></a>capacity.smem.max_dynamic_smem_2cta_bytes | 115712 B measured | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] | `get q:arch/capacity.smem.max_dynamic_smem_2cta_bytes` |
| <a id="v-3120fab7f72b"></a>capacity.smem.occupancy_ladder | 每 SM 的 SMEM 预算整除每 block 的动态请求与预留量之和。 measured | gpu=[cc10.3]，toolkit=[driver=580.105.08, nvcc=13.2.51]，probe=[smem_carveout_probe]，dimensions=[1KB] | `get q:arch/capacity.smem.occupancy_ladder` |
| <a id="v-77d32ea4544a"></a>capacity.smem.optin_max_per_block | 232448 B/block measured | — | `get q:arch/capacity.smem.optin_max_per_block` |
| <a id="v-69a5281283ae"></a>capacity.smem.reserved_per_block_bytes | 1024 B measured | — | `get q:arch/capacity.smem.reserved_per_block_bytes` |
| <a id="v-3f8682996174"></a>capacity.smem.tma_write_path_shares_lsu_read_port | False measured | gpu=[GPU2]，workload=[nrep=4000, warp 共同原点, grid=1]，probe=[async_occupancy_probe]，dimensions=[1GB] | `get q:arch/capacity.smem.tma_write_path_shares_lsu_read_port` |
| <a id="v-b545c17762e5"></a>capacity.smem.total | 233472 B/SM measured | dimensions=[228KB] | `get q:arch/capacity.smem.total` |

</details>



**ATH 原授权实例与模型**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="ath-1f32dd7b0cc1"></a>capacity.smem.effective_l1_kb /value | 未给单标量 KB | ATH B300 / sm_103 系列；probe=[carveout_probe] | `get q:arch/capacity.smem.effective_l1_kb` |



<a id="resource-tmem"></a>

### resource tmem



<details>
<summary>参数选择（13 组）</summary>

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-23b961942a1d"></a>capacity.tmem.alloc_cost_cyc | 298 cyc measured | — | `get q:arch/capacity.tmem.alloc_cost_cyc` |
| <a id="v-ec838ffd4e64"></a>capacity.tmem.alloc_cost_cyc_cta_group2 | 343 cyc measured | — | `get q:arch/capacity.tmem.alloc_cost_cyc_cta_group2` |
| <a id="v-3c270edc210c"></a>capacity.tmem.budget_scope | per_sm measured | — | `get q:arch/capacity.tmem.budget_scope` |
| <a id="v-c23303adf788"></a>capacity.tmem.dealloc_cost_cyc | 206 cyc measured | — | `get q:arch/capacity.tmem.dealloc_cost_cyc` |
| <a id="v-6aa023888fc8"></a>capacity.tmem.dealloc_mandatory | True measured | — | `get q:arch/capacity.tmem.dealloc_mandatory` |
| <a id="v-7597bc08aa82"></a>capacity.tmem.legal_sizes · /value/0 | 32 col measured | — | `get q:arch/capacity.tmem.legal_sizes` |
| <a id="v-8c40c9ce1372"></a>capacity.tmem.legal_sizes · /value/1 | 64 col measured | — | `get q:arch/capacity.tmem.legal_sizes` |
| <a id="v-a96ff619ad9b"></a>capacity.tmem.legal_sizes · /value/2 | 128 col measured | — | `get q:arch/capacity.tmem.legal_sizes` |
| <a id="v-67f394a19e84"></a>capacity.tmem.legal_sizes · /value/3 | 256 col measured | — | `get q:arch/capacity.tmem.legal_sizes` |
| <a id="v-2eac565192e7"></a>capacity.tmem.legal_sizes · /value/4 | 512 col measured | — | `get q:arch/capacity.tmem.legal_sizes` |
| <a id="v-10b55c52fe20"></a>capacity.tmem.port_scope | per_subpartition_bound_to_warp_id measured | gpu=[GPU2]，workload=[nrep=4000, warp 共同原点, grid=1]，probe=[async_occupancy_probe]，dimensions=[1GB] | `get q:arch/capacity.tmem.port_scope` |
| <a id="v-96877d8feb2b"></a>capacity.tmem.relinquish_cost_cyc | 31 cyc measured | — | `get q:arch/capacity.tmem.relinquish_cost_cyc` |
| <a id="v-f4e22e50246b"></a>capacity.tmem.total | 512 col/SM measured | dimensions=[256KB] | `get q:arch/capacity.tmem.total` |

</details>



<a id="resource-warps"></a>

### resource warps



**参数选择**

| 参数、探针或派生请求 | 量、单位及状态 | 原条件与窗口 | 正式入口 |
| --- | --- | --- | --- |
| <a id="v-9b8fd60093ce"></a>capacity.warps.max_blocks_per_sm | 32 measured | — | `get q:arch/capacity.warps.max_blocks_per_sm` |
| <a id="v-8b97b579f025"></a>capacity.warps.total | 64 warp/SM measured | — | `get q:arch/capacity.warps.total` |



<a id="details-roofline"></a>

### 计算访存比与脊点 · [正文](#roofline)



**原卡历史资料怎样区分指令、峰值和用途**

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-421aa3d21915"></a>B300 | B300 | Precision = FP16/BF16 Tensor；Ridge Point (FLOPs/Byte) = 2,250 / 8.0 ≈ 281.25 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_b300.md L165](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L165) |
| <a id="v-d1d4e3fbdb8f"></a>B300 | B300 | Precision = FP8 Tensor；Ridge Point (FLOPs/Byte) = 4,500 / 8.0 ≈ 562.5 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_b300.md L166](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L166) |
| <a id="v-0dc751d3acf2"></a>B300 | B300 | Precision = FP4 Tensor；Ridge Point (FLOPs/Byte) = 13,500 / 8.0 ≈ 1,688 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_b300.md L167](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L167) |
| <a id="v-cc4705d548c8"></a>B300 | B300 | Precision = FP32 CUDA；Ridge Point (FLOPs/Byte) = 75 / 8.0 ≈ 9.4 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_b300.md L168](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L168) |
| <a id="v-64b9ac92798e"></a>B300 | B300 | Precision = TF32 Tensor；Ridge Point (FLOPs/Byte) = 1,100 / 8.0 ≈ 137.5 | Roofline Analysis Assistance / Identifying Bottlenecks · [hardware_specs_b300.md L169](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L169) |



**此处算术推导**

证据：`4169750 Oct25 p.5 单 GPU 各精度与带宽列`

| 参数或技术问题 | 值与原单位 | 适用范围 |
| --- | --- | --- |
| <a id="v-7f83e39781ad"></a>额定 Roofline 脊点 / FP64 合列 | 0.155844 FLOP/byte | HGX B300 单 GPU；1.2 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |
| <a id="v-b679c3248c62"></a>额定 Roofline 脊点 / FP32 CUDA | 9.740260 FLOP/byte | HGX B300 单 GPU；75 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |
| <a id="v-c5cbcb73f295"></a>额定 Roofline 脊点 / TF32 dense，sparse/2 | 142.857143 FLOP/byte | HGX B300 单 GPU；1100 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |
| <a id="v-20af82a6bafd"></a>额定 Roofline 脊点 / FP16 / BF16 dense，sparse/2 | 292.207792 FLOP/byte | HGX B300 单 GPU；2250 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |
| <a id="v-5f21b8150030"></a>额定 Roofline 脊点 / FP8 / FP6 dense，sparse/2 | 584.415584 FLOP/byte | HGX B300 单 GPU；4500 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |
| <a id="v-95580cc241b5"></a>额定 Roofline 脊点 / FP4 dense，单 GPU 印值 | 1818.181818 FLOP/byte | HGX B300 单 GPU；14000 TFLOPS ÷ 7.7 TB/s；两个发行表值均有舍入 |



<a id="details-synchronization"></a>

### 同步与参与条件 · [正文](#synchronization)


<a id="reading-cluster"></a>

可移植 cluster 上限 8 CTA，ATH 的特定机器另给非可移植 16。CTA group 的两个 peer 参与要求来自 PTX。ATH 对 TPC 放置在组件页作肯定描述，GPC 页仍有假设。 具体 SMID 配对、GPC 分布和 peer 带宽提升需要同一部署的实测映射。


**原厂 TMEM 集体协议**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="tmem-77de26b1c752"></a>P12 | ::1 每 CTA 一 warp；::2 每个 peer CTA 各一 warp 共同申请/释放，且释放前使两 CTA 的 TMEM 访问同步；两方 warp 最终都要参与。全 warp 活跃、全 lane 同指令同 nCols，.sync 等待全 warp，.aligned 分支须一致。 版本／格式／合同；数值及单位见原事实 | tcgen05.alloc / dealloc.cta_group::2.sync.aligned | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-issue-granularity) |



**原厂资源与完成合同**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-c3944045c655"></a>P13 | 申请分配粒度 32 列，nCols 为 [32,512] 中 2 的幂；同 CTA 后继申请列数不得增加；退出前显式归还所有申请，dealloc 指向此前分配。relinquish 放弃该 CTA 以后分配的权限；commit 让 mbarrier 跟踪本发出线程先前同 CTA group 的受支持异步操作，完成后 arrive::one。 版本／格式／合同；数值及单位见原事实 | tcgen05.relinquish_alloc_permit / commit | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen-async-sync-operations-commit) |



**原厂 descriptor 与形状表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="descriptor-4111aea3ae7d"></a>P14 | 位 4–5 的 dtype 对该列可 F16=0 或 F32=1；bits 7–9 A、10–12 B 可 E4M3=0、E5M2=1、E2M3=3、E3M2=4、E2M1=5。dense no-ws、group1 可 M64/128、N 为 8 的倍数至 256、K32。D 是 TMEM accumulation/destination，enable-input-d 决定是否读原 D。 版本／格式／合同；数值及单位见原事实 | .kind::f8f6f4 / non-blockscaled / D | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) |



**原厂读回布局**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-9880f3734a64"></a>P15 | 16-bit D 在 TMEM 每 32-bit word 仅低半字有一个元素；tcgen05.ld 可选择把两个 16-bit chunk 打包进一个寄存器。warpgroup 的 warp 0/1/2/3 分别可读 TMEM lanes 0–31/32–63/64–95/96–127；M=128 group1 的地址见 Fig 211–212。 版本／格式／合同；数值及单位见原事实 | Matrix D in Tensor Memory / tcgen05.ld.pack::16b | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-data-path-layout-d) |



**原件的适用条件**

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-df496beb59b9"></a>::1 每 CTA 一 warp；::2 每个 peer CTA 各一 warp 共同申请/释放，且释放前使两 CTA 的 TMEM 访问同步；两方 warp 最终都要参与。全 warp 活跃、全 lane 同指令同 nCols，.sync 等待全 warp，.aligned 分支须一致。 | 文档允许 dealloc 阻塞。T-5-E7 leader-only 后续 5/5 是该报告的行为；即使能运行，也不改变文档合作参与要求。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-issue-granularity) #tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit；#tcgen05-issue-granularity |
| <a id="v-c5cfee0e1fa4"></a>申请分配粒度 32 列，nCols 为 [32,512] 中 2 的幂；同 CTA 后继申请列数不得增加；退出前显式归还所有申请，dealloc 指向此前分配。relinquish 放弃该 CTA 以后分配的权限；commit 让 mbarrier 跟踪本发出线程先前同 CTA group 的受支持异步操作，完成后 arrive::one。 | 释放、放弃许可、异步完成是三个动作。后继 kernel 5/5、0/5 是 H2 观测，模型手册不生成次数。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen-async-sync-operations-commit) #tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit；#tcgen-async-sync-operations-commit |
| <a id="v-9ebcfde17c5b"></a>位 4–5 的 dtype 对该列可 F16=0 或 F32=1；bits 7–9 A、10–12 B 可 E4M3=0、E5M2=1、E2M3=3、E3M2=4、E2M1=5。dense no-ws、group1 可 M64/128、N 为 8 的倍数至 256、K32。D 是 TMEM accumulation/destination，enable-input-d 决定是否读原 D。 | 这确立允许的 D 表示。内部逐步累加精度、一个未辨 descriptor 的实际指令及长 K 的舍入结论仍需原实测。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) #tcgen05-instuction-desc-kind-tf32-f16-f8f6f4；#tcgen05-kind-shapes；#tcgen05-mma-instructions-mma |
| <a id="v-b9caff20015d"></a>16-bit D 在 TMEM 每 32-bit word 仅低半字有一个元素；tcgen05.ld 可选择把两个 16-bit chunk 打包进一个寄存器。warpgroup 的 warp 0/1/2/3 分别可读 TMEM lanes 0–31/32–63/64–95/96–127；M=128 group1 的地址见 Fig 211–212。 | 物理 TMEM 存放和寄存器读回分开。不能从 N128 占列数、数到半字错误或一次全零测试推断累加格式。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-data-path-layout-d) #tcgen05-packing-formats-mat-d；#tcgen05-tensor-memory-ld-st-packing-unpacking；#tcgen05-tensor-memory-ld-st-access-restrictions；#tcgen05-data-path-layout-d |



<a id="details-tensor-core"></a>

### 矩阵计算与乘加 · [正文](#tensor-core)


<a id="reading-fp4"></a>

HGX 单 GPU FP4 Tensor Core 原表以 sparse、dense 顺序给出 18、14 PFLOPS。HGX 八卡为 144、108 PFLOPS，dense 均摊 13.5。相邻 GB300 NVL72 单 GPU 为 20、15 PFLOPS。 旧档 L30 写 TOPS，L71–72 比较栏写 TFLOPS。保留原列并以厂商 PFLOPS 作主规格。额定表没有给实钟、具体 SS/TS、依赖链或持续值。

<a id="reading-other-peak"></a>

HGX B300 单 GPU BF16/FP16 原印 4.5 PLFOPS。八卡 36 PFLOPS 与稀疏脚注支持校读为 4.5 PFLOPS sparse、2.25 PFLOPS dense。单 GPU INT8 307 TOPS sparse，按脚注为 153.5 dense。八卡 3 POPS 均摊为 375，再折半为 187.5。 FP8/FP6 为 9 sparse、4.5 dense PFLOPS，TF32 为 2.2 sparse、1.1 dense PFLOPS。ATH BF16 2290 TFLOPS 属作者输入。额定与 workload 数值分别取原形状、时钟及窗口。

<a id="reading-ath-peak"></a>

固定 ATH 的 derive 在其 148 SM 模型中给 FP4 的 SS/TS 估算上界 9164.0/8196.7 TFLOPS，BF16 为 2290.0/2048.3 TFLOPS。该公式让经 tcgen05.cp 向 A 供数的 TS 受约 72 cyc/cp 的节奏约束，MMA 参数为 64.4 cyc/tile-MMA。 将其标为 ATH 自身按 operand form 的推导。该模型使用的接口与时钟参数不能给厂商 18/14 PFLOPS 额定添加未披露 SS/TS，也不能当作任意 kernel 的持续量。

<a id="result-fp4"></a>

单卡 18 sparse、14 dense PFLOPS；整机 144/108 PFLOPS；整机 dense 均摊 13.5 FP4 Tensor Core sparse/dense。额定，整卡分母；原厂原整数精度。两种表示并列；形状、SS/TS、频率和实作吞吐有独立分母

<a id="result-bf16"></a>

单 GPU dense 折算 2.25 PFLOPS；全核 2108.57/2102.74 TFLOP/s；隔离单/双 SM 15.50/30.75 额定 BF16 与 148 SM 全设备 UMMA BF16 日期分列。峰值原表标 4.5 PLFOPS，按 36 PFLOPS/8 和脚注校单位；CUDA events 全核；独立功耗约 30s。测量与规格各归原行；运行功率约 1095.55/1091.37 W，原机 limit 1100 W

[规格与精度选型](../../programming/cute-cpp/b300-blockscaled-gemm-layout.md#example-89)


**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-89a4765782aa"></a>facts._build_b300.tensor_peak_tflops.bf16 | 2290.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Ebf16` |
| <a id="v-338a6d8a5c2a"></a>facts._build_b300.tensor_peak_tflops.fp16 | 2290.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp16` |
| <a id="v-a7e4c9d65503"></a>facts._build_b300.tensor_peak_tflops.fp4 | 9164.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp4` |
| <a id="v-34f7cd2bf82d"></a>facts._build_b300.tensor_peak_tflops.fp8 | 4581.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp8` |
| <a id="v-e3b17579c2c7"></a>facts._build_b300.tensor_peak_tflops.nvfp4 | 9164.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Envfp4` |
| <a id="v-154864d79f9b"></a>facts._build_b300.tensor_peak_tflops.tf32 | 1146.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:code/facts._build_b300.tensor_peak_tflops%2Etf32` |



**参数选择**

原条件与窗口：精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数、探针或派生请求 | 量、单位及状态 | 正式入口 |
| --- | --- | --- |
| <a id="v-29b9b5b40817"></a>sm_103/tensor_peak_tflops.bf16 | 2290.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.bf16` |
| <a id="v-f987927f8a5e"></a>sm_103/tensor_peak_tflops.fp16 | 2290.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.fp16` |
| <a id="v-dc7dd156fa26"></a>sm_103/tensor_peak_tflops.fp4 | 9164.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.fp4` |
| <a id="v-ca02593eedfb"></a>sm_103/tensor_peak_tflops.fp8 | 4581.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.fp8` |
| <a id="v-55d519853341"></a>sm_103/tensor_peak_tflops.nvfp4 | 9164.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.nvfp4` |
| <a id="v-45fe4e056fb9"></a>sm_103/tensor_peak_tflops.tf32 | 1146.0 TFLOPS measured &#124; 原标签下的峰值来源声明；代码/跨架构表 | `get q:xarch/sm_103/tensor_peak_tflops.tf32` |



<details>
<summary>原卡历史资料怎样区分指令、峰值和用途（15 组）</summary>

| 板型或原架构 | 参数 | 原列名、数值及口径 | 适用范围与固定来源 |
| --- | --- | --- | --- |
| <a id="v-695921723370"></a>B300 | TF32 (Tensor Core) | Peak TFLOPS / TOPS = 1,100 TFLOPS；With 2:4 Sparsity = 2,200 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)；Training / inference matrix multiply · [hardware_specs_b300.md L27](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L27) |
| <a id="v-21880e068f0e"></a>B300 | FP16 | BF16 (Tensor Core) / Peak TFLOPS / TOPS = 2,250 TFLOPS；BF16 (Tensor Core) / With 2:4 Sparsity = 4,500 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)；Training / inference · [hardware_specs_b300.md L28](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L28) |
| <a id="v-ba8cfefebbe8"></a>B300 | FP8 | FP6 (Tensor Core, FP32 Accumulate) / Peak TFLOPS / TOPS = 4,500 TFLOPS；FP6 (Tensor Core, FP32 Accumulate) / With 2:4 Sparsity = 9,000 TFLOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)；Inference / low-precision training · [hardware_specs_b300.md L29](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L29) |
| <a id="v-05846378cbb0"></a>B300 | INT8 (Tensor Core) | Peak TFLOPS / TOPS = 187.5 TOPS；With 2:4 Sparsity = 375 TOPS | NVIDIA B300 Data Center GPU (GB300 / sm_103)；3 POPS÷8 的 sparse 375、再半为 187.5 TOPS；HGX 单 GPU sparse 307 TOPS。 规格或系统对照见 H12。；Official HGX B300 total (3 sparse POPS / 8 GPUs; dense is half) · [hardware_specs_b300.md L31](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L31) |
| <a id="v-43ec96f79e1f"></a>B300 | FP4 Peak (dense) | B300 (GB300 / sm_103) = 13,500 TFLOPS (13.5 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences；按数据格式、执行单元及稠密／结构稀疏选择矩阵计算分母。 规格或系统对照见 H07。 · [hardware_specs_b300.md L71](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L71) |
| <a id="v-7db6c575f073"></a>B300 | FP4 Peak (sparse) | B300 (GB300 / sm_103) = 18,000 TFLOPS (18 PFLOPS) TFLOPS, PFLOPS | B300 vs B200 Key Differences；按数据格式、执行单元及稠密／结构稀疏选择矩阵计算分母。 规格或系统对照见 H07。 · [hardware_specs_b300.md L72](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L72) |
| <a id="v-84adde0d9675"></a>B300 | FP16/BF16 Tensor | B300 (GB300 / sm_103) = 2,250 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L73](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L73) |
| <a id="v-dd15b16feb6d"></a>B300 | FP8 Tensor | B300 (GB300 / sm_103) = 4,500 TFLOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L74](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L74) |
| <a id="v-f117eb289acd"></a>B300 | INT8 Tensor | B300 (GB300 / sm_103) = 187.5 TOPS | B300 vs B200 Key Differences · [hardware_specs_b300.md L75](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L75) |
| <a id="v-5b28a2e59ae5"></a>B300 | FP4 Tensor throughput | SM103 (B300 Blackwell Ultra) = 13.5 PFLOPS dense / 18 PFLOPS sparse | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L109](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L109) |
| <a id="v-86ec0b9b9a29"></a>B300 | tcgen05.mma | UMMA / SM103 (B300 Blackwell Ultra) = Supported | Blackwell Ultra Architecture Key Parameters (sm_103) / Key Differences from SM100 (B200) · [hardware_specs_b300.md L114](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L114) |
| <a id="v-fb4a113bc41a"></a>Blackwell Ultra / SM103 | FP16 | BF16 GEMM / SM103 Path = tcgen05.mma (UMMA) | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips；Warp-group level MMA with TMEM accumulators · [hardware_specs_b300.md L134](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L134) |
| <a id="v-065874b04e66"></a>Blackwell Ultra / SM103 | TF32 GEMM | SM103 Path = tcgen05.mma (UMMA) | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips；TF32 path with FP32 accumulate · [hardware_specs_b300.md L135](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L135) |
| <a id="v-8119ea879007"></a>Blackwell Ultra / SM103 | FP8 | FP6 GEMM / SM103 Path = Block-scaled UMMA | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips；Handle scale factors; FP6 support added in sm_103 · [hardware_specs_b300.md L136](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L136) |
| <a id="v-71d0855a96ed"></a>Blackwell Ultra / SM103 | FP4 GEMM | SM103 Path = NVFP4 / MXFP4 enhanced UMMA | Blackwell Ultra Architecture Key Parameters (sm_103) / Tensor Core / MMA Programming Tips；Primary inference target; +50% dense throughput vs sm_100 · [hardware_specs_b300.md L137](https://github.com/alibaba/atrex-kernel-agent/blob/ebce3d754c46287d8008352c0a012b12f4f0651c/gpu-wiki/docs/nvidia/blackwell-ultra/hardware-specs/hardware_specs_b300.md#L137) |

</details>



**原厂单 GPU 规格**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="gpu-aa05288a44bb"></a>FP4 Tensor Core / HGX B300 | 18 PFLOPS sparse、14 PFLOPS dense（原表整数精度）。 PFLOPS | FP4 Tensor Core / HGX B300；原厂单 GPU 规格；#page=5；同一单 GPU 表 / FP4 Tensor Core¹；脚注 1 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |
| <a id="gpu-2bad155db55e"></a>INT8；TF32；FP64/FP64 Tensor Core | INT8 307 TOPS sparse；TF32 2.2 PFLOPS sparse。合并标签 FP64/FP64 Tensor Core 为 1.2 TFLOPS。 TOPS；PFLOPS；TFLOPS | INT8；TF32；FP64/FP64 Tensor Core；原厂单 GPU 规格；#page=5；单 GPU INT8 Tensor Core²、TF32 Tensor Core²、FP64/FP64 Tensor Core | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



**原厂单 GPU 规格＋脚注换算**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="gpu-29042ff8f146"></a>FP8/FP6 Tensor Core | 9 PFLOPS sparse；依据脚注 2 换算 4.5 PFLOPS dense。 PFLOPS | FP8/FP6 Tensor Core；原厂单 GPU 规格＋脚注换算；#page=5；单 GPU FP8/FP6 Tensor Core² / HGX B300 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



**原厂单 GPU 原表印字**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="gpu-f885f40e42fd"></a>FP16/BF16 Tensor Core | 原页单位印作 4.5 PLFOPS；结合 HGX 八卡页 36 PFLOPS sparse ÷8，单位可校读为 PFLOPS；再按脚注得到 2.25 PFLOPS dense。 PLFOPS（原误植）；PFLOPS | FP16/BF16 Tensor Core；原厂单 GPU 原表印字；#page=5；单 GPU FP16/BF16 Tensor Core² / HGX B300 | [厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) |



<details>
<summary>采集实例或工作负载（28 组）</summary>

适用范围：Moral 的 00_ldgsts_s2_bif16 报告；NCU 2025.4.0.0。 · [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz)

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="v-b0325348061b"></a>active_sms | 1 count | `analysis/umma_device_scaling.csv:2#active_sms` |
| <a id="v-e5005ac35dc0"></a>cluster_count | 0 count | `analysis/umma_device_scaling.csv:2#cluster_count` |
| <a id="v-5816d0544c93"></a>mean_tflops | 15.501544 TFLOP/s | `analysis/umma_device_scaling.csv:2#mean_tflops` |
| <a id="v-a5cb1c7888f5"></a>mean_tflops_per_sm | 15.501544 TFLOP/s/SM | `analysis/umma_device_scaling.csv:2#mean_tflops_per_sm` |
| <a id="v-e9ebc866ba9f"></a>mean_effective_sm_clock_mhz | 1916.987440 MHz | `analysis/umma_device_scaling.csv:2#mean_effective_sm_clock_mhz` |
| <a id="v-3769f84962af"></a>smi_mean_sm_clock_mhz | 2032.000000 MHz | `analysis/umma_device_scaling.csv:2#smi_mean_sm_clock_mhz` |
| <a id="v-a041b39edbeb"></a>mean_temperature_c | 48.214815 °C | `analysis/umma_device_scaling.csv:2#mean_temperature_c` |
| <a id="v-d06ff2dde9be"></a>active_sms | 148 count | `analysis/umma_device_scaling.csv:3#active_sms` |
| <a id="v-aadccd8c14c8"></a>cluster_count | 0 count | `analysis/umma_device_scaling.csv:3#cluster_count` |
| <a id="v-42a9eef206ef"></a>mean_tflops | 2108.574292 TFLOP/s | `analysis/umma_device_scaling.csv:3#mean_tflops` |
| <a id="v-eb0c002b891c"></a>mean_tflops_per_sm | 14.247124 TFLOP/s/SM | `analysis/umma_device_scaling.csv:3#mean_tflops_per_sm` |
| <a id="v-c4abe6273f86"></a>mean_effective_sm_clock_mhz | 1766.893242 MHz | `analysis/umma_device_scaling.csv:3#mean_effective_sm_clock_mhz` |
| <a id="v-a1b2d25fae5b"></a>smi_mean_sm_clock_mhz | 1906.765152 MHz | `analysis/umma_device_scaling.csv:3#smi_mean_sm_clock_mhz` |
| <a id="v-22bb27d6a580"></a>mean_temperature_c | 65.909091 °C | `analysis/umma_device_scaling.csv:3#mean_temperature_c` |
| <a id="v-9c04a7ae077a"></a>active_sms | 2 count | `analysis/umma_device_scaling.csv:4#active_sms` |
| <a id="v-228cfcb64b17"></a>cluster_count | 1 count | `analysis/umma_device_scaling.csv:4#cluster_count` |
| <a id="v-103493d2868a"></a>mean_tflops | 30.747125 TFLOP/s | `analysis/umma_device_scaling.csv:4#mean_tflops` |
| <a id="v-194817cb01db"></a>mean_tflops_per_sm | 15.373562 TFLOP/s/SM | `analysis/umma_device_scaling.csv:4#mean_tflops_per_sm` |
| <a id="v-93b8e52a83fb"></a>mean_effective_sm_clock_mhz | 1916.912615 MHz | `analysis/umma_device_scaling.csv:4#mean_effective_sm_clock_mhz` |
| <a id="v-83fdcae52e6a"></a>smi_mean_sm_clock_mhz | 2032.000000 MHz | `analysis/umma_device_scaling.csv:4#smi_mean_sm_clock_mhz` |
| <a id="v-c62b828848d7"></a>mean_temperature_c | 48.939394 °C | `analysis/umma_device_scaling.csv:4#mean_temperature_c` |
| <a id="v-22c389b0afb2"></a>active_sms | 148 count | `analysis/umma_device_scaling.csv:5#active_sms` |
| <a id="v-6feced75da78"></a>cluster_count | 74 count | `analysis/umma_device_scaling.csv:5#cluster_count` |
| <a id="v-6631fe28264b"></a>mean_tflops | 2102.743555 TFLOP/s | `analysis/umma_device_scaling.csv:5#mean_tflops` |
| <a id="v-0a084d3459a0"></a>mean_tflops_per_sm | 14.207727 TFLOP/s/SM | `analysis/umma_device_scaling.csv:5#mean_tflops_per_sm` |
| <a id="v-5c01e0d47203"></a>mean_effective_sm_clock_mhz | 1776.411565 MHz | `analysis/umma_device_scaling.csv:5#mean_effective_sm_clock_mhz` |
| <a id="v-baa387af7711"></a>smi_mean_sm_clock_mhz | 1920.646465 MHz | `analysis/umma_device_scaling.csv:5#smi_mean_sm_clock_mhz` |
| <a id="v-93de75251a2a"></a>mean_temperature_c | 66.618687 °C | `analysis/umma_device_scaling.csv:5#mean_temperature_c` |

</details>



**固定历史资料的原卡与字段**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-64b708862a79"></a>tf32 dense | 1100 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis; Training / inference matrix multiply | [b300.json L36](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L36-L36) |
| <a id="v-052e34e55efc"></a>tf32 sparse_2to4 | 2200 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=tf32; raw engine=tensor-core; provenance=architecture-analysis; Training / inference matrix multiply | [b300.json L38](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L38-L38) |
| <a id="v-15f713f170dc"></a>bf16 dense | 2250 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis; Training / inference | [b300.json L45](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L45-L45) |
| <a id="v-90eb170b1cde"></a>bf16 sparse_2to4 | 4500 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=bf16; raw engine=tensor-core; provenance=architecture-analysis; Training / inference | [b300.json L47](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L47-L47) |
| <a id="v-94bec0522850"></a>fp8 dense | 4500 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis; Inference / low-precision training | [b300.json L54](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L54-L54) |
| <a id="v-ace7e2181a19"></a>fp8 sparse_2to4 | 9000 TFLOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=fp8; raw engine=tensor-core; provenance=architecture-analysis; Inference / low-precision training | [b300.json L56](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L56-L56) |
| <a id="v-2bb6de58437e"></a>int8 dense | 187.5 TOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=int8; raw engine=tensor-core; provenance=architecture-analysis; Official HGX B300 total (3 sparse POPS / 8 GPUs; dense is half) | [b300.json L72](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L72-L72) |
| <a id="v-3e43109bd962"></a>int8 sparse_2to4 | 375 TOPS | b300；arch=blackwell-ultra; sm_arch=sm_103; cc=10.3; dtype=int8; raw engine=tensor-core; provenance=architecture-analysis; Official HGX B300 total (3 sparse POPS / 8 GPUs; dense is half) | [b300.json L74](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/hardware_wiki/records/spec-sheet/nvidia/blackwell-ultra/b300.json#L74-L74) |



**ATH 原授权实例与模型**

适用范围：ATH B300 / sm_103 系列；精度/架构的来源字面量；由 derive 的具体形式计算整卡上限。

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="ath-0dfbd0c44cd6"></a>facts._build_b300.tensor_peak_tflops.bf16 | 2290.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Ebf16` |
| <a id="ath-f91b0ab7263b"></a>facts._build_b300.tensor_peak_tflops.fp16 | 2290.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp16` |
| <a id="ath-2dba4ba818e8"></a>facts._build_b300.tensor_peak_tflops.fp4 | 9164.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp4` |
| <a id="ath-872c04adf5bf"></a>facts._build_b300.tensor_peak_tflops.fp8 | 4581.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Efp8` |
| <a id="ath-b8003715ccbd"></a>facts._build_b300.tensor_peak_tflops.nvfp4 | 9164.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Envfp4` |
| <a id="ath-385c8e134752"></a>facts._build_b300.tensor_peak_tflops.tf32 | 1146.0 TFLOPS | `get q:code/facts._build_b300.tensor_peak_tflops%2Etf32` |



**原件的适用条件**

[厂商原列](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5)

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-23c0ca716ed7"></a>18 PFLOPS sparse、14 PFLOPS dense（原表整数精度）。 | 原行写 FP4；未指定 SS/TS、矩阵形状和功率时钟。此处采用 sparse&#124;dense 两个明示值。 | #page=5；同一单 GPU 表 / FP4 Tensor Core¹；脚注 1 |
| <a id="v-b2517cf3722e"></a>9 PFLOPS sparse；依据脚注 2 换算 4.5 PFLOPS dense。 | 脚注的二分之一只用于 ² 的行；各 operand form 实际吞吐另证。 | #page=5；单 GPU FP8/FP6 Tensor Core² / HGX B300 |
| <a id="v-e014b3183864"></a>原页单位印作 4.5 PLFOPS；结合 HGX 八卡页 36 PFLOPS sparse ÷8，单位可校读为 PFLOPS；再按脚注得到 2.25 PFLOPS dense。 | “PLFOPS”保留为源误植。2.25 为换算，非来自特定 BF16 probe。 | #page=5；单 GPU FP16/BF16 Tensor Core² / HGX B300 |
| <a id="v-72b9ba8bb39b"></a>INT8 307 TOPS sparse；TF32 2.2 PFLOPS sparse。合并标签 FP64/FP64 Tensor Core 为 1.2 TFLOPS。 | 前两行按脚注 2 dense 为一半。FP64 源行未拆出独立 Tensor Core 通路；CC 手册类型表和具体指令另核。 | #page=5；单 GPU INT8 Tensor Core²、TF32 Tensor Core²、FP64/FP64 Tensor Core |



<a id="details-toolchain"></a>

### 编译与采集版本 · [正文](#toolchain)


<a id="reading-env"></a>

L20D 历史案的 build_target 为 10.3a，设备 CC 为 10.3。原元数据载 nvcc 13.1.115、驱动 580.105.08、NCU 2025.4.1.0。Moral 实验用 nvcc 13.1.80、CuTe DSL 4.6.1、驱动 610.43.02。Session 写 CUDA 13.3、采集器 2025.4.0.0，复读工具为 2025.4.1.0。 CycleScope 具名 trace 的 driver_version 与 cuda_version 都写 13.2。其 suite 另有明确驱动与 profiler 版本。gpu004 主运行和内嵌 GEMM 环境分列。


**CUDA 原厂发布项**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="cuda-16bf4f19b9e4"></a>P01 | 12.9 GA 新增 SM 10.3 三种 compiler target；分发组件 CUDA NVCC 12.9.41、cuobjdump 12.9.26、nvdisasm 12.9.19。 版本／格式／合同；数值及单位见原事实 | sm_103, sm_103f, sm_103a | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-component-versions) |



**原厂分发组件表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-eef9d4d697c0"></a>P02 | NVCC 12.9.86；cuobjdump 12.9.82；nvdisasm 12.9.88。 版本／格式／合同；数值及单位见原事实 | CUDA 12.9 Update 1 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) |
| <a id="v-2b9cf616a387"></a>P03 | NVCC、cuobjdump、nvdisasm 均 13.2.51；13.2.0 归档 PTX ISA 9.2（ptx）。 版本／格式／合同；数值及单位见原事实 | CUDA 13.2 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) |



**原厂编译目标表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-53ac6c15c863"></a>P04 | 前者是 NVCC 虚拟架构表中的三个独立拼写，后者是实际 GPU 架构表中的三个独立拼写；--gpu-code 控制嵌入实际或虚拟目标。 版本／格式／合同；数值及单位见原事实 | compute_103{,f,a}；sm_103{,f,a} | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-compiler-driver-nvcc/index.html#gpu-code-code-code) |



**原厂兼容表**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-c1cda2761af1"></a>P05 | 表列 compute_100f 覆盖 CC 10.0 和 10.3；compute_103f 仅列 10.3。a 类代码要求精确 CC。 版本／格式／合同；数值及单位见原事实 | compute_100f / compute_103f / architecture-specific | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-family-specific-compatibility) |



**原厂 ISA 引入**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="isa-71b20e8f163a"></a>P06 | 8.8 新增 103/103a 和 family f targets；用于 tcgen05 新增 .block16/.block32 和 K=96；K=96 的专用目标是 sm_103a。 版本／格式／合同；数值及单位见原事实 | sm_103 / sm_103a / sm_103f | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) |



**原厂发行支持＋已固定源码**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-24c6764e5054"></a>P22 | 2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels；列 example 89/90 与 sm103 单测。cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。 版本／格式／合同；数值及单位见原事实 | CUTLASS C++ / Blackwell SM103 / B300 GPUs | [厂商原列](https://github.com/NVIDIA/cutlass/releases/tag/v4.2.0) |



**原厂 CUDA C++ 示例配置**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="cuda-c-90964641cd2b"></a>P23 | 默认 A/B E2M1 配 UE4M3 scale、VS16，A row-major/B column-major 且连续 32 元素，C/D BF16，累加 float；tile 128×128×768、cluster 2×4×1。向 mainloop 分别给 A/B stride 和 SFA/SFB layout；can_implement、run、host blockscaled ref 是独立步骤。 版本／格式／合同；数值及单位见原事实 | example 89 / Sm103 / KernelTmaWarpSpecialized1SmBlockScaledMxNvf4UltraVs16Sm103 | [厂商原列](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449) |



**原厂具名发行支持**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-2da5be838421"></a>P24 | 2026-02-26 的公告称 CuTe DSL 以 CTK 13.1 支持 GB300；同节链接 SM103 batched 3xFP4 blockscaled GEMM。源码自身写 Blackwell SM103 并有 MXF4 格式/参考路径。 版本／格式／合同；数值及单位见原事实 | CuTe DSL / GB300 / CTK 13.1；SM103 dense blockscaled GEMM | [厂商原列](https://github.com/NVIDIA/cutlass/releases/tag/v4.4.0) |



**原厂 Python 示例源码**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="python-d7bc8694dab8"></a>P25 | MXF4 使用 E2M1、E8M0、scale vector 32；A[M,K,L] 与 B[N,K,L] 的 K 连续。tile M/N 各 128 或 256；M=256 的 cluster M 为偶数，M/N 为 2 的幂且各≤4、乘积≤16。实装 A/B 连续维 16 B、C 32 B。可执行参考以每侧数据乘 scale 后 einsum；有 --skip_ref_check 跳过开关。 版本／格式／合同；数值及单位见原事实 | Sm103BlockScaledPersistentDenseGemmKernel | [厂商原列](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2848) |



**原厂示例计量公式**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-6eea8c8e9166"></a>P26 | 该例以每次乘加 2 FLOP，用 2×M×N×K/1e9 除以秒（batch 固定 1）；未额外计 scale、访存或 epilogue。老 Toolkit、错误 CC、缺编译宏时存在 0 退出而未执行 kernel 的路径。 版本／格式／合同；数值及单位见原事实 | CUTLASS example 89 GFLOP/s；CUDA C++ 验证入口 | [厂商原列](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L538) |



**原厂 scale 矩阵形状**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="scale-08f0193bc18c"></a>P27 | K=96，block32 的 scale_A 为 M×3、scale_B 为 3×N；mxf4nvf4 block16 对应 M×6、6×N。SMEM descriptor 的 leading dimension stride 使用 byte-address mode 的 Target ISA Note 明列 sm_103a。 版本／格式／合同；数值及单位见原事实 | .block16 / .block32 / K=96 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-shared-memory-descriptor-target-isa-note) |



**后续版本原厂复对**

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-58597e218e77"></a>P28 | 9.3 仍把 group2 的 alloc、dealloc、relinquish 列为两个 peer CTA 各一 warp 的集体操作；.kind::i8 专用清单继续没有 103；base .ashift 的 M 与 A collector 限制仍在。 版本／格式／合同；数值及单位见原事实 | ISA 9.3 / sm_103 / CTA group::2 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.3.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) |



**实调原厂已核哈希的工具（CPU）**

适用范围：ptxas --version / --help，Linux x86_64

| 参数或技术问题 | 值与原单位 | 证据 |
| --- | --- | --- |
| <a id="cpu-73971b174ba8"></a>P29 | 12.9, V12.9.41 Build cuda_12.9.r12.9/compiler.35813241_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 版本／格式／合同；数值及单位见原事实 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.41-archive.tar.xz) |
| <a id="cpu-ef52decb9295"></a>P30 | 12.9, V12.9.86 Build cuda_12.9.r12.9/compiler.36037853_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 版本／格式／合同；数值及单位见原事实 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.86-archive.tar.xz) |
| <a id="cpu-cc15b75cd35c"></a>P31 | 13.2, V13.2.51 Build cuda_13.2.r13.2/compiler.37434383_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 版本／格式／合同；数值及单位见原事实 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-13.2.51-archive.tar.xz) |



<details>
<summary>采集实例或工作负载（22 组）</summary>

| 参数或技术问题 | 值与原单位 | 适用范围 | 证据 |
| --- | --- | --- | --- |
| <a id="v-fd9079af9c03"></a>cuda_toolkit | Cuda compilation tools, release 13.1, V13.1.80 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/cuda_toolkit` |
| <a id="v-d4f3adaaa3c5"></a>cutlass_commit | e05f953a5b3d38adc240df2ff928e0421c2abba3 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/cutlass_commit` |
| <a id="v-9f696d6787fa"></a>python | 3.12.3 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/python` |
| <a id="v-ed26777f5b12"></a>packages/torch | 2.10.0+cu130 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/packages/torch` |
| <a id="v-965a8758243a"></a>packages/nvidia-cutlass-dsl | 4.6.1 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/packages/nvidia-cutlass-dsl` |
| <a id="v-cbeaaf5bdbac"></a>packages/cuda-python | 13.0.3 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/packages/cuda-python` |
| <a id="v-0bcda23f6dea"></a>packages/cuda-bindings | 13.0.3 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/packages/cuda-bindings` |
| <a id="v-a5a4f79240f3"></a>packages/nvidia-cublas | 13.1.0.3 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/packages/nvidia-cublas` |
| <a id="v-74bd9608247e"></a>nsight_compute | Version 2025.4.0.0 (build 36690805) (public-release) | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/nsight_compute` |
| <a id="v-ab31678568ac"></a>gpu/driver_version | 610.43.02 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/driver_version` |
| <a id="v-8a3cb3323eec"></a>gpu/power_limit | 1100.00 W | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/power_limit` |
| <a id="v-fefba9acd479"></a>gpu/clocks_max_sm | 2032 MHz | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/clocks_max_sm` |
| <a id="v-7abac35732e2"></a>gpu/clocks_max_memory | 3996 MHz | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/clocks_max_memory` |
| <a id="v-ca89b58073fe"></a>gpu/ecc_mode_current | Enabled | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/ecc_mode_current` |
| <a id="v-a6bd88497985"></a>gpu/vbios_version | 97.10.41.00.02 | NVIDIA B300 SXM6 AC；2026-10-21；capture metadata | [Moral 数据包](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/study-20261021T202311Z.tar.gz) `gemm-profile-hot/metadata.json#/gpu/vbios_version` |
| <a id="v-86d33b4b036f"></a>name | NVIDIA L20D 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/name` |
| <a id="v-1082739af310"></a>build_target | 10.3a 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/build_target` |
| <a id="v-a78d1eabab03"></a>driver | 580.105.08 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/driver` |
| <a id="v-e0c67c949870"></a>torch | 2.9.0+cu130 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/torch` |
| <a id="v-eff840733e27"></a>torch_cuda | 13.0 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/torch_cuda` |
| <a id="v-c52b1708c99f"></a>nvcc | V13.1.115 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/nvcc` |
| <a id="v-f9760e6a5208"></a>ncu | 2025.4.1.0 标签／版本 | NVIDIA L20D；历史 MXFP4 测量环境；原显示名 NVIDIA L20D | `448ab852500e244b07dff024418c27e6d097f320:kernel_wiki/aka-cuda-operators-20261030/operators/gemm/dense/mxfp4_gemm/performance/ncu/result.json#/environment/ncu` |

</details>



<details>
<summary>原件的适用条件（16 组）</summary>

| 可作的判断 | 原设备、单位或仍缺的证据 | 原件定位 |
| --- | --- | --- |
| <a id="v-623e16282e06"></a>12.9 GA 新增 SM 10.3 三种 compiler target；分发组件 CUDA NVCC 12.9.41、cuobjdump 12.9.26、nvdisasm 12.9.19。 | 安装包组件版本；历史 H2 报告的 ptxas 小版本需从该机或原构建响应取得。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.0/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-component-versions) #general-cuda；#cuda-toolkit-major-component-versions |
| <a id="v-764ab9989d8c"></a>NVCC 12.9.86；cuobjdump 12.9.82；nvdisasm 12.9.88。 | 同一 12.9 主次号包含不同工具修订；P01/P02 不合并为同一二进制。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) #cuda-toolkit-major-components；表的 Update 1 各组件 |
| <a id="v-17084749a949"></a>NVCC、cuobjdump、nvdisasm 均 13.2.51；13.2.0 归档 PTX ISA 9.2（ptx）。 | 包表与某案 nvcc 同号仍不证明同一 ptxas、cubin 或 PC。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-toolkit-release-notes/index.html#cuda-toolkit-major-components) #cuda-toolkit-major-components；13.2 GA component table |
| <a id="v-ca698cce79ab"></a>前者是 NVCC 虚拟架构表中的三个独立拼写，后者是实际 GPU 架构表中的三个独立拼写；--gpu-code 控制嵌入实际或虚拟目标。 | 记录 -arch/-code、.target、ELF 架构和运行设备为四项。三后缀的特性集合有区别。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/cuda-compiler-driver-nvcc/index.html#gpu-code-code-code) #gpu-feature-list；#virtual-architecture-feature-list；#gpu-code-code-code |
| <a id="v-5a23937aeb8e"></a>表列 compute_100f 覆盖 CC 10.0 和 10.3；compute_103f 仅列 10.3。a 类代码要求精确 CC。 | 10.3 CC 号本身不携带 a/f 后缀。10.0 专用 a 指令不能直接按“10.3 数字更高”归类。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/cuda-programming-guide/05-appendices/compute-capabilities.html#compute-capabilities-family-specific-compatibility) #architecture-specific-features；#compute-capabilities-family-specific-compatibility；§5.1.2.3 |
| <a id="v-b814f752ee57"></a>8.8 新增 103/103a 和 family f targets；用于 tcgen05 新增 .block16/.block32 和 K=96；K=96 的专用目标是 sm_103a。 | 同算子 mainloop tile 的 K=768 与单指令 K=96 各有分母；先检查 kind、shape 和 CTAs。 | [厂商原列](https://docs.nvidia.com/cuda/archive/12.9.1/parallel-thread-execution/index.html#tcgen05-matrix-shape-target-isa-note) #changes-in-ptx-isa-version-8-8；#tcgen05-matrix-shape-target-isa-note |
| <a id="v-6dac4027eb7c"></a>K=96，block32 的 scale_A 为 M×3、scale_B 为 3×N；mxf4nvf4 block16 对应 M×6、6×N。SMEM descriptor 的 leading dimension stride 使用 byte-address mode 的 Target ISA Note 明列 sm_103a。 | 这是单次 MMA 的布局，不等同于批量输入的 host scale tensor 或 CUTLASS mainloop tile 布局。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.2.0/parallel-thread-execution/index.html#tcgen05-shared-memory-descriptor-target-isa-note) #tcgen05-mma-scale-valid-comb；#tcgen05-shared-memory-descriptor-target-isa-note |
| <a id="v-28ceeeb9c685"></a>2025-09-18 发布的 CUTLASS v4.2.0 宣布 B300 SM103 kernels；列 example 89/90 与 sm103 单测。cpp:503–520 将示例运行条件写为 CUDA≥12.9、实机 CC exactly 10.3，另受 CUTLASS_ARCH_MMA_SM103_SUPPORTED 编译门控。 | 目标支持证明与实际 case 0 正确性证书各自独立。此 release 不证明跑过该 case。 | [厂商原列](https://github.com/NVIDIA/cutlass/releases/tag/v4.2.0) 公开 release v4.2.0；release body 的 Support for Blackwell SM103 kernels for B300 GPUs；source cpp#L33 |
| <a id="v-14966b6de9f3"></a>2026-02-26 的公告称 CuTe DSL 以 CTK 13.1 支持 GB300；同节链接 SM103 batched 3xFP4 blockscaled GEMM。源码自身写 Blackwell SM103 并有 MXF4 格式/参考路径。 | 保留发布项原产品名；B300 与 GB300 共享 CC 10.3，不能把发布说明当 B300 case 0 原机结果。 | [厂商原列](https://github.com/NVIDIA/cutlass/releases/tag/v4.4.0) v4.4.0 release notes / CuTe DSL；dsl#L48 |
| <a id="v-13a67e6d10ea"></a>默认 A/B E2M1 配 UE4M3 scale、VS16，A row-major/B column-major 且连续 32 元素，C/D BF16，累加 float；tile 128×128×768、cluster 2×4×1。向 mainloop 分别给 A/B stride 和 SFA/SFB layout；can_implement、run、host blockscaled ref 是独立步骤。 | 默认配置是 NVF4 型 scale，不能把 example 89 名称直接当 MXFP4 VS32。H1 的 VS32 工况按其本身 commit 单列。 | [厂商原列](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L449) #L84，#L103，#L127，#L365，#L387，#L449；Git tag v4.2.0 |
| <a id="v-c1f9bde22e40"></a>该例以每次乘加 2 FLOP，用 2×M×N×K/1e9 除以秒（batch 固定 1）；未额外计 scale、访存或 epilogue。老 Toolkit、错误 CC、缺编译宏时存在 0 退出而未执行 kernel 的路径。 | 这给出算子算术强度分子的约定。B300 数据表单行未给其标定 kernel、operand form、FMA 计法或时钟；验证还应看实际 launch 和 reference。 | [厂商原列](https://github.com/NVIDIA/cutlass/blob/59b61c606fe7aa4d33e60d3e6352cbfde98361c3/examples/89_sm103_fp4_ultra_gemm/89_sm103_fp4_ultra_gemm.cu#L538) #L253–258；#L483–491；#L505–520；#L538–542 |
| <a id="v-9b160a77e9cc"></a>MXF4 使用 E2M1、E8M0、scale vector 32；A[M,K,L] 与 B[N,K,L] 的 K 连续。tile M/N 各 128 或 256；M=256 的 cluster M 为偶数，M/N 为 2 的幂且各≤4、乘积≤16。实装 A/B 连续维 16 B、C 32 B。可执行参考以每侧数据乘 scale 后 einsum；有 --skip_ref_check 跳过开关。 | 此处未构建或运行，公开源不证明任意尾 tile 或所有输入。在所用修订逐个核 can_implement、控制台参数、reference 及 scale layout。 | [厂商原列](https://github.com/NVIDIA/cutlass/blob/c213bfdfc1f4ffb156c69d51d07efcf7f367f2fb/examples/python/CuTeDSL/blackwell/sm103_dense_blockscaled_gemm_persistent.py#L2848) #L48、#L136、#L2364、#L2405、#L2472、#L2848，tag v4.4.0 |
| <a id="v-dbc322c1cd5d"></a>9.3 仍把 group2 的 alloc、dealloc、relinquish 列为两个 peer CTA 各一 warp 的集体操作；.kind::i8 专用清单继续没有 103；base .ashift 的 M 与 A collector 限制仍在。 | 用 9.2 解释原报告的目标时代；9.3 的复对提供版本参照，同一厂商的手册不计作独立原机复现。 | [厂商原列](https://docs.nvidia.com/cuda/archive/13.3.0/parallel-thread-execution/index.html#tcgen05-mma-instructions-mma) #tcgen05-issue-granularity；#tcgen05-instructions-tcgen05-alloc-dealloc-relinquish-alloc-permit；#tcgen05-mma-instructions-mma |
| <a id="v-8574b14a3a47"></a>12.9, V12.9.41 Build cuda_12.9.r12.9/compiler.35813241_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.41-archive.tar.xz) 原字段复核 12.9.0 行；包内 cuda_nvcc-linux-x86_64-12.9.41-archive/bin/ptxas |
| <a id="v-6366f72be345"></a>12.9, V12.9.86 Build cuda_12.9.r12.9/compiler.36037853_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-12.9.86-archive.tar.xz) 原字段复核 12.9.1 行；包内 cuda_nvcc-linux-x86_64-12.9.86-archive/bin/ptxas |
| <a id="v-9cbdcc366620"></a>13.2, V13.2.51 Build cuda_13.2.r13.2/compiler.37434383_0；--help 的 gpu-name 枚举含 sm_103、sm_103a、sm_103f。 | 这里只执行版本和选项查询。没有生成 cubin、使用 GPU 或证明 H2 现场正好使用该发行件。 | [厂商原列](https://developer.download.nvidia.com/compute/cuda/redist/cuda_nvcc/linux-x86_64/cuda_nvcc-linux-x86_64-13.2.51-archive.tar.xz) 原字段复核 13.2.0 行；包内 cuda_nvcc-linux-x86_64-13.2.51-archive/bin/ptxas |

</details>
