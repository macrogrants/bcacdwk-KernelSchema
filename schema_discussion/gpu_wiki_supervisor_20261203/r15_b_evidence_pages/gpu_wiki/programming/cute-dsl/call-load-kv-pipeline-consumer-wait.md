# load_kv_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9c9eaed659eb66"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv`：`load_kv_consumer_state`。 [mla_decode_fp16.py 第 2300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2300)

<a id="args-5589ac0c52bc81"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk`：`load_kv_consumer_state`。 [mla_decode_fp16.py 第 2223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2223)

[返回load_kv_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
