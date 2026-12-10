# PORTABLE · 输入与测试条件（21）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5124db7be7964"></a> `test_block_sparse_splitkv_oversplit_sparse_blocks`。断言要求 以下条件不成立（`torch.isnan(out_split).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2532)

<a id="rule-3351e73d4b30b"></a> `test_blockscaled_gemm_python_interface`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L84)

<a id="rule-a6a928a1bbe58"></a> `test_blockscaled_gemm_python_interface`。测试把 `'a_major'` 轮换为 `['k']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L54)

<a id="rule-45990d97c5d81"></a> `test_blockscaled_gemm_python_interface`。测试把 `'alpha_dtype'` 轮换为 `['float32']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L58)

<a id="rule-87f94e798c75d"></a> `test_blockscaled_gemm_python_interface`。测试把 `'b_major'` 轮换为 `['k']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L55)

<a id="rule-dc6e802aab5d9"></a> `test_blockscaled_gemm_python_interface`。测试把 `'batch_size'` 轮换为 `[16, 64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_multi_gpu_cute_dsl_blockscaled_gemm_fusion.py#L331)

<a id="rule-32b5041b3db5e"></a> `test_blockscaled_gemm_python_interface`。测试把 `'c_major'` 轮换为 `['n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L56)

<a id="rule-f8666d51c68eb"></a> `test_blockscaled_gemm_python_interface`。测试把 `'cluster_shape_mn'` 轮换为 `[(1, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L60)

<a id="rule-0312194ba8a04"></a> `test_blockscaled_gemm_python_interface`。测试把 `'enable_dst_signals'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L63)

<a id="rule-c8ea782b0106a"></a> `test_blockscaled_gemm_python_interface`。测试把 `'fuse_alpha'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L57)

<a id="rule-03287609370b2"></a> `test_blockscaled_gemm_python_interface`。测试把 `'iterations'` 轮换为 `[3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L62)

<a id="rule-6dca3c4c3b3d6"></a> `test_blockscaled_gemm_python_interface`。测试把 `'kn'` 轮换为 `[(7168, 4096), (2048, 7168)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L32)

<a id="rule-26482b81cebbf"></a> `test_blockscaled_gemm_python_interface`。测试把 `'lm'` 轮换为 `[(1, 1024), (2, 512), (4, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L31)

<a id="rule-e5d4b2a387df8"></a> `test_blockscaled_gemm_python_interface`。测试把 `'mma_tiler_mn'` 轮换为 `[(128, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L59)

<a id="rule-90b2f0a654e72"></a> `test_blockscaled_gemm_python_interface`。测试把 `'tolerance'` 轮换为 `[0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L61)

<a id="rule-498cd2de77fb0"></a> `test_blockscaled_gemm_python_interface`。分支 `enable_dst_signals`。断言要求 `torch.all(dst_signals == sm_count)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_blockscaled_gemm.py#L211)

<a id="rule-12026f695b9fa"></a> `test_canonicalize_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((1, Ellipsis), (4, 5, 6))` 等于 `(1, None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L24)

<a id="rule-ecadcd44736c8"></a> `test_canonicalize_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((1, Ellipsis, 2), (4, 5, 6, 7))` 等于 `(1, None, None, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L25)

<a id="rule-cfb81f12aed87"></a> `test_canonicalize_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((1, slice(None), 2))` 等于 `(1, None, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L22)

<a id="rule-b4845a99a04fc"></a> `test_canonicalize_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((Ellipsis, 2), (4, 5, 6))` 等于 `(None, None, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L23)

<a id="rule-9ce5c4ad76b64"></a> `test_canonicalize_hierarchical_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((((1, slice(None)), slice(None)), Ellipsis), (((2, 3), 4), 5, 6))` 等于 `(((1, None), None), None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L43)

<a id="rule-9019009bc2b2d"></a> `test_canonicalize_hierarchical_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index(((1, slice(None)), 2))` 等于 `((1, None), 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L34)

<a id="rule-698075465e3bd"></a> `test_canonicalize_hierarchical_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index(((Ellipsis, 1), 2), ((4, 5), 6))` 等于 `((None, 1), 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L35)

<a id="rule-c98c8c3c9dbb3"></a> `test_canonicalize_hierarchical_colon_and_ellipsis`。断言要求 `_canonicalize_cute_tensor_index((Ellipsis, (1, slice(None), 2)), (4, (5, 6, 7)))` 等于 `(None, (1, None, 2))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L39)

<a id="rule-ad69e0a9aa6cb"></a> `test_canonicalize_single_full_slice`。断言要求 `_canonicalize_cute_tensor_index(Ellipsis, (4, 5, 6))` 等于 `(None, None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L50)

<a id="rule-98ba2c960d4db"></a> `test_canonicalize_single_full_slice`。断言要求 `_canonicalize_cute_tensor_index(slice(None))` 对象是 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/dsl/test_cute_tensor_indexing.py#L49)

<a id="rule-7f02ec47a9a8d"></a> `test_compact_block_sparse_indices`。断言要求 `torch.equal(out_compact, out_full)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2617)

