# ab_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f8ad60ee49fda5"></a> `GemmSm100.load_AB_gather_A`：`ab_producer_state`，`peek_ab_empty_status`，`is_tma_warp`。 [gemm_sm100.py 第 1798 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1798)

<a id="args-a84c2ccfcf6c95"></a> `GemmSm100.load_AB_tma_gather`：`ab_producer_state`，`peek_ab_empty_status`，`is_tma_warp`。 [gemm_sm100.py 第 1856 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1856)

<a id="args-aee6d86e332e7d"></a> `GemmSm90.load_AB_gather_A`：`ab_producer_state`，`peek_ab_empty_status`，`is_tma_warp`。 [gemm_sm90.py 第 981 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L981)

<a id="args-0814317950994e"></a> `PersistentDenseGemmKernel.kernel`：`ab_producer_state`，`peek_ab_empty_status`。 [gemm_allreduce_two_shot.py 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L932)

<a id="args-0e94b767b8ab43"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`ab_producer_state`，`peek_ab_empty_status`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1554 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1554)

<a id="args-5e2856712d29d6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`ab_producer_state`，`peek_ab_empty_status`。 [dense_blockscaled_gemm_sm100.py 第 991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L991)

<a id="args-6fe8b485d80af5"></a> `kernel`：`ab_producer_state`。 [dense_gemm_7min.py 第 408 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L408)

[返回ab_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
