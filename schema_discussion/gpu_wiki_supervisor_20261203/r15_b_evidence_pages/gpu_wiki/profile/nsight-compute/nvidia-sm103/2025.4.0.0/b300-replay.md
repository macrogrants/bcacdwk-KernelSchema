# B300 · 重放及预热遍数

这批报告均采自同一公开研究，collector 2025.4.0.0、importer 2025.4.1.0。C1/C2/C3 指三个独立 campaign，G 指 GEMM 或校准部分；相同编号在不同 campaign 中仍是不同 action。链接可打开对应报告 SHA、函数及输入。

<a id="profiler-perfworks-session-reuse-field"></a>

## `profiler__perfworks_session_reuse`

PerfWorks 会话的复用状态

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` （原单位栏空） | 全部 34 份已返回报告 |

<a id="profiler-replayer-passes-field"></a>

## `profiler__replayer_passes`

完成这组指标所使用的 replay pass 数

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `1.00` pass | 全部 34 份已返回报告 |

<a id="profiler-replayer-passes-type-warmup-field"></a>

## `profiler__replayer_passes_type_warmup`

采集器统计的 warmup pass 数，独立于应用自行运行的五次预热

| 同值、单位 | 确实返回该值的 action |
|---|---|
| `0.00` pass | 全部 34 份已返回报告 |

[返回B300 专题](b300-bf16-gemm.md#metrics) · [GPU Wiki 目录](../../../../README.md)
