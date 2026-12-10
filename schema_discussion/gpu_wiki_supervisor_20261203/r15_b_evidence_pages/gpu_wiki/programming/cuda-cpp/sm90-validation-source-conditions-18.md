# SM90 · 输入与测试条件（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-39e53d7f394fd"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.dtype` 不属于 `(torch.float16, torch.bfloat16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1669)

<a id="rule-63b9dd83638db"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1612)

<a id="rule-cd873ef3522d5"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.shape[-1]` 不等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1665)

<a id="rule-a1dbc6814424a"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`max_seqlen` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1641)

<a id="rule-7ece371acf3e7"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`t.dtype` 不等于 `k.dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1673)

<a id="rule-9b1a64401e980"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`t.shape` 不等于 `(total_t_blocks, num_sab_heads, 64, 64)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1658)

<a id="rule-a099b0b22ef66"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`total_seqlen` 不等于 `k.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1624)

<a id="rule-02cf1b7a521cb"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`cu_seqlens.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1636)

<a id="rule-fb6ffcc3a1fbb"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`tensor.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1678)

<a id="rule-69f8a637a85f0"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`alpha.ndim` 不等于 `2`） 或 （`alpha.shape[0]` 不等于 `k.shape[0]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1620)

<a id="rule-ff5ef4efab316"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`num_sab_heads` 小于 `num_k_heads`） 或 （`num_sab_heads % num_k_heads` 不等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1647)

<a id="rule-296b98539502f"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`num_sab_heads` 小于 `num_v_heads`） 或 （`num_sab_heads % num_v_heads` 不等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1652)

<a id="rule-8d9a2f78d854a"></a> `cp_delta_rule_mn_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`v.ndim` 不等于 `3`） 或 （`v.shape[0]` 不等于 `k.shape[0]`） 或 （`v.shape[2]` 不等于 `k.shape[2]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1616)

<a id="rule-da4552a9af075"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3656)

<a id="rule-cadbaad3d6969"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`alpha.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3720)

<a id="rule-d85c6cbe5e502"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`alpha.shape[1]` 不等于 `num_sab_heads`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3671)

<a id="rule-926e0ad33696d"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cp_chunk_len % 64` 不等于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3645)

<a id="rule-d334c5cdb7945"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cu_seqlens.dtype` 不等于 `torch.int64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3649)

<a id="rule-0d0030687c398"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`max_seqlen` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3658)

<a id="rule-d2ba62e7c0c4b"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`o.shape[1]` 不等于 `num_sab_heads`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3667)

<a id="rule-6b7ed27bb1442"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`q.dtype` 不属于 `(torch.float16, torch.bfloat16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3706)

<a id="rule-8542d327a8469"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`q.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3616)

<a id="rule-33d2d77e89aec"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`q.shape[-1]` 不等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3702)

<a id="rule-583af0ce6ccc0"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`t.shape` 不等于 `(total_t_blocks, num_sab_heads, 64, 64)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3682)

<a id="rule-bdedff1406841"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`total_seqlen` 不等于 `q.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3641)

<a id="rule-f77362e016f84"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`_FullyFusedDeltaRuleSm90.can_implement(num_q_heads, num_k_heads, num_v_heads, d, q.element_size())`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3677)

<a id="rule-85641c64d7cd4"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`cu_seqlens.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3653)

<a id="rule-8d4e00c00d201"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`tensor.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3741)

<a id="rule-0818f15712121"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`alpha.ndim` 不等于 `2`） 或 （`alpha.shape[0]` 不等于 `q.shape[0]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3637)

<a id="rule-d9337981a6962"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`fixed_state.shape` 不等于 `expected_fixed_state_shape`） 或 （`state.shape` 不等于 `expected_state_shape`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3692)

<a id="rule-a03430cc4f439"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`initial_state` 对象不同于 `None`） 且 （`initial_state.dtype` 不等于 `torch.float32`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3724)

<a id="rule-d52f71942e53b"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`initial_state` 对象不同于 `None`） 且 （`initial_state.shape` 不等于 `expected_state_shape`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3698)

