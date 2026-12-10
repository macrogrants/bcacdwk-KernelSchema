# kk_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-5bc12f5a925b8a"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`kk_producer_state`。 [delta_rule_cp_sm90.py 第 2610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2610)

<a id="args-0960aaac502534"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`kk_producer_state`。 [delta_rule_sm90.py 第 1532 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1532)

[返回kk_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
