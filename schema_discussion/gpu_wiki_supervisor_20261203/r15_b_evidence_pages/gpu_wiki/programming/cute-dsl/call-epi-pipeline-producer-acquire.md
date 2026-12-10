# epi_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-bc7d73adc3d521"></a> `GemmBase.epilogue`：`epi_producer_state`。 [gemm_base.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L138)

<a id="args-e5cd6209921d96"></a> `GemmSm100.kernel`：`epi_producer_state`。 [gemm_sm100.py 第 1410 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1410)

<a id="args-ebc6c1e8ae08a9"></a> `GemmSymmetricMixin.epilogue`：`epi_producer_state`。 [gemm_symmetric.py 第 123 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L123)

[返回epi_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
