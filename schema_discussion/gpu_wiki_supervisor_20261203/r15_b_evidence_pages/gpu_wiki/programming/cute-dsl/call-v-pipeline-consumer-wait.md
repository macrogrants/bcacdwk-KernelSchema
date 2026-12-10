# v_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-92adc61e8360a8"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`v_consumer_state`。 [delta_rule_cp_sm90.py 第 835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L835)

<a id="args-b0efad3755b850"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`v_consumer_state`。 [delta_rule_sm120.py 第 965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L965)

<a id="args-5fb6801ba8d796"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`v_consumer_state`。 [delta_rule_sm90.py 第 870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L870)

[返回v_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
