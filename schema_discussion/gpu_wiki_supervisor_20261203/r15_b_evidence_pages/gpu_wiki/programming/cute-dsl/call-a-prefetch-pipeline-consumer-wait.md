# a_prefetch_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-892f84c38505ea"></a> `GemmSm100.kernel`：`a_prefetch_consumer_state`。 [gemm_sm100.py 第 1156 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1156)

<a id="args-aa8f445bc22598"></a> `gather_k_get_copy_fn.prefetch_from_smem_fn`：`a_prefetch_consumer_state`。 [copy_utils.py 第 1353 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1353)

<a id="args-186e5df5e28bf7"></a> `gather_k_get_tma_copy_fn.prefetch_from_smem_fn`：`a_prefetch_consumer_state`。 [copy_utils.py 第 1471 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1471)

[返回a_prefetch_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
