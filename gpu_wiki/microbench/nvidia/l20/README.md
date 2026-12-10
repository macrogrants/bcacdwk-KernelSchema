# L20 微基准

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [nvidia](../README.md) › l20

本目录对应 Ada 架构 NVIDIA L20（与 SM103 历史任务名 `L20D` 区分）。

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E21301 L20 的 split-Q 与流水](E21301-attention-split-q-tiling-and-stages.md) | 同形状改 Q/K swizzle 或改用 QKV tiling 会快多少？ | H=48、N=16384、D=512 |
| [E21302 L20 的 GEMM 基准](E21302-gemm-precision-swizzle-and-matched-baseline.md) | 按 M/N/K 如何找到可配对的 FP32、TF32 或 FP16 基线？ | SGEMM 378 格、HGEMM 单列作者理论分母 |
| [E21302 数据表（TSV）](E21302-gemm-precision-swizzle-and-matched-baseline.tsv) | 逐形状查 SGEMM 的时间与 swizzle（27 个 M/N/K × 14 个实现，共 378 格） | FP32/TF32、平均 ms、作者 TFLOP/s |
