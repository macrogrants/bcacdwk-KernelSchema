# PORTABLE · 输入与测试条件（31）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-55cdc68f0843d"></a> `test_varlen_score_mod_kvcache`。测试把 `'varlen_k'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L787)

<a id="rule-f42deed09fc02"></a> `test_varlen_score_mod_kvcache`。测试把 `'varlen_q'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L786)

<a id="rule-d77177a4a315b"></a> `test_varlen_score_mod_with_paged_kvcache_global`。抛出 `ValueError` 的分支条件为 `(非（aux_type == 'kv'）) and (非（aux_type == 'q'）) and (非（aux_type == 'q_and_kv'）) and (非（aux_type == 'q_concat'）) and (非（aux_type == 'kv_with_cu'）) and (非（aux_type == 'multi_buffer'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1101)

<a id="rule-17dc1432c90d2"></a> `test_varlen_score_mod_with_paged_kvcache_global`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L1143)

<a id="rule-ff482052b5ed9"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L943)

<a id="rule-6b5030f04210e"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'page_size'` 轮换为 `[None, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L944)

<a id="rule-7cc855c970b5a"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L947)

<a id="rule-0128cf71cec84"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'score_mod_tuple'` 轮换为 `TEST_PAIRS_WITH_GLOBAL`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L949)

<a id="rule-7c452dfef8404"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L948)

<a id="rule-5bd2dc52847cd"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'varlen_k'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L946)

<a id="rule-0b1195b3a640a"></a> `test_varlen_score_mod_with_paged_kvcache_global`。测试把 `'varlen_q'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L945)

<a id="rule-0d2c96f918086"></a> `test_varlen_static_masks`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L439)

<a id="rule-e316426335591"></a> `test_varlen_static_masks`。测试把 `'kv_mode'` 轮换为 `['mha', 'gqa']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L440)

<a id="rule-f854f21568bb7"></a> `test_varlen_static_masks`。测试把 `'mask_name'` 轮换为 `STATIC_MASK_NAMES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L441)

<a id="rule-3201345172cef"></a> `test_varlen_static_masks`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L438)

<a id="rule-3742ba728ad22"></a> `test_varlen_with_global_idx_score_mod`。抛出 `ValueError` 的分支条件为 `(非（aux_type == 'kv'）) and (非（aux_type == 'q'）) and (非（aux_type == 'q_and_kv'）) and (非（aux_type == 'q_concat'）) and (非（aux_type == 'kv_with_cu'）) and (非（aux_type == 'multi_buffer'）)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L730)

<a id="rule-ea6015d068ed1"></a> `test_varlen_with_global_idx_score_mod`。断言要求 `out_cute_final.shape` 等于 `out_ref_final.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L767)

<a id="rule-7a9baa0cb4552"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L596)

<a id="rule-d80fc1a000bdc"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L599)

<a id="rule-619fad90e3b8a"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'score_mod_tuple'` 轮换为 `TEST_PAIRS_WITH_GLOBAL`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L601)

<a id="rule-302fcb57883fc"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L600)

<a id="rule-dc625c2e32e15"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'varlen_k'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L598)

<a id="rule-fcc88e922d48f"></a> `test_varlen_with_global_idx_score_mod`。测试把 `'varlen_q'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L597)

<a id="rule-ff79dc572b801"></a> `test_varlen_with_score_mod`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L499)

<a id="rule-283a8d8cb9949"></a> `test_varlen_with_score_mod`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L406)

<a id="rule-dc082326f65ee"></a> `test_varlen_with_score_mod`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L409)

<a id="rule-dec31c1048648"></a> `test_varlen_with_score_mod`。测试把 `'score_mod_tuple'` 轮换为 `TEST_PAIRS_NO_GLOBAL`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L411)

<a id="rule-e5089f2424d12"></a> `test_varlen_with_score_mod`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L410)

<a id="rule-3e998744895db"></a> `test_varlen_with_score_mod`。测试把 `'varlen_k'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L408)

<a id="rule-bb0d58a9d04b6"></a> `test_varlen_with_score_mod`。测试把 `'varlen_q'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L407)

