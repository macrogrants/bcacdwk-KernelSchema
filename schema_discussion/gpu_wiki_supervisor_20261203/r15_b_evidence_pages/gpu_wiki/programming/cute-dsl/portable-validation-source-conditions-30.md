# PORTABLE · 输入与测试条件（30）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-561bf162d55af"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1036)

<a id="rule-b86f05f218889"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1245)

<a id="rule-5437b509e0a32"></a> `test_sm100_block_sparse_q_stage1`。断言要求 `observed.get('q_stage')` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L842)

<a id="rule-2ec2b022b9d26"></a> `test_sm100_block_sparse_q_stage1`。断言要求 `observed.get('q_stage')` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1051)

<a id="rule-738ea88702b58"></a> `test_sm100_block_sparse_sink_all_masked`。断言要求 `torch.allclose(lse, expected, atol=0.0, rtol=0.0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L800)

<a id="rule-b6330e746dcf9"></a> `test_sm100_block_sparse_sink_all_masked`。断言要求 `torch.allclose(lse, expected, atol=0.0, rtol=0.0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1009)

<a id="rule-4e28fc769209c"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `(dk.transpose(1, 2) - dk_ref).abs().max().item()` 不超过 `rtol * (dk_pt - dk_ref).abs().max().item() + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1027)

<a id="rule-3a759937c3c9a"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `(dq.transpose(1, 2) - dq_ref).abs().max().item()` 不超过 `rtol * (dq_pt - dq_ref).abs().max().item() + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1024)

<a id="rule-fc039eef9c763"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `(dv.transpose(1, 2) - dv_ref).abs().max().item()` 不超过 `rtol * (dv_pt - dv_ref).abs().max().item() + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1030)

<a id="rule-05d094d42749d"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `(out.transpose(1, 2) - out_ref).abs().max().item()` 不超过 `rtol * (out_pt - out_ref).abs().max().item() + out_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1021)

<a id="rule-2c1d527b4f35d"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `cfg.dQ_swapAB`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L904)

<a id="rule-dfdd64c0c2f22"></a> `test_sm90_block_sparse_score_mod_backward_with_dq_swapab`。断言要求 `cfg.m_block_size` 等于 `80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L903)

<a id="rule-eeea69c131a01"></a> `test_static_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L670)

<a id="rule-ec9a61886776e"></a> `test_static_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L761)

<a id="rule-b145e4ce30d33"></a> `test_static_masks`。测试把 `'headdim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L669)

<a id="rule-dddbf68bec399"></a> `test_static_masks`。测试把 `'headdim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L760)

<a id="rule-718c8066cad73"></a> `test_static_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L668)

<a id="rule-d32a3ca0ba16d"></a> `test_static_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa', 'mqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L759)

<a id="rule-a23d5e87c201c"></a> `test_static_masks`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'mini_causal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L672)

<a id="rule-59be9f7536bad"></a> `test_static_masks`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'mini_causal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L763)

<a id="rule-faf3ecc721a03"></a> `test_static_masks`。测试把 `'nheads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L667)

<a id="rule-3c41bc6499e66"></a> `test_static_masks`。测试把 `'nheads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L758)

<a id="rule-5cd8ae4e0dd4b"></a> `test_static_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS_COMPREHENSIVE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L666)

<a id="rule-934b091497562"></a> `test_static_masks`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `SEQLEN_PAIRS_COMPREHENSIVE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L757)

<a id="rule-6545b327039b7"></a> `test_static_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(128, 128), (128, 112)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L676)

<a id="rule-8a65106b3ff7c"></a> `test_static_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(128, 128), (128, 112)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L767)

<a id="rule-84db879c2e319"></a> `test_static_masks`。测试把 `'use_block_sparsity'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L671)

<a id="rule-9ee61663b30af"></a> `test_static_masks`。测试把 `'use_block_sparsity'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L762)

<a id="rule-bab594ba7e9a3"></a> `test_unary_ops`。断言要求 `torch.equal(absf_out, absf_expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/test/examples/CuTeDSL/test_math.py#L74)

<a id="rule-b4107cde46ee7"></a> `test_unary_ops`。断言要求 `torch.equal(absf_out, absf_expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_math.py#L78)

<a id="rule-dbd4b8a7aef06"></a> `test_unary_ops`。断言要求 `torch.equal(floor_out, floor_expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/b46b16d003484063bca4ed365e44095c4c6ed633/test/examples/CuTeDSL/test_math.py#L75)

<a id="rule-8c9971e9a4d5e"></a> `test_unary_ops`。断言要求 `torch.equal(floor_out, floor_expected)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/test_math.py#L79)

<a id="rule-a11c818435ff4"></a> `test_varlen`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L739)

<a id="rule-f09be7c88fbb9"></a> `test_varlen`。断言要求 `ok`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L49)

<a id="rule-d521db115b43a"></a> `test_varlen`。断言要求 `ok`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L49)

<a id="rule-27baf48c22620"></a> `test_varlen`。测试把 `'B'` 轮换为 `[1, 7, 20]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L8)

<a id="rule-04b7935ccbb94"></a> `test_varlen`。测试把 `'B'` 轮换为 `[1, 7, 20]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L8)

<a id="rule-0282f41d973c7"></a> `test_varlen`。测试把 `'D'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L10)

