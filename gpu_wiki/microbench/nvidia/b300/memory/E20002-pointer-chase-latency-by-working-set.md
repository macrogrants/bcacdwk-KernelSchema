# E20002 指针链与工作集延迟

B300 的单线程 8 B 随机指针链在默认缓存策略下，32 KiB、64 MiB、256 MiB 三档分别测得 **48.30、293.30、664.89 cycles/load**。另一台 B300 SXM6 AC 以 CUDA event 测 1 GiB 的 4 B 索引环，得 **346.230 ns/load**。先选与应用相同的地址表示、缓存策略与工作集，再按各自的时钟和步数读表。

<a id="pointer-chase"></a>

## 在自己的卡上测一条依赖链

自写示例用一个线程读取 `next[node]`。随机排列的所有节点首尾相接，第 k 次返回的 uint32 索引参与第 k+1 次的地址计算。每次 `ld.global.cg.u32` 取 4 B，采用 L2 缓存策略并旁路 L1 数据缓存。设置一圈预热后用 `clock64()` 在同一线程内取首尾 SM 周期，逐次校验末索引，报告七次总周期的 min/median/max。[源码](../../../../examples/memory/pointer_chase.cu) · [构建、CPU 自检、SASS 和真机命令](../../../../examples/memory/README.md)

例如 `./chase 65536 262145` 用 256 KiB 工作集走四圈再加一步。初始主机建环、H2D 拷贝、kernel 启动、回传与 CPU 校验均在设备计时窗外。计时内包括循环控制、寻址、加载等待与末值判定。可固定工作集、逐次增加整圈数，以总周期对步数的斜率估稳定的 cyc/step。检查每一跳的寄存器依赖与末值校验才能识别循环被消除或只计到发起的情况。预热和实际访问范围共同影响驻留，时钟和 TLB 也会影响结果。

