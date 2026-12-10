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

<a id="gemm-hot"></a>

## 同形状换 tile，各算各的字节与时间

工况是 BF16 A/B、FP32 输出、L=1。采集提交的 `gemm_comparison.py:27–32` 把 `persistent_2cta` 与 `persistent_2cta_256x256` 配给同一 `PersistentDenseGemmKernel` 类；均为 cluster (2,1)、双 CTA、tile M=256，tile N 从 128 改为 256。第 138–145 行按所选实例检查可实现性和 active-cluster 设置。每个形状的两个 worker 的 `operands_sha256.a` 和 `.b` 分别相等，`validation.first_launch`、`after_profiled_launch` 均为 PASS。每个 worker 先验一次，预热五次，在 NVTX `gb300_gemm_profile/` 中选一次普通 launch。application replay，cache/clock control 为 none，pipeline boost 为 dynamic，每份报告一个 pass。[固定实现的两个配置](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/gemm_comparison/gemm_comparison.py#L27-L32) · [所选实例的检查与编译](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/gemm_comparison/gemm_comparison.py#L138-L145) · [采集代码的模式与输入校验](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L45-L110) · [采集过滤](https://github.com/Antoniomv7/gb300-microbench/blob/5f6902c536a2d35183d2d2cbe0ec2561364f4884/scripts/profile_gemm.py#L178-L199)

每行是 `gemm-profile-hot/` 中一份报告的唯一 launch。三列原键依次为 `dram__bytes_read.sum`、`dram__bytes_write.sum`、`gpu__time_duration.sum`，单位行依次为 **byte、byte、ns**。最后一列按本行 `(读 + 写)/时长` 计算；1 byte/ns = 1 十进制 GB/s。

| 报告前缀 · M=N=K · tile M×N | DRAM 读（byte） | DRAM 写（byte） | 时长（ns） | 推得 GB/s |
|---|---:|---:|---:|---:|
| 00 · 4096 · 256×128 | 43,549,696 | 67,417,088 | 84,864 | 1,307.584 |
| 01 · 4096 · 256×256 | 61,414,400 | 67,848,448 | 84,608 | 1,527.785 |
| 03 · 8192 · 256×128 | 3,501,944,320 | 272,498,432 | 771,648 | 4,891.405 |
| 04 · 8192 · 256×256 | 2,053,920,000 | 273,749,760 | 557,536 | 4,174.923 |

**4096³。** 输出本身有 `4096² × 4 = 67,108,864` B，两个实测写量与此同量级。宽 tile 的物理 DRAM 读增加 41.02%，同一 launch 的 global TMA load 计数 `l1tex__m_xbar2l1tex_read_bytes_mem_global_op_tma_ld.sum` 却从 1,610,612,736 降到 1,073,741,824 byte。TMA 指标观察 L2 到 L1TEX 的特定载入路径，DRAM 指标观察显存接口，两者相除缺少计算 L2 命中率的请求分母。这两次 profile 时长只差 256 ns。查看另一次重复计时，包内 `analysis/gemm_profile.csv` 第 2、3 行的 `graph_mean_kernel_time_us` 为 81.970、80.603 µs。该实验每种计时策略各预热 5 次、计时 20 次，构图与编译在计时窗外。[2025.4 指标命名与计量](https://archive.docs.nvidia.com/nsight-compute/2025.4/ProfilingGuide/index.html#metrics-naming-conventions)

**8192³。** 宽 tile 的 DRAM 读减少约 1.45 GB，用时从 771.648 降到 557.536 µs，折算出的 DRAM GB/s 也下降。另一份计时窗中，`analysis/gemm_profile.csv` 第 5、6 行的 graph 均值由 **761.378 降到 564.107 µs**；它统计 5 次预热后 20 次计时的重复实验，NCU 的两行则各取一个经过验证的普通 launch。对能整除 tile 的 BF16 几何，作者按 `2MNK × (1/tile_m + 1/tile_n)` 预测 TMA 输入供给字节；本形状预测从 12,884,901,888 降至 8,589,934,592 byte，与这两个报告的 global TMA load 计数各自相等。该模型的预测对象是这段 TMA 路径。若要在这两种输入中选择 tile，应先看目标形状的执行时间，再问流量的变化是否支持预期复用。要判定是否转为计算或发射受限，还需要该 launch 的 SM 或调度器计数。私有 MXFP4 与这个公开 BF16 实验在精度、输入与缓存协议上均不同。[作者的 BF16 几何模型](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#geometry-and-traffic) · [作者的重复计时方法](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md) · [L20D 报告实际缺的键](../2025.4.1.0/b300-mxfp4-gemm.md#missing-metrics) · [公开搬运指令的对照实验](b300-async-copy.md#traffic-window)

<a id="rectangular"></a>

## M 很长、N 很窄时还值得试宽 tile 吗

取同一采集的 06、07 两份报告，`M=32768,N=512,K=4096,L=1`。在这个输入上，两份 worker 的 A/B 摘要仍分别相同，前后验证均 PASS。用 256×128 和 256×256，原 `gpu__time_duration.sum` 为 193,408、121,792 ns；另一窗的 `graph_mean_kernel_time_us` 为 183.684、115.253 µs（包内 `analysis/gemm_profile.csv` 第 8、9 行）。两种计时都支持将宽 tile 纳入这个非方阵的首批候选。新形状须检查 cluster 驻留、tile 是否整除及实际供给量。[原报告取得方法](#one-launch) · [实验的计时边界](https://github.com/Antoniomv7/gb300-microbench/blob/b6d72b970142dbed778212e25b1e73cb0abf3a38/docs/methodology.md#timing-and-effective-clock)

[按工具回目录](../../../../README.md#by-tool)
