# self.clc.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c98e7dd3bd263a"></a> `SingleTileLPTScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 614 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L614)

<a id="args-ca0796c5eee771"></a> `SingleTileVarlenScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1087)

<a id="args-82c6c365eef907"></a> `Sm100FmhaClcDynamicTileScheduler.advance_to_next_work`：`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1606)

[返回self.clc.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