<a id="rule-6bb33ec09fd51"></a> `test_compact_block_sparse_indices`。断言要求 `torch.isfinite(out_compact).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2615)

<a id="rule-99c3c6767d392"></a> `test_compact_block_sparse_indices`。断言要求 以下条件不成立（`torch.isnan(out_compact).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2614)

<a id="rule-94006aa5f16f0"></a> `test_compute_block_sparsity_mask_mod_aux_scalars_runs`。断言要求 `blocks.mask_block_cnt.shape` 等于 `(1, 1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2678)

<a id="rule-c7b8e158649eb"></a> `test_compute_block_sparsity_mask_mod_aux_scalars_runs`。断言要求 `blocks.mask_block_idx.shape` 等于 `(1, 1, 2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2679)

<a id="rule-54e690d950283"></a> `test_compute_fold_sq_ratio`。断言要求 `FP16.compute_fold_sq_ratio(H, S_q, m_tile)` 等于 `expected`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L403)

<a id="rule-a4910f31a6ec3"></a> `test_compute_fold_sq_ratio`。断言要求 `FP8.compute_fold_sq_ratio(H, S_q, m_tile)` 等于 `expected`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L407)

<a id="rule-df5d762fc74d0"></a> `test_cute_dsl_decode_paged_wrapper`。测试把 `'batch_size'` 轮换为 `[1, 4, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L196)

<a id="rule-0526d6b50ff12"></a> `test_cute_dsl_decode_paged_wrapper`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L199)

<a id="rule-e0061b54d4382"></a> `test_cute_dsl_decode_paged_wrapper`。测试把 `'kv_len'` 轮换为 `[129, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L197)

<a id="rule-b9d2ea886fed1"></a> `test_cute_dsl_decode_paged_wrapper`。测试把 `'page_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L198)

<a id="rule-0f4bc150e4efb"></a> `test_cute_dsl_decode_paged_wrapper_lse_both_reductions`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L805)

<a id="rule-1767598d2ec11"></a> `test_cute_dsl_decode_paged_wrapper_o_scale`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L530)

<a id="rule-0fa7706d182a4"></a> `test_cute_dsl_decode_paged_wrapper_reduction_none`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L859)

<a id="rule-e13924043882f"></a> `test_cute_dsl_decode_paged_wrapper_reduction_none`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L862)

<a id="rule-dbe41140c9be2"></a> `test_cute_dsl_decode_paged_wrapper_reduction_none`。测试把 `'kv_len'` 轮换为 `[129, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L860)

<a id="rule-7462ea10f0dfe"></a> `test_cute_dsl_decode_paged_wrapper_reduction_none`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L861)

<a id="rule-7965a80c1c021"></a> `test_cute_dsl_decode_paged_wrapper_reuses_workspace`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L934)

<a id="rule-e69b4d0afcfbd"></a> `test_cute_dsl_decode_paged_wrapper_speculative_runtime`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L423)

