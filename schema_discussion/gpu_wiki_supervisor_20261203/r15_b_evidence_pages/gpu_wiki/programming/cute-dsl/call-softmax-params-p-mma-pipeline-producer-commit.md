# softmax_params.p_mma_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7265fd2481a4cd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`p_mma_producer_state`。 [mla_decode_fp16.py 第 2853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2853)

<a id="args-17efcf40e150a5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`p_mma_producer_state`。 [mla_decode_fp8.py 第 3256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3256)

[返回softmax_params.p_mma_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
