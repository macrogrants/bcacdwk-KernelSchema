# load_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1767943f0bbc8c"></a> `FlashAttentionMLAForwardSm100.mma_inner`：`consumer_state`。 [flash_fwd_mla_sm100.py 第 2474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2474)

<a id="args-7f77e91dc32ae0"></a> `FlashAttentionSparseMLABackwardSm100.mma_inner`：`consumer_state`。 [flash_bwd_mla_sm100.py 第 1733 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1733)

<a id="args-61202352c08c11"></a> `NVFP4QuantizeTMAKernel.kernel`：`consumer_state`。 [nvfp4_quantize.py 第 1300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1300)

[返回load_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
