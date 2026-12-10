# k_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6ecb3b852206ae"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 950 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L950)

<a id="args-6a6f296b2071a5"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 2585 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2585)

<a id="args-6679e26d3522be"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`k_consumer_state`。 [delta_rule_cp_sm90.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L425)

<a id="args-7669830864cdd8"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`k_consumer_state`。 [delta_rule_sm120.py 第 1020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1020)

<a id="args-07fedbae6d3dd1"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`k_consumer_state`。 [delta_rule_sm90.py 第 973 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L973)

<a id="args-d16ea7b3478d38"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`k_consumer_state`。 [delta_rule_sm90.py 第 1495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1495)

[返回k_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
