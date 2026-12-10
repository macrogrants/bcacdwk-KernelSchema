# PORTABLE · 输入与测试条件（29）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-69b8a089d1539"></a> `test_patch_is_idempotent`。断言要求 `cute_tensor._Tensor.__getitem__` 对象是 `patched_getitem`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L66)

<a id="rule-df6f2e3228006"></a> `test_patched_getitem_reaches_real_cute_tensor`。断言要求 `str(hierarchical[(..., 1), 2])` 等于 `str(hierarchical[(None, 1), 2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L60)

<a id="rule-b1181c6536e36"></a> `test_patched_getitem_reaches_real_cute_tensor`。断言要求 `str(tensor[0, ..., 2])` 等于 `str(tensor[0, None, 2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L57)

<a id="rule-e7c80f77f6147"></a> `test_patched_getitem_reaches_real_cute_tensor`。断言要求 `str(tensor[:, 1, 2])` 等于 `str(tensor[None, 1, 2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L56)

<a id="rule-95585df4c80c9"></a> `test_patched_setitem_forwards_canonicalized_index`。断言要求 `captured` 等于 `[((None, 1, 2), 'sentinel'), ((0, None, 2), 'sentinel2')]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L87)

<a id="rule-7ec78f9d53c1d"></a> `test_persistent_blocksparse_empty_tiles`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, nheads_q, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1466)

<a id="rule-f0c12d724496d"></a> `test_persistent_blocksparse_empty_tiles`。断言要求 `out.shape` 等于 `(batch_size, seqlen_q, nheads_q, headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1885)

<a id="rule-b87b6e7bb5ce2"></a> `test_persistent_blocksparse_empty_tiles`。断言要求 以下条件不成立（`out.isnan().any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1467)

<a id="rule-f07f74e74bf2d"></a> `test_persistent_blocksparse_empty_tiles`。断言要求 以下条件不成立（`out.isnan().any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1886)

<a id="rule-968cd83ed6142"></a> `test_persistent_cache_hit_logs_at_host_level_only`。断言要求 `'Loading compiled function from disk'` 不属于 `caplog.text`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_cache_utils.py#L23)

<a id="rule-adc76c24d7d82"></a> `test_persistent_cache_hit_logs_at_host_level_only`。断言要求 `'Loading compiled function from disk'` 属于 `caplog.text`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_cache_utils.py#L28)

<a id="rule-c3b96b3ca973e"></a> `test_persistent_cache_hit_logs_at_host_level_only`。断言要求 `cache_utils.JITPersistentCache(tmp_path)._try_load_from_storage(key)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_cache_utils.py#L22)

<a id="rule-ce8fff2ae4f5a"></a> `test_persistent_cache_hit_logs_at_host_level_only`。断言要求 `cache_utils.JITPersistentCache(tmp_path)._try_load_from_storage(key)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_cache_utils.py#L27)

<a id="rule-c6ba9b26070d7"></a> `test_q_boundary_masking_block_sparse_bwd`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'document']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L513)

<a id="rule-70f919039db73"></a> `test_q_boundary_masking_block_sparse_bwd`。测试把 `'mask_name'` 轮换为 `['block_diagonal', 'document']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L600)

<a id="rule-246d8e8e59ae8"></a> `test_q_boundary_masking_block_sparse_bwd`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `Q_BOUNDARY_SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L512)

<a id="rule-a285a31855b87"></a> `test_q_boundary_masking_block_sparse_bwd`。测试把 `'seqlen_q,seqlen_k'` 轮换为 `Q_BOUNDARY_SEQLEN_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L599)

<a id="rule-86476f53bf5ee"></a> `test_rejects_multiple_ellipses`。测试把 `'idx'` 轮换为 `[(Ellipsis, Ellipsis), (0, Ellipsis, Ellipsis)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L97)

<a id="rule-369c33f07155d"></a> `test_score_mod_with_paged_kvcache`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L574)

<a id="rule-f1e4c9cadaedc"></a> `test_score_mod_with_paged_kvcache`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L527)

<a id="rule-f8a453495b344"></a> `test_score_mod_with_paged_kvcache`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L554)

<a id="rule-576d517a20b0c"></a> `test_score_mod_with_paged_kvcache`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L507)

<a id="rule-6a05450a2efeb"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L558)

<a id="rule-e2b04b5f36b8f"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L511)

<a id="rule-0dd5c13b8cf2d"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L560)

<a id="rule-0dcbacee6e939"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L513)

<a id="rule-f2a9d74c10cea"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L559)

<a id="rule-3bac3d4b9a021"></a> `test_score_mod_with_paged_kvcache`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L512)

<a id="rule-7173ee6e45fd8"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L555)

<a id="rule-a9de74404b0d0"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L508)

<a id="rule-335dcbe9b1403"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L557)

<a id="rule-5c86938ab8840"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L510)

<a id="rule-07a7d4dac1b48"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L556)

<a id="rule-d5a5c15733c38"></a> `test_score_mod_with_paged_kvcache`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L509)

<a id="rule-7aefc2e187e6f"></a> `test_score_mod_with_paged_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L428)

<a id="rule-b6fc5e30a50d9"></a> `test_score_mod_with_paged_kvcache`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L381)

