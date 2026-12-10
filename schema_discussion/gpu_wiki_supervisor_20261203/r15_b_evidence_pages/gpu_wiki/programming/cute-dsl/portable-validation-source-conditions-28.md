# PORTABLE · 输入与测试条件（28）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-68694fb7c1255"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L857)

<a id="rule-f029cc725e1e6"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L869)

<a id="rule-e5672fbd9a1d1"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L735)

<a id="rule-d44e53b33b2aa"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dk - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L737)

<a id="rule-ac3f0935dea26"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L729)

<a id="rule-f25f69d87b7c9"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dq - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L731)

<a id="rule-e965ea211950c"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L741)

<a id="rule-f3fa8a613cbb2"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `(dv - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L743)

<a id="rule-16c193338f552"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dk_unpad, dk_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L779)

<a id="rule-a1181ca7481d1"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dk_unpad, dk_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L781)

<a id="rule-4241487c1aab0"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dq_unpad, dq_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L778)

<a id="rule-59ae1d645b7f6"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dq_unpad, dq_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L780)

<a id="rule-e5f3704be4f14"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dv_unpad, dv_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L780)

<a id="rule-79f94a51ca080"></a> `test_flash_attn_varlen_output`。分支 `dtype != torch.float8_e4m3fn and (not has_qv) and (not dv > 256) and (not attention_chunk != 0) and (dv == d and d <= 128 or (d == 192 and dv == 128)) and (not has_learnable_sink) and (not is_sm90)`。断言要求 `torch.equal(dv_unpad, dv_unpad2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L782)

<a id="rule-d38f63efa696d"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `(out_masked - out_ref_masked).abs().max().item()` 不超过 `2 * (out_pt_masked - out_ref_masked).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L265)

<a id="rule-bb3c969c82c6b"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `(out_masked - out_ref_masked).abs().max().item()` 不超过 `2 * (out_pt_masked - out_ref_masked).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L265)

<a id="rule-7d25e3dec08d5"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dk_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L287)

<a id="rule-c9e13369608e9"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dk_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L287)

<a id="rule-88bf58f4a37ca"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dk_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L284)

<a id="rule-1fc13b7d11d81"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dk_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L284)

<a id="rule-3668c1c78ce37"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dq_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L286)

<a id="rule-1eeb836e3d526"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dq_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L286)

<a id="rule-3e4df6c785788"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dq_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L283)

<a id="rule-90a48895240cf"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dq_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L283)

<a id="rule-80a5dbb509f6a"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dv_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L288)

<a id="rule-58f710a00c175"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dv_in.abs().max().item()` 大于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L288)

<a id="rule-cea856b837e97"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dv_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L285)

<a id="rule-a682a1eb4f102"></a> `test_flash_attn_varlen_unpad_output`。断言要求 `dv_in.isfinite().all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L285)

<a id="rule-fdc72aa08c31a"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L181)

<a id="rule-3917179817296"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L181)

<a id="rule-e12669c200925"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L182)

<a id="rule-04412ddd6a5b3"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'d'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L182)

<a id="rule-dd10dde0e1795"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L179)

<a id="rule-72a540e91e9ab"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L179)

<a id="rule-f4919ecac7c01"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L180)

<a id="rule-560acd0afa085"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'mha_type'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L180)

<a id="rule-e884d3ea3d1ed"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'seqlen'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L183)

<a id="rule-0fb79b2aa4155"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'seqlen'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L183)

<a id="rule-939efc4eec5d1"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'unpad_q,unpad_kv'` 轮换为 `[(True, True), (False, False), (True, False), (False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_fast.py#L184)

<a id="rule-23c39572c62c4"></a> `test_flash_attn_varlen_unpad_output`。测试把 `'unpad_q,unpad_kv'` 轮换为 `[(True, True), (False, False), (True, False), (False, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_fast.py#L184)

<a id="rule-8452bc5b569f8"></a> `test_for_loop_carried_var_with_reused_loop_target`。断言要求 `actual` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_for_control_flow.py#L73)

<a id="rule-723041abe6832"></a> `test_for_loop_carried_var_with_reused_loop_target`。断言要求 `actual` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/test_for_control_flow.py#L44)

<a id="rule-7ac5ed70d3fde"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。断言要求 `err_broadcast_dq` 小于 `0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1297)

<a id="rule-5b9e2fda24ef9"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。断言要求 `err_broadcast_dq` 小于 `0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1716)

<a id="rule-bd58d1f630800"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。断言要求 `err_no_broadcast_dq` 小于 `0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1298)

<a id="rule-f51d3c15136f0"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。断言要求 `err_no_broadcast_dq` 小于 `0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1717)

<a id="rule-9d519f7caed9d"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dk_err` 不超过 `bwd_rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1411)

<a id="rule-99130b9970179"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dk_err` 不超过 `bwd_rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1830)

<a id="rule-a59bd291da9d5"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dq_err` 不超过 `bwd_rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1410)

<a id="rule-aa8db18c59016"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dq_err` 不超过 `bwd_rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1829)

<a id="rule-032c2d486a182"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dv_err` 不超过 `bwd_rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1412)

<a id="rule-6e174647d0dd4"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_dv_err` 不超过 `bwd_rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1831)

<a id="rule-d195d8e606db4"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1367)

<a id="rule-6843ae5e35ae5"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1786)

<a id="rule-34947dce1f913"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `k.stride()[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1332)

