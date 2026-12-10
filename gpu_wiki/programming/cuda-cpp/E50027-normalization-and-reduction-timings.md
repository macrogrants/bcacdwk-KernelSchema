# E50027　归约、归一化和 softmax 比较

归约窗口还需对齐累积 dtype、归约轴、输出形式和精度要求。dot、RMSNorm 与 softmax 均可遍历同一个 S×K，却分别产生标量、逐行缩放的矩阵或概率。相同 shape 的 mean_ms 只在同一操作及输出合同下可比。

适用条件为 CUDA C++，机型未披露；保留每格形状、变体、原单位和比较范围。

<a id="timings"></a>

## 同一形状的原报告均值

| 操作 | 形状×实现格 | 有时长的格 | 比较输入 | 实现与时长（ms） |
| --- | --- | --- | --- | --- |
| dot-product | 63 | 63 | S=1024, K=1024 | out_f32f32 0.01124835 / out_f32x4f32 0.01134133 |
| layer-norm | 48 | 41 | N=4096, K=512 | out_f32 0.01898599 / out_f32x4 0.00600958 |
| reduce | 234 | 234 | S=1024, K=1024 | out_f32f32 0.01104856 / out_f32x4f32 0.01093769 |
| rms-norm | 54 | 47 | N=4096, K=512 | out_f32 0.01198173 / out_f32x4 0.00517488 |
| softmax | 56 | 50 | S=4096, H=256 | out_f32(per) 0.00634432 / out_f32x4(per) 0.00403881 |

<a id="data"></a>

## 查自己的形状

在 [完整逐格表](E50027-normalization-and-reduction-timings.tsv) 中按 `operator`、`shape`、`variant` 匹配。`mean_ms` 为 LeetCUDA 热身后同步窗的单次均值（留空表示未报告），`original_check` 记录明确的通过或失败；`keep` 列仅用于 E50028 的 8 个 NMS 格。E50026–E50028 全组 20 个操作共 1,573 格（1,541 有时长、32 缺值、404 显式通过、16 有时长但标失败，另 8 格有 `keep`），来源 `xlite-dev/LeetCUDA`（修订 `a7d8838d`）。

## 相关条目

[逐元素和激活向量化的原始比较](E50026-elementwise-vector-timings.md) · [矩阵、重排和索引算子计时](E50028-matrix-and-index-timings.md)
