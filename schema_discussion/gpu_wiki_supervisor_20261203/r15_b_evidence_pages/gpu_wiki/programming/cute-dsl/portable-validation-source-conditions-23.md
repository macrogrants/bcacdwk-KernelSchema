# PORTABLE · 输入与测试条件（23）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6268d0fadcc97"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1235)

<a id="rule-570d42ab14813"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L1014)

<a id="rule-b61d64f0287e4"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1208)

<a id="rule-63668e6ba6272"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L987)

<a id="rule-b4e415976fc77"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1207)

<a id="rule-d087ee6d7548e"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L986)

<a id="rule-da2876bb2f947"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1209)

<a id="rule-20e674103d104"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L988)

<a id="rule-8a2fdce8ef94e"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1179)

<a id="rule-3064c691e256e"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L958)

<a id="rule-2afe4e03f0832"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1180)

<a id="rule-88801fe528ac0"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L959)

<a id="rule-2c34a54b2fbaa"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1181)

<a id="rule-56addb3ea0ed6"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L960)

<a id="rule-ae1f9156b9790"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS_PACK_GQA`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1182)

<a id="rule-45a1397ccc9b0"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS_PACK_GQA`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L961)

<a id="rule-e13656e35be4f"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(128, 128), (128, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1178)

<a id="rule-e4a155697e9ae"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(128, 128), (128, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L957)

<a id="rule-195fa82acc46f"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1174)

<a id="rule-c47fc02a86323"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L953)

<a id="rule-29d5f53bb424e"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1173)

<a id="rule-2c6b8069ddbde"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L952)

<a id="rule-52503fabd8b84"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1175)

<a id="rule-07c71da4a052a"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L954)

<a id="rule-b9d3fc41e0d43"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1148)

<a id="rule-bcf2bf7eafbd0"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L927)

<a id="rule-b00b74406bca4"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1147)

<a id="rule-93619f5d04ccd"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L926)

<a id="rule-d9e8c61c6cc28"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1149)

<a id="rule-f5cb5c67066af"></a> `test_cute_vs_flex_attention_backward_with_aux`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L928)

<a id="rule-b5a0e9503f503"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1119)

<a id="rule-f6389e0cf2049"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L898)

<a id="rule-2d64452a4f4f2"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1120)

<a id="rule-c8155249b7a39"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L899)

<a id="rule-053b9d34d5826"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS_WITH_AUX`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1121)

<a id="rule-c74f18c65b9cd"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS_WITH_AUX`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L900)

<a id="rule-dba1c68f3e1ee"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 64), (128, 128), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1111)

<a id="rule-29139582aca75"></a> `test_cute_vs_flex_attention_backward_with_aux`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 64), (128, 128), (256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L890)

<a id="rule-cbde715bd4664"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L344)

<a id="rule-a1653261eebda"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L297)

<a id="rule-7945887f85a1f"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L321)

<a id="rule-d36c11e4d9d66"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L274)

<a id="rule-f45a9df03511e"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L325)

<a id="rule-6deb97ecd4341"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L278)

<a id="rule-6baa210e7ab57"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L327)

<a id="rule-62417a5fa9f6f"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L280)

<a id="rule-b325211846763"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L326)

<a id="rule-264a99f4c9f88"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L279)

<a id="rule-3a25b55821259"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L322)

<a id="rule-87768c936f731"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L275)

<a id="rule-83853b1fc362d"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L324)

<a id="rule-394786a88cf3f"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L277)

<a id="rule-ac58efbd36214"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L323)

<a id="rule-d3b74cb201f70"></a> `test_cute_vs_flex_attention_with_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L276)

<a id="rule-4936cfbe7f30e"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L280)

<a id="rule-f44e8e8bbcfcf"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L233)

<a id="rule-1a1da02db77e9"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L279)

<a id="rule-6aa215cf0c6df"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L232)

<a id="rule-9c56a7214dd53"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L281)

<a id="rule-d85005324a6c2"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L234)

<a id="rule-2f1e82b8556bd"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L278)

<a id="rule-d985d2eb3eda3"></a> `test_cute_vs_flex_attention_with_aux_tensors`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L231)

<a id="rule-0719b392590f2"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `cute_score_mod == score_mod_10`。断言要求 `buffer.shape` 等于 `(batch_size,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L306)

<a id="rule-01dbec80584bb"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `cute_score_mod == score_mod_10`。断言要求 `buffer.shape` 等于 `(batch_size,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L259)

<a id="rule-7f5a5d8880fb4"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `head_bias.shape` 等于 `(num_q_heads,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L312)

<a id="rule-7b44a1deab1d4"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `head_bias.shape` 等于 `(num_q_heads,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L265)

<a id="rule-839c793e393f3"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `pos_scale.shape` 等于 `(seqlen_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L313)

<a id="rule-1e568c170502a"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `pos_scale.shape` 等于 `(seqlen_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L266)

<a id="rule-873b4a3d59c53"></a> `test_cutedsl_autograd_matches_triton`。测试把 `'D'` 轮换为 `[320, 384, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L74)

