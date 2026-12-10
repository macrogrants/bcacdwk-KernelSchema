# x_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-976ce626722f6c"></a> `SSDKernel._warp_epilog`：`x_consumer_state`，`peek_rd_x_full_status`。 [ssd_kernel.py 第 1946 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1946)

<a id="args-8447e80d71af5a"></a> `SSDKernel._warp_mma_inter`：`x_consumer_state`，`peek_x_full_status`。 [ssd_kernel.py 第 3170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3170)

<a id="args-3bc3a7ee20b287"></a> `SSDKernel._warp_mma_intra`：`x_consumer_state`，`peek_x_full_status`。 [ssd_kernel.py 第 2579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2579)

[返回x_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
