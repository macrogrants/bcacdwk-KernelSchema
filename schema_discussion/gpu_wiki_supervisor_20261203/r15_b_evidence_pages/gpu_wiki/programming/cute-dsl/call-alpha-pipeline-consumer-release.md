# alpha_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e8bef58ccc38b0"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_cp_sm90.py 第 956 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L956)

<a id="args-ea803b2ceee73d"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`alpha_consumer_state`。 [delta_rule_cp_sm90.py 第 2626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2626)

<a id="args-33eb4df6fce773"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_sm120.py 第 1023 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1023)

<a id="args-d4e9d63f311ef9"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_sm90.py 第 976 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L976)

<a id="args-b9b825437c0204"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`alpha_consumer_state`。 [delta_rule_sm90.py 第 1547 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1547)

[返回alpha_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
