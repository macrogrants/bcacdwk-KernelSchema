# common_params.p_cor_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-74cafaa53ec95b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`p_cor_consumer_state`。 [mla_decode_fp16.py 第 3064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3064)

<a id="args-737dc4643d325b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`p_cor_consumer_state`。 [mla_decode_fp8.py 第 3490 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3490)

[返回common_params.p_cor_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
