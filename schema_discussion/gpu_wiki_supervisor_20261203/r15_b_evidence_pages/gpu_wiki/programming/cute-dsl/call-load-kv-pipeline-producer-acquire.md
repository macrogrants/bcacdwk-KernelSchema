# load_kv_pipeline.producer_acquire · 调用时的参数与作用域

等当前 stage 变为空闲，取得生产槽。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3de1cd52a06f10"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`load_kv_producer_state`。 [mla_decode_fp16.py 第 1918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1918)

<a id="args-fc0807d1f7e9be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_tile`：`load_kv_producer_state`。 [mla_decode_fp16.py 第 1990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1990)

[返回load_kv_pipeline.producer_acquire 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
