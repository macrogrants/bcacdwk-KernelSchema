# E10001 B300 的硬件规格与适用条件

Antonio Moral 发布的 B300 SXM6 AC 微测数据中，每个 block 默认可用 49,152 B shared，函数 opt-in 上限为 232,448 B/block，片上总额为 233,472 B/SM；驱动每个 block 预留 1,024 B。这台卡启用 148 SM，GB110 系列上限为 160 SM。另一台显示 NVIDIA L20D 的 CC 10.3 实例缺完整 OEM SKU 对应关系。

**一个 block 的 shared 申请上限是多少，启用的 SM 有几个？**

<a id="identity"></a>

## 型号、设备与板型

| 参数 | 值 | 适用对象 |
| --- | --- | --- |
| 芯片与计算能力 | GB110，CC 10.3 | MIG 620 的 B300 行。 CUDA 产品表同列 B300、GB300，区分板型还需设备标识。 |
| 组成与启用 SM | 两个 die，NV-HBI 10 TB/s。 系列最多 160 SM | 芯片内部连接和系列上限。 Moral 的设备属性与 gpu004 的设备快照各报 **148 SM**。 |
| 公开实机 PCI 标识 | Device **3182** / Subsystem Vendor **10DE** / Subsystem Device **20E6**（十六进制） | Moral 回显的名称和完整三元组均对应 B300 SXM6 AC。 采集驱动 610.43.02。 Linux 参考驱动支持表也有这块板的精确行。 |
| 任务检索名 L20D | 原名 NVIDIA L20D，设备 CC 10.3，构建环境记 10.3a | 三项分别来自原部署的名称、设备属性和构建记录。 同驱动的公开 SKU 对照不能将全部字段配成一个 B300 型号。 |

<a id="execution-limits"></a>

## 每 CTA 与每 SM 的资源预算

| 参数 | 值 | 作用域与出处 |
| --- | --- | --- |
| Warp、CTA 与常驻上限 | 32 threads/warp，1,024 threads/block，至多 32 blocks、64 warps、2,048 threads/SM | CC 10.3 的资源上限。 实际驻留 CTA 数还取决于函数请求。 |
| 寄存器 | 65,536 个 32-bit 寄存器/SM（256 KiB/SM），每 block 最多 65,536 个，每 thread 最多 255 个 | 给定函数的寄存器需按 warp 取整。 138 regs/thread 的两种线程配置均未能启动。 |
| SMEM 默认、opt-in、每 SM | **49,152 B/block**（48 KiB），**232,448 B/block**（227 KiB），**233,472 B/SM**（228 KiB） | Moral 实验机另报 **1,024 B/block** 驱动预留。 大于默认动态 SMEM 的请求需对该函数设置 opt-in，再核静态和动态用量。 |

