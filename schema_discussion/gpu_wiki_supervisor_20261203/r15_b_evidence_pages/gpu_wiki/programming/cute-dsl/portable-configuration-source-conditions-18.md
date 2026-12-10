# PORTABLE · 内核配置如何取值（18）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e36fcda463118"></a> `test_cute_dsl_vs_trtllm_gen`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L592)

<a id="rule-779f8feae0041"></a> `test_cute_dsl_vs_trtllm_gen`。缩放项 `softmax_scale` 取 `1.0 / latent_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L573)

<a id="rule-d22ea768961a2"></a> `test_cute_score_mod_aux_tensors_and_scalars_match_flex`。缩放项 `score_scale` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1261)

<a id="rule-72d74d84850e5"></a> `test_cute_score_mod_bwd_aux_scalars_matches_flex`。缩放项 `score_scale` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1299)

<a id="rule-d993b141bc2e5"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L381)

<a id="rule-2ccab0b3bdb5d"></a> `test_cute_score_mod_with_aux_tensors_vectorized`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L334)

<a id="rule-d44857de4b89b"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L309)

<a id="rule-8009efb8643a7"></a> `test_cute_vs_flex_attention_with_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L262)

<a id="rule-c4b50d1dff35f"></a> `test_flash_attn_kvcache`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L972)

<a id="rule-97eccbda6fb8e"></a> `test_flash_attn_kvcache`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1133)

<a id="rule-41e4a312d7621"></a> `test_flash_attn_mla_absorbed`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L2134)

<a id="rule-b5ae930f8786b"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L128)

<a id="rule-63aef6a9eb138"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L196)

<a id="rule-d72c06467102c"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L92)

<a id="rule-763712f5b3c36"></a> `test_flash_attn_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L92)

<a id="rule-9930a54c9c481"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L191)

<a id="rule-fe9e88ee00fe3"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L262)

<a id="rule-ff10dadcdf137"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L155)

<a id="rule-02bb2eaab6321"></a> `test_flash_attn_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L155)

<a id="rule-aff8db6efebb7"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L488)

<a id="rule-7a4a33e88df15"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L633)

<a id="rule-a3b9fcccf6bb8"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L427)

<a id="rule-dbccc9ff5ff05"></a> `test_flash_attn_varlen_output`。数据类型 `dtype_ref` 取 `torch.bfloat16 if dtype == torch.float8_e4m3fn else dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L429)

<a id="rule-1c08db98b550f"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L550)

<a id="rule-ed0da6be081d0"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L697)

<a id="rule-4654d46ef121b"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_race_condition.py#L488)

<a id="rule-48ca33c98ee08"></a> `test_flash_attn_varlen_output`。分支 `非（dtype == torch.float8_e4m3fn）`。缩放项 `(q_descale, k_descale, v_descale)` 取 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_race_condition.py#L490)

<a id="rule-fb142cb9ef7c3"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1223)

<a id="rule-f3dfed3013353"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1642)

<a id="rule-fceedc2740e05"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1220)

<a id="rule-9a87ac1e7c00a"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1639)

<a id="rule-8e8f645e03397"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1221)

<a id="rule-e08bc650007af"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1640)

<a id="rule-bf8fab664100f"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1233)

<a id="rule-0dc61cfb28527"></a> `test_gqa_block_sparse_broadcast_pattern_recompilation`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1652)

<a id="rule-0e3772d6c2dea"></a> `test_gqa_expand_stride_zero_bug`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1337)

<a id="rule-b90ec8eeefc23"></a> `test_gqa_expand_stride_zero_bug`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1756)

<a id="rule-6eeb94260eac1"></a> `test_grouped_gemm_nt_masked_output_layout_contract`。几何形状 `sf_shape` 取 `(32, 4, rm, 4, rk, E)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L287)

<a id="rule-30a548732c02f"></a> `test_persistent_blocksparse_empty_tiles`。tile 配置 `(tile_m, tile_n)` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1426)

<a id="rule-92710ae789163"></a> `test_persistent_blocksparse_empty_tiles`。tile 配置 `(tile_m, tile_n)` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1845)

<a id="rule-11f8269436f6f"></a> `test_persistent_blocksparse_empty_tiles`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1429)

<a id="rule-ffcb4eeb1951c"></a> `test_persistent_blocksparse_empty_tiles`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1848)

<a id="rule-574b64196862a"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device=device, dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L643)

