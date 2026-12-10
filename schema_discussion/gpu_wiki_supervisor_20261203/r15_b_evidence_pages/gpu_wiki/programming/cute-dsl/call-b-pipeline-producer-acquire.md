# b_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0704ae1508c606"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`b_producer_state`，`peek_ab_empty_status`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2020)

<a id="args-cf8547f2ac31a1"></a> `SSDKernel._warp_tma_b_c`：`b_producer_state`，`peek_b_empty_status`。 [ssd_kernel.py 第 3030 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3030)

[返回b_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
