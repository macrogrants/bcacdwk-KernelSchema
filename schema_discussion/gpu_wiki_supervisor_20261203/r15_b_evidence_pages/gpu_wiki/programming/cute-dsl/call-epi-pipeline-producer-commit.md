# epi_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5560c151e0b043"></a> `GemmBase.epilogue`：`epi_producer_state`。 [gemm_base.py 第 140 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L140)

<a id="args-99dcc2733c22a3"></a> `GemmSm100.kernel`：`epi_producer_state`。 [gemm_sm100.py 第 1413 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1413)

<a id="args-ff6620592a6cf1"></a> `GemmSymmetricMixin.epilogue`：`epi_producer_state`。 [gemm_symmetric.py 第 125 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L125)

[返回epi_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