<a id="rule-21eda2db9f7aa"></a> `test_cute_dsl_decode_ragged`。测试把 `'batch_size'` 轮换为 `[1, 4, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L131)

<a id="rule-f38b4a9e41150"></a> `test_cute_dsl_decode_ragged`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L133)

<a id="rule-1c411e32b0869"></a> `test_cute_dsl_decode_ragged`。测试把 `'kv_len'` 轮换为 `[128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_decode.py#L132)

<a id="rule-b876394fcb098"></a> `test_cute_dsl_gemm_allreduce_two_shot`。测试把 `'world_size'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L482)

<a id="rule-1df5602274416"></a> `test_cute_dsl_mla_decode_alibi`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L883)

<a id="rule-a5445efc672a9"></a> `test_cute_dsl_mla_decode_alibi`。测试把 `'page_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L885)

<a id="rule-86342a56c2328"></a> `test_cute_dsl_mla_decode_alibi`。测试把 `'seq_len_k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L884)

<a id="rule-23223d5b83447"></a> `test_cute_dsl_mla_decode_attention_sink`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1043)

<a id="rule-ed14f79b7f709"></a> `test_cute_dsl_mla_decode_attention_sink`。测试把 `'page_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1045)

<a id="rule-067efe17b8a4b"></a> `test_cute_dsl_mla_decode_attention_sink`。测试把 `'seq_len_k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1044)

<a id="rule-4ce02e983abb5"></a> `test_cute_dsl_mla_decode_fold_sq`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L264)

<a id="rule-7eb0309447855"></a> `test_cute_dsl_mla_decode_fold_sq`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L268)

<a id="rule-7371f191dcf7b"></a> `test_cute_dsl_mla_decode_fold_sq`。测试把 `'num_heads'` 轮换为 `[16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L266)

<a id="rule-9e4e0a0bb277d"></a> `test_cute_dsl_mla_decode_fold_sq`。测试把 `'q_len'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L267)

<a id="rule-b3a06ff7bdb4f"></a> `test_cute_dsl_mla_decode_fold_sq`。测试把 `'seq_len_k'` 轮换为 `[128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L265)

<a id="rule-61f912b0c15a3"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'batch_size'` 轮换为 `[1, 4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L140)

<a id="rule-5f525b7e08fb4"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L143)

<a id="rule-e58f1fb44d35c"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L145)

<a id="rule-8a8130ec05486"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'page_size'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L142)

<a id="rule-a3ac6927aaf52"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'q_len'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L144)

<a id="rule-c720f2500dee0"></a> `test_cute_dsl_mla_decode_fp16`。测试把 `'seq_len_k'` 轮换为 `[128, 512, 2048, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L141)

<a id="rule-8365deca686ba"></a> `test_cute_dsl_mla_decode_fp16`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L215)

<a id="rule-c7e005480a13f"></a> `test_cute_dsl_mla_decode_fp16`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `lse.shape` 等于 `(batch_size, q_len, num_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L216)

<a id="rule-d1bb1b357ac3d"></a> `test_cute_dsl_mla_decode_fp8`。断言要求 `out.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L713)

<a id="rule-4b2184c5b4e60"></a> `test_cute_dsl_mla_decode_fp8`。断言要求 `out.shape` 等于 `(batch_size, q_len, num_heads, latent_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L714)

<a id="rule-0a35e737e5d9b"></a> `test_cute_dsl_mla_decode_fp8`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L715)

<a id="rule-1493c802fe6c9"></a> `test_cute_dsl_mla_decode_fp8`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L629)

<a id="rule-16b559ce836e1"></a> `test_cute_dsl_mla_decode_fp8`。测试把 `'enable_pdl'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L633)

<a id="rule-af80aebb70549"></a> `test_cute_dsl_mla_decode_fp8`。测试把 `'num_heads'` 轮换为 `[128, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L632)

