# H200 微基准

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [nvidia](../README.md) › h200

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E21201 H200 张量精度](E21201-tensor-throughput-and-unsupported-dtypes.md) | 哪些精度可和 B200 对比，哪些行缺少分母？ | INT8→INT32、FP4/FP6、New 与 N/A |
| [E21202 H200 长序列 attention](E21202-ffpa-attention-forward-and-backward.md) | D=512 时如何按输入长度配对 FFPA 与 SDPA 的前向和反向？ | 40 行显式方向、8K/16K、FP16/BF16、GQA 与非对齐长度 |
