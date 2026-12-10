# tensor_pipeline.producer_commit · 调用时的参数与作用域

把本 stage 的生产完成交给消费者。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-eef78933c9a59c"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`tensor_producer_state`。 [delta_rule_cp_sm90.py 第 1853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1853)

<a id="args-a5029b396f1a4c"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`tensor_producer_state`。 [delta_rule_cp_sm90.py 第 721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L721)

[返回tensor_pipeline.producer_commit 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
