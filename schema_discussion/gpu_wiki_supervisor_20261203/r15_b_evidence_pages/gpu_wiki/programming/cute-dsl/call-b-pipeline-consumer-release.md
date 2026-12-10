# b_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f19b26357d9f61"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`b_consumer_state`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2337)

<a id="args-0b54c0e8ba18bc"></a> `SSDKernel._warp_mma_intra`：`b_consumer_state`，`pipeline.PipelineOp.TCGen05Mma`。 [ssd_kernel.py 第 2529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2529)

<a id="args-7d229535fd49ee"></a> `SSDKernel._warp_pre_inter`：`b_consumer_state`，`pipeline.PipelineOp.AsyncThread`。 [ssd_kernel.py 第 1529 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1529)

[返回b_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
