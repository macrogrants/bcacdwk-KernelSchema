# phase2_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3b57e28e3532f3"></a> `MoEDynamicKernel.kernel`：`phase2_cons_state`，`phase2_peek`。 [moe_dynamic_kernel.py 第 2340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2340)

<a id="args-7b6efa1eed5a7f"></a> `MoEMicroKernel.kernel`：`phase2_cons_state`，`phase2_peek`。 [moe_micro_kernel.py 第 2027 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2027)

<a id="args-fb2c44353c68df"></a> `MoEStaticKernel.kernel`：`phase2_cons_state`，`phase2_peek`。 [moe_static_kernel.py 第 1944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1944)

[返回phase2_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
