# a_prefetch_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-35c83eaec33104"></a> `GemmSm100.kernel`：`a_prefetch_consumer_state`。 [gemm_sm100.py 第 1171 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1171)

<a id="args-0a74c9f8a6e0b1"></a> `gather_k_get_copy_fn.prefetch_from_smem_fn`：`a_prefetch_consumer_state`。 [copy_utils.py 第 1361 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1361)

<a id="args-14f02fd4a34b7d"></a> `gather_k_get_tma_copy_fn.prefetch_from_smem_fn`：`a_prefetch_consumer_state`。 [copy_utils.py 第 1475 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1475)

[返回a_prefetch_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