<a id="rule-36c10a524be08"></a> `test_score_mod_with_paged_kvcache`。测试把 `'page_size'` 轮换为 `[None, 1, 4, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L429)

<a id="rule-1642662c4a85e"></a> `test_score_mod_with_paged_kvcache`。测试把 `'page_size'` 轮换为 `[None, 1, 4, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L382)

<a id="rule-5c04a827758ec"></a> `test_score_mod_with_paged_kvcache`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 2), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L430)

<a id="rule-46c44ee669293"></a> `test_score_mod_with_paged_kvcache`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 2), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L383)

<a id="rule-16c656acb5db7"></a> `test_score_mod_with_paged_kvcache`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L441)

<a id="rule-dd221cd78a802"></a> `test_score_mod_with_paged_kvcache`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L394)

<a id="rule-c7ba3e14f87e9"></a> `test_score_mod_with_paged_kvcache`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(1, 128), (64, 256), (64, 800), (256, 256), (113, 203)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L431)

<a id="rule-91acbd1db9ac8"></a> `test_score_mod_with_paged_kvcache`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(1, 128), (64, 256), (64, 800), (256, 256), (113, 203)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L384)

<a id="rule-9e56295a83083"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L735)

<a id="rule-2373626703cbc"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L688)

<a id="rule-3234f17abcb2a"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L715)

<a id="rule-2b6728b5d0f8b"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L668)

<a id="rule-0e9630dda7df5"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L719)

<a id="rule-73d0c297a4e46"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L672)

<a id="rule-9b911162f1740"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L721)

<a id="rule-5dac3d535ca4a"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_pt).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L674)

<a id="rule-83c2b99ae6eb9"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L720)

<a id="rule-075541618e750"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L673)

<a id="rule-10d573d365f13"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L716)

<a id="rule-828f1b36ed743"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L669)

<a id="rule-41dc1868a1f0a"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L718)

<a id="rule-3ce45c9c05d25"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_pt).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L671)

<a id="rule-7900384c2b29a"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L717)

<a id="rule-efc9e78056ec7"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L670)

<a id="rule-62dfbe36f68d2"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L579)

<a id="rule-9326cd5273aa6"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L532)

<a id="rule-f8a8a70446324"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'page_size'` 轮换为 `[None, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L580)

<a id="rule-966415d7ea79b"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'page_size'` 轮换为 `[None, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L533)

<a id="rule-c33705e221035"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L581)

<a id="rule-1fb9e0e7d0de1"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'qhead_per_kvhead,num_kv_heads'` 轮换为 `[(1, 1), (4, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L534)

<a id="rule-340be6a5a2d42"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L590)

<a id="rule-994c1b2fd9eb3"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'score_mod_pair'` 轮换为 `TEST_PAIRS_WITH_AUX_TENSORS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L543)

<a id="rule-c2824d012a8ac"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 128), (128, 256), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L582)

<a id="rule-3fb1d06f833d6"></a> `test_score_mod_with_paged_kvcache_aux_tensors`。测试把 `'seqlen_q,seqlen_kv'` 轮换为 `[(64, 128), (128, 256), (256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L535)

<a id="rule-dfccc305386c3"></a> `test_single_doc_bwd_minimal`。断言要求 `dk_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L662)

<a id="rule-953bcc44dff46"></a> `test_single_doc_bwd_minimal`。断言要求 `dk_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L753)

<a id="rule-181e6b687a458"></a> `test_single_doc_bwd_minimal`。断言要求 `dq_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L661)

<a id="rule-265845f81f9fa"></a> `test_single_doc_bwd_minimal`。断言要求 `dq_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L752)

<a id="rule-bcc136adea0b5"></a> `test_single_doc_bwd_minimal`。断言要求 `dv_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L663)

<a id="rule-4b7e3df3c6806"></a> `test_single_doc_bwd_minimal`。断言要求 `dv_err` 小于 `0.05`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L754)

<a id="rule-845051363112c"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L937)

<a id="rule-d23efbb2bb293"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1146)

<a id="rule-63feda7352620"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_ref.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L927)

<a id="rule-1b1f2d0067bb7"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_ref.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1136)

<a id="rule-50d87d23d4f88"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L930)

<a id="rule-e85d031cf8b47"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1139)

<a id="rule-bd2c34a83a393"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L931)

<a id="rule-f5fb7a3169bfb"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1140)

<a id="rule-c21d67051f1d8"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L928)

<a id="rule-bea14a7a0fcfb"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1137)

<a id="rule-f5fe7da95c6cf"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L929)

<a id="rule-de9f6ddfaa200"></a> `test_sm100_block_sparse_coarse_blocks`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1138)

<a id="rule-9ce1a14122fa3"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1044)

<a id="rule-54c06ca236df6"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1253)

<a id="rule-62c9059f385aa"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `observed.get('q_subtile_factor')` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1023)

<a id="rule-1f08dcc95375f"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `observed.get('q_subtile_factor')` 等于 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1232)

<a id="rule-800784d07402c"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_ref.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1034)

<a id="rule-b05e25786ca19"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_ref.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1243)

<a id="rule-4ff56c3e85c54"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1037)

<a id="rule-73af5ab07fd39"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1246)

<a id="rule-a84e87597267e"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1038)

<a id="rule-3f8adb2821d7b"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1247)

<a id="rule-461673b52ff70"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L1035)

<a id="rule-5969933cd2de4"></a> `test_sm100_block_sparse_coarse_blocks_mismatch`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L1244)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