<a id="rule-010a31d633fa1"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。分支 `非（cute_score_mod == score_mod_10）；cute_score_mod == score_mod_11`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device=device, dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L596)

<a id="rule-9a591622340bf"></a> `test_single_doc_bwd_minimal`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L591)

<a id="rule-bd33cbe3fafb1"></a> `test_single_doc_bwd_minimal`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L678)

<a id="rule-fb667925829ed"></a> `test_single_doc_bwd_minimal`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L568)

<a id="rule-aeaed46810088"></a> `test_single_doc_bwd_minimal`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L655)

<a id="rule-1d2dc6439c3de"></a> `test_single_doc_bwd_minimal`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L569)

<a id="rule-a882d23a8bfff"></a> `test_single_doc_bwd_minimal`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L656)

<a id="rule-d718a0686b053"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `sparse_tile_m` 取 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L855)

<a id="rule-307c53548268b"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `sparse_tile_m` 取 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1064)

<a id="rule-5492f56665da6"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L853)

<a id="rule-cdbba7cc3c45e"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1062)

<a id="rule-bae63b71200d8"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L854)

<a id="rule-970bd216ad0e7"></a> `test_sm100_block_sparse_coarse_blocks`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1063)

<a id="rule-18bf260edff4a"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `sparse_tile_m` 取 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L952)

<a id="rule-0de9b068d7020"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `sparse_tile_m` 取 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1161)

<a id="rule-d007ba6a3fba0"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L950)

<a id="rule-b03435a46e17e"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1159)

<a id="rule-7bbf52ff6a16b"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L951)

<a id="rule-6fdbc405ceb07"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1160)

<a id="rule-d1caf180d328b"></a> `test_sm100_block_sparse_sink_all_masked`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L782)

<a id="rule-e95e1dec60882"></a> `test_sm100_block_sparse_sink_all_masked`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L991)

<a id="rule-14751ff701c5e"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。tile 配置 `tile_m` 取 `80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1138)

<a id="rule-6a85266044a6d"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。tile 配置 `tile_m` 取 `80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1351)

<a id="rule-ab44a61b78e0e"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1139)

<a id="rule-5576ec6794c08"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1352)

<a id="rule-95235a300aabe"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。块配置 `bad_block_size_q` 取 `100`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1358)

<a id="rule-7f4e103091970"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1174)

<a id="rule-dc3039a541cfb"></a> `test_sm90_block_sparse_bwd_mismatched_q_block_granularity_error_message`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1390)

<a id="rule-aa5bff7d13d93"></a> `test_sm90_block_sparse_explicit_192_block_size`。块配置 `block_size_kv` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1527)

<a id="rule-5606394b8624a"></a> `test_sm90_block_sparse_explicit_192_block_size`。块配置 `block_size_q` 取 `192`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1526)

<a id="rule-46843df4562a6"></a> `test_sm90_block_sparse_explicit_192_block_size`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1529)

<a id="rule-5268e7fb65297"></a> `test_sm90_block_sparse_infers_block_size`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1424)

<a id="rule-d784ea88bc374"></a> `test_sm90_block_sparse_infers_block_size`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1425)

<a id="rule-e2c4d4e34518b"></a> `test_sm90_block_sparse_infers_block_size`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1427)

<a id="rule-c035404d5001e"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。块配置 `block_size_kv` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L893)

<a id="rule-e512d86739d1b"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。块配置 `block_size_q` 取 `640`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L892)

<a id="rule-c3accbbad1237"></a> `test_varlen_block_sparse`。tile 配置 `tile_m` 取 `256 if COMPUTE_CAPABILITY >= 10 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L921)

<a id="rule-1382f98249aab"></a> `test_varlen_block_sparse`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L922)

<a id="rule-9be81cd99ad8e"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。tile 配置 `sparse_tile_m` 取 `256 if sum(seqlens_q) > 128 else 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1092)

<a id="rule-6d761bfd00a07"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1093)

<a id="rule-29acd20d2e9e9"></a> `test_varlen_score_mod_with_paged_kvcache_global`。分支 `非（aux_type == 'kv'）；非（aux_type == 'q'）；非（aux_type == 'q_and_kv'）；非（aux_type == 'q_concat'）；非（aux_type == 'kv_with_cu'）；aux_type == 'multi_buffer'`。缩放项 `head_scale` 取 `torch.randn(num_heads, device=device, dtype=dtype) * 0.1 + 1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1083)

<a id="rule-28048178bbae2"></a> `test_varlen_score_mod_with_paged_kvcache_global`。分支 `非（aux_type == 'kv'）；非（aux_type == 'q'）；非（aux_type == 'q_and_kv'）；非（aux_type == 'q_concat'）；非（aux_type == 'kv_with_cu'）；aux_type == 'multi_buffer'`。缩放项 `rel_pos_scale` 取 `torch.randn(max_rel_pos * 2 + 1, device=device, dtype=dtype) * 0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1086)

