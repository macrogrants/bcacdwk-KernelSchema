# E40018　RTX A4500 的六个 NCU action 能解释哪些访存差异？

<a id="samples"></a>

NVIDIA 随安装包分发的三对示教报告均记录 **NVIDIA RTX A4500（CC 8.6、56 SM）**，各含 1 个 range、1 个 action、839 个不同 metric 名。采集端为 **Nsight Compute Target `2023.3.0.0 build 33266684`**（命令路径含 `2023.3.1`），导入端为 `2025.4.1.0`；六次 Session 均记 CUDA 12.3、display driver 545.19。附表保留采集时间（原时区未注明）、输入、几何、原计数与字节，读表即可复算。[六个 action 及完整 metric 名](E40018-sample-actions.tsv) · [E10029 报告设备的可见容量及其他资源](../../../../hardware/nvidia/E10029-rtx-a4500-device-attributes.md#reported-device)

| 同一示例的两次独立启动 | 输入和每 CTA 线程 | 同窗可比的计数 | 单 action 时长 |
| --- | --- | --- | --- |
| Sobel float / double | 1024×1024 像素，grid 64×64，block 16×16 | 22 / 34 regs/thread；float 的 long-scoreboard 原始 warp 样本共 372，其中最热 PC 有 274（73.7%） | 31,872 / 628,032 ns |
| FP32 transposeCoalesced / transposeNoBankConflicts | 8192×8192，grid 256×256，block 32×8，均 24 regs/thread | 每个 action 都是 8,388,608 global-load sectors / 2,097,152 requests = 4；shared-load conflicts 为 65,011,712 / 0，shared-load wavefronts 为 67,446,928 / 2,098,898 | 1,420,832 / 997,632 ns |
| addConstDouble / addConstDouble3 | 同为 1,048,576 个 double3、每数组 24 MiB，block 256，grid 12,288 / 4,096，均 16 regs/thread | 同为 98,304 global-load requests；分别 786,432 / 2,359,296 sectors，即 8 / 24 sectors/request | 89,728 / 89,856 ns |

**Sobel 的 274/372 是谁的份额？** 分母是 float 版该 action 单个 stall reason 的原始样本，分子是同一 reason 下绝对 PC `0x7ff17525d470` 的命中数；换成全部 stall、总周期或整卡耗时都会改变分母。若要追查 float/double 的耗时差，下一步查两份 action 的动态指令、管线与编译资源；这对含访存与控制流的图像核不能用来测 FP64 峰值。[原 PC 的统计方法](../../nvidia-sm103/2025.4.0.0/E40007-pc-correlation-and-source-lines.md#measurement)

**转置加一列为何值得查 shared？** 两核均将 32×32 tile 搬入 shared，第二份把物理行距从 32 改为 33 个 float。global load 同为 4 sectors/request，而 shared load 额外 wavefront 归零，耗时比 `1,420,832 / 997,632 = 1.424×`。迁到新输入时，须同步查 load/store 路径、字节与时长，并重新核对 tile、访问方向与冲突。

**double3 的 sectors/request 变三倍，时间也变三倍吗？** 同一块数组分别按连续标量 `double`（三倍线程数）或每线程一个 `double3` 读取。两次 duration 仅差 128 ns，物理 DRAM read 分别为 25,170,176 B 与 25,172,480 B。可见 L1 全局 load 的 `sectors/request` 不能直接换算成 DRAM 字节、实测 GB/s 或端到端加速；做对照时须固定元素数与总工作量，取目标层的同窗分子分母。

来源为 NVIDIA Nsight Compute 安装包随附的 `instructionMix`、`sharedBankConflicts`、`uncoalescedGlobalAccesses` 范例。此页只保留示例输入与可核实的事实。
