# deltas_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a5b5976a3f8e68"></a> `SSDKernel._warp_epilog`：`deltas_consumer_state`，`peek_deltas_full_status`。 [ssd_kernel.py 第 1936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1936)

<a id="args-b8dd32c6aff5b6"></a> `SSDKernel._warp_pre_inter`：`deltas_consumer_state`，`peek_deltas_full_status`。 [ssd_kernel.py 第 1451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1451)

<a id="args-d738ed6cb3aec7"></a> `SSDKernel._warp_pre_intra`：`deltas_consumer_state`，`peek_deltas_full_status`。 [ssd_kernel.py 第 2322 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2322)

[返回deltas_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
