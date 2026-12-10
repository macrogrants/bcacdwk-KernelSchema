# k_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c6f94a9ff7b51a"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`k_producer_state`。 [delta_rule_cp_sm90.py 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L91)

<a id="args-a2006842fcdc10"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`k_producer_state`。 [delta_rule_sm120.py 第 512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L512)

<a id="args-cf1ef1847e1ed1"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`k_producer_state`。 [delta_rule_sm90.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L501)

[返回k_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
