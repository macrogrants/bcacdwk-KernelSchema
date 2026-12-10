# ab_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4e1cbc28734dc0"></a> `GemmSm100.mma`：`ab_consumer_state`。 [gemm_sm100.py 第 1934 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1934)

<a id="args-374e5ad0a97b31"></a> `GemmSm120.mma`：`ab_read_state`。 [gemm_sm120.py 第 615 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L615)

<a id="args-c76d9d5d9a7232"></a> `GemmSm90.mma`：`ab_release_state`。 [gemm_sm90.py 第 1107 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1107)

<a id="args-13cccce129b311"></a> `PersistentDenseGemmKernel.kernel`：`ab_consumer_state`。 [gemm_allreduce_two_shot.py 第 1073 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1073)

<a id="args-70300d1ee4a9b9"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`ab_consumer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1827)

<a id="args-8ef025aa8d0573"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`ab_consumer_state`。 [dense_blockscaled_gemm_sm100.py 第 1274 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1274)

<a id="args-df482b380bfa6b"></a> `kernel`：`ab_consumer_state`。 [dense_gemm_7min.py 第 465 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L465)

[返回ab_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