<a id="rule-326d7fc4029c4"></a> `test_varlen`。测试把 `'D'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L10)

<a id="rule-2ca4737461df9"></a> `test_varlen`。测试把 `'H'` 轮换为 `[1, 4, 6]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L9)

<a id="rule-1991a7fdfae8a"></a> `test_varlen`。测试把 `'H'` 轮换为 `[1, 4, 6]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L9)

<a id="rule-8fd2ba7834186"></a> `test_varlen`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L13)

<a id="rule-a729b96fe3ac5"></a> `test_varlen`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L13)

<a id="rule-fba55a01f79c6"></a> `test_varlen`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L15)

<a id="rule-a9be859c4dbd9"></a> `test_varlen`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L15)

<a id="rule-c536ddfda3928"></a> `test_varlen`。测试把 `'mask_name'` 轮换为 `['causal', 'block_diagonal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L711)

<a id="rule-301574096304b"></a> `test_varlen`。测试把 `'max_seq_len'` 轮换为 `[8, 64, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L12)

<a id="rule-b3df18fd57668"></a> `test_varlen`。测试把 `'max_seq_len'` 轮换为 `[8, 64, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L12)

<a id="rule-0d07ef0fcf676"></a> `test_varlen`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L16)

<a id="rule-6d98bc7cf1824"></a> `test_varlen`。测试把 `'mha_type'` 轮换为 `['mha', 'mqa', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L16)

<a id="rule-5f353b80f0ab5"></a> `test_varlen`。测试把 `'min_seq_len'` 轮换为 `[1, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L11)

<a id="rule-9609cb27c1647"></a> `test_varlen`。测试把 `'min_seq_len'` 轮换为 `[1, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L11)

<a id="rule-95924d79c52a6"></a> `test_varlen`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L710)

<a id="rule-e63934fbb62fa"></a> `test_varlen`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `VARLEN_SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L708)

<a id="rule-817404fd79694"></a> `test_varlen`。测试把 `'softmax_scale'` 轮换为 `[None, 0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L14)

<a id="rule-9267da6422481"></a> `test_varlen`。测试把 `'softmax_scale'` 轮换为 `[None, 0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L14)

<a id="rule-98b8108de6faf"></a> `test_varlen`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128), (64, 128), (128, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L709)

<a id="rule-8b4edf5ec7613"></a> `test_varlen_block_sparse`。断言要求 `max_err` 不超过 `0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1042)

<a id="rule-c353b915f93cf"></a> `test_varlen_block_sparse`。断言要求 以下条件不成立（`torch.isnan(out_with_block_sparsity).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1040)

<a id="rule-9e9e0dd79f4c1"></a> `test_varlen_block_sparse`。测试把 `'head_broadcast'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L902)

<a id="rule-078d5236a1607"></a> `test_varlen_block_sparse`。测试把 `'mask_name'` 轮换为 `BLOCK_SPARSE_MASK_NAMES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L898)

<a id="rule-d3610e0e9bccd"></a> `test_varlen_block_sparse`。测试把 `'seqlens'` 轮换为 `BLOCK_SPARSE_SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L897)

<a id="rule-ea0dd7d292129"></a> `test_varlen_block_sparse`。测试把 `'use_seqused_k'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L901)

<a id="rule-6cf63ec910ec8"></a> `test_varlen_block_sparse`。测试把 `'varlen_k'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L900)

<a id="rule-699c75c9224e8"></a> `test_varlen_block_sparse`。测试把 `'varlen_q'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L899)

<a id="rule-3e825d41667be"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。断言要求 `(out_split - out_no_block_sparsity).abs().max().item()` 不超过 `0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1169)

<a id="rule-73cf4c3c5f80b"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。断言要求 `(out_unsplit - out_no_block_sparsity).abs().max().item()` 不超过 `0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1168)