<a id="rule-790a13b2a3a20"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`k.dtype` 不等于 `q.dtype`） 或 （`v.dtype` 不等于 `q.dtype`） 或 （`o.dtype` 不等于 `q.dtype`） 或 （`t.dtype` 不等于 `q.dtype`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3715)

<a id="rule-9f25231439e4c"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`k.ndim` 不等于 `3`） 或 （`v.ndim` 不等于 `3`） 或 （`o.ndim` 不等于 `3`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3620)

<a id="rule-1bb8d1825211d"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`k.shape[0]` 不等于 `q.shape[0]`） 或 （`v.shape[0]` 不等于 `q.shape[0]`） 或 （`o.shape[0]` 不等于 `q.shape[0]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3629)

<a id="rule-acfed8e2c9088"></a> `cp_delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`k.shape[2]` 不等于 `q.shape[2]`） 或 （`v.shape[2]` 不等于 `q.shape[2]`） 或 （`o.shape[2]` 不等于 `q.shape[2]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3635)

<a id="rule-4a8b5a046d7b0"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `max_seqlen` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L485)

<a id="rule-a6614b91471a9"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`beta.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L505)

<a id="rule-70f83fbe12150"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`cu_seqlens.dtype` 不等于 `torch.int64`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L478)

<a id="rule-3319bfafa2005"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.dtype` 不属于 `(torch.float16, torch.bfloat16)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L501)

<a id="rule-124a517d31d8d"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.ndim` 不等于 `3`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L466)

<a id="rule-47f6ca3cd4e90"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`k.shape[-1]` 不等于 `128`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L497)

<a id="rule-e90d2e2dc1b5c"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`max_seqlen` 不超过 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L487)

<a id="rule-d66f271b2d0ae"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （`total_seqlen` 不等于 `k.shape[0]`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L474)

<a id="rule-9cf6a688c5a69"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`cu_seqlens.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L482)

<a id="rule-ecea4b7987ffd"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （以下条件不成立（`tensor.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L508)

<a id="rule-19f3619f28338"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`beta.ndim` 不等于 `2`） 或 （`beta.shape[0]` 不等于 `k.shape[0]`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L470)

<a id="rule-c21b5717f5bf9"></a> `cp_delta_rule_t_precompute_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （以下条件不成立（`_skip_check`）） 且 （（`num_sab_heads` 小于 `num_k_heads`） 或 （`num_sab_heads % num_k_heads` 不等于 `0`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L492)

<a id="rule-7f2a6b82f312f"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `D` 不等于 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2320)

<a id="rule-22b8a67046ab8"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `cu_seqlens.dtype` 不等于 `torch.int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2348)

<a id="rule-6d74f644787ce"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `kernel_dtype` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2331)

<a id="rule-ac8c94edce0d1"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 `state.dtype` 不等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2346)

<a id="rule-81159134d6d9c"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`_FullyFusedDeltaRuleSm90.can_implement(num_q_heads, num_k_heads, num_v_heads, D, q.element_size())`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2318)

<a id="rule-6ba4525e2726d"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`tensor.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2361)

<a id="rule-aa757fcc94d45"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`alpha` 对象不同于 `None`） 且 （`alpha.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2338)

<a id="rule-390b5dc354456"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`beta` 对象不同于 `None`） 且 （`beta.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2340)

<a id="rule-ad0deeb81b97a"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`init_state` 对象不同于 `None`） 且 （`init_state.dtype` 不等于 `torch.float32`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2342)

<a id="rule-f05bdfa1d7a36"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`k.dtype` 不等于 `q.dtype`） 或 （`v.dtype` 不等于 `q.dtype`） 或 （`o.dtype` 不等于 `q.dtype`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2334)

<a id="rule-3ebe5e67292a8"></a> `delta_rule_prefill_dsl_sm90`。抛出 `RuntimeError` 的分支条件为 （`tensor` 对象不同于 `None`） 且 （以下条件不成立（`tensor.is_contiguous()`））。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2364)

<a id="rule-0aee0c8c7a357"></a> `fix_alignments`。断言要求 `len(layout)` 等于 `len(operand_keys)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L688)

<a id="rule-ac8b98e8a92a9"></a> `fix_alignments`。断言要求 `len(layout)` 等于 `len(operand_keys)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L738)

