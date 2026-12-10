# common_params.p_cor_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-41bb00ea8b9223"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.compute`：`p_cor_producer_state`。 [mla_decode_fp16.py 第 2369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2369)

<a id="args-9719d34b87ddb7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`p_cor_producer_state`。 [mla_decode_fp16.py 第 2880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2880)

<a id="args-8775597b204df4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.compute`：`p_cor_producer_state`。 [mla_decode_fp8.py 第 2536 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2536)

<a id="args-ed339190691449"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax_advance_to_next_group`：`p_cor_producer_state`。 [mla_decode_fp8.py 第 2481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2481)

[返回common_params.p_cor_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