历史窗可按元素和时钟直接定位。[默认缓存 8 B 指针与 shared 对照的 10 个工况](#latency-conditions) · [4 B 索引和 CUDA event 的四次采集](#index-ring-events)

### CycleScope B300 r2 的协议、探针与摘要

| 层级 | 协议预设 | 固定版本的探针实际编码 | 作者摘要和适用条件 |
| --- | --- | --- | --- |
| L1 | 4 KiB、warm | 8 KiB，4 B 步长，`.ca`，整环预热后计 128 hops | 38.47 cyc/load，来源登记单线程、`clock64`、每格 32 样本，spread 为 0。 |
| L2 | 2 MiB、warm，拟按 8 个 SM 分 near/far | 2 MiB，4 KiB 步长，`.cg`，整环预热后计 128 hops，一个 block 一个 thread | 链 320.7 cyc/load，spread 1.7%，作者标 experimental。同轮单发 306.4，早期单发 305.4，链较早期单发高 5.02%。缺分 SM 的两组样本。 |
| DRAM | 1 GiB、pass 0、cache-control all | 2 GiB，随机 4 KiB 页环，64 hops，循环前及每样本前写 512 MiB scratch，分波使用 `.cg` 和 `.cv` | 894.4 cyc/load，spread 6.2%，超过 5% 判据。登记的旧模型值仍为 874.9。 |

协议为每轮 1,024 hops、四轮。运行脚本指定每格 32 次采样、4 次热身。r2 当次逐样本记录缺失，无法将摘要的三个周期值与实际采用的二进制、工作集、频率或 near/far 分组逐一对应。另有早期汇总把默认指针链的 L1/L2/DRAM 值从 38/309/746 调为 36/293/665 cyc，单条记录未给足以与下表逐工况对齐的参数。RTX PRO 5000/sm120 上的建议探针和拟测指令链也没有本卡的实际读数。

<a id="index-ring-events"></a>

## 1 GiB 索引环的四个 event 窗

gpu004 在 B300 SXM6 AC 上用 Sattolo 洗牌建 1 GiB 的 uint32 单环，由一个线程从 0 走 1,000,000 hops。先预热 3 次，每轮用 CUDA events 测 3 次 kernel 后除以 3，7 轮取中位。计时结束后另发一个遍历整环的 kernel，核验终点回到 0。表中 ms 是**每次 kernel** 的样本统计。换算为 ns/load 时，以中位 ms 乘 10⁶，再除以 1,000,000 loads，两列的数值因此相等。主快照的驱动为 610.57.04，CUDA 12.9。

| 快照时间（UTC，2026 年） | 最小 ms/kernel | 中位 ms/kernel | 最大 ms/kernel | 中位 ns/load |
| --- | ---: | ---: | ---: | ---: |
| 10-12 22:50:21 | 346.1266276041667 | 346.2300211588542 | 346.4042561848958 | 346.2300211588542 |
| 11-05 23:44:00 | 351.8887532552083 | 352.0104573567708 | 352.3240152994792 | 352.0104573567708 |
| 11-05 23:46:50 | 350.3852945963542 | 350.4541422526042 | 350.6566975911458 | 350.4541422526042 |
| 11-05 23:46:52 | 357.9509684244792 | 357.9940999348958 | 358.3559977213542 | 357.9940999348958 |

每一步是依赖寻址。该 event 窗计整个 kernel 的壁钟时间。跨机的标称 GHz 无法给出这些运行的 SM 周期数。

<a id="latency-conditions"></a>

## 默认缓存的 8 B 地址链和 4 B shared 对照

B300 的全局内存实验以一个线程沿自然对齐的 `void**` 随机单环访问，每个 8 B 槽存下一槽的地址。默认缓存策略，`clock64` 计 SM 周期，多次重复取最小。表内 L1、L2、DRAM 为原实验对工作集的分类，访问宽度是每条指令读取的**有效字节**。最后一行是另一个读 shared 的 4 B 整数链。

| 读到寄存器的操作 | 原报层级 | 工作集 B | 步数（loads） | B/load | 周期/load |
| --- | --- | ---: | ---: | ---: | ---: |
| LDG | L1 | 2,048 | 16,384 | 8 | 32.93 |
| LDG | L1 | 8,192 | 16,384 | 8 | 36.07 |
| LDG | L1 | 32,768 | 16,384 | 8 | 48.30 |
| LDG | L1 | 131,072 | 16,384 | 8 | 97.3 |
| LDG | L2 | 1,048,576 | 16,384 | 8 | 279.0 |
| LDG | L2 | 8,388,608 | 16,384 | 8 | 292.09 |
| LDG | L2 | 67,108,864 | 16,384 | 8 | 293.30 |
| LDG | DRAM | 268,435,456 | 33,554,432 | 8 | 664.89 |
| LDG | DRAM | 1,073,741,824 | 33,554,432 | 8 | 797.51 |
| ld.shared.b32（LDS） | SMEM | 131,072 | 16,384 | 4 | 28.57 |

<a id="latency-missing-fields"></a>

## 哪些量还需另测

这 10 个工况均未报告带宽、冲突、占用率或 sector 利用率。要比较多个独立请求的持续速率，需要另选并行度和有效字节分母。异步操作占用 shared 路径时，可在同一 grid 用中性对照和四连发 TCGEN05 拷贝分别测发射窗、shared 探针峰值和完成窗。[异步资源占用与配对对照](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#async-occupancy-conditions)

[按请求百分比查有效 L1 下界与转折](../scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#carveout-threshold)

[用请求大小、时延和带宽求在途深度](../measurement/E20046-roofline-bandwidth-compute-and-stage-budgets.md#requests-in-flight)

## 相关实验与规格

[缓存驻留、驱逐与分区](E20018-cache-persistence-eviction-and-partitions.md) · [TLB reach 与页表](E20040-tlb-reach-page-size-and-address-translation.md) · [B300 的硬件规格与适用条件](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [LDGSTS 与 TMA 流水的有效带宽](E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma) · [双卡 NVLink 读写方向](E20005-peer-transfers-and-nvlink-direction.md#p2p) · [异步资源占用与探针干扰](../scheduling/E20027-asynchronous-resource-occupancy-and-interference.md#async-occupancy-conditions) · [参考 active.max 的实际测窗和序号](../../../../profile/nsight-compute/nvidia-sm103/2026.1.1.0/E40009-active-cycles-case-identity.md#active-cycles) · [按 SASS 操作校准依赖、结果和发射](../measurement/E20110-sass-dependency-and-issue-calibration.md#calibration-windows)