<a id="rule-c5fe56cf5d9a4"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `k.stride()[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1751)

<a id="rule-0e1a0f0a6baa8"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `torch.isfinite(out_fwd).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1349)

<a id="rule-2032171847bda"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `torch.isfinite(out_fwd).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1768)

<a id="rule-0276035538d60"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `v.stride()[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1333)

<a id="rule-e782fd2c2f058"></a> `test_gqa_expand_stride_zero_bug`。断言要求 `v.stride()[2]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1752)

<a id="rule-b48e0e8ebc3e2"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dk).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1380)

<a id="rule-63743727bda8d"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dk).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1799)

<a id="rule-6e13b35df6eef"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dq).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1379)

<a id="rule-cc7f3173ab850"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dq).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1798)

<a id="rule-2e92e8acf7db5"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dv).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1381)

<a id="rule-06bd02570aa1a"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(dv).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1800)

<a id="rule-1aed6b0bcb771"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(out_fwd).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1348)

<a id="rule-917ebb3f34792"></a> `test_gqa_expand_stride_zero_bug`。断言要求 以下条件不成立（`torch.isnan(out_fwd).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1767)

<a id="rule-3f759f5909e24"></a> `test_grouped_gemm_nt_masked_output_layout_contract`。断言要求 以下条件不成立（`torch.isnan(perturbed[1]).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L321)

<a id="rule-aad1bacad4c02"></a> `test_mla_decode_auto_dispatches_to_cute_dsl_for_block_size_128`。断言要求 `out.shape` 等于 `(args['query'].size(0), 1, args['query'].size(2), 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1755)

<a id="rule-c883dcfd5a21f"></a> `test_mla_decode_auto_dispatches_to_cute_dsl_for_block_size_128`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1756)

<a id="rule-d72305e2a00cb"></a> `test_parameterized_masks`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L351)

<a id="rule-135f96bc9b9cd"></a> `test_parameterized_masks`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L351)

<a id="rule-c703428560fac"></a> `test_parameterized_masks`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L286)

<a id="rule-f9cd952bb0412"></a> `test_parameterized_masks`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L286)

<a id="rule-e167f9c91231a"></a> `test_parameterized_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L711)

<a id="rule-145ca4d6215c7"></a> `test_parameterized_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L802)

<a id="rule-68c2c2b574e78"></a> `test_parameterized_masks`。测试把 `'headdim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L710)

<a id="rule-5894f49f7d960"></a> `test_parameterized_masks`。测试把 `'headdim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L801)

<a id="rule-cc833c5c58fbc"></a> `test_parameterized_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L709)

<a id="rule-fcda6b422d7f2"></a> `test_parameterized_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L800)

<a id="rule-0aa04f4211a07"></a> `test_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('block_causal', None), ('sliding_window', 128), ('sliding_window', 256), ('sliding_window', 512), ('document', None)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L713)

<a id="rule-a72fc1c91f56d"></a> `test_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('block_causal', None), ('sliding_window', 128), ('sliding_window', 256), ('sliding_window', 512), ('document', None)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L804)

<a id="rule-0d8169f32aaf6"></a> `test_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('sliding_window', 64), ('sliding_window', 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L288)

<a id="rule-f950cfb1ea8e0"></a> `test_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('sliding_window', 64), ('sliding_window', 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L288)

<a id="rule-db22b8f462443"></a> `test_parameterized_masks`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L287)

<a id="rule-0d2a1296aa51e"></a> `test_parameterized_masks`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L287)

<a id="rule-22150f4cb1c64"></a> `test_parameterized_masks`。测试把 `'nheads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L708)

<a id="rule-3707af9f0fc77"></a> `test_parameterized_masks`。测试把 `'nheads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L799)

<a id="rule-f2811361ac132"></a> `test_parameterized_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS_SMOKE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L707)

<a id="rule-27f9bc3a12cb5"></a> `test_parameterized_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS_SMOKE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L798)

<a id="rule-722b6e8414c2f"></a> `test_parameterized_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L282)

<a id="rule-e196d6ccb9650"></a> `test_parameterized_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L282)

<a id="rule-e75d99eaca99f"></a> `test_parameterized_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(128, 128), (128, 112), (64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L724)

<a id="rule-499e0d2a89fe2"></a> `test_parameterized_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(128, 128), (128, 112), (64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L815)

<a id="rule-e4f77a9aa5ad1"></a> `test_parameterized_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128), (64, 128), (128, 64), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L283)

<a id="rule-3d2533433fcf1"></a> `test_parameterized_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128), (64, 128), (128, 64), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L283)

<a id="rule-919ed2acb6a11"></a> `test_parameterized_masks`。测试把 `'use_autograd'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L816)

<a id="rule-b2630bd4953cd"></a> `test_parameterized_masks`。测试把 `'use_block_sparsity'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L712)

<a id="rule-987d4bed89b7c"></a> `test_parameterized_masks`。测试把 `'use_block_sparsity'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L803)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
