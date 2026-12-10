# E40001　一次 GEMM 的 DRAM 字节与带宽

B300 SXM6 AC 的 4096³ BF16 persistent-2CTA 热启动中，取同一 action 的 DRAM 读 43,549,696 B、写 67,417,088 B，除以同 action 的 84,864 ns，得 **1,307.584 GB/s**（十进制下 `1 B/ns = 1 GB/s`）。热启动时输入已在缓存中，逻辑 A/B/C 大小或 TMA 请求量都不能代替设备实际 DRAM 字节。

适用条件：Nsight Compute `2025.4.0.0`、NVIDIA B300 SXM6 AC（SM103，CC 10.3）、热 launch、十进制 GB/s。具名报告来自 Antonio Moral 的 GB300 microbench 研究。

[复算时窗或读取自己的报告](../../../../examples/profiling/ncu_action.py)

<a id="measurement"></a>

## 测量与判读

先用 range、action、kernel 名与 grid 确认目标启动，再取同一 action 的 `dram__bytes_read.sum`、`dram__bytes_write.sum` 和 `gpu__time_duration.sum` 的 raw 值及单位。若时长单位为 µs，先乘 1,000 转为 ns。同名函数的另一次采集独立成行，不要跨行相除。

<a id="one-launch"></a>

## 同一输入的 tile 与时间窗

在作者的 8192³ BF16 输入上，可优先试 `256×256` tile：相比 `256×128`，单次 NCU launch 和独立 graph 重复计时都更短。4096³ 上单次 NCU 差值仅 256 ns，应结合同一形状的重复计时判断。

<a id="detail-3"></a>

