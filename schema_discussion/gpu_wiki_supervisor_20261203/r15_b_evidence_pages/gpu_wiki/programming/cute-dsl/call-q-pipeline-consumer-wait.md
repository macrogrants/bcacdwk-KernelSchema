# q_pipeline.consumer_wait · 调用时的参数与作用域

等当前 stage 的满屏障达到所需 phase。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-23ad448d4e7a84"></a> `CPDeltaRulePrefillSm90.run_aux_loop_body`：`q_consumer_state`。 [delta_rule_cp_sm90.py 第 2570 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2570)

<a id="args-d485ad878d845f"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`q_consumer_state`。 [delta_rule_sm120.py 第 926 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L926)

<a id="args-4ada969157d094"></a> `_FullyFusedDeltaRuleSm90.compute_loop_body`：`q_consumer_state`。 [delta_rule_sm90.py 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L826)

<a id="args-9b40bf38cc4e21"></a> `_FullyFusedDeltaRuleSm90.run_aux_loop_body`：`q_consumer_state`。 [delta_rule_sm90.py 第 1479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1479)

[返回q_pipeline.consumer_wait 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
