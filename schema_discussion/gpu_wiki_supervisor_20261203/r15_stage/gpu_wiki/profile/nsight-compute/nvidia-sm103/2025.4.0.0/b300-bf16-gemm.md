# Nsight Compute 2025.4.0.0 · 改宽 BF16 tile 后，B300 的流量和时间怎样变

<a id="one-launch"></a>

## 取得公开报告，先核采集器和 launch

在作者的 8192³ BF16 输入上，先试 256×256 tile：相比 256×128，单次 NCU launch 和独立 graph 重复计时都更短。4096³ 的单次差值只有 256 ns，应结合该形状的重复计时。下面的源和数据可公开回查。

Antonio Moral 的研究数据来自 NVIDIA B300 SXM6 AC（CC 10.3）。数据发布提交为 `b6d72b970142dbed778212e25b1e73cb0abf3a38`，采集程序提交为 `5f6902c536a2d35183d2d2cbe0ec2561364f4884`。原包随作者 BSD-3-Clause 项目发布，第三方工具与生成代码依各自条款。以下是对作者报告的独立计算。可在没有 GPU 的 Linux 主机上，用 Nsight Compute CLI 离线导入。[数据说明与校验和](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/data/README.md) · [Antonio Moral 的许可](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/LICENSE) · [设备身份](../../../../hardware/nvidia/B300_hardware_datasheet.md#identity)

在可写目录运行下列 Bash。解包后，同目录下的 `.worker.json` 保存每个 GEMM 报告的输入摘要和校验状态，同名 `.csv` 保存作者的指标导出。

```bash
release=b6d72b970142dbed778212e25b1e73cb0abf3a38
bundle=study-20261021T202311Z.tar.gz
repo_api=https://api.github.com/repos/Antoniomv7/gb300-microbench
curl -fsSL -H "Accept: application/vnd.github.raw+json" \
    "$repo_api/contents/data/$bundle?ref=$release" -o "$bundle" &&
  echo "8d410c2230ffad11be094df427c53394ed6145782d7a5890b6378c649a81254f  $bundle" | sha256sum -c - &&
  tar -xzf "$bundle"
study="$PWD/runs/study-20261021T202311Z"
rep="$study/gemm-profile-hot/00_4096x4096x4096_persistent_2cta.ncu-rep"
ncu --version
ncu --import "$rep" --page session --csv
metrics=dram__bytes_read.sum,dram__bytes_write.sum,gpu__time_duration.sum
ncu --import "$rep" --page raw --metrics "$metrics" --csv \
    --print-units base --print-fp --print-kernel-base function
```

Session 中的 `Nsight Compute Target` 为 **2025.4.0.0 build 36690805**，本页复读的导入器为 **2025.4.1.0 build 37053803**。上述 `00` 报告的 SHA-256 是 `3c8caae60919e5d4ef2843789778a7eecd519de63368e8d1325bf6f8a89dd6ec`。raw 中只出现 ID 0，context 1、stream 7，grid `(2,1,74)`、block `(192,1,1)`。其他报告会复用这些编号，回读时连同完整文件名或摘要一起记。示例命令只选三个计数，读表头、单位、该次 launch 的值三行即可。去掉 `--metrics "$metrics"` 可与作者完整 CSV 逐列比对，查看 TMA 计数等其他已采字段。[2025.4 CLI 报告导入](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile-import)

[同一公开设备回显](../../../../hardware/nvidia/B300_hardware_datasheet.md#identity)。Moral 原 rep SHA + action，公开 SXM6 AC/CC10.3；与 L20D 部署独立。

[用 34 份报告各自的 SHA 与 launch 检查原件](b300-report-provenance.md)。

<a id="gemm-hot"></a>

## 同形状换 tile，各算各的字节与时间

工况是 BF16 A/B、FP32 输出、L=1。采集提交的 `gemm_comparison.py:27–32` 把 `persistent_2cta` 与 `persistent_2cta_256x256` 配给同一 `PersistentDenseGemmKernel` 类；均为 cluster (2,1)、双 CTA、tile M=256，tile N 从 128 改为 256。第 138–145 行按所选实例检查可实现性和 active-cluster 设置。每个形状的两个 worker 的 `operands_sha256.a` 和 `.b` 分别相等，`validation.first_launch`、`after_profiled_launch` 均为 PASS。每个 worker 先验一次，预热五次，在 NVTX `gb300_gemm_profile/` 中选一次普通 launch。application replay，cache/clock control 为 none，pipeline boost 为 dynamic，每份报告一个 pass。[固定实现的两个配置](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/gemm_comparison/gemm_comparison.py#L27-L32) · [所选实例的检查与编译](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/gemm_comparison/gemm_comparison.py#L138-L145) · [采集代码的模式与输入校验](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L45-L110) · [采集过滤](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L178-L199)

每行是 `gemm-profile-hot/` 中一份报告的唯一 launch。三列原键依次为 `dram__bytes_read.sum`、`dram__bytes_write.sum`、`gpu__time_duration.sum`，单位行依次为 **byte、byte、ns**。最后一列按本行 `(读 + 写)/时长` 计算；1 byte/ns = 1 十进制 GB/s。

| 报告前缀 · M×N×K · 实现 | DRAM 读（B） | DRAM 写（B） | 本次时长（ns） | 推得 GB/s | 另窗 graph 均值（µs） |
|---|---|---|---|---|---|
|

<a id="history-d0a0069ee77151"></a> **b200 / orin-profiling-decode-gemm-b200**。沿原卡/原 kernel 读部署、架构推算或 tensor active/MFU 的分母；推算和应用指标只在其原范围使用。 原位置 `ebce3d75:gpu-wiki/docs/nvidia/blackwell/b200/ref-docs/orin-profiling-decode-gemm-b200.md@1-6`。

<a id="gemm-profile-hot-00-4096x4096x4096-persistent-2cta"></a>00 · 4096×4096×4096 · 256×128 | 43,549,696 | 67,417,088 | 84,864 | 1,307.584 | 81.970 |
| <a id="gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256"></a>01 · 4096×4096×4096 · 256×256 | 61,414,400 | 67,848,448 | 84,608 | 1,527.785 | 80.603 |
| <a id="gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported"></a>02 · 4096×4096×4096 · cuBLASLt | 59,276,544 | 67,763,456 | 82,496 | 1,539.953 | 77.417 |
| <a id="gemm-profile-hot-03-8192x8192x8192-persistent-2cta"></a>03 · 8192×8192×8192 · 256×128 | 3,501,944,320 | 272,498,432 | 771,648 | 4,891.405 | 761.378 |
| <a id="gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256"></a>04 · 8192×8192×8192 · 256×256 | 2,053,920,000 | 273,749,760 | 557,536 | 4,174.923 | 564.107 |
| <a id="gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported"></a>05 · 8192×8192×8192 · cuBLASLt | 1,163,942,912 | 272,312,832 | 512,480 | 2,802.560 | 519.218 |
| <a id="gemm-profile-hot-06-32768x512x4096-persistent-2cta"></a>06 · 32768×512×4096 · 256×128 | 1,077,597,184 | 72,055,552 | 193,408 | 5,944.184 | 183.684 |
| <a id="gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256"></a>07 · 32768×512×4096 · 256×256 | 545,787,392 | 68,279,552 | 121,792 | 5,041.932 | 115.253 |
| <a id="gemm-profile-hot-08-32768x512x4096-heuristic-first-supported"></a>08 · 32768×512×4096 · cuBLASLt | 277,057,280 | 68,609,792 | 95,872 | 3,605.506 | 90.231 |

**4096³。** 输出本身有 `4096² × 4 = 67,108,864` B，两个实测写量与此同量级。宽 tile 的物理 DRAM 读增加 41.02%，同一 launch 的 global TMA load 计数 `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum` 却从 1,610,612,736 降到 1,073,741,824 byte。TMA 指标观察 L2 到 L1TEX 的特定载入路径，DRAM 指标观察显存接口，两者相除缺少计算 L2 命中率的请求分母。这两次 profile 时长只差 256 ns。查看另一次重复计时，包内 `analysis/gemm_profile.csv` 第 2、3 行的 `graph_mean_kernel_time_us` 为 81.970、80.603 µs。该实验每种计时策略各预热 5 次、计时 20 次，构图与编译在计时窗外。[2025.4 指标命名与计量](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions)

**8192³。** 宽 tile 的 DRAM 读减少约 1.45 GB，用时从 771.648 降到 557.536 µs，折算出的 DRAM GB/s 也下降。另一份计时窗中，`analysis/gemm_profile.csv` 第 5、6 行的 graph 均值由 **761.378 降到 564.107 µs**；它统计 5 次预热后 20 次计时的重复实验，NCU 的两行则各取一个经过验证的普通 launch。对能整除 tile 的 BF16 几何，作者按 `2MNK × (1/tile_m + 1/tile_n)` 预测 TMA 输入供给字节；本形状预测从 12,884,901,888 降至 8,589,934,592 byte，与这两个报告的 global TMA load 计数各自相等。该模型的预测对象是这段 TMA 路径。若要在这两种输入中选择 tile，应先看目标形状的执行时间，再问流量的变化是否支持预期复用。要判定是否转为计算或发射受限，还需要该 launch 的 SM 或调度器计数。私有 MXFP4 与这个公开 BF16 实验在精度、输入与缓存协议上均不同。[作者的 BF16 几何模型](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#geometry-and-traffic) · [作者的重复计时方法](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md) · [L20D 报告实际缺的键](../2025.4.1.0/b300-mxfp4-gemm.md#missing-metrics) · [公开搬运指令的对照实验](b300-async-copy.md#traffic-window)

[额定与实取流量的比较](../../../../hardware/nvidia/B300_hardware_datasheet.md#memory)。规格表的层级、DRAM 字节加和和同 launch 时间分别记录。

<a id="rectangular"></a>

## M 很长、N 很窄时还值得试宽 tile 吗

取同一采集的 06、07 两份报告，`M=32768,N=512,K=4096,L=1`。在这个输入上，两份 worker 的 A/B 摘要仍分别相同，前后验证均 PASS。用 256×128 和 256×256，原 `gpu__time_duration.sum` 为 193,408、121,792 ns；另一窗的 `graph_mean_kernel_time_us` 为 183.684、115.253 µs（包内 `analysis/gemm_profile.csv` 第 8、9 行）。两种计时都支持将宽 tile 纳入这个非方阵的首批候选。新形状须检查 cluster 驻留、tile 是否整除及实际供给量。[原报告取得方法](#one-launch) · [实验的计时边界](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#timing-and-effective-clock)

[按工具回目录](../../../../README.md#by-tool)

**cuBLASLt 需要单列。** 02、05、08 三个 heuristic_first_supported 实例的函数名分别为 `nvjet_sm103_tss_128x256_64x6_2x2_2cta_h_bz_TNT`, `nvjet_sm103_tss_128x256_64x6_2x1_2cta_v_bz_TNT`, `nvjet_sm103_tss_256x128_64x5_2x2_2cta_h_bz_TNT`。同形状三个 worker 使用相同 A/B 摘要且前后均验数。32768×512×4096 上 08 相对 07 的单次时长再低约 21.3%；这不是把 CuTe tile 进一步改宽，而是换到另一种实际选中的库算法。在自己的调用上应保留输入与 cache 状态，重新取得算法选择和验证结果。

<a id="tma-byte-calibration"></a>

## TMA 路径与 DRAM 是否计同一批字节

独立单播校准的 useful 传输为 17,226,006,528 B，global TMA load 原计数相同，DRAM 读为 17,226,103,296 B。单个路径计数和整卡 DRAM 在该次 launch 有各自的边界。

校准报告的同 action、PTX 与发行头坐标；计数归整 launch。[报告 PC 的 PTX 与源码落在哪里](../../../../programming/sass/b300-blockscaled-mma.md#report-source)

<a id="tma-counts"></a> 把 global TMA load 字节与此处校准对照。前九行是各自形状和实现的一次 launch，cal 是流读校准。

| 原 action | global TMA load sum（B） |
|---|---|
| [G-00](b300-bf16-gemm.md#gemm-profile-hot-00-4096x4096x4096-persistent-2cta) | 1,610,612,736 |
| [G-01](b300-bf16-gemm.md#gemm-profile-hot-01-4096x4096x4096-persistent-2cta-256x256) | 1,073,741,824 |
| [G-02](b300-bf16-gemm.md#gemm-profile-hot-02-4096x4096x4096-heuristic-first-supported) | 1,073,741,824 |
| [G-03](b300-bf16-gemm.md#gemm-profile-hot-03-8192x8192x8192-persistent-2cta) | 12,884,901,888 |
| [G-04](b300-bf16-gemm.md#gemm-profile-hot-04-8192x8192x8192-persistent-2cta-256x256) | 8,589,934,592 |
| [G-05](b300-bf16-gemm.md#gemm-profile-hot-05-8192x8192x8192-heuristic-first-supported) | 8,589,934,592 |
| [G-06](b300-bf16-gemm.md#gemm-profile-hot-06-32768x512x4096-persistent-2cta) | 1,610,612,736 |
| [G-07](b300-bf16-gemm.md#gemm-profile-hot-07-32768x512x4096-persistent-2cta-256x256) | 1,073,741,824 |
| [G-08](b300-bf16-gemm.md#gemm-profile-hot-08-32768x512x4096-heuristic-first-supported) | 1,342,177,280 |
| [G-cal](b300-bf16-gemm.md#gemm-profile-hot-calibration-tma-stream) | 17,226,006,528 |

<a id="gemm-profile-hot-calibration-tma-stream"></a> 原校准有效字节 17,226,006,528 B，TMA global load 17,226,006,528 B，DRAM 读/写 17,226,103,296 / 5,508,096 B。GPU 用时 2,486,048 ns；TMA/有效字节 = 1.000000。校准只证明该流读中的这条计数路径；GEMM 的 TMA/DRAM 比率还反映片上复用，不能解释成 L2 命中率。

<a id="replay-controls"></a>

## 两次相同名字的采集可比较哪些窗口

先记 replay 模式、pass、冷热状态、NVTX 过滤和计时边界。热缓存配对各有五次预热，application replay，cache 与 clock control 为 none；内部 MXFP4 则有输入重放和驱逐。CLI --launch-skip 数过滤命中，--launch-skip-before-match 数所有 launch。graph replay 的事件与单普通 launch 也分别取时间。

[同名 kernel 的选择、单次与多轮重放](b300-capture-and-replay.md#range) · [独立的 profile-only 与 graph 分支](b300-capture-and-replay.md#single)。

<a id="guide-d0f08da1c"></a> **选择指标。** 吞吐指标取组成计数器百分比的最大值，区分 burst 与 sustained 峰值。 counter 按实例 sum/avg/min/max；每秒速率、active/elapsed 归一各有单位和时间窗。 识别计数所在硬件单元、流水级、方向、类型、roll-up 与 submetric。 区分各硬件单元的时钟域及 active、elapsed 周期。 [Metrics Overview](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-overview) · [Metrics Entities](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) · [Metrics Naming Conventions](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions) · [Cycle Metrics](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#cycle-metrics)

<a id="guide-71c9e76c5"></a> **重放和测量环境。** 工具可重复运行同一 kernel，并在需要时保存、还原相关内存。 多 pass 时整个应用重新运行，需有可重现的 kernel、GPU 和 stream 匹配。 控制时钟会改变测量环境，none 留给目标工作负载和驱动。 flush 策略影响各 pass 的初始缓存内容，none 下应复核进入目标 launch 前的访问。 跨 pass 的比率可能受运行间差异影响；本批可以从每个 raw 的 replayer_passes 实查。 [Kernel Replay](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#kernel-replay) · [Application Replay](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#application-replay) · [2.6.2. Clock Control](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#clock-control) · [2.6.3. Cache Control](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#cache-control) · [Multi-pass data collection](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#multi-pass-data-collection)

<a id="guide-e11840b25"></a> **launch、occupancy 与 profiler 的不同性质。** registers_per_thread 与 shared_mem_per_block_allocated 依所属 launch 的配置取值。 maximum_warps_per_active_cycle_pct 是资源限制下的 theoretical occupancy。 replayer_passes 保留该结果的 profiling pass 数。 [2.4.2. Launch Metrics](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#launch-metrics) · [2.4.3. Occupancy Metrics](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#occupancy-metrics) · [2.4.14. Profiler Metrics](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#profiler-metrics)

<a id="guide-60d283c35"></a> **导入、选定 kernel 与定位源信息。** --import 可以过滤、读取离线报告。 session 给采集环境，raw 给选中 launch 的计数。 指标名及单位须随值核对。 查询芯片可用的基名和 suffix，明确采集和过滤选项。 同作者使用 base、print-fp、function 名显示，才能逐字符比同一 CSV。 2025.4 发布条目与原采集器 2025.4.0.0 的位置。 2025.4.1 增量与修复，报告导入器为这一小版本。 [4.3.4. Profile Import](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile-import) · [4.3.3. Output Pages](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#output-pages) · [4.3.6. Metrics and Units](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#metrics-and-units) · [4.4.4. Profile](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#profile) · [4.4.8. Console Output](https://archive.docs.nvidia.com/nsight-compute/2025.4/NsightComputeCli/index.html#console-output) · [1.1.2. Updates in 2025.4](https://archive.docs.nvidia.com/nsight-compute/2025.4/ReleaseNotes/index.html#updates-in-2025-4) · [1.1.1. Updates in 2025.4.1](https://archive.docs.nvidia.com/nsight-compute/2025.4/ReleaseNotes/index.html#updates-in-2025-4-1)

<a id="metrics"></a>

## 如何选择单位和分母

DRAM 的 .sum 是字节，.sum.per_second 是 byte/s。sm__throughput.avg.pct_of_peak_sustained_elapsed 以 elapsed 周期的持续峰值作分母；同一 throughput 的各 constituent 取最大。分别检查 metric 目录中可请求的键、原表是否有实际值、该值附什么单位。34 份中 28 份有读写总量，未采的字段留空。

## 哪些原键区分读、写与 shared 冲突



| 条件和事实 | 证据类型或适用范围 | 固定修订的出处或编译结果 |
|---|---|---|
|

| 原文、实作或模型怎样限定这个判断 | 回源 |
|---|---|
| <a id="source-e05-dram-bytes-read-sum"></a>所有 DRAM 单元实例读字节之和 物理 DRAM 读量；原单位 byte | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-dram-bytes-write-sum"></a>所有 DRAM 单元实例写字节之和 物理 DRAM 写量；原单位 byte | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-gpu-time-duration-sum"></a>报告中匹配 launch 的 GPU 时长；按单位行读时基 same-launch elapsed time；原单位 ns | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-l1tex-m-xbar2l1tex-read-bytes-mem-global-op-tma-ld-sum"></a>global TMA load 从 L2 进入 L1TEX M-stage 的累计字节 计数位置为 L2→L1TEX，跨实例求和；原单位 byte | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions) |
| <a id="source-e05-sm-cycles-elapsed-avg-per-second"></a>平均 SM elapsed 周期换算到每秒；用 SM 时钟域 跨 SM 取平均，再转 Hz；原单位 hz | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#cycle-metrics) |
| <a id="source-e05-sm-throughput-avg-pct-of-peak-sustained-elapsed"></a>SM 吞吐综合量取构成它的管线计数器利用率最大值，定义假设 SMSP 负载理想均衡 按 elapsed 周期的 sustained peak，跨实例平均；需要定位时可查 breakdown；原单位 % | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-overview) |
| <a id="source-e05-smsp-issue-active-avg-pct-of-peak-sustained-active"></a>SMSP 发出指令的周期数，以活跃时持续峰值表示 SMSP active 周期窗口及 sustained peak；原单位 % | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-smsp-warps-eligible-avg-per-cycle-active"></a>每 SMSP 的可发射 warp 数按活跃周期归一 每 active cycle，跨 SMSP 平均；原单位 warp | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-dram-throughput-avg-pct-of-peak-sustained-elapsed"></a>DRAM 吞吐所达持续峰值百分比 elapsed 时段，按工具 GB110 的持续峰值；原单位 % | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-dram-bytes-read-sum-per-second"></a>DRAM 读取字节总量换算为速率 原目录为 byte/s；总字节与持续时间另读原键；原单位 byte/s | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-sm-cycles-active-max"></a>至少有一个 warp 在途的 SM 周期，在所有 SM 中取最大 active cycles，以 SM 自身时钟计；原单位 cycle | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#cycle-metrics) |
| <a id="source-e05-sm-warps-active-avg-pct-of-peak-sustained-active"></a>SM 实际活跃 warp 相对可持续峰值的比例，供 achieved occupancy 每个 SM 的 active 时段；原单位 % | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-entities) |
| <a id="source-e05-sm-maximum-warps-per-active-cycle-pct"></a>launch 配置允许的理论 occupancy 理论 active warps / 最大值；核 launch 资源门禁；原单位 % | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#occupancy-metrics) |
| <a id="source-e05-launch-registers-per-thread"></a>被报告 kernel 每线程分配的寄存器数 register/thread；配套查 block 分配及 occupancy limit；原单位 register/thread | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#launch-metrics) |
| <a id="source-e05-launch-shared-mem-per-block-allocated"></a>每 block 分配的共享内存 byte/block；区分 static、dynamic、driver 各项；原单位 byte/block | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#launch-metrics) |
| <a id="source-e05-profiler-replayer-passes"></a>NCU 为该结果执行的 profiling pass 总数 pass；与 benchmark 的预热或统计重复各自计量；原单位 pass | [固定原来源](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#profiler-metrics) |

<a id="history-c69aa8517fdee3"></a> **generic / profiling-tools-by-arch**。技术表按实际部署卡与 CC 选择。FP64 比例、最大 blocks、warpgroup 粒度和工具 section 各按原版查，不按 CC 把不同产品的规格统一。 原位置 `ebce3d75:gpu-wiki/docs/nvidia/common/kernel-opt/profiling-tools-by-arch.md@9-21`。

<a id="impl-143d624fbabe"></a>l1tex__data_bank_conflicts_pipe_lsu 是所引指标名称表中 L1TEX 口径的 LSU 总计 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L12](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L12) |
| <a id="impl-26ea98f85d1c"></a>l1tex__data_bank_conflicts_pipe_lsu_cmd_read 是所引指标名称表中 L1TEX 口径的 LSU 读命令 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L13](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L13) |
| <a id="impl-5ee80fd00674"></a>l1tex__data_bank_conflicts_pipe_lsu_cmd_write 是所引指标名称表中 L1TEX 口径的 LSU 写命令 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L14](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L14) |
| <a id="impl-ed0942d585da"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_global 是所引指标名称表中 L1TEX 口径的 global 路径 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L15](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L15) |
| <a id="impl-f6d904eb5933"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_global_op_atom 是所引指标名称表中 L1TEX 口径的 global 原子操作 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L16](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L16) |
| <a id="impl-516ce4924337"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_global_op_ld 是所引指标名称表中 L1TEX 口径的 global load bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L17](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L17) |
| <a id="impl-057e984f00f2"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_global_op_red 是所引指标名称表中 L1TEX 口径的 global reduction bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L18](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L18) |
| <a id="impl-01a1c732d4a0"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_global_op_st 是所引指标名称表中 L1TEX 口径的 global store bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L19](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L19) |
| <a id="impl-797fead80b06"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_shared 是所引指标名称表中 L1TEX 口径的 shared 路径 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L20](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L20) |
| <a id="impl-016230406f7f"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_atom 是所引指标名称表中 L1TEX 口径的 shared atomics bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L21](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L21) |
| <a id="impl-c4b602217ec6"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ld 是所引指标名称表中 L1TEX 口径的 shared load bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L22](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L22) |
| <a id="impl-bfb8b2d58097"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts 是所引指标名称表中 L1TEX 口径的 LDGSTS 共享目的访问 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L23](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L23) |
| <a id="impl-0623853fec18"></a>l1tex__data_bank_conflicts_pipe_lsu_mem_shared_op_st 是所引指标名称表中 L1TEX 口径的 shared store bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L24](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L24) |
| <a id="impl-9053c56c4e01"></a>sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts 是所引指标名称表中 每 SM 口径的 LDGSTS 共享目的访问 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L27](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L27) |
| <a id="impl-5ff313d58768"></a>sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts_cache_access 是所引指标名称表中 每 SM 口径的 LDGSTS 的 cache-access 变体 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L28](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L28) |
| <a id="impl-86b221845a15"></a>sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts_cache_bypass 是所引指标名称表中 每 SM 口径的 LDGSTS 的 cache-bypass 变体 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L29](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L29) |
| <a id="impl-efa47441dac6"></a>sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldsm 是所引指标名称表中 每 SM 口径的 矩阵 shared load (LDSM) bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L30](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L30) |
| <a id="impl-d2db61864ee3"></a>sm__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_st 是所引指标名称表中 每 SM 口径的 shared store bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L31](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L31) |
| <a id="impl-98fc37a357b3"></a>smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts 是所引指标名称表中 每 SMSP 口径的 LDGSTS 共享目的访问 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L33](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L33) |
| <a id="impl-d6e1e8f7ed8f"></a>smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts_cache_access 是所引指标名称表中 每 SMSP 口径的 LDGSTS 的 cache-access 变体 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L34](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L34) |
| <a id="impl-d3571f6d2af0"></a>smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldgsts_cache_bypass 是所引指标名称表中 每 SMSP 口径的 LDGSTS 的 cache-bypass 变体 bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L35](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L35) |
| <a id="impl-a6727007c15c"></a>smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_ldsm 是所引指标名称表中 每 SMSP 口径的 矩阵 shared load (LDSM) bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L36](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L36) |
| <a id="impl-9cc1f0599f2b"></a>smsp__sass_l1tex_data_bank_conflicts_pipe_lsu_mem_shared_op_st 是所引指标名称表中 每 SMSP 口径的 shared store bank-conflict 计数。需在实际报告确认该原键与后缀可用。 | 作者对该实现的说明 | [bank_conflicts.md L37](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/bank_conflicts.md#L37) |

<a id="occupancy"></a>

## 理论可驻留与实际活跃分别查哪里

原报告均有 sm__maximum_warps_per_active_cycle_pct，按 launch 资源给理论 occupancy。实际 active warp occupancy 要 sm__warps_active.avg.pct_of_peak_sustained_active，这组报告均缺。模型预测 0 CTA/SM 时还应读该次实际 kernel 的分配粒度、动态 shared、返回状态。

[设备与模型的适用范围](../../../../hardware/nvidia/B300_hardware_datasheet.md#execution-limits)。理论 occupancy、实测 active warp、资源错误码分别保留。

[资源门禁与错误归因的对照](../../../../microbench/nvidia/B300/instructions.md#dfma-launch-gate)。ATH 原工况缺 CUDA 错误码；版本化模型的拒绝不可替代它。

[按实际 launch 比较请求/分配寄存器与 shared](b300-resource-and-rollup-checks.md#resources) · [定位理论驻留的限制资源](b300-resource-and-rollup-checks.md#limits)。

<a id="scheduler"></a>

## 为什么需要 eligible 和 issue 两项

eligible warp 的 per_cycle_active 观察调度器有多少候选，issue-active 的 sustained_active 表示活跃周期中能否发射。两键在 34 个真实报告里均缺，不能用较高理论 occupancy 重建。需要判断是否依赖阻塞时先补同一 kernel、同一采集窗的实值。

<a id="classifier"></a>

## 诊断分类器的判词受哪些缺省值影响

AKA 工具 18 个 emit 分支经 CPU 正反输入复演。真实 34 份仅有其所需 24 输入中的 5 个，给出 A-high 6、K-medium 3、其余 25 无 emit。A-high 六项是刻意只用一个或两个 SM 的 UMMA 探针。F 在高 FMA 比例且 tensor 缺键时也可触发，须先检查缺省行为再归因。

[逐判据选择独立验证或下一组指标](b300-classifier-decisions.md)。

<a id="hotspots"></a>

## IAction 能解出一条指令就有动态样本吗

34 个 action 共 9209 个 metric/report 项，2324 个带实例关联 ID，按报告与各自反汇编绝对地址求交均为空。以 launch__block_size 的 ID=0 请求 sass_by_pc 能解码函数入口，但这个 ID 来自 launch 实例；没有把 block_size、时间或 DRAM 字节分给该指令的依据。本组没有 pcsamp 命名指标。

九份 BF16 各以自己的报告和函数核静态位置，五种符号文本。[没有 lineinfo 时最多知道什么](../../../../programming/sass/b300-blockscaled-mma.md#report-limits)

九份 BF16 报告各有一个 action，但其中没有可将运行时字节或 stall 归到某个静态 PC 的计数。同一库在不同形状会选到不同 nvJet 符号。先用上表的原单位比较整核；如要判定哪个加载热点，需在同一工作负载采集所支持的源级/PC 计数，并对上同一份函数与地址。

<a id="active-cycles"></a>

## CycleScope 的 active.max 能与 duration 互换吗

CycleScope 固定 8cc965b1 的 full_gpu/reference.tsv 有七个 suite 共 500 个具名 case，每个有三次 active.max 的摘要，环境登记 2026.1.1.0。CUF-DSL-BS-SM103-C04 的 min/median/max 为 32772/33190/33219 cycle；active.max 取各 SM 活跃周期中的最大者。该 suite 未随每个 case 交付原 rep。五个独立 trace 中只有一组名称/几何相同，trace 与 NCU ordinal 仍不同。此段仅用作窗口比较。

[方法导航](../../../../microbench/nvidia/B300/memory.md#pointer-chase)。工作集、层级、依赖、时钟；Suite active.max 不能换算历史 pointer-chase 的壁钟。

[原版套件测量方法](../../../../microbench/nvidia/B300/instructions.md#timing-windows)。登记 NCU 2026.1.1.0；500 组原摘要，各 case 的 Session/rep 未取得。

[cublas 的原工况及重复窗口](../2026.1.1.0/b300-cublas-active-cycles.md)。

[cutlass 的原工况及重复窗口](../2026.1.1.0/b300-cutlass-active-cycles.md)。

[deepgemm 的原工况及重复窗口](../2026.1.1.0/b300-deepgemm-active-cycles.md)。

[flashattention 的原工况及重复窗口](../2026.1.1.0/b300-flashattention-active-cycles.md)。

[flashinfer 的原工况及重复窗口](../2026.1.1.0/b300-flashinfer-active-cycles.md)。

[flashmla 的原工况及重复窗口](../2026.1.1.0/b300-flashmla-active-cycles.md)。

[triton 的原工况及重复窗口](../2026.1.1.0/b300-triton-active-cycles.md)。

CycleScope 的 500 个作者参考结果来自同一套登记环境：B300 SXM6 AC、nvcc 13.2.78、driver 580.159.03、NCU 2026.1.1.0 build 37634170，cache-control all、clock-control none。每次取最忙 SM 的 active cycles，再在三个独立重复间取中位/范围。作者原参考行不含每次 Session 或原始 rep；未知的跨采集地址对应不能从这里重建。

<a id="other-captures"></a>

## 只有作者摘要或路径时怎样保留事实

FlashKDA 已取得公开决策和条件，六个具名 NCU 文件在三个固定树均缺。应分别引用作者交付的汇总和缺件状态。PR 附件、作者机的本地路径、无目标许可的表各自留在相应来源索引。

[采集 worker](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L76) · [2025.4 指标命名](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions) · [独立 suite 原摘要](https://github.com/CycleScope-project/CycleScope/blob/8cc965b1593e5e050b178bb62fbbdc9be0d184e8/suites/blackwell/full_gpu/reference.tsv)

[返回 GPU Wiki 目录](../../../../README.md#by-tool)
