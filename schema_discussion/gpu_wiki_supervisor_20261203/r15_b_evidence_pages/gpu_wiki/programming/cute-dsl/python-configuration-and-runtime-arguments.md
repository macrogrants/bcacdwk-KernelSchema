# Python 调用 · 可实例化的 dtype 与 tile

编译时类型、测试输入和设备实参具有不同作用。下列用固定源的实际参数判断可选变体。

<a id="python-19798dfcd6084c"></a> `test_score_mod`。该版生成器/测试为 `TEST_PAIRS_WITH_AUX_TENSORS` 提供的候选输入是 `[(score_mod_10, batch_bias), (score_mod_11, dual_buffer_bias)]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L73)

<a id="python-88bddfc0ea02af"></a> `test_score_mod`。该版生成器/测试为 `TEST_PAIRS_WITH_AUX_TENSORS` 提供的候选输入是 `[(score_mod_10, batch_bias), (score_mod_11, dual_buffer_bias)]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L67)

<a id="python-2d9611ad9b8f4d"></a> `interface`。该版生成器/测试为 `torch2cute_dtype_map` 提供的候选输入是 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32, torch.float8_e4m3fn: cutlass.Float8E4M3FN, torch.float8_e5m2: cutlass.Float8E5M2}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L251)

<a id="python-f9be4f9febb002"></a> `cute_dsl_utils`。该版生成器/测试为 `torch2cute_dtype_map` 提供的候选输入是 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32, torch.float8_e4m3fn: cutlass.Float8E4M3FN, torch.float8_e5m2: cutlass.Float8E5M2}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L25)

<a id="python-15d45cb1d80b43"></a> `BatchPrefillCuteDSLWrapper.plan`。该版生成器/测试为 `_dtype_map` 提供的候选输入是 `{torch.float16: (cutlass.Float16, cutlass.Float16), torch.bfloat16: (cutlass.BFloat16, cutlass.BFloat16), torch.float8_e4m3fn: (cutlass.Float8E4M3FN, cutlass.Float16)}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L269)

<a id="python-9dc5ab32cfe924"></a> `FlashAttentionBenchmark._compile_kernel`。该版生成器/测试为 `aux_tensors_cute` 提供的候选输入是 `[]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L387)

<a id="python-a5eb7ea7d8ef49"></a> `FlashAttentionBenchmark._create_tensors`。该版生成器/测试为 `tensors['aux_tensors']` 提供的候选输入是 `[doc_id.contiguous()]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L259)

<a id="python-42afbc187f1db7"></a> `_run_mask_test`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L239)

<a id="python-1f2f21cd82b460"></a> `_run_mask_test`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L333)

<a id="python-5ef9b99116e946"></a> `_run_mask_test`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L230)

<a id="python-6618bbefd185de"></a> `_run_mask_test`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L324)

<a id="python-e11732c2a81917"></a> `_run_varlen_global_mask_test`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[doc_ids_q, doc_ids_k]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L524)

<a id="python-b55dec655aad80"></a> `_run_varlen_global_mask_test`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[thresholds]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L529)

<a id="python-460c5fdbb402ca"></a> `_run_varlen_global_mask_test`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[windows]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L534)

<a id="python-e0d36ea266aeb6"></a> `_run_varlen_mask_test`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L295)

<a id="python-dcbe3250edc7b4"></a> `test_block_sparse_bwd_deterministic`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2129)

<a id="python-74e5dbebe157f3"></a> `test_cute_mask_mod_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[make_packed_mask_aux_tensor(batch_size, seqlen_q, seqlen_k)]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L935)

<a id="python-c9ea616f032f77"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L377)

<a id="python-76466e03754906"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L330)

<a id="python-fce2b440add5c6"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L382)

<a id="python-c0a6fc9d692672"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L335)

<a id="python-7b6d564eb75495"></a> `test_cute_vs_flex_attention_with_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L304)

<a id="python-0b6bce25daff3c"></a> `test_cute_vs_flex_attention_with_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L257)

<a id="python-b273df11b41cc7"></a> `test_cute_vs_flex_attention_with_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L310)

<a id="python-32883eb3395161"></a> `test_cute_vs_flex_attention_with_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L263)

<a id="python-e518bea00261ff"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L639)

<a id="python-18c46b99becf63"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[buffer]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L592)

<a id="python-85e3c850ee59f1"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L644)

<a id="python-3bdb686f05e2ea"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L597)

<a id="python-91df784a46a230"></a> `test_single_doc_bwd_minimal`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L582)

<a id="python-20bd8c1daa2fbb"></a> `test_single_doc_bwd_minimal`。该版生成器/测试为 `aux_tensors_arg` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L669)

<a id="python-c987db38e4963c"></a> `test_varlen_block_sparse`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L998)

<a id="python-15f9e8df1d0716"></a> `test_varlen_block_sparse`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[doc_ids]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L988)

<a id="python-6584776bc46d0f"></a> `test_varlen_mask_mod_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[make_packed_mask_aux_tensor(batch_size, max_seqlen_q, max_seqlen_k)]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L717)

<a id="python-3cdcb78da99644"></a> `test_varlen_score_mod_kvcache`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L874)

<a id="python-54a8155c7c4dc7"></a> `test_varlen_score_mod_kvcache`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L880)

<a id="python-80473fc1c85f78"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[batch_bias, head_scale, q_pos_bias, kv_pos_bias, rel_pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1089)

<a id="python-0b376dabc53836"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1062)

<a id="python-b894346bba8184"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1066)

<a id="python-f0cd60f7af6a92"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1075)

<a id="python-95ddd50e1ad8c8"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[kv_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1079)

<a id="python-40fce5824d979d"></a> `test_varlen_score_mod_with_paged_kvcache_global`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[q_bias, kv_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1071)

<a id="python-2b59895f121522"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[batch_bias, head_scale, q_pos_bias, kv_pos_bias, rel_pos_scale]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L718)

<a id="python-173b6353efcbc5"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L691)

<a id="python-50663ac4e62b5f"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L695)

<a id="python-5ea082671b3245"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L704)

<a id="python-7284bd9e3d65b5"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[kv_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L708)

<a id="python-0d43eed97bf8de"></a> `test_varlen_with_global_idx_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[q_bias, kv_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L700)

<a id="python-70a13d4ff28caf"></a> `test_varlen_with_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L461)

<a id="python-6f5e39af37b6a7"></a> `test_varlen_with_score_mod`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L467)

<a id="python-c0e838abbd4082"></a> `test_varlen_with_score_mod_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L556)

<a id="python-fdf321ca626ea4"></a> `test_varlen_with_score_mod_vectorized`。该版生成器/测试为 `aux_tensors` 提供的候选输入是 `[head_bias, pos_bias]`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L561)

<a id="python-cbcb910dbfe5c6"></a> `torch_to_cutlass_dtype`。该版生成器/测试为 `dtype_map` 提供的候选输入是 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32, torch.float8_e5m2: cutlass.Float8E5M2, torch.float8_e4m3fn: cutlass.Float8E4M3FN}`。实际分发使用其中哪一项仍要核调用者。 [原调用](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L73)

[返回Python 调用 专题](layout-and-pipelines.md#stages) · [GPU Wiki 目录](../../README.md)
