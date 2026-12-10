# E21002 B200 的硬件解压与分层工作集

B200 的 nvCOMP 实验以 100 MB 数据集、64 KB chunk 分别按压缩输入与解压输出计 GB/s。[chunk 的 85% 判据](#decompression-inflight-chunks)在方法节与表 III 图注用了不同分母，[SpMV 的 3.16×](#compressed-spmv)是另一组整算子估算。

**解压输入/输出字节、chunk 在途量与缓存遍历各测什么？**

<a id="measurement-conditions"></a>

## 设备、计时与输入

本页收录两部分来源：一条历史 L2 延迟技术笔记（缺实测条件），以及 Aaron Jarmusch 等 `2512.02189v3` 在 B200 上的硬件解压引擎（nvCOMP）、压缩 SpMV 与 STREAM Triad 测量。阅读带宽前先核对分子是压缩输入字节、解压输出字节还是逻辑数组字节。

<a id="cache-latency"></a>

## 技术笔记的远近 L2 延迟有哪几项缺测条件？

历史笔记按 V100、A100、H100、所称 Blackwell 依次列出 6、40、50、126 MB，并以两个约 63 MB 分区解释最后一项；近/远访问延迟估为约 300/800 cycles（H200 远端约 700，A100 近/远约 200/550）。原节缺少工作集、指针链、发起 SM、频率及逐点报告，且标题与内文的设备身份冲突，仅作历史估算。要复现分区差异，须先固定设备与首发 SM，控制工作集、访问模式和命中层级，并成对记录依赖 load 的原始周期。

<a id="working-set-bandwidth-summary"></a>

## 跨工作集的有效带宽

在 `2512.02189v3` 的跨设备汇总表中，B200 的 STREAM Triad（4–16 GB 数组）报 **4.14 TB/s**（H200 列为 `—`，细分数组档见[下方 STREAM Triad 表](#stream-triad-working-sets)）。同卡的 [SpMV 稀疏矩阵、平均耗时与压缩基线](#compressed-spmv) 使用整算子窗口。

<a id="decompression-formats"></a>

## 100 MB 输入的解压吞吐与延迟

Aaron Jarmusch 等用 64 KB chunk 解压 100 MB 数据集。输入和输出带宽分别按压缩数据读入量与解压数据产生量计算，时延覆盖端到端解压；`cascaded` 与 `ans` 只报告输出带宽和时延。

| 格式 | 压缩比 | 输入 GB/s | 输出 GB/s | 时延 ms | 作者用例 |
| --- | --- | --- | --- | --- | --- |
| lz4 | 1.00× | 173.23 | 172.55 | 0.608 | — |
| snappy | 1.91× | 61.38 | 117.24 | 0.894 | Real-time |
| zstd | 2.00× | 77.50 | 154.94 | 0.677 | General |
| gzip | 2.00× | 42.00 | 83.83 | 1.251 | Legacy |
| cascaded | N/A | N/A | 213.42 | 0.491 | — |
| bitcomp | 3.00× | 154.02 | 462.37 | 0.227 | Scientific |
| ans | N/A | N/A | 539.21 | 0.194 | — |

<a id="lz4-data-patterns"></a>

## LZ4 的数据模式如何改变输入和输出带宽？

Aaron Jarmusch 等使用 100 MB 数据集和 LZ4，分别计压缩输入与解压输出的字节。

| 数据模式 | 压缩比 | 输入 GB/s | 输出 GB/s | 时延 ms |
| --- | --- | --- | --- | --- |
| Random | 1.00× | 173.23 | 172.55 | 0.608 |
| Mixed | 1.98× | 80.11 | 158.94 | 0.660 |
| Repetitive | 15.02× | 14.63 | 219.80 | 0.477 |
| Zeros | 245.45× | 0.85 | 209.83 | 0.500 |

<a id="decompression-inflight-chunks"></a>

## 解压 chunk 大小时应保持多少在途操作？

B200 的表 III 对 100 MB 载荷启用 nvCOMP 硬件解压，扫描 1…1024 个并发操作。CPU 预压缩，设备端计解压及搬运，100 次热身后取 1000 次均值。方法节的 85% 效率按「每操作吞吐 ÷ 峰值单操作吞吐」定义，表 III 图注却写「维持约 85% 以上峰值吞吐的最小并发」。两种表述均出自作者，表中也没有注明峰值 GB/s 所取的压缩输入或解压输出端。

饱和批大小另按继续增加并发时约 5% 的边际吞吐增益取点。例如 128 KB 的深度为 8、饱和批大小为 256，都是这组请求尺寸和判据下的实验值，不能据此确定整卡队列的物理槽数。

| chunk | 峰值 GB/s | 流水深度（并发操作） | 饱和批大小 | 相对串行的最大倍数 |
| --- | --- | --- | --- | --- |
| 32 KB | 55.84 | 1 | 1024 | 89.11× |
| 64 KB | 71.70 | 2 | 512 | 60.61× |
| 128 KB | 87.67 | 8 | 256 | 35.77× |
| 256 KB | 112.10 | 8 | 256 | 47.19× |

<a id="compressed-spmv"></a>

## 压缩表示的 SpMV：3.16× 的基线是什么？

Jarmusch 等 v3 的表 XIV 报下面三组 SpMV 整算子数据。§VII-A 的整算子协议为 10 次热身后取 100 次均值。

| 稀疏矩阵 | 稀疏率 | GFLOP/s | 平均 ms |
| --- | ---: | ---: | ---: |
| webbase-1M | 99.99% | 5.08 | 39.32 |
| circuit5M | 99.95% | 4.94 | 201.44 |
| ldoor | 99.98% | 5.03 | 71.93 |

三行都印 **3.16×**。表题写「Hardware Decompression」，正文将该倍数称为**软件压缩表示相对未压缩基线的估算**，并称稀疏行指针数组的 RLE 压缩比约 8.2×。论文没有给出与每行配对的未压缩时间，也没有分离硬件 DE 在这些 SpMV 调用中的贡献。独立 DE 微测的 GB/s、并发请求数和串行基线见[表 III 的 chunk 窗口](#decompression-inflight-chunks)。[SpMV 表 XIV 与同节正文](https://arxiv.org/html/2512.02189v3#S7.T14)

<a id="stream-triad-working-sets"></a>

## STREAM triad 的工作集与字节口径

据 `2512.02189v3`（B200）：

| Array Size | B200 带宽 (TB/s) | B200 % peak |
| --- | ---: | ---: |
| 4 GB | 4.141 | 51.8% |
| 16 GB | 4.140 | 51.8% |

<a id="working-set-protocol"></a>

## 缓存与 DRAM 的工作集和计时方式

下表汇总 `2512.02189v3` 各节未直接并入上表的环境、单请求基线与口径说明（设备为 B200，H200 对照仅依原段）：

| 论文章节 | 协议边界或补充观测 | 关键数值 |
| --- | --- | --- |
| IV-A 2 Decompression Engine Characterization | 七种格式均用 100 MB 预压缩数据集，设备端计时含解压与数据传输，100 次热身后取 1000 次均值，输入与输出字节分别作分子。并发扫描 32–256 KB chunk、1–1024 请求；作者以约 85% 单操作峰值界定流水深度、约 5% 边际增益界定饱和。 | 100 MB、32–256 KB、85%、5% |
| V-A Tensor Memory (TMEM) | 作者说明 B200 TMEM 组织为每 SM 512 columns × 128 lanes × 32 bit（256 KB）；宽度/stride 测例的 64×64 FP8 tile 为 4 KB，文中带宽结论按作者 TMEM 方法使用。 | 256 KB/SM、4 KB tile、16 TB/s |
| V-B Decompression Engine (DE) | 论文正文给出 0.227–1.251 ms 的端到端时延范围（含超过 1 ms 的 gzip），具体按表 I 各格式核对（表中 ans 为 0.194 ms）。V-B 正文另报单请求带宽从 32 KB 的 0.63 GB/s 升至 256 KB 的 3.13 GB/s；表 III 的并发观测中，32 KB 请求至 batch=1024 仍上升，128–256 KB 在 batch≈256 达饱和口径；作者给出 32–64 KB 小块流水深度 1–2、128–256 KB 约 8，随数据与实现变化。 | 正文 0.227–1.251 ms（表 I ans 0.194 ms）；单请求 0.63→3.13 GB/s；深度 1–2 vs ~8 |
| VII-A Experimental Methodology | 环境为 CUDA 12.6，STREAM/DGEMM 标 driver 560.x、nvcc 12.6；文中 L2 hit-rate 由 throughput counters 推得，非逐请求命中计数。 | L2 hit-rate 68–84% |
| VII-C 2 Sustained Memory Bandwidth | STREAM Triad 使用三数组，本机仅实测 4 GB 与 16 GB，64/128 GB 档未运行（原文另涉 192/384 GB 语境）；已测两档约 4.14 TB/s，约占 8 TB/s 理论峰值的 52%。 | 4–16 GB 约 4.14 TB/s（~52% of 8 TB/s） |

## 相关实验与规格

[B200 的硬件规格与适用条件](../../../hardware/nvidia/E10002-b200-hardware-specifications.md) · [B200 上 FlashInfer 的 FP8 GEMM 与专家路由计时](E21003-flashinfer-fp8-gemm-and-moe-windows.md)

实验与规格表据 Aaron Jarmusch 等的论文改编，按设备、精度与计时窗重新编排。[论文与原表](https://arxiv.org/html/2512.02189v3) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
