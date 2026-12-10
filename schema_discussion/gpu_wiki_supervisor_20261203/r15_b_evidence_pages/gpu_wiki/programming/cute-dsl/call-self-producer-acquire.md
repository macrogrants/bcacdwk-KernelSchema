# self.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-46f414ae42310a"></a> `PipelineUmmaAsync.producer_tail.then_body`：`state`。 [custom_pipeline.py 第 399 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L399)

<a id="args-a4498389d49adb"></a> `_PipelineIndexPhaseMixin.producer_acquire_w_index_phase`：`state`，`try_acquire_token`，`loc=loc`，`ip=ip`。 [pipeline.py 第 103 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L103)

[返回self.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