<a id="rule-fc2d3a5d866e5"></a> `test_varlen_with_score_mod_vectorized`。断言要求 `torch.equal(out, out_ref)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L594)

<a id="rule-c37b01169a7df"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L515)

<a id="rule-726c8d1f4d855"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L518)

<a id="rule-4540066547e2e"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'score_mod_vec_tuple'` 轮换为 `TEST_PAIRS_VECTORIZED_NO_GLOBAL`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L520)

<a id="rule-e3fd2ccaf6bea"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'seqlens_q,seqlens_k'` 轮换为 `SEQLEN_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L519)

<a id="rule-fd6d9c00fece3"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'varlen_k'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L517)

<a id="rule-7c1a39795fca2"></a> `test_varlen_with_score_mod_vectorized`。测试把 `'varlen_q'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L516)

<a id="rule-759e62b2f3343"></a> `tiled_copy_2d`。断言要求 `num_threads % gmem_threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L100)

<a id="rule-7b22014ad15e5"></a> `tiled_copy_2d`。断言要求 `num_threads % threads_per_row` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L258)

<a id="rule-c4950c245578b"></a> `tma_gather4_load`。抛出 `ValueError` 的分支条件为 `len(row_indices)` 不等于 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L861)

<a id="rule-92316e4b42ea9"></a> `tma_gather4_load`。断言要求 `multicast_mask_val` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L877)

<a id="rule-47eb4d8c194b1"></a> `tmem_store_atom_from_load_atom`。断言要求 `ratio` 属于 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L71)

<a id="rule-e2ad4a4863b89"></a> `tmem_store_atom_from_load_atom`。断言要求 `src_dtype.width % dst_dtype.width` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L69)

<a id="rule-c27828cd13c2c"></a> `tmem_store_atom_from_load_atom`。断言要求 `src_dtype.width` 至少为 `dst_dtype.width`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L68)

<a id="rule-1ddece59cd608"></a> `tmem_store_atom_from_load_atom`。分支 `const_expr(isinstance(load_op, tcgen05.Ld16x64bOp))`。断言要求 `ratio` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L77)

<a id="rule-2522c291c6661"></a> `tmem_store_atom_from_load_atom`。分支 `该源位置选中的条件分支`。断言要求 `repeat.value % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L93)

<a id="rule-16756c2f16b1e"></a> `tmem_store_atom_from_load_atom`。分支 `非（const_expr(isinstance(load_op, tcgen05.Ld16x64bOp))）；const_expr(isinstance(load_op, tcgen05.Ld16x128bOp))`。断言要求 `ratio` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L80)

<a id="rule-0dc4c514cb5ba"></a> `tmem_store_atom_from_load_atom`。分支 `非（const_expr(isinstance(load_op, tcgen05.Ld16x64bOp))）；非（const_expr(isinstance(load_op, tcgen05.Ld16x128bOp))）；非（const_expr(isinstance(load_op, tcgen05.Ld16x256bOp))）；const_expr(isinstance(load_op, tcgen05.Ld16x32bx2Op))`。断言要求 `ratio` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L89)

<a id="rule-d793cddbebe31"></a> `torch_dtype_for_cutlass`。抛出 `TypeError` 的分支条件为 `dtype` 不属于 `TORCH_DTYPE_MAP`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L67)

<a id="rule-5031d054c6097"></a> `torch_flash_ref`。断言要求 `B` 等于 `B_kv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L246)

<a id="rule-538c3cf0950cb"></a> `torch_flash_ref`。断言要求 `B` 等于 `B_kv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L246)

<a id="rule-f07fb5f858318"></a> `torch_flash_ref`。断言要求 `H_kv` 等于 `v.shape[-2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L244)

<a id="rule-375db3541ccf2"></a> `torch_flash_ref`。断言要求 `H_kv` 等于 `v.shape[-2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L244)

<a id="rule-5a72b705960c8"></a> `torch_flash_ref`。断言要求 `d` 等于 `k.shape[-1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L245)

<a id="rule-8ff63bf56d0c9"></a> `torch_flash_ref`。断言要求 `d` 等于 `k.shape[-1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L245)

<a id="rule-ee9ac76127e6f"></a> `torch_flash_ref`。断言要求 `q.device` 等于 `k.device` 等于 `v.device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L248)

