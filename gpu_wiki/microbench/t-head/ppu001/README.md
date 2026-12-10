# PPU001 微基准

[GPU Wiki](../../../README.md) › [microbench](../../README.md) › [t-head](../README.md) › ppu001

| 条目或数据 | 读者问题 | 关键词或适用条件 |
| --- | --- | --- |
| [E21601 PPU001 的 shared bank 与 AIU 搬运](E21601-shared-bank-and-aiu-transfer-patterns.md) | stride=8 是广播还是同 bank 不同字，AIU 与 cp.async 怎么算带宽分子？ | [PPU001 / PPU0015 的 shared 跨距](E21601-shared-bank-and-aiu-transfer-patterns.md#access-patterns) · [PPU001 的 AIU / cp.async 往返与 event 时窗](E21601-shared-bank-and-aiu-transfer-patterns.md#aiu-transfer) |

PPU0015（M890）的 `tc02`、AIU 2D tile 与 5D im2col 见[平头哥硬件规格](../../../hardware/t-head/E10021-ppu001-hardware-specifications.md#ppu0015-aiu)。