[每 CTA 动态量 113→114 KiB 时，occupancy API 给出的每 SM 两块→一块](../../microbench/nvidia/b300/scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#dynamic-shared-residency)。

<a id="compute"></a>

## 计算吞吐与精度

HGX B300 的 FP32 CUDA 峰值为 75 TFLOPS，矩阵运算需另选输入精度、稀疏条件与操作数来源。

<a id="tensor-core"></a>

## Tensor Core 精度与峰值

下表选用 NVIDIA 4169750（Oct25）第 5 页的 **Individual Blackwell Ultra GPU Specifications → HGX B300**。 相邻的 GB300 NVL72 单 GPU 栏为 FP4 20 sparse/15 dense PFLOPS，本页取右侧 HGX B300 栏的 18/14。 BF16 的 dense 由稀疏脚注换算。 Moral 的实际运行是 BF16 输入、FP32 累加、148 SM 的全设备 UMMA，用整个 kernel 的 CUDA event 算 TFLOP/s。

| 精度 | 实测 dense | 官方 dense（HGX，TDP 至 1,100 W） | 官方 sparse | 换算或测量条件 |
| --- | --- | --- | --- | --- |
| FP32 | — | 75 TFLOPS | — | 单 GPU 明列，八卡另列 600 TFLOPS。 |
| BF16 Tensor Core | 2,108.574292 / 2,102.743555 TFLOP/s | 2.25 PFLOPS | 4.5 PFLOPS | 分别 93.71% / 93.46%，各自以 2,250 TFLOPS 为分母。 对应 148 个单 SM work unit / 74 个双 SM work unit。 单 GPU 原表印作「4.5 PLFOPS」，按平台 36 PFLOPS、八卡及脚注 2 校读。 |
| FP4 Tensor Core | — | **14 PFLOPS** | **18 PFLOPS** | 产品表显示到整数。 八卡 dense 原列 108 PFLOPS，均摊为 **13.5 PFLOPS/GPU**。 |
| FP8/FP6 Tensor Core | — | 4.5 PFLOPS | 9 PFLOPS | dense 按脚注 2 取半，精度标签沿用原合列。 |
| INT8 Tensor Core | 见下方 warp 指令微测 | **153.5 TOPS**（307 ÷ 2） | **307 TOPS** | PDF 第 5 页右下单 GPU 栏的印值带脚注 2。 |

<a id="hgx-int8"></a>

### HGX B300 单 GPU 的 INT8 峰值怎样由厂规复算？

NVIDIA 4169750（Oct25）第 5 页下半张表的右栏给 HGX B300 **每 GPU 307 sparse TOPS**，脚注 2 给出 dense 为一半，即 **153.5 dense TOPS**。该页上半的系统 Tensor 算力只有 FP4 与 FP8/FP6。官网另一张 HGX 平台规格表把产品列标为 **8× Blackwell Ultra SXM**，INT8 行印 **3 sparse POPS**，脚注同样给出 dense 减半。按十进制单位均摊，3 × 1000 ÷ 8 = **375 sparse TOPS/GPU**，再除 2 为 **187.5 dense TOPS/GPU**。由 PDF 的 307 乘回 8 得 2.456 POPS。两份原厂资料均未解释其与 3 POPS 的差异，也未公布足以归因的精确频率或未舍入规格。[Blackwell Ultra 数据表第 5 页](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5) · [HGX 官网平台列与脚注](https://www.nvidia.com/en-us/data-center/hgx/#specifications)

已有两组 B300 dense S8 warp MMA 指令微测，一组用整卡 CUDA event，另一组用每 SM 周期及同程序的校准频率。选择持续值时可按计时窗查原数与运算量。[B300 的两次 INT8 指令微测](../../microbench/nvidia/b300/tensor/E20031-warp-matrix-instructions-and-fragment-loads.md#dense-s8-warp)

<a id="fp4-operand-peak"></a>

### 148 SM 模型如何估算两种 FP4 指令的整卡峰值？

B300 微测库的 `peak_tflops` 模型按 148 个启用 SM 和 MMA 负载下的时钟参数 1.902 GHz 估计整卡上界。它按一次 MAC 计两次浮点运算，单位为 TFLOP/s。其逐精度记录里有两个 FP4 数值，单项未另印单位。选择时须先认出 MMA 的 kind、K 和 A 的供数路径。

| 具体指令 | 模型中的整卡量 | 如何应用 |
| --- | --- | --- |
| block-scaled FP4，`.kind::mxf4.block_scale.block32`、K64，示例 idesc 为 `0x08a00480` | **9,164 TFLOP/s** | 对应 `fp4_nvfp4_mxf4_blockscale`。A、B 都从 shared 读的 SS 直接采用该上界。若走 TS、B 从 shared 读且每个 tile 要用 `tcgen05.cp` 向 TMEM 供 A，则 64.4 cyc/tile-MMA 和约 72 cyc/cp 给出 9,164×64.4/72≈**8,196.7 TFLOP/s**。若 A 已在 TMEM，须另核其实际供数节奏。 |
| 非块缩放 dense E2M1，`.kind::f8f6f4`、K32 | **4,582 TFLOP/s** | 对应 `fp4_e2m1_dense`，是另一个 kind 的峰值记录。 |

用 BF16 验证单位，模型选 SS 时为 2,290.0 TFLOP/s，选上述有 cp 的 TS 为 2,048.3 TFLOP/s。HGX 产品表另给单 GPU FP4 的 18 sparse / 14 dense PFLOPS；Antonio Moral 的 BF16 实测按整个 kernel 的 CUDA event 时长统计。三者各有自己的工作量与时间条件。[各操作数路径的模型参数](../../microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md#ss-ts-peak) · [按 MMA 与 FMA 负载区分有效时钟](../../microbench/nvidia/b300/measurement/E20045-effective-clock-power-and-active-sm-scaling.md)

<a id="memory"></a>

## 显存、带宽与缓存

| 参数 | 值 | 范围与出处 |
| --- | --- | --- |
| HGX 单 GPU 显存 / 带宽 | 270 GB / 7.7 TB/s | 额定，十进制单位。 |
| 软件可见显存 | Moral 与 gpu004 各报 287,416,123,392 B（约 267.677 GiB） | Moral 的 `device__attribute_total_memory` 与 gpu004 的 `memory_bytes`。 |
| 另一份软件可见显存 | CycleScope 报 287,428,640,768 B（约 267.689 GiB） | 与上一值相差 12,517,376 B，即 11.9375 MiB。 现有记录未配对控制 ECC、MIG、驱动保留量或 SKU，差额原因未知。 |
| MIG | B300 288 GB 产品支持 `7g.269gb` | 此 profile 在 MIG 表的 memory、SM、L2 三列为 Full，最多一个实例。 名称与软件可见字节各有定义。 |

| 访问模式 | 实测 | 效率（以 7.7 TB/s 额定值为参照） |
| --- | --- | --- |
| Moral 全卡 global→shared，LDGSTS，4 stages、64 KiB 在途/SM | 7,024.05 GB/s | 91.22%，分子为逻辑载荷/整核 event 时长。 |
| 同一配置的单播 2D TMA | 6,961.02 GB/s | 90.40%，同一逻辑载荷口径。 |

这两行各先取每个 campaign 的中位，再平均三个中位。 若要判断实际 DRAM 流量，改用同一个 NCU 报告的读写计数和时长，分别读出入方向，再与额定带宽比较。

<a id="on-chip-memory"></a>

## 片上存储

| 层级 | 容量 | 实测带宽 | 实测延迟 |
| --- | --- | --- | --- |
| 寄存器文件 | 256 KiB/SM，按 reg32 计 | — | 依赖算术请按指令、操作数和测窗查表。 |
| 共享内存 / 统一缓存池 | CC 10.x 表中统一池 256 KB，SMEM 至多 228 KB/SM，32 banks | QuACK B300 单测 read 约 128、write 约 112 B/clk/SM，conflict-free | 读写带宽来自每线程 `uint4` 路径。 依赖 load 的延迟需另一计时窗。 |
| TMEM | 128 行 × 512 列，每格 32 bits，共 256 KiB/SM | — | 预算按列。 128×256 FP32 累加器占 256 列，两份用完 512 列，其他 TMEM 操作数需另留空间。 |
| L2 | Moral 为 132,644,864 B（126.5 MiB），最大 persisting L2 属性 82,903,040 B | — | 另一组 B300 微测在 64 MiB 工作集、默认缓存策略下以单线程 8 B 地址链测得 293.30 cyc/load。 |

在自备卡上测同一工作集时，先区分环里放的是 8 B 指针还是 4 B 下标。4 B 索引例采用 `.cg` 和 SM 周期；gpu004 的 1 GiB 索引环以 CUDA event 计 ns/load。[指针链的工作集、缓存策略与时钟](../../microbench/nvidia/b300/memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase)

<a id="interconnect"></a>

## 互联与传输方向

| 参数 | 值 | 方向与分母 |
| --- | --- | --- |
| NVLink 5 | 18 links/GPU × 100 GB/s = **1.8 TB/s** | 每链与总数均为双向合计。 对称时折合 900 GB/s 单向。 |
| PCIe Gen6 ×16 | 256 GB/s | 额定双向合计，按对称折 128 GB/s 单向。 实际路径还受主机及拓扑约束。 |
| gpu004 两卡 CE read | GPU0 发起、GPU1 → GPU0，764.161 GB/s | 512 MiB，逐格独立运行，CUDA events、七次中位。 对端请求和数据方向各自记录。 |

<a id="roofline"></a>

## 运算强度与屋顶线

把同一 HGX 单 GPU 的 dense 峰值除以 **7.7 TB/s**，用十进制 SI，得到下列规格推算。 以 BF16 为例，2,250 TFLOPS ÷ 7.7 TB/s = 292.21 FLOP/Byte。 放到 roofline 上的实测点，还应以该 kernel 的 FLOP 和同一计时窗所访问的 HBM 字节求算术强度。

| 精度 | 峰值算力 | 脊点算术强度（FLOP/Byte） |
| --- | --- | --- |
| FP32 | 75 TFLOPS | 9.74 |
| BF16 | 2.25 PFLOPS | 292.21 |
| FP4 | 14 PFLOPS | 1,818.18 |

<a id="specifications"></a>

## 规格与适用边界

选 CTA 大小时先看单个 block 和每 SM 的资源预算；估算吞吐时先选定 HGX 单 GPU、八卡平台或具名实机，再选精度与操作数来源。本页 Moral 实机为 NVIDIA B300 SXM6 AC；历史 MXFP4 实例的原显示名为 NVIDIA L20D，OEM 板号仍待部署方核实。

历史引用八卡系统表的常见折算包括：FP4 `144/108 PFLOP/s ÷ 8 = 18/13.5 PFLOP/s`（`13,500 TFLOP/s ÷ 8 TB/s = 1,687.5 FLOP/B`）、系统 FP32/FP64 `600/10 TFLOP/s ÷ 8 = 75/1.25 TFLOP/s`、HGX INT8 `3 sparse POPS ÷ 8 ÷ 2 = 187.5 dense TOPS`；BF16 2,250、FP8 4,500 与带宽须各随来源，精度与稀疏条件不可跨列（原表与差异见 [HGX INT8 两张原厂表](#hgx-int8) 与 [八卡系统与单卡折算](#eight-gpu)）。`sm_103` 与 `sm_100` 的机器目标分别按工具链核对。

<a id="toolchain"></a>

## 编译目标与运行环境

按 CC 选择可运行函数时还须检查构建目标。原案例的驱动 580.105.08、nvcc 13.1.115、NCU 2025.4.1.0 与 Moral 的采集环境分别登记。选用 `sm_103`、`sm_103f` 或 `sm_103a` 时，按具体指令、操作数与该版工具的接受条件核对。

<a id="synchronization"></a>

## 线程组与同步

同一 cluster 的 CTA 协同驻留于同一 GPC。可移植上限为 8 CTA，独立微测实例另记非可移植上限 16 CTA；单次 launch 按形状、实例资源与函数的 cluster 配置核对。CTA 间访问 peer 的分布式共享内存时，对方 CTA 须已进入运行且尚未退出。Group 2 的 TMEM 申请和释放各需成对 CTA 中各一个完整 warp 参与，MMA 发起另有自己的参与者。

<a id="numeric-behavior"></a>

## 数值宽度、舍入与编码

同为 E2M1 输入的 FP4 核可采用不同 scale：历史 MXFP4 候选每 32 元素共用一份二次幂 scale，例 89 的默认 NVFP4 为每 16 元素一份 UE4M3。比较精度时须同时固定 unpack 顺序、累加类型与最终转换。PTX 非 block-scaled `.kind::f8f6f4` 允许 descriptor 选择 F16 或 F32 的 D 表示，判断具体舍入行为需核同一操作数、D 位及读回值。

计算寄存器或内存中紧凑 payload 的逻辑流量时，该实验的“据规格推导”字段按每元素字节计（32 个值对应 FP4 16 B、FP6 24 B、FP32 128 B、FP64 256 B）；scale、padding、实际容器宽度与缓存事务另计。

| 数值格式 | 逻辑宽度 |
| --- | --- |
| FP4 | 0.5 B/elem |
| FP6 | 0.75 B/elem |
| FP32 | 4.0 B/elem |
| FP64 | 8.0 B/elem |

<a id="power-thermal"></a>

## 功耗、温度与运行频率

HGX 的 TDP 可配置至 **1,100 W**，Moral 这台 SXM6 AC 的上限亦设为 1,100 W。下表为 10 s 预热、至少 30 s 稳态采样下的三组 campaign 汇总，用同一遥测表的持续算力除以板功耗求能效。

| 负载（全设备） | 板功耗（W） | SM 时钟（MHz） | 温度（°C） | 持续算力（TFLOP/s） | 能效（TFLOPS/W，推算） |
| --- | --- | --- | --- | --- | --- |
| BF16 UMMA，单 SM work unit | 1,095.545416 | 1,901.768066 | 66.632512 | 2,102.002628 | 1.919 |
| BF16 UMMA，双 SM work unit | 1,091.374057 | 1,919.279685 | 64.119933 | 2,100.580827 | 1.925 |

功耗表中的 `mean_sustained_tflops` 与上方 [Tensor Core 表](#tensor-core) 的 CUDA-event 实测（原表 §3 `mean_tflops`）来自独立采样。散热规划看整机，DGX B300 标准系统为 10 RU 风冷，供电表给 14.5 kW（busbar）或 15.1 kW（PSU）。

<a id="eight-gpu"></a>

## 八卡系统与单卡折算

下表把 HGX/DGX B300 的八卡平台原数、单卡原列与均摊值放在同一行对照，避免跨表拼接口径：

| 指标 | 单卡原列 | 8 卡原列（及均摊） | 出处与适用口径 |
| --- | --- | --- | --- |
| HGX FP32 | 75 TFLOPS | 八卡 SXM 600 TFLOPS（旧推导 600÷8=75 属作者折算） | 单卡独立列见 4169750（Oct25）`#page=5`；8 卡见 HGX 官网 `#specifications`（HGX B300 / 8x NVIDIA Blackwell Ultra SXM） |
| HGX FP4（sparse / dense） | 18 / 14 PFLOPS | 144 / 108 PFLOPS（均摊 **18 / 13.5 PFLOPS/GPU**） | 4169750 `#page=5` 上半 Total FP4 Tensor Core¹（脚注 1、2）。单卡保留整数 14，13.5 为整机均摊，二者均非逐卡实测 |
| HGX FP8/FP6（sparse / dense） | 9 / 4.5 PFLOPS | 72 PFLOPS sparse（按脚注 2 取半即 dense 36 PFLOPS） | 4169750 `#page=5` 上半 Total FP8/FP6 Tensor Core²（脚注 2） |
| HGX FP16/BF16、TF32、INT8 | BF16 4.5/2.25 PFLOPS；INT8 307/153.5 TOPS（见 [Tensor Core 表](#tensor-core)） | 整板 sparse：FP16/BF16 36 PFLOPS、TF32 18 PFLOPS、INT8 3 POPS（按脚注 2 取半换算 dense） | 8 卡见 HGX 官网 `#specifications`（脚注 2）。平台列须先换单位再均摊；单卡直接读 4169750 `#page=5` 右栏，INT8 两表原数及差额见 [HGX INT8 复算](#hgx-int8) |
| HGX 平台规模、显存、带宽与 NVLink | 270 GB / 7.7 TB/s；NVLink 5 双向 1.8 TB/s | 8 个 Blackwell Ultra GPU、0 个 Grace CPU（宿主 OEM CPU 另列）；总快速内存 2.1 TB、总带宽 62 TB/s、总 NVLink Switch 14.4 TB/s | 4169750 `#page=5` 上半 Technical Specifications。实体机采集拓扑及单对 peer 载荷速率须按实际路由与方向另核 |
| DGX B300（用户指南） | 288 GB | 8 × NVIDIA B300 Blackwell Ultra GPUs，8 × 288 GB（表标 2.3 TB total），2 个第 5 代 NVLink Switch | 原厂 DGX 用户指南 `#dgx-b300-feature-summary`（GPU / GPU memory / NVSwitch）。不得由 288 GB 推称历史负载的软件可见字节数 |
| DGX B300（数据表） | —（整机口径） | 8×Blackwell Ultra SXM，整机总 GPU 内存 2.1 TB、62 TB/s，2 个 NVLink Switch（14.4 TB/s 汇总），系统供电 14.5 kW（busbar）/ 15.1 kW（PSU） | 原厂 DGX 数据表 `#page=3`（DGX B300 Technical Specifications）。供电数为整机系统规格 |

- **单卡原列与八卡均摊：** 引用分母时标明具体原表（例如 FP4 14 与 108÷8=13.5 PFLOPS、INT8 153.5 与 3 POPS÷8÷2=187.5 TOPS），不可跨表混用或读成逐卡实测。
- **DGX / HGX 内存容量差异：** DGX 用户指南列 `8×288 GB / 2.3 TB`，DGX 数据表与 HGX 平台表均列 `2.1 TB / 62 TB/s`；由单卡显示容量乘 8 得到的 `2,160 GB` 或 `2,304 GB` 均须标为算术值。两份 DGX 原厂文件未说明差异原因，显示精度、卡型细分与实际可用量以系统厂商定义为准。

## 相关实验与规格

- **B300 微测与编程：** [设备查询、实例身份与拓扑](../../microbench/nvidia/b300/measurement/E20042-device-attributes-identity-and-topology.md) · [驻留 warp、CTA 与各级资源预算](../../microbench/nvidia/b300/scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md) · [SM103 的工具、编译目标与运行支持](../../microbench/nvidia/b300/measurement/E20044-sm103-compiler-target-and-runtime-compatibility.md) · [按 CTA group 与 SS/TS 选峰值](../../microbench/nvidia/b300/tensor/E20049-tensor-peak-by-cta-group-and-operand-source.md) · [屋顶线、带宽分母与缓冲级数](../../microbench/nvidia/b300/measurement/E20046-roofline-bandwidth-compute-and-stage-budgets.md) · [MXFP4 GEMM 的解包、缩放与写回](../../programming/cuda-cpp/E50001-mxfp4-gemm-writeback.md#input-contract) · [tcgen05 block-scaled MMA 的操作数和尺度](../../programming/ptx/E80001-blockscaled-mma-operands.md#build-target)
- **NCU 性能报告：** [L20D 多 launch 的五窗中位](../../profile/nsight-compute/nvidia-sm103/2025.4.1.0/E40002-l20d-capture-medians.md#launch) · [B300 sm_103a 的 NCU 校准量](../../profile/nsight-compute/nvidia-sm103/2026.1/E40017-calibration-denominators-and-metric-scope.md#calibration) · [GPU1 的 GB110 与 L20D 显示名、GPU2 两次自测](../../profile/nsight-compute/nvidia-sm103/2026.1/E40019-workload-preconditions-and-profiler-windows.md#workload-preconditions)
- **原厂产品表：** [NVIDIA Blackwell Ultra 规格，第 5 页](https://dam-cdn.nvd.orangelogic.com/AssetLink/1k0p832eq8r5ca0u5383ie5o4tp3bst1.pdf#page=5)（HGX 单 GPU 与平台规格分列）
