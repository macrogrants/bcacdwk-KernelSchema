# B300 SXM6 AC · Nsight Compute 2026.1.1.0

[该平台的采集版本](../README.md) › 2026.1.1.0

本目录收录 B300 SXM6 AC 上 NCU `2026.1.1.0` 的 CycleScope 参考数据（7 套共 500 个 case）。指标 `sm__cycles_active.max` 取各 SM 活跃周期的最大值；每个 case 独立采集三次，表中列中位数与最小–最大范围。先读 E40009 核对口径，再按套件与实际输入查找目标 launch。

[采集口径与时钟](#method) · [七套工作负载的 500 个具体 case](#suites)

<a id="method"></a>

## 采集口径与时钟

| 条目或本地表 | 可用输入与查询条件 |
| --- | --- |
| [E40009 怎样选择 active.max 的一次启动？](E40009-active-cycles-case-identity.md) | B300 SXM6 AC 环境、指标定义与匹配顺序：按 case、ordinal、grid/block/cluster 与 SM kHz 对照三次重复。 |

<a id="suites"></a>

## 七套工作负载的 500 个具体 case

| 条目或本地表 | 规模与代表性检索要点 |
| --- | --- |
| [E40010 cuBLASLt 的形状、布局与周期](E40010-cublas-active-cycles.md) | 50 个 case。示例 [BLF-BATCHED-C00](E40010-cublas-active-cycles.md#blf-batched-c00)：BF16 512³、batch 64、NN、beta=0，见 ordinal 3。 |
| [E40011 CUTLASS GEMM、分组与卷积周期](E40011-cutlass-active-cycles.md) | 100 个 case。示例 [CUF-DSL-BS-SM103-C04](E40011-cutlass-active-cycles.md#cuf-dsl-bs-sm103-c04)：ordinal 17，2×4×1 cluster。 |
| [E40012 DeepGEMM 的 NN、NT、masked 与 einsum 周期](E40012-deepgemm-active-cycles.md) | 100 个 case。按转置、有效 M、expert 数或 [einsum](E40012-deepgemm-active-cycles.md#dgf-bf16-einsum-bhd-hdr-bhr-c03) 下标选定工作量与 launch。 |
| [E40013 FlashAttention 的前向、反向与变长周期](E40013-flashattention-active-cycles.md) | 100 个 case。注意登记值与实际张量差异：如 [FAF-BWD-HD192-2C-C04](E40013-flashattention-active-cycles.md#faf-bwd-hd192-2c-c04) 实际 SQ=256、SK=1280、Dq=Dv=128。 |
| [E40014 FlashInfer 的 GQA、MLA、分组 GEMM 与 sampling 周期](E40014-flashinfer-active-cycles.md) | 50 个 case。示例 [FIF-MLA-FP16-C02](E40014-flashinfer-active-cycles.md#fif-mla-fp16-c02) 的实际 batch 为 74；GQA 另核头数、页长与分片。 |
| [E40015 FlashMLA 的 sparse decode、latent 与预填充周期](E40015-flashmla-active-cycles.md) | 50 个 case。示例 [MLF-MLDEC-H128-NOSPLIT-C01](E40015-flashmla-active-cycles.md#mlf-mldec-h128-nosplit-c01)：KV 长 8192、topk=512，选 ordinal 10。 |
| [E40016 Triton 与 Gluon 的归约、top-k 与 attention 周期](E40016-triton-active-cycles.md) | 50 个 case。示例 [reduce-R03](E40016-triton-active-cycles.md#trf-tk-reduce-r03) 输入 8×1024×640，topk-R03 输入 6465×96。 |

E40009–E40016 的参考数据由 The CycleScope authors 以 MIT 许可发布，见 [CycleScope-LICENSE.txt](CycleScope-LICENSE.txt)。若需查 Tensor active 的合成 MMA 正控（仅记到 `2026.1`、缺 patch 号），见 [`2026.1` 的合成 MMA 正控](../2026.1/E40019-workload-preconditions-and-profiler-windows.md#synthetic-mma)。
