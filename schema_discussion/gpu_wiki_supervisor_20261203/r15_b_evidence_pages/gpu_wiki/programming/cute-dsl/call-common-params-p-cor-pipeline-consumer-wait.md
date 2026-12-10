# common_params.p_cor_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-97daaf1b5f3ae6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`p_cor_consumer_state`。 [mla_decode_fp16.py 第 3027 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3027)

<a id="args-d4d6a07f966b0d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`p_cor_consumer_state`。 [mla_decode_fp8.py 第 3453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3453)

[返回common_params.p_cor_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
