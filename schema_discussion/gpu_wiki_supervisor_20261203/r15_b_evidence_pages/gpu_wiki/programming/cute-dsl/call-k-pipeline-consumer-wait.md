# k_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-49cb62a613fe03"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L834)

<a id="args-09b7e1bb61b3fc"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 2569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2569)

<a id="args-59367bd093c289"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L392)

<a id="args-074781449dd9c8"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`k_consumer_state`。 [delta_rule_sm120.py 第 890 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L890)

<a id="args-6a7a4f4a48452d"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`k_consumer_state`。 [delta_rule_sm90.py 第 851 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L851)

<a id="args-12f85ec4b0d04a"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`k_consumer_state`。 [delta_rule_sm90.py 第 1463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1463)

[返回k_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
