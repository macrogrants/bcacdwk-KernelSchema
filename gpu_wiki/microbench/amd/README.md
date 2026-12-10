# AMD Instinct 微基准与算子测量

[GPU Wiki](../../README.md) › [microbench](../README.md) › amd

MI300X 与 MI308X 属 gfx942（CDNA3），MI355X 属 gfx950（CDNA4）；各卡的 LDS bank 数、服务相和测量口径不同，按具体卡型查阅。

| 入口 | 收录编号 | 读者问题 | 关键词或条件 |
| --- | --- | --- | --- |
| [MI300X](mi300x/README.md) | E21501–21502 | 怎样匹配 ATT 的一条指令与 dispatch，或还原 MFMA 分片？ | gfx942、rocprofv3、CK tile |
| [MI308X](mi308x/README.md) | E21503 | 为何同一 dispatch 的 LDS 冲突百分比和时间占比不同？ | 位压缩 mask、P50、墙钟 |
| [MI355X](mi355x/README.md) | E21504 | 怎样验证 LDS 的行相关 XOR 和 D256 attention 性能？ | gfx950、16×128 tile · [lane 0/12 与 0/4 的 CDNA4 16-lane 服务相判定](mi355x/E21504-lds-swizzle-and-attention-dispatch.md#ds-read-b128-phases) |
