# Nsight Compute 2025.4.0.0 · B300 上一次 LDGSTS 搬了多少数据

<a id="traffic-window"></a>

## 在同一次 launch 核读、写和时长

读 Antonio Moral 原包中的 `campaign-1/ncu/00_ldgsts_s2_bif16.ncu-rep`，SHA-256 为 `43c79fe885c083ff00763403f845e0b6ec32ff630418217768baf81c7176616f`。原机 NVIDIA B300 SXM6 AC、CC 10.3，采集器 2025.4.0.0 build 36690805。用 `ncu --import "$copy_rep" --page session --csv` 查采集器，`copy_rep` 是该报告的路径；同一工具加 `--page raw --csv --print-units base --print-fp` 读一行指标值。作者原 CSV 和 `campaign-1/ncu/index.json` 的 `cases[0]` 可交叉核对。[取得定版数据和导入器说明](b300-bf16-gemm.md#one-launch) · [公开作者数据说明](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/README.md)

本次是 `ldgsts_benchmark_kernel`，ID 0、context 1、stream 7，148 个 CTA，每 CTA 128 个线程。配置为 2 个 stage，每 SM 在途 16 KiB；命令申请 512 MiB 工作集，应用内遍历 32 遍，预热 0 ms。这次 NCU 采集使用 kernel replay、cache/clock control 为 none，`profiler__replayer_passes` 为 1 pass。前一个 32 是应用代码的遍历次数，后一个 1 是采集器为取得本组计数所需的 pass 数。[采集版本的遍历、commit 与 wait](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L84-L121) · [同卡不同拷贝协议](../../../../microbench/nvidia/B300/memory.md#ldgsts-tma)

| 同一行的原指标 | 原单位 | 原值 |
|---|---|---:|
| `dram__bytes_read.sum` | byte | 17,226,318,080 |
| `dram__bytes_write.sum` | byte | 5,102,848 |
| `gpu__time_duration.sum` | ns | 5,534,048 |

整次 kernel 的物理 DRAM 读写速率为 `(17,226,318,080 + 5,102,848) / 5,534,048 = 3,113.710` 十进制 GB/s。作者另用 CUDA event 统计有效输入带宽，三轮、每轮 30 个样本，先取各轮中位数再平均，同配置得到 **3,121.525 GB/s**（包内 `analysis/memory_paths.csv` 第 2 行）。前者的分子包括显存接口全部读写，后者用基准程序定义的有效输入量，两者各有计时窗。要比较更深的 pipeline，先固定工作集、stage、在途字节与上述计量方式，再选匹配的另一组结果。[B300 的 stage 对照](../../../../microbench/nvidia/B300/memory.md#ldgsts-tma)

如果问题变成“这 17 GB 读量有多少属于某一条 LDGSTS”，可以在**这份**报告的同一 action 上查到 PC `0x100055df970` 的 PTX、SASS 及作者源行。整核字节字段没有逐 PC 归属。静态出现 12 处也不足以分摊流量。[同一 action 的三个 PC 接口](../../../../programming/sass/b300-blockscaled-mma.md#report-source) · [B300 工作集怎样影响依赖访存](../../../../microbench/nvidia/B300/memory.md#pointer-chase)

[按工具回目录](../../../../README.md#by-tool)

[原作者 campaign 对照](../../../../microbench/nvidia/B300/memory.md#ldgsts-tma)。同 SHA 的 NCU 字节与时长可相除；作者 event/useful、各三轮样本独立。

[18 次拷贝测量如何按方法和轮次比较](b300-copy-campaigns.md)。

[逐原题的已有卡的测法](b300-async-copy-traffic-window.md)。

[原工况和例中指令](b300-async-copy-traffic-window-source-observations.md)。

<a id="umma"></a>

## 发射一个 MMA 与完整 kernel 的时间窗如何分开

在第一轮单 SM、N256/D256 的报告中查函数 umma_1sm_m128n256k16_d256。作者 .cu 第 67 行对应第一个 UTCHMMA，70 行另有 255 个静态位置，71 行 UTCBAR 属 commit。2SM 是独立报告及函数。kernel event、active SM 数、每次 commit/wait 和原样本中位数必须各记分母。

同份 UMMA 报告、action、PC 与作者 .cu；逐 PC 动态计数缺。[报告 PC 的 PTX 与源码落在哪里](../../../../programming/sass/b300-blockscaled-mma.md#report-source)

[采集版 .cu 第20行](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/memory_paths/ldgsts.cu#L20) · [发布包与数据来源](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38)

[返回 GPU Wiki 目录](../../../../README.md#by-tool)

[同原作者算子的不同窗口](../../../../microbench/nvidia/B300/instructions.md#mma-issue)。Moral 的 UMMA rep、原 study group/campaign、active SM 各自定位；同一静态 PC 无动态发射次数。

[单 SM 和双 SM 的六次 UMMA launch 究竟测到什么](b300-umma-campaigns.md)。