这批数据采集自 NVIDIA B300 SXM6 AC（CC 10.3），采集程序提交为 `5f6902c5`，下表速率为对作者原报告的独立复算。在无 GPU 的 Linux 主机上，也可用 Nsight Compute CLI 离线导入原 `.ncu-rep`。[B300 SXM6 AC 的设备身份](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#identity)

<a id="gemm-hot"></a>

## 同形状换 tile，各算各的字节与时间

工况为 BF16 A/B、FP32 输出、`L=1`。同形状两个 worker 的 `operands_sha256.a` 与 `.b` 分别一致，`validation.first_launch` 和 `after_profiled_launch` 均为 PASS。每个 worker 先验一次、预热五次，再在 NVTX `gb300_gemm_profile/` 内选一次普通 launch；采用 application replay，cache/clock control 为 `none`，pipeline boost 为 `dynamic`，每份报告 1 pass。

<a id="detail-5"></a>

每行对应 `gemm-profile-hot/` 中一份报告的唯一 launch。三列原键依次为 `dram__bytes_read.sum`、`dram__bytes_write.sum`、`gpu__time_duration.sum`，单位行依次为 **byte、byte、ns**；推得带宽按本行 `(读 + 写) / 时长` 计算（`1 B/ns = 1` 十进制 GB/s）。[研究版本与测量资料](https://github.com/Antoniomv7/gb300-microbench/tree/b6d72b970142dbed778212e25b1e73cb0abf3a38) · [G 组与 campaign 工况区分](E40006-occupancy-and-counter-rollups.md#identities)

<a id="detail-6"></a>

| 报告前缀 · M×N×K · 实现 | DRAM 读（B） | DRAM 写（B） | 本次时长（ns） | 推得 GB/s | 另窗 graph 均值（µs） |
| --- | --- | --- | --- | --- | --- |
| 00 · 4096×4096×4096 · 256×128 | 43,549,696 | 67,417,088 | 84,864 | 1,307.584 | 81.970 |
| 01 · 4096×4096×4096 · 256×256 | 61,414,400 | 67,848,448 | 84,608 | 1,527.785 | 80.603 |
| 02 · 4096×4096×4096 · cuBLASLt | 59,276,544 | 67,763,456 | 82,496 | 1,539.953 | 77.417 |
| 03 · 8192×8192×8192 · 256×128 | 3,501,944,320 | 272,498,432 | 771,648 | 4,891.405 | 761.378 |
| 04 · 8192×8192×8192 · 256×256 | 2,053,920,000 | 273,749,760 | 557,536 | 4,174.923 | 564.107 |
| 05 · 8192×8192×8192 · cuBLASLt | 1,163,942,912 | 272,312,832 | 512,480 | 2,802.560 | 519.218 |
| 06 · 32768×512×4096 · 256×128 | 1,077,597,184 | 72,055,552 | 193,408 | 5,944.184 | 183.684 |
| 07 · 32768×512×4096 · 256×256 | 545,787,392 | 68,279,552 | 121,792 | 5,041.932 | 115.253 |
| 08 · 32768×512×4096 · cuBLASLt | 277,057,280 | 68,609,792 | 95,872 | 3,605.506 | 90.231 |

<a id="rectangular"></a>

## M 很长、N 很窄时还值得试宽 tile 吗

取同一采集的 06、07 两份报告（`M=32768, N=512, K=4096, L=1`），两份 worker 的 A/B 摘要仍分别一致、前后验证均 PASS。`256×128` 与 `256×256` 的原 `gpu__time_duration.sum` 分别为 193,408 ns 与 121,792 ns，另窗 `graph_mean_kernel_time_us` 分别为 183.684 µs 与 115.253 µs。两种计时都支持在这个非方阵上把宽 tile 纳入首批候选；换到新形状时再核 cluster 驻留、tile 整除性与实际供给量。

<a id="tma-byte-calibration"></a>

## TMA 路径与 DRAM 是否计同一批字节

独立单播校准中，useful 传输与 global TMA load 原计数同为 17,226,006,528 B，而 DRAM 读为 17,226,103,296 B。单条 TMA 路径的字节计数与整卡 DRAM 读字节各有边界，不能互相替代。

<a id="detail-9"></a>

下表给出各 action 整次 launch 的 `global TMA load` 总字节（校准报告的同 action、PTX 与发行头坐标均随原件对应）。

<a id="detail-10"></a>

| action | global TMA load sum（B） |
| --- | --- |
| G-00 | 1,610,612,736 |
| G-01 | 1,073,741,824 |
| G-02 | 1,073,741,824 |
| G-03 | 12,884,901,888 |
| G-04 | 8,589,934,592 |
| G-05 | 8,589,934,592 |
| G-06 | 1,610,612,736 |
| G-07 | 1,073,741,824 |
| G-08 | 1,342,177,280 |
| G-cal | 17,226,006,528 |

<a id="replay-controls"></a>

## 两次相同名字的采集可比较哪些窗口

对比同名 kernel 的两次采集前，先核对 replay 模式、pass 数、冷热状态、NVTX 过滤和计时边界。本页热缓存配对均含五次预热、application replay 且 cache/clock control 为 `none`；内部 MXFP4 则包含输入重放与缓存驱逐。过滤时，`--launch-skip` 只计过滤命中，`--launch-skip-before-match` 计全部 launch；graph replay 的事件计时与单次普通 launch 也应分开记录。

<a id="other-captures"></a>

## FlashKDA 的寄存器数能解释哪种驻留差异

FlashKDA 的 MIT 决策记录给出 B300 上两个函数的 occupancy API 结果：两者均为 256 线程/CTA、静态 shared 8,192 B、动态 shared 0 B。主实现 `cfbi::rows_kernel` 用 128 regs/thread，API 返回 2 CTA/SM；参考实现 `cfbi::ref::rows_kernel` 用 40 regs/thread，返回 6 CTA/SM。按每 SM 65,536 个 32-bit 寄存器粗算，分别是 `floor(65,536 / (256 × 128)) = 2` 和 `floor(65,536 / (256 × 40)) = 6`。这两组数字只能判断调寄存器后**理论驻留上限是否变化**；要判断活跃 CTA、瓶颈或时延，仍须对同函数、同输入、同冷热窗采集对应 action。

作者记录保留的改动顺序为 trims、staged E tile、once-per-row A fragments，另登记了 B300 的六组冷/热计数（`n=1` 与 `n=128` 各有 `pos49 cold`、`pos49 warm`、`pos63 cold`）。三份公开修订均缺这六个计数文件，因此现有记录只能确认 occupancy API 数值，无法提供这些窗口的实际字节、stall 或 PC。

## 相关条目

[LDGSTS、TMA 和 UMMA 的采集范围](E40005-async-copy-traffic-by-launch.md) · [占用预算、周期和计数归一化](E40006-occupancy-and-counter-rollups.md) · [参考 active.max 的实际测窗和序号](../2026.1.1.0/E40009-active-cycles-case-identity.md) · [E10001 b300-hardware-specifications](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md) · [B300 的硬件规格与适用条件 · identity](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#identity) · [B300 的硬件规格与适用条件 · memory](../../../../hardware/nvidia/E10001-b300-hardware-specifications.md#memory) · [驻留 warp、CTA 与各级资源预算 · execution-limits](../../../../microbench/nvidia/b300/scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#execution-limits) · [驻留 warp、CTA 与各级资源预算 · occupancy](../../../../microbench/nvidia/b300/scheduling/E20043-resident-warps-blocks-and-launch-resource-limits.md#occupancy)
