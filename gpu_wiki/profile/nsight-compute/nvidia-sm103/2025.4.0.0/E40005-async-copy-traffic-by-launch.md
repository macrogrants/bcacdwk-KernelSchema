# E40005　LDGSTS、TMA 和 UMMA 的采集范围

B300 的 campaign 1（两级流水、16 KiB 在途）LDGSTS 启动读取 **17,226,318,080 B**、写入 **5,102,848 B**，耗时 **5,534,048 ns**，物理 DRAM 带宽 **3,113.710 GB/s**。每份报告独立按 `(读 B + 写 B) / GPU ns` 复算；与 TMA 比较时须固定 stages、在途字节和参与 CTA，而 event 有效带宽按算法有用字节计，分子与时窗不同。

适用条件：Nsight Compute `2025.4.0.0`、B300 SM103（Antonio Moral 的 GB300 microbench 研究）；方向、stage、活动范围与报告文件身份须各自匹配。

[复算时窗或读取自己的报告](../../../../examples/profiling/ncu_action.py)

<a id="measurement"></a>

## 测量与判读

三轮 copy 均用 148 CTA、128 线程/CTA、kernel replay，cache 与 clock control 均为 `none`。UMMA 的 issue 间隔、等待全部 MMA 完成的时钟窗与整个 kernel 的 `duration` 度量的是不同事件。

<a id="traffic-window"></a>

## 在同一次 launch 核读、写和时长

设备为 NVIDIA B300 SXM6 AC（CC 10.3），采集器 `2025.4.0.0 build 36690805`。用 `ncu --import "$copy_rep" --page session --csv` 核采集器身份（`$copy_rep` 为报告路径），再用 `--page raw --csv --print-units base --print-fp` 读指标值。本轮报告只有 1 个 range、1 个 action，以下字节、时长和 PC 均取自该 action。

<a id="detail-3"></a>

本次 launch 为 `ldgsts_benchmark_kernel`（ID 0、context 1、stream 7，148 CTA × 128 线程），配置 2 stages、每 SM 在途 16 KiB；工作集 512 MiB，应用内遍历 **32 遍**，预热 0 ms。NCU 采用 kernel replay、cache/clock control 为 `none`，`profiler__replayer_passes` 为 **1 pass**。前者 32 是应用循环次数，后者 1 是采集器取得本组计数所需的重放 pass 数。

<a id="detail-4"></a>

| 同一行的原指标 | 原单位 | 原值 |
| --- | --- | --- |
| `dram__bytes_read.sum` | byte | 17,226,318,080 |
| `dram__bytes_write.sum` | byte | 5,102,848 |
| `gpu__time_duration.sum` | ns | 5,534,048 |

<a id="detail-5"></a>

整核物理 DRAM 读写速率为 `(17,226,318,080 + 5,102,848) / 5,534,048 = 3,113.710`（十进制 GB/s）。作者另用 CUDA event 测有效输入带宽（三轮 × 30 样本，各轮取中位再平均），同配置得 **3,121.525 GB/s**。前者分子含显存接口全部读写，后者仅计基准定义的有效输入字节，且各自独立计时。

<a id="detail-6"></a>

若想问“这 17 GB 读量有多少来自某一条 LDGSTS”：在**这份**报告的同一 action 上，可由绝对 PC `0x100055df970` 查到 PTX、SASS 与作者源行，但整核字节字段没有逐 PC 归属，静态出现 12 处也不能用来分摊流量。[同一 action 的 PC 与 metric 关联](E40007-pc-correlation-and-source-lines.md)

<a id="detail-7"></a>

| stages | 在途 KiB | 搬运路径 | campaign 1 | campaign 2 | campaign 3 |
| --- | --- | --- | --- | --- | --- |
| 2 | 16 | ldgsts | 3,113.710（00） | 3,115.222（00） | 3,116.611（00） |
| 2 | 16 | tma | 3,025.691（01） | 3,026.593（01） | 3,028.907（01） |
| 4 | 32 | ldgsts | 5,128.812（03） | 5,113.663（03） | 5,108.702（03） |
| 4 | 32 | tma | 4,671.943（02） | 4,670.971（02） | 4,670.125（02） |
| 8 | 64 | ldgsts | 6,696.625（04） | 6,697.933（04） | 6,688.832（04） |
| 8 | 64 | tma | 4,793.505（05） | 4,798.768（05） | 4,798.437（05） |

<a id="umma"></a>

## 发射一个 MMA 与完整 kernel 的时间窗如何分开

在第一轮单 SM、N256/D256 的报告中查 `umma_1sm_m128n256k16_d256`：源码第 67 行对应首个 `UTCHMMA`，第 70 行另有 255 个静态位置，第 71 行 `UTCBAR` 属 commit；2SM 对应独立的报告与函数。kernel event、active SM 数、每次 commit/wait 与原样本中位数必须各自保留分母。

<a id="detail-9"></a>

下表由同组 UMMA 报告的 action、PC 与作者 `.cu` 核对而来；各报告均缺逐 PC 动态计数。

<a id="detail-10"></a>

| 轮次 | 原实现 | grid | GPU µs | SM 平均 GHz | 静态 UTCHMMA 位置 |
| --- | --- | --- | --- | --- | --- |
| campaign-1 | umma_1sm | `(1, 1, 1)` | 17,288.384 | 2.019173 | 256 |
| campaign-1 | umma_2sm | `(2, 1, 1)` | 17,430.080 | 2.018997 | 256 |
| campaign-2 | umma_1sm | `(1, 1, 1)` | 17,323.360 | 2.018117 | 256 |
| campaign-2 | umma_2sm | `(2, 1, 1)` | 17,467.488 | 2.018081 | 256 |
| campaign-3 | umma_1sm | `(1, 1, 1)` | 17,289.632 | 2.019221 | 256 |
| campaign-3 | umma_2sm | `(2, 1, 1)` | 17,431.200 | 2.019463 | 256 |

## 相关条目

[一次 GEMM 的 DRAM 字节与带宽](E40001-gemm-action-bandwidth.md) · [NCU 的相关 ID、绝对 PC 和源码](E40007-pc-correlation-and-source-lines.md) · [从同一 action 的绝对 PC 找源行](../../../../programming/sass/E90002-absolute-pcs-and-line-information.md) · [E10001 b300-hardware-specifications](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [LDGSTS 与 TMA 流水的有效带宽 · ldgsts-tma](../../../../microbench/nvidia/b300/memory/E20004-ldgsts-and-tma-pipeline-bandwidth.md#ldgsts-tma) · [指针链与工作集延迟 · pointer-chase](../../../../microbench/nvidia/b300/memory/E20002-pointer-chase-latency-by-working-set.md#pointer-chase) · [TCGEN05 MMA 的发射、完成和供数 · mma-issue](../../../../microbench/nvidia/b300/tensor/E20003-tcgen05-mma-issue-and-completion.md#mma-issue) · [TCGEN05 MMA 的发射、完成和供数 · cta-group-and-clock](../../../../microbench/nvidia/b300/tensor/E20003-tcgen05-mma-issue-and-completion.md#cta-group-and-clock)
