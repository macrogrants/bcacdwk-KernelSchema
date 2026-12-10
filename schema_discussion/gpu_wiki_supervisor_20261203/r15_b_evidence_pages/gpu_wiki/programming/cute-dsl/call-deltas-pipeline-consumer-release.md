# deltas_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0bc7b271f0f795"></a> `SSDKernel._warp_epilog`：`deltas_consumer_state`。 [ssd_kernel.py 第 2104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2104)

<a id="args-6f9e7e55e01cfc"></a> `SSDKernel._warp_pre_inter`：`deltas_consumer_state`。 [ssd_kernel.py 第 1532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1532)

<a id="args-95d54b43945f8c"></a> `SSDKernel._warp_pre_intra`：`deltas_consumer_state`。 [ssd_kernel.py 第 2385 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2385)

[返回deltas_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
