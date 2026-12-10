# inter1_acc_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c0fd1a7ce8e93c"></a> `SSDKernel._warp_mma_inter`：`inter1_acc_producer_state`。 [ssd_kernel.py 第 3197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3197)

[返回inter1_acc_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
