# x_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-531b673db99119"></a> `SSDKernel._warp_epilog`：`x_consumer_state`，`pipeline.PipelineOp.AsyncThread`。 [ssd_kernel.py 第 2112 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2112)

<a id="args-9a8712e24c68c4"></a> `SSDKernel._warp_mma_inter`：`x_consumer_state`。 [ssd_kernel.py 第 3195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3195)

<a id="args-0dbdc0593cf9e9"></a> `SSDKernel._warp_mma_inter`：`x_consumer_state`，`pipeline.PipelineOp.TCGen05Mma`。 [ssd_kernel.py 第 3191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3191)

<a id="args-f16330bc6da717"></a> `SSDKernel._warp_mma_intra`：`x_consumer_state`。 [ssd_kernel.py 第 2600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2600)

<a id="args-68468ddb07ef1b"></a> `SSDKernel._warp_mma_intra`：`x_consumer_state`，`pipeline.PipelineOp.TCGen05Mma`。 [ssd_kernel.py 第 2596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2596)

[返回x_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
