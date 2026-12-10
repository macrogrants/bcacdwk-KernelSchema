# load_q_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6863a6de12f620"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk`：`load_q_consumer_state`。 [mla_decode_fp16.py 第 2220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2220)

<a id="args-c41d6338d12102"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma`：`load_q_consumer_state`。 [mla_decode_fp8.py 第 2211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2211)

<a id="args-c2384b326ff0f5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk`：`load_q_consumer_state`。 [mla_decode_fp8.py 第 2351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2351)

[返回load_q_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
