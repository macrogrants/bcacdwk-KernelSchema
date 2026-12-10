# ab_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-666fc785ee9cb7"></a> `GemmSm100.mma`：`ab_consumer_state`，`peek_ab_full_status`。 [gemm_sm100.py 第 1911 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1911)

<a id="args-58d1aae386ce10"></a> `GemmSm120.mma`：`ab_read_state`，`peek_ab_full_status`。 [gemm_sm120.py 第 597 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L597)

<a id="args-76f68d8f4411f7"></a> `GemmSm90.mma`：`ab_read_state`，`peek_ab_full_status`。 [gemm_sm90.py 第 1080 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1080)

<a id="args-45e2ae466055dc"></a> `PersistentDenseGemmKernel.kernel`：`ab_consumer_state`，`peek_ab_full_status`。 [gemm_allreduce_two_shot.py 第 1048 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1048)

<a id="args-d521e4d8755fb4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`ab_consumer_state`，`peek_ab_full_status`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1768)

<a id="args-0171a0d84b91e2"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`ab_consumer_state`，`peek_ab_full_status`。 [dense_blockscaled_gemm_sm100.py 第 1216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1216)

<a id="args-d25d4099764c37"></a> `kernel`：`ab_consumer_state`。 [dense_gemm_7min.py 第 447 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L447)

[返回ab_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
