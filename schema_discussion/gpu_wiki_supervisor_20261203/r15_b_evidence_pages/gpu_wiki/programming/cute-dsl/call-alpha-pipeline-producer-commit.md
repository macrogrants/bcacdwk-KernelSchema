# alpha_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a0494bf41e9374"></a> `CPDeltaRuleMNPrecomputeSm90.run_load_alpha_role`：`alpha_producer_state`。 [delta_rule_cp_sm90.py 第 1028 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1028)

<a id="args-a188c3c91c1585"></a> `_FullyFusedDeltaRuleSm120.run_load_alpha_role`：`alpha_producer_state`。 [delta_rule_sm120.py 第 1130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1130)

<a id="args-6354118db26ebe"></a> `_FullyFusedDeltaRuleSm90.run_load_alpha_role`：`alpha_producer_state`。 [delta_rule_sm90.py 第 1084 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1084)

[返回alpha_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