<a id="rule-284412707713a"></a> `test_cute_dsl_mla_decode_fp8`。测试把 `'page_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L631)

<a id="rule-4bd87e02a9fe4"></a> `test_cute_dsl_mla_decode_fp8`。测试把 `'seq_len_k'` 轮换为 `[128, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L630)

<a id="rule-6e7afe65b00ba"></a> `test_cute_dsl_mla_decode_fp8`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `lse.data_ptr()` 等于 `lse_buf.data_ptr()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L705)

<a id="rule-af8eabe550bbf"></a> `test_cute_dsl_mla_decode_fp8`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `lse.dtype` 等于 `torch.float32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L707)

<a id="rule-8e9536a524dfc"></a> `test_cute_dsl_mla_decode_fp8`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `lse.shape` 等于 `(batch_size * q_len, num_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L706)

<a id="rule-9874daf651aec"></a> `test_cute_dsl_mla_decode_fp8`。分支 `cute_dsl_impl == 'monolithic'`。断言要求 `torch.isfinite(lse).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L708)

<a id="rule-9e3b8645724bf"></a> `test_cute_dsl_mla_decode_fp8_alibi`。断言要求 `torch.isfinite(out).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1469)

<a id="rule-389932e508130"></a> `test_cute_dsl_mla_decode_fp8_alibi`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1400)

<a id="rule-c796fd10d8453"></a> `test_cute_dsl_mla_decode_fp8_alibi`。测试把 `'num_heads'` 轮换为 `[128, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1403)

<a id="rule-f4604f154031b"></a> `test_cute_dsl_mla_decode_fp8_alibi`。测试把 `'page_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1402)

<a id="rule-f9dc177c19498"></a> `test_cute_dsl_mla_decode_fp8_alibi`。测试把 `'seq_len_k'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1401)

<a id="rule-50017382eb984"></a> `test_cute_dsl_mla_decode_fp8_attention_sink`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1548)

<a id="rule-84e9f9affd690"></a> `test_cute_dsl_mla_decode_fp8_attention_sink`。测试把 `'page_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1550)

<a id="rule-cad4bbfa2a7af"></a> `test_cute_dsl_mla_decode_fp8_attention_sink`。测试把 `'seq_len_k'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1549)

<a id="rule-f78fe9d4b0f9b"></a> `test_cute_dsl_mla_decode_fp8_soft_capping`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1475)

<a id="rule-79f8659cb7bb1"></a> `test_cute_dsl_mla_decode_fp8_soft_capping`。测试把 `'page_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1477)

<a id="rule-c6c4e51b01ad2"></a> `test_cute_dsl_mla_decode_fp8_soft_capping`。测试把 `'seq_len_k'` 轮换为 `[128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1476)

<a id="rule-4dc5be3673d4d"></a> `test_cute_dsl_mla_decode_rpe`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1282)

<a id="rule-d9080b6583c1b"></a> `test_cute_dsl_mla_decode_rpe`。测试把 `'page_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1284)

<a id="rule-c1d1a65d38aa6"></a> `test_cute_dsl_mla_decode_rpe`。测试把 `'seq_len_k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1283)

<a id="rule-b47b0cc20321f"></a> `test_cute_dsl_mla_decode_soft_capping`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L963)

<a id="rule-b260095701e2b"></a> `test_cute_dsl_mla_decode_soft_capping`。测试把 `'page_size'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L965)

<a id="rule-371451816fe3b"></a> `test_cute_dsl_mla_decode_soft_capping`。测试把 `'seq_len_k'` 轮换为 `[256, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L964)

<a id="rule-1feada677c346"></a> `test_cute_dsl_mla_decode_soft_capping_small_cap`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1622)

<a id="rule-b982c9d6aa181"></a> `test_cute_dsl_mla_decode_soft_capping_small_cap`。测试把 `'page_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1624)

<a id="rule-7708d5707523e"></a> `test_cute_dsl_mla_decode_soft_capping_small_cap`。测试把 `'seq_len_k'` 轮换为 `[200]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1623)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