<a id="rule-fc17c6762ad57"></a> `fix_alignments`。断言要求 `len(layout)` 等于 `len(operand_keys)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L738)

<a id="rule-64ce8d0ffb810"></a> `fix_alignments`。断言要求 （`k` 属于 `data_types`） 且 （`data_types[k]` 属于 `DataTypeSize`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L690)

<a id="rule-2391afaa89c3e"></a> `fix_alignments`。断言要求 （`k` 属于 `data_types`） 且 （`data_types[k]` 属于 `DataTypeSize`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L740)

<a id="rule-9c6437b584a96"></a> `fix_alignments`。断言要求 （`k` 属于 `data_types`） 且 （`data_types[k]` 属于 `DataTypeSize`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L740)

<a id="rule-fde2d3d99911e"></a> `generate_fp16_bf16_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L136)

<a id="rule-23c768b59d35e"></a> `generate_fp16_bf16_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L136)

<a id="rule-efdd02755c338"></a> `generate_fp16_bf16_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L136)

<a id="rule-d108aafa8bc09"></a> `generate_fp8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L143)

<a id="rule-88e8707c695ba"></a> `generate_fp8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L143)

<a id="rule-17718de05358a"></a> `generate_fp8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L143)

<a id="rule-32140cce2225c"></a> `generate_int8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L150)

<a id="rule-d0dc2ae79ee15"></a> `generate_int8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L150)

<a id="rule-8390b691d4119"></a> `generate_int8_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L150)

<a id="rule-0bc0af2a172af"></a> `generate_tf32_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L129)

<a id="rule-32bccbfb392f5"></a> `generate_tf32_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L129)

<a id="rule-533b88f7ce936"></a> `generate_tf32_math_instruction_shapes_sm90`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L129)

<a id="rule-a85fb1b61acf4"></a> `get_cluster_sizes`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L367)

<a id="rule-8f3eef598b4f6"></a> `get_cluster_sizes`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L367)

<a id="rule-bbcd342e8c6f9"></a> `get_cluster_sizes`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L367)

<a id="rule-0ceab3d6ca8d0"></a> `get_mma_multipliers`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L358)

<a id="rule-5ac90ef6d4451"></a> `get_mma_multipliers`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L358)

<a id="rule-6339769ae038a"></a> `get_mma_multipliers`。断言要求 （`isinstance(level, int)`） 且 （`level` 至少为 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L358)

<a id="rule-c3b1c1d57aa80"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 0)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L597)

<a id="rule-ec6edecb29d61"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 0)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L624)

<a id="rule-6a4e1632e690c"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 0)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L624)

<a id="rule-9650e99150742"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 1)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L641)

<a id="rule-c2da36a500264"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 1)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L681)

<a id="rule-bf5fe15bbda12"></a> `get_valid_schedules`。分支 `CudaToolkitVersionSatisfies(cuda_version, 12, 1)；can_do_tma_epilogue`。断言要求 以下条件不成立（`requires_transposed_epilogue`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L681)

<a id="rule-dddea341dc47a"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 `grid_size` 小于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L318)

<a id="rule-8facc97cd51e3"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 `grid_size` 小于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L318)

<a id="rule-89a9603d19315"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 `grid_size` 小于 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L318)

<a id="rule-9dd4afe70002d"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L353)

<a id="rule-5eb63f97d000a"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L353)

<a id="rule-cb691d0f37b6a"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 大于 `256`） 或 （`cta_shape[1]` 大于 `256`） 或 （`cta_shape[2]` 大于 `256`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L353)

<a id="rule-bfdc088e9b3ba"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L323)

<a id="rule-ac686d618d73c"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L323)

<a id="rule-df837fba9bfa4"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[0]` 小于 `64`） 或 （`cta_shape[0] % 64` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L323)

<a id="rule-5c61e917e0ba9"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L329)

<a id="rule-d789460931d86"></a> `is_tile_desc_valid`。返回 `False` 的分支条件为 （`cta_shape[1]` 小于 `16`） 或 （`cta_shape[1] % 8` 不等于 `0`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L329)

[返回SM90 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-907c823e8)
