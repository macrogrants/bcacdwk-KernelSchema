# MI355X 微基准

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [amd](../README.md) › mi355x

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E21504 MI355X 的 LDS swizzle](E21504-lds-swizzle-and-attention-dispatch.md) | 怎样还原行相关 XOR 的列置换并选同形状 attention 对照？ | gfx950、16×128 LDS tile、D256、wave 指令宽度 |

**常用段落直达：**

- [ds_read_b128 的四个服务相与 16 B 地址反例](E21504-lds-swizzle-and-attention-dispatch.md#ds-read-b128-phases) · [4096³ / 8192³ FP8 GEMM 从 LDS 换址到双缓冲的时间](E21504-lds-swizzle-and-attention-dispatch.md#fp8-gemm-stages) · [HCA decode 的 30.4/34.9 µs 和图捕获容量](E21504-lds-swizzle-and-attention-dispatch.md#hca-compression-decode)。
