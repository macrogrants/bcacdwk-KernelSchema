# common_params.mma_o_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-396c7b30322291"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`mma_o_consumer_state`。 [mla_decode_fp16.py 第 3276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3276)

<a id="args-7e648a6a5ec802"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`mma_o_consumer_state`。 [mla_decode_fp16.py 第 3119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3119)

<a id="args-4e4d3a2b29af42"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`mma_o_consumer_state`。 [mla_decode_fp8.py 第 3702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3702)

<a id="args-cc4ba1f0e7e252"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`mma_o_consumer_state`。 [mla_decode_fp8.py 第 3545 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3545)

[返回common_params.mma_o_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
