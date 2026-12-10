# tile_info_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4826fe5ea2d727"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tile_info_producer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1525 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1525)

<a id="args-6dfa78ca804ad6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tile_info_producer_state`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1417)

[返回tile_info_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
