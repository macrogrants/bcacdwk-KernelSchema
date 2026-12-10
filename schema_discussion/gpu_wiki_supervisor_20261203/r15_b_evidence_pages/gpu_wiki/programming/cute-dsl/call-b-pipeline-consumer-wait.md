# b_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b5cb748187b87e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`b_consumer_state`，`peek_b_full_status`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2276)

<a id="args-d6e38a9d6d99ff"></a> `SSDKernel._warp_mma_intra`：`b_consumer_state`，`peek_b_full_status`。 [ssd_kernel.py 第 2511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2511)

<a id="args-74867c91196f9e"></a> `SSDKernel._warp_pre_inter`：`b_consumer_state`，`peek_b_full_status`。 [ssd_kernel.py 第 1450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1450)

[返回b_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
