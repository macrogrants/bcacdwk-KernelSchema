# self.clc.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dc5081f14c6099"></a> `SingleTileLPTScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 616 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L616)

<a id="args-ea5c427853e5bf"></a> `SingleTileVarlenScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1089 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1089)

<a id="args-f62f657563fb28"></a> `Sm100FmhaClcDynamicTileScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1608 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1608)

[返回self.clc.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
