# E50026　逐元素和激活向量化的原始比较

在同一操作、shape、输入输出 dtype 和检查结果下比较 mean_ms。元素宽度相同也可能改用半精度计算、向量搬运或不同激活近似。先筛原结果明确通过的格，再核端点和尾行。LeetCUDA 的原机型未披露。

适用条件为 CUDA C++，机型未披露；同一作者同一 shape/单位内比较。

<a id="timings"></a>

## 同一形状的原报告均值

| 操作 | 形状×实现格 | 有时长的格 | 比较输入 | 实现与时长（ms） |
| --- | --- | --- | --- | --- |
| elementwise | 72 | 72 | S=1024, K=1024 | out_f32 0.00598025 / out_f32x4 0.00410318 |
| elu | 72 | 72 | S=1024, K=1024 | out_f32 0.00429201 / out_f32x4 0.00371671 |
| gelu | 80 | 80 | S=2048, K=4096（首段调整精度） | out_f32 0.13425708 / out_f32x4 0.14128804 |
| hardshrink | 72 | 72 | S=1024, K=1024 | out_f32 0.00428367 / out_f32x4 0.00370097 |
| hardswish | 72 | 72 | S=1024, K=1024 | out_f32 0.00399518 / out_f32x4 0.00348544 |
| relu | 72 | 72 | S=1024, K=1024 | out_f32 0.00527740 / out_f32x4 0.00370884 |
| sigmoid | 72 | 72 | S=1024, K=1024 | out_f32 0.00563478 / out_f32x4 0.00370646 |
| swish | 72 | 72 | S=1024, K=1024 | out_f32 0.01246500 / out_f32x4 0.01006508 |

<a id="data"></a>

## 查自己的形状

在 [完整逐格表](E50026-elementwise-vector-timings.tsv) 中按 `operator`、`shape`、`variant` 匹配。`mean_ms` 为 LeetCUDA 热身后同步窗的单次均值（留空表示未报告），`original_check` 记录明确的通过或失败；`keep` 列仅用于 E50028 的 8 个 NMS 格。E50026–E50028 全组 20 个操作共 1,573 格（1,541 有时长、32 缺值、404 显式通过、16 有时长但标失败，另 8 格有 `keep`），来源 `xlite-dev/LeetCUDA`（修订 `a7d8838d`）。

## 相关条目

[归约、归一化和 softmax 比较](E50027-normalization-and-reduction-timings.md) · [矩阵、重排和索引算子计时](E50028-matrix-and-index-timings.md)