<a id="rule-1c17dddba44dc"></a> `test_varlen_with_global_idx_score_mod`。分支 `非（aux_type == 'kv'）；非（aux_type == 'q'）；非（aux_type == 'q_and_kv'）；非（aux_type == 'q_concat'）；非（aux_type == 'kv_with_cu'）；aux_type == 'multi_buffer'`。缩放项 `head_scale` 取 `torch.randn(num_heads, device='cuda', dtype=dtype) * 0.1 + 1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L712)

<a id="rule-202b90bd6dbe2"></a> `test_varlen_with_global_idx_score_mod`。分支 `非（aux_type == 'kv'）；非（aux_type == 'q'）；非（aux_type == 'q_and_kv'）；非（aux_type == 'q_concat'）；非（aux_type == 'kv_with_cu'）；aux_type == 'multi_buffer'`。缩放项 `rel_pos_scale` 取 `torch.randn(max_rel_pos * 2 + 1, device='cuda', dtype=dtype) * 0.1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L715)

<a id="rule-618a09a8e0193"></a> `tiled_copy_2d`。线程数 `gmem_threads_per_row` 取 `major_mode_size // copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L99)

<a id="rule-6583253299d13"></a> `tma_get_copy_fn`。共享内存配置 `(smem_tensor, gmem_tensor)` 取 `(src_tensor, dst_tensor) if src_is_smem else (dst_tensor, src_tensor)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L338)

<a id="rule-a0f9847f46a0d"></a> `tma_get_copy_fn`。共享内存配置 `(smem_tensor, gmem_tensor)` 取 `(src_tensor, dst_tensor) if src_is_smem else (dst_tensor, src_tensor)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L997)

<a id="rule-3826875afc30c"></a> `tmem_reg_frag`。数据类型 `frag_dtype` 取 `partitioned.element_type if const_expr(dtype is None) else dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1102)

<a id="rule-46a77145b43ac"></a> `to_cute_tensor`。分支 `t.dtype in (torch.float8_e4m3fn, torch.float8_e5m2)`。类型 `tensor.element_type` 取 `cutlass.Float8E4M3FN if t.dtype == torch.float8_e4m3fn else cutlass.Float8E5M2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/cute_dsl_utils.py#L75)

<a id="rule-3306372091e83"></a> `to_cute_tensor`。分支 `t.dtype in (torch.float8_e4m3fn, torch.float8_e5m2)`。类型 `tensor.element_type` 取 `cutlass.Float8E4M3FN if t.dtype == torch.float8_e4m3fn else cutlass.Float8E5M2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/cute_dsl_utils.py#L66)

<a id="rule-02d4d8864b9de"></a> `trace_json_payload`。缩放项 `scale` 取 `0.001`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/format.py#L133)

<a id="rule-0ed1801dbcb9e"></a> `transpose_view`。几何形状 `shape` 取 `(a.shape[1], a.shape[0], *a.shape[2:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L12)

<a id="rule-73ef92a7d8962"></a> `unpack_gqa_layout`。步幅 `stride_unpacked` 取 `(seqlen_stride, *[T.stride[i] for i in range(1, head_idx)], head_stride, *[T.stride[i] for i in range(head_idx + 1, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L106)

<a id="rule-a71286812a6cb"></a> `unpack_gqa_layout`。步幅 `stride_unpacked` 取 `(seqlen_stride, *[T.stride[i] for i in range(1, head_idx)], head_stride, *[T.stride[i] for i in range(head_idx + 1, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L106)

<a id="rule-9116c8dacf51e"></a> `unswizzle_sf`。tile 配置 `num_k_tiles` 取 `(col + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L907)

<a id="rule-e6a8b70847213"></a> `unswizzle_sf`。tile 配置 `num_k_tiles` 取 `(col + factor - 1) // factor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L937)

<a id="rule-be9e2aa2771c6"></a> `unswizzle_sf`。tile 配置 `num_m_tiles` 取 `(row + 128 - 1) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L906)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