<a id="rule-e512eeef7e724"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。断言要求 `torch.isfinite(out_split).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1167)

<a id="rule-109908e415210"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。断言要求 以下条件不成立（`torch.isnan(out_split).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1166)

<a id="rule-93659b15af1f9"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。测试把 `'mask_name'` 轮换为 `VARLEN_BLOCK_SPARSE_SPLITKV_MASKS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1082)

<a id="rule-3f5aa40db2837"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `VARLEN_BLOCK_SPARSE_SPLITKV_SEQLENS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1083)

<a id="rule-c7054314199fb"></a> `test_varlen_block_sparse_splitkv_matches_unsplit`。测试把 `'use_seqused_k'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L1081)

<a id="rule-9a53e2833df53"></a> `test_varlen_global_masks`。测试把 `'mask_name'` 轮换为 `GLOBAL_MASK_NAMES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L611)

<a id="rule-d4e3f63833cb0"></a> `test_varlen_global_masks`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L610)

<a id="rule-f121c70186472"></a> `test_varlen_mask_mod_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L750)

<a id="rule-bc24f7ac07ef3"></a> `test_varlen_mask_mod_vectorized`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L674)

<a id="rule-a804341565850"></a> `test_varlen_mask_mod_vectorized`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L675)

<a id="rule-84bd89712f578"></a> `test_varlen_mask_mod_vectorized`。测试把 `'mask_case'` 轮换为 `VEC_MASK_TEST_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L676)

<a id="rule-bb4fab7dccb08"></a> `test_varlen_mask_mod_vectorized`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS_SMOKE`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L673)

<a id="rule-fd0e0c28a1445"></a> `test_varlen_matches_fixed_length`。断言要求 `vl_full_cnt[h, global_m].item()` 等于 `fixed_full_cnt[b, h, m].item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L840)

<a id="rule-e10f7d34ed2c2"></a> `test_varlen_matches_fixed_length`。断言要求 `vl_full_set` 等于 `fixed_full_set`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L855)

<a id="rule-a86825b9b3fcf"></a> `test_varlen_matches_fixed_length`。断言要求 `vl_mask_cnt[h, global_m].item()` 等于 `fixed_mask_cnt[b, h, m].item()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L837)

<a id="rule-3e41e33742fc5"></a> `test_varlen_matches_fixed_length`。断言要求 `vl_mask_set` 等于 `fixed_mask_set`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L851)

<a id="rule-b4ede9e910b49"></a> `test_varlen_matches_fixed_length`。测试把 `'nheads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L795)

<a id="rule-9e48d681d510f"></a> `test_varlen_matches_fixed_length`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L796)

<a id="rule-26df192d5f68d"></a> `test_varlen_parameterized_masks`。断言要求 `all_match`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L792)

<a id="rule-e92aaccfe43b9"></a> `test_varlen_parameterized_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L464)

<a id="rule-e69c0663b58d6"></a> `test_varlen_parameterized_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L465)

<a id="rule-71d4086376645"></a> `test_varlen_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `PARAMETERIZED_MASK_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L466)

<a id="rule-6f1984f99c4f2"></a> `test_varlen_parameterized_masks`。测试把 `'mask_name,window_size'` 轮换为 `[('causal', None), ('sliding_window', 64), ('sliding_window', 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L752)

<a id="rule-94286961d9832"></a> `test_varlen_parameterized_masks`。测试把 `'nheads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L751)

<a id="rule-b1dc61dbe35a0"></a> `test_varlen_parameterized_masks`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L463)

<a id="rule-db85e671329c1"></a> `test_varlen_parameterized_masks`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `[([128, 128], [128, 128]), ([64, 128, 256], [64, 128, 256]), ([100, 200], [100, 200])]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L742)

<a id="rule-90ec71e9ef7d9"></a> `test_varlen_parameterized_masks`。测试把 `'tile_m,tile_n'` 轮换为 `[(64, 64), (128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L750)

<a id="rule-bd12012d458c5"></a> `test_varlen_score_mod_kvcache`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L926)

<a id="rule-77f5840bb268c"></a> `test_varlen_score_mod_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L784)

<a id="rule-ce35a736c3537"></a> `test_varlen_score_mod_kvcache`。测试把 `'page_size'` 轮换为 `[None, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L785)

<a id="rule-6da0081fb2644"></a> `test_varlen_score_mod_kvcache`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L788)

<a id="rule-06e2fe6e43748"></a> `test_varlen_score_mod_kvcache`。测试把 `'score_mod_tuple'` 轮换为 `TEST_PAIRS_NO_GLOBAL`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L790)

<a id="rule-ec4be48f1bc27"></a> `test_varlen_score_mod_kvcache`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L789)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
