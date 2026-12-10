# PORTABLE · 输入与测试条件（22）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-487a0403101d1"></a> `test_cute_dsl_mla_decode_variable_seq_len`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L413)

<a id="rule-0b0c8a66a73b5"></a> `test_cute_dsl_mla_decode_variable_seq_len`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L416)

<a id="rule-3d8d017eda28e"></a> `test_cute_dsl_mla_decode_variable_seq_len`。测试把 `'page_size'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L415)

<a id="rule-bddb990e9d3ff"></a> `test_cute_dsl_mla_decode_variable_seq_len`。测试把 `'seq_len_k'` 轮换为 `[128, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L414)

<a id="rule-4209594b7c1a8"></a> `test_cute_dsl_mla_decode_via_api`。断言要求 `out.shape` 等于 `(batch_size, q_len, num_heads, latent_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L551)

<a id="rule-8109e1e7a1de3"></a> `test_cute_dsl_mla_decode_via_api`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L552)

<a id="rule-43ec99eeee4c3"></a> `test_cute_dsl_mla_decode_via_api`。测试把 `'batch_size'` 轮换为 `[1, 4, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L493)

<a id="rule-403be178e81db"></a> `test_cute_dsl_mla_decode_via_api`。测试把 `'num_heads'` 轮换为 `[128, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L495)

<a id="rule-9f6754c68d564"></a> `test_cute_dsl_mla_decode_via_api`。测试把 `'seq_len_k'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L494)

<a id="rule-fd19634635a7b"></a> `test_cute_dsl_mla_decode_via_api_with_sinks`。断言要求 `out.shape` 等于 `(batch_size, query.shape[1], num_heads, latent_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1169)

<a id="rule-9d8991303b6a7"></a> `test_cute_dsl_mla_decode_via_api_with_sinks`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1170)

<a id="rule-ff5b66c58530c"></a> `test_cute_dsl_mla_decode_via_api_with_sinks`。测试把 `'cute_dsl_impl_arg'` 轮换为 `['auto', 'modular']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1119)

<a id="rule-6e649cd3f1a6b"></a> `test_cute_dsl_vs_trtllm_gen`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L555)

<a id="rule-bdb3d2ee29b18"></a> `test_cute_dsl_vs_trtllm_gen`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L557)

<a id="rule-38d8820763058"></a> `test_cute_dsl_vs_trtllm_gen`。测试把 `'seq_len_k'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L556)

<a id="rule-9cdc383f71f26"></a> `test_cute_mask_mod_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L962)

<a id="rule-cb70a781e830c"></a> `test_cute_mask_mod_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L908)

<a id="rule-41283c79a1f95"></a> `test_cute_mask_mod_vectorized`。测试把 `'mask_case'` 轮换为 `VEC_MASK_TEST_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L909)

<a id="rule-4825a1d555ede"></a> `test_cute_mask_mod_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 4), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L907)

<a id="rule-3dc57fafd859e"></a> `test_cute_mask_mod_vectorized`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `[(128, 128), (256, 256), (113, 203), (256, 512), (1024, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L903)

<a id="rule-f7b0e86e1576e"></a> `test_cute_score_mod_aux_scalars_matches_flex`。断言要求 `cute_error` 不超过 `2 * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1256)

<a id="rule-13643401ac915"></a> `test_cute_score_mod_aux_scalars_matches_flex`。测试把 `'score_scale'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1238)

<a id="rule-23b572497fecc"></a> `test_cute_score_mod_aux_tensors_and_scalars_match_flex`。断言要求 `cute_error` 不超过 `2 * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1285)

<a id="rule-84ce957442180"></a> `test_cute_score_mod_bwd_aux_scalars_matches_flex`。断言要求 `(cute_out - ref).abs().max().item()` 不超过 `rtol * (pt - ref).abs().max().item() + atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1330)

<a id="rule-a3baa9969d84d"></a> `test_cute_score_mod_bwd_aux_scalars_matches_flex`。测试把 `'use_autograd'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1288)

<a id="rule-72c898bf975f6"></a> `test_cute_score_mod_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L275)

<a id="rule-74af7d66c2b7a"></a> `test_cute_score_mod_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L228)

<a id="rule-336f991a99d97"></a> `test_cute_score_mod_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L247)

<a id="rule-f659d73f789b3"></a> `test_cute_score_mod_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L200)

<a id="rule-f5e1ca9a94681"></a> `test_cute_score_mod_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L246)

<a id="rule-13aa01944baa3"></a> `test_cute_score_mod_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L199)

<a id="rule-64b1cad0efecb"></a> `test_cute_score_mod_vectorized`。测试把 `'score_mod_vec_pair'` 轮换为 `TEST_PAIRS_VECTORIZED`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L248)

<a id="rule-026dc7ee3f3ce"></a> `test_cute_score_mod_vectorized`。测试把 `'score_mod_vec_pair'` 轮换为 `TEST_PAIRS_VECTORIZED`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L201)

<a id="rule-cd437f1e66672"></a> `test_cute_score_mod_vectorized`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L245)

<a id="rule-1c19c37f83b7d"></a> `test_cute_score_mod_vectorized`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L198)

<a id="rule-ee79a1af004da"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L398)

<a id="rule-6714bb3bc8659"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L351)

<a id="rule-4b6606e5dad82"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L351)

<a id="rule-d64295898b755"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L304)

<a id="rule-f22646a724634"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L350)

<a id="rule-7e8ef7fda2acc"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L303)

<a id="rule-6e6f09d48d114"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'score_mod_vec_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS_VECTORIZED`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L352)

