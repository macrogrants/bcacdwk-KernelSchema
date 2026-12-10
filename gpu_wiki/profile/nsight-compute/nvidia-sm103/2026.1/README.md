# B300 sm_103a · Nsight Compute 2026.1 的校准与自测

[SM103 的采集版本](../README.md) › 2026.1

本目录收录原记录仅标到 minor 版本 `2026.1` 的校准与自测数据；所涉 GB110 指标词典已分别核过 `2026.1.0.0` 和 `2026.1.1.0`（具体构建号见 [GB110 字典](E40017-calibration-denominators-and-metric-scope.md#gb110-collector-dictionary)）。

| 条目或数据表 | 能回答的问题 |
| --- | --- |
| [E40017 如何判断 bank、发射、Tensor 和 FP32 的分母？](E40017-calibration-denominators-and-metric-scope.md) | matmul 的 shared 冲突占 0.07610%，GELU 的 issue-active 为 66.9%，纯 FFMA 与混合指令的峰值参照各有工作量；附一次配对采集模板。 |
| [E40017 GB110 的 23 条校准用字段](E40017-gb110-metrics.tsv) | 配合 [11 个基名 × 44 个派生名](E40017-calibration-denominators-and-metric-scope.md#gb110-collector-dictionary) 与 [CC 10.3 的 TC 图表及规则路径](E40017-calibration-denominators-and-metric-scope.md#gb110-tensor-chart-and-rule) 使用。 |
| [E40017 校准量和原 metric](E40017-metric-calibrations.tsv) | 按 `case` 和 `quantity` 查完整指标名、已知分子/分母、单位与原值；`NA` 表示缺数或无此项。 |
| [E40019 为什么有 19 PASS、1 INVALID？](E40019-workload-preconditions-and-profiler-windows.md) | GPU1 设备识别、GPU2 两次自测窗、经典 MMA 的 active 与应用 TFLOP/s；另含 [BF16 warp MMA 合成正控](E40019-workload-preconditions-and-profiler-windows.md#synthetic-mma) 与 [before/after 判胜口径](E40019-workload-preconditions-and-profiler-windows.md#comparison-basis)。 |
| [E40019 stride 1/32 的 29.49× 耗时比](E40019-workload-preconditions-and-profiler-windows.md#shared-stride-reference) | 同核 148×1024 下区分 MIO throttle、short scoreboard 与 shared 冲突计数。 |
| [E40019 三个阶段的输入与结果](E40019-selftest-cases.tsv) | 按快照、GPU ordinal、case 查询 NCU duration、原 L2 hit、硬件峰值百分比与独立应用吞吐。 |
| [E40019 20 个公开 B300 参考 launch](E40019-b300-reference-launches.tsv) | 同口径对照表（采集器 build 未记录），按原表选列并统一单位标签，见 [ChewingOn Apache-2.0 许可](ChewingOn-LICENSE.txt)。 |

**相近入口：** 查真实 4096³ BF16 GEMM 的同 action 字节与时长，见 [`2025.4.0.0` E40001](../2025.4.0.0/E40001-gemm-action-bandwidth.md#gemm-hot)；查精确版 `2026.1.1.0` 的 CUTLASS 启动与 active cycles，见 [`2026.1.1.0` E40011](../2026.1.1.0/E40011-cutlass-active-cycles.md#cuf-dsl-bs-sm103-c04)。