<a id="rule-66dbe6d86f80d"></a> `test_cutedsl_autograd_matches_triton`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L75)

<a id="rule-576806d4ff4bd"></a> `test_cutedsl_autograd_matches_triton`。测试把 `'is_causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L73)

<a id="rule-4d896a726dffe"></a> `test_cutedsl_autograd_nonaligned_matches_sdpa`。测试把 `'N'` 轮换为 `NONALIGNED_AUTOGRAD_SEQLENS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L296)

<a id="rule-25e3d3ef5b637"></a> `test_cutedsl_autograd_nonaligned_matches_sdpa`。测试把 `'is_causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L295)

<a id="rule-59241aa46f245"></a> `test_cutedsl_falls_back_for_small_head_dim`。测试把 `'D'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L109)

<a id="rule-892b70a68f5e0"></a> `test_cutedsl_forward_matches_triton`。测试把 `'D'` 轮换为 `[320, 384, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L44)

<a id="rule-0f1fdbbd34642"></a> `test_cutedsl_forward_matches_triton`。测试把 `'Hq,Hkv'` 轮换为 `[(8, 8), (16, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L43)

<a id="rule-dd69eeeabacf1"></a> `test_cutedsl_forward_matches_triton`。测试把 `'is_causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L42)

<a id="rule-c261334e202e1"></a> `test_cutedsl_forward_nonaligned_matches_sdpa`。测试把 `'Nq,Nkv,is_causal'` 轮换为 `NONALIGNED_FORWARD_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L260)

<a id="rule-a2206b4fcafe4"></a> `test_cutedsl_routes_through_ffpaattnfunc`。测试把 `'D'` 轮换为 `[320, 384, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_cute.py#L217)

<a id="rule-f355b3e461244"></a> `test_dq_write_order_document_mask`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(512, 512), (1024, 1024), (2048, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2384)

<a id="rule-9721c1c6dd8aa"></a> `test_dq_write_order_document_mask`。测试把 `'spt'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2385)

<a id="rule-86f0257340f33"></a> `test_dq_write_order_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('block_causal', None), ('sliding_window', 128), ('sliding_window', 256), ('sliding_window', 512)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2365)

<a id="rule-8febe10a7d4e2"></a> `test_dq_write_order_parameterized_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `WRITE_ORDER_SEQLENS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2364)

<a id="rule-7d83d06b29246"></a> `test_dq_write_order_parameterized_masks`。测试把 `'spt'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2375)

<a id="rule-f2c8ecb8c1718"></a> `test_dq_write_order_static_masks`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'mini_causal', 'prefix_lm', 'dilated_sliding_window']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2356)

<a id="rule-987a7afaf9ab7"></a> `test_dq_write_order_static_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `WRITE_ORDER_SEQLENS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2355)

<a id="rule-5f5cec0b86d1a"></a> `test_dq_write_order_static_masks`。测试把 `'spt'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2357)

<a id="rule-715558e01d43e"></a> `test_edge_cases`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L417)

<a id="rule-5e7ceb0132ca7"></a> `test_edge_cases`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L417)

<a id="rule-14ac72b7aea97"></a> `test_edge_cases`。测试把 `'seqlen_q,seqlen_k,tile_m,tile_n'` 轮换为 `[(1, 1, 64, 64), (63, 63, 64, 64), (65, 65, 64, 64), (129, 129, 128, 128), (100, 200, 64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L354)

<a id="rule-0c5b15635c664"></a> `test_edge_cases`。测试把 `'seqlen_q,seqlen_k,tile_m,tile_n'` 轮换为 `[(1, 1, 64, 64), (63, 63, 64, 64), (65, 65, 64, 64), (129, 129, 128, 128), (100, 200, 64, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L354)

<a id="rule-dd5a0c3ea863f"></a> `test_empty_dataclass_union`。断言要求 `out.item()` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_dataclasses.py#L72)

<a id="rule-f8ac48a778c24"></a> `test_empty_dataclass_union`。测试把 `'tag,expected'` 轮换为 `[(A(), 0), (B(), 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_dataclasses.py#L65)

<a id="rule-5fcb0de8874b3"></a> `test_fast_sampling`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L481)

<a id="rule-374f901bff222"></a> `test_fast_sampling`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L481)

<a id="rule-1224a081f8ccf"></a> `test_fast_sampling`。测试把 `'mask_name'` 轮换为 `['causal', 'block_diagonal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L425)

<a id="rule-dcc465823899d"></a> `test_fast_sampling`。测试把 `'mask_name'` 轮换为 `['causal', 'block_diagonal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L425)

<a id="rule-f862eb4eeb00d"></a> `test_fast_sampling`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L424)

<a id="rule-3ab7c7af160ff"></a> `test_fast_sampling`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L424)

<a id="rule-5805faf7c2863"></a> `test_fast_sampling`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L420)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
