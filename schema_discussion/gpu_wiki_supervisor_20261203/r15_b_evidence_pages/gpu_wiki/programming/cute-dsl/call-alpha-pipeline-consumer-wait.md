# alpha_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-62b51ac8aba22c"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_cp_sm90.py 第 837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L837)

<a id="args-144c98a238f62d"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`alpha_consumer_state`。 [delta_rule_cp_sm90.py 第 2590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2590)

<a id="args-696302e1b25b0f"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_sm120.py 第 892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L892)

<a id="args-eb7f60b48fd78d"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`alpha_consumer_state`。 [delta_rule_sm90.py 第 828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L828)

<a id="args-61c26f20c34b61"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`alpha_consumer_state`。 [delta_rule_sm90.py 第 1501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1501)

[返回alpha_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
