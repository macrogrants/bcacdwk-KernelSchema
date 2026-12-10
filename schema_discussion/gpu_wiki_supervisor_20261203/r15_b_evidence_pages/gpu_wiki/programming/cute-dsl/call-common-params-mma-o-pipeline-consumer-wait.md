# common_params.mma_o_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d9ee9a7e34dac5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`mma_o_consumer_state`。 [mla_decode_fp16.py 第 3164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3164)

<a id="args-244126cd88cbfd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`mma_o_consumer_state`。 [mla_decode_fp16.py 第 3091 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3091)

<a id="args-7156eaf380fc24"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`mma_o_consumer_state`。 [mla_decode_fp8.py 第 3591 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3591)

<a id="args-4ee89cdcabf5fc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`mma_o_consumer_state`。 [mla_decode_fp8.py 第 3518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3518)

[返回common_params.mma_o_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
