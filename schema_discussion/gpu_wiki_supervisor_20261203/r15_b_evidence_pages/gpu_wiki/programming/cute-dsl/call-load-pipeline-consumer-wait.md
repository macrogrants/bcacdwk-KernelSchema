# load_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5be7ef548ad621"></a> `FlashAttentionMLAForwardSm100.mma_inner`：`consumer_state`。 [flash_fwd_mla_sm100.py 第 2465 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2465)

<a id="args-817d6aa5b7fb4a"></a> `FlashAttentionSparseMLABackwardSm100.mma_inner`：`consumer_state`。 [flash_bwd_mla_sm100.py 第 1731 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1731)

<a id="args-28e0f6db5c8733"></a> `NVFP4QuantizeTMAKernel.kernel`：`consumer_state`。 [nvfp4_quantize.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1205)

[返回load_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
