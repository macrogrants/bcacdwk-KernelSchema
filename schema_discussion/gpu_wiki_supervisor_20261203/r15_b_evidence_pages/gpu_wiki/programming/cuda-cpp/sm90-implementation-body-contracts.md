# SM90 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-0c32219798891b"></a> `CPDeltaRuleFixupSm90.__init__`。该输入/中间配置 `self.m_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1779)

<a id="body-4cfd6eaeb5dcb1"></a> `CPDeltaRuleFixupSm90.__init__`。该输入/中间配置 `self.n_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1780)

<a id="body-380a6eb6d64479"></a> `CPDeltaRuleMNPrecomputeSm90.__init__`。该输入/中间配置 `self.alpha_stage` 从 `4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L603)

<a id="body-626aa1cfddfada"></a> `CPDeltaRuleMNPrecomputeSm90.__init__`。该输入/中间配置 `self.k_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L600)

<a id="body-88597f489e3da1"></a> `CPDeltaRuleMNPrecomputeSm90.__init__`。该输入/中间配置 `self.t_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L602)

<a id="body-73c45a801c1b62"></a> `CPDeltaRuleMNPrecomputeSm90.__init__`。该输入/中间配置 `self.v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L601)

<a id="body-56a9368ec69b91"></a> `CPDeltaRulePrefillSm90.__init__`。该输入/中间配置 `self.t_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2400)

<a id="body-cbae915e9aca9b"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.alpha_beta_stage` 从 `5` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L145)

<a id="body-5e6ce71530b23b"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.k_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L140)

<a id="body-7d1111f162dff8"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.kk_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L144)

<a id="body-dd86e953586610"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.o_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L142)

<a id="body-6edb7bc0bc1f8c"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L139)

<a id="body-6153cfec1d9376"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.qk_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L143)

<a id="body-98bf8fa2fc032b"></a> `_FullyFusedDeltaRuleSm90.__init__`。该输入/中间配置 `self.v_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L141)

<a id="body-0c35de2ff32718"></a> `is_valid`。返回 `is_valid` 中的 `seq_idx >= 0 && seq_idx < params.num_seqs`。该表达式计算地址/下标，改变步幅、坐标或元素表示应重新检查访问边界。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/kernel/tile_scheduler.hpp#L41)

<a id="body-b7b316151f6942"></a> `next_power_of_two`。返回 `next_power_of_two` 中的 `static_cast<T>(1) << detail::ceil_log2(n)`。调用者消费的是此函数返回的表示，在后续阶段发生的类型转换或取整另核。 [具体调用点](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kda/sm90/utils/math.hpp#L50)

[返回SM90 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