<a id="rule-fc6f83957c2ce"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'score_mod_vec_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS_VECTORIZED`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L305)

<a id="rule-71063622a3d67"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L349)

<a id="rule-40c9f4be1d75a"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L302)

<a id="rule-b943df7a6de16"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `cute_score_mod == score_mod_10`。断言要求 `buffer.shape` 等于 `(batch_size,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L378)

<a id="rule-a1be39e1fcbba"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `cute_score_mod == score_mod_10`。断言要求 `buffer.shape` 等于 `(batch_size,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L331)

<a id="rule-93ab330234531"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `head_bias.shape` 等于 `(num_q_heads,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L383)

<a id="rule-b22afff38412a"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `head_bias.shape` 等于 `(num_q_heads,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L336)

<a id="rule-9a085d622b18c"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `pos_scale.shape` 等于 `(seqlen_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L384)

<a id="rule-ca38b9c060c98"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。断言要求 `pos_scale.shape` 等于 `(seqlen_q,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L337)

<a id="rule-f427e8a03402d"></a> `test_cute_vs_flex_attention`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L240)

<a id="rule-5d500657f6528"></a> `test_cute_vs_flex_attention`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L193)

<a id="rule-549ef6fb4a7d0"></a> `test_cute_vs_flex_attention`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L217)

<a id="rule-f91f9a2fcd9a5"></a> `test_cute_vs_flex_attention`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L170)

<a id="rule-4e6ebdc6f0c24"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L221)

<a id="rule-03a9b58b01a43"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L174)

<a id="rule-725bca2f28162"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L223)

<a id="rule-6de4665f6b27b"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L176)

<a id="rule-ba9ad3d893f6f"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L222)

<a id="rule-55eb743d5f45d"></a> `test_cute_vs_flex_attention`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L175)

<a id="rule-fb4bca48fe231"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L218)

<a id="rule-e147f9bb0d483"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L171)

<a id="rule-2b5a1430740f7"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L220)

<a id="rule-23427468bf7c6"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L173)

<a id="rule-a439fa4bb4a71"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L219)

<a id="rule-7583f94d82a3b"></a> `test_cute_vs_flex_attention`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L172)

<a id="rule-4060756878d75"></a> `test_cute_vs_flex_attention`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L194)

<a id="rule-58d6706b037ff"></a> `test_cute_vs_flex_attention`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L147)

<a id="rule-e51d4f976552f"></a> `test_cute_vs_flex_attention`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 2), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L193)

<a id="rule-ae933cb9a2139"></a> `test_cute_vs_flex_attention`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 2), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L146)

<a id="rule-f52f4546b7bcb"></a> `test_cute_vs_flex_attention`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L195)

<a id="rule-c52b0dee8cdbc"></a> `test_cute_vs_flex_attention`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L148)

<a id="rule-228ff099428c4"></a> `test_cute_vs_flex_attention`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L192)

<a id="rule-8bf7279191c1a"></a> `test_cute_vs_flex_attention`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L145)

<a id="rule-43236da2c8cfd"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1098)

<a id="rule-515310b078400"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L877)

<a id="rule-17e02157747c2"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1097)

<a id="rule-46a9ae09882c7"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L876)

<a id="rule-702805381a346"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1099)

<a id="rule-fe8689b3a35c3"></a> `test_cute_vs_flex_attention_backward`。断言要求 `cute_dv_err` 不超过 `rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L878)

<a id="rule-8b7fdb07c1f57"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1072)

<a id="rule-56c76cf26f5e6"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L851)

<a id="rule-e656d784b217d"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1071)

<a id="rule-8b592271c0a85"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L850)

<a id="rule-c64aa4cabf2ce"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1073)

<a id="rule-23fa67a2e4941"></a> `test_cute_vs_flex_attention_backward`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L852)

<a id="rule-374a14dc33157"></a> `test_cute_vs_flex_attention_backward`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1049)

<a id="rule-b2e63d85a62a8"></a> `test_cute_vs_flex_attention_backward`。测试把 `'dim'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L829)

<a id="rule-51616951003dc"></a> `test_cute_vs_flex_attention_backward`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1050)

<a id="rule-981f4104d6ac5"></a> `test_cute_vs_flex_attention_backward`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L830)

<a id="rule-25daf95bc7427"></a> `test_cute_vs_flex_attention_backward`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1051)

<a id="rule-bf153c55f6aa4"></a> `test_cute_vs_flex_attention_backward`。测试把 `'score_mod_triple'` 轮换为 `BWD_TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L831)

<a id="rule-887d52029c9b5"></a> `test_cute_vs_flex_attention_backward`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 64), (128, 128), (256, 256), (512, 512), (799, 3), (3, 799), (128, 256), (256, 128), (113, 203)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1035)

<a id="rule-723cf280406e3"></a> `test_cute_vs_flex_attention_backward`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 64), (128, 128), (256, 256), (512, 512), (799, 3), (3, 799), (128, 256), (256, 128), (113, 203)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L815)

<a id="rule-e9ab458c1e49b"></a> `test_cute_vs_flex_attention_backward`。测试把 `'use_autograd'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1052)

<a id="rule-aa36f20d1479b"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1234)

<a id="rule-dad66ebaf7082"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dk_err` 不超过 `rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L1013)

<a id="rule-32d8c6c3aebbe"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1233)

<a id="rule-6a269ed04452d"></a> `test_cute_vs_flex_attention_backward_pack_gqa`。断言要求 `cute_dq_err` 不超过 `rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L1012)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
