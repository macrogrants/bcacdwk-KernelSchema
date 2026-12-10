# load_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f8ce9867d69ee7"></a> `FlashAttentionMLAForwardSm100.load_inner`：`producer_state`。 [flash_fwd_mla_sm100.py 第 2146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2146)

<a id="args-03c2a42200c0d6"></a> `FlashAttentionSparseMLABackwardSm100.load_inner`：`producer_state`。 [flash_bwd_mla_sm100.py 第 1488 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1488)

<a id="args-7eaf5d41198361"></a> `NVFP4QuantizeTMAKernel.kernel`：`producer_state`。 [nvfp4_quantize.py 第 1160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1160)

[返回load_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