<a id="rule-6fc54d5a644cc"></a> `torch_flash_ref`。断言要求 `q.device` 等于 `k.device` 等于 `v.device`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L248)

<a id="rule-dfe49678df1a1"></a> `torch_flash_ref`。断言要求 （`q.is_floating_point()`） 且 （`k.is_floating_point()`） 且 （`v.is_floating_point()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L249)

<a id="rule-eb9641e874daf"></a> `torch_flash_ref`。断言要求 （`q.is_floating_point()`） 且 （`k.is_floating_point()`） 且 （`v.is_floating_point()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L249)

<a id="rule-29783d0e799a5"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `cu_seqlens_k.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L230)

<a id="rule-3286f969fe894"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `cu_seqlens_k.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L230)

<a id="rule-8aeb34af04900"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `k.dim()` 等于 `v.dim()` 等于 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L232)

<a id="rule-fe0eb9505396f"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `k.dim()` 等于 `v.dim()` 等于 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L232)

<a id="rule-5d138fe03f2e1"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `total_k` 等于 `k.shape[0]` 等于 `v.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L231)

<a id="rule-d878d715912c8"></a> `torch_flash_ref`。分支 `cu_seqlens_k is not None`。断言要求 `total_k` 等于 `k.shape[0]` 等于 `v.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L231)

<a id="rule-eac00aed0fb5e"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L219)

<a id="rule-e1f0538c31d3f"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `cu_seqlens_q.dim()` 等于 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L219)

<a id="rule-deaf6fcc97566"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `q.dim()` 等于 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L221)

<a id="rule-ffbe3406e5dea"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `q.dim()` 等于 `3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L221)

<a id="rule-86d34e1bc85b6"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `total_q` 等于 `q.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L220)

<a id="rule-fc14551c2b007"></a> `torch_flash_ref`。分支 `cu_seqlens_q is not None`。断言要求 `total_q` 等于 `q.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L220)

<a id="rule-0d68d33824899"></a> `torch_flash_ref`。分支 `非（cu_seqlens_k is not None）`。断言要求 `k.dim()` 等于 `v.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L236)

<a id="rule-df0edf8e38c83"></a> `torch_flash_ref`。分支 `非（cu_seqlens_k is not None）`。断言要求 `k.dim()` 等于 `v.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L236)

<a id="rule-a567f78164409"></a> `torch_flash_ref`。分支 `非（cu_seqlens_k is not None）`。断言要求 `k.shape[0]` 等于 `v.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L237)

<a id="rule-0f58a8218da46"></a> `torch_flash_ref`。分支 `非（cu_seqlens_k is not None）`。断言要求 `k.shape[0]` 等于 `v.shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L237)

<a id="rule-9ac4ca4bde485"></a> `torch_flash_ref`。分支 `非（cu_seqlens_q is not None）`。断言要求 `q.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L225)

<a id="rule-506cbc65cbbaf"></a> `torch_flash_ref`。分支 `非（cu_seqlens_q is not None）`。断言要求 `q.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L225)

<a id="rule-0ced715222553"></a> `torch_sanity_check`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/conftest.py#L128)

<a id="rule-2d7f0371cb00b"></a> `torch_sanity_check`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/conftest.py#L128)

<a id="rule-f4565f61d9c50"></a> `torch_sanity_check`。抛出 `RuntimeError` 的分支条件为 以下条件不成立（`torch.cuda.is_available()`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/conftest.py#L143)

<a id="rule-596e51ef0bf08"></a> `torch_to_cutlass_dtype`。抛出 `TypeError` 的分支条件为 `dtype` 不属于 `dtype_map`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L81)

<a id="rule-5318da7576d5a"></a> `vec_op`。分支 `const_expr(is_colvec)`。断言要求 `cute.size(tCrC_f32_mn, mode=[0])` 等于 `cute.size(tCrVec)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L20)

<a id="rule-2306d09862a83"></a> `vec_op`。分支 `非（const_expr(is_colvec)）`。断言要求 `cute.size(tCrC_f32_mn, mode=[1])` 等于 `cute.size(tCrVec)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/broadcast_utils.py#L24)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
