# self._scheduler_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a2c5babc1db13d"></a> `TileScheduler.get_current_work`：`self._pipeline_state`。 [tile_scheduler.py 第 366 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L366)

[返回self._scheduler_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
