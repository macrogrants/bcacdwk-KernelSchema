# beta_pipeline.consumer_release · 调用时的参数与作用域

本组结束读取后归还槽，防止提前覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c9e74994a1cba9"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`beta_consumer_state`。 [delta_rule_cp_sm90.py 第 440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L440)

<a id="args-34bc9821b2f8e2"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`beta_consumer_state`。 [delta_rule_sm120.py 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L922)

<a id="args-13548191b5c757"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`beta_consumer_state`。 [delta_rule_sm90.py 第 1550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1550)

[返回beta_pipeline.consumer_release 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
