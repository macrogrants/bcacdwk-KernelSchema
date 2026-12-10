# PORTABLE · 输入与测试条件（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b18576f997ffd"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `call_tracker['getsource']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L159)

<a id="rule-bd970c2deed24"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `call_tracker['sha256']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L160)

<a id="rule-955766bebc6bc"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `call_tracker['sha256']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L160)

<a id="rule-6fc1b737b2a79"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `result` 等于 `'wrapped-fast-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L161)

<a id="rule-d1a58efe7b8eb"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `result` 等于 `'wrapped-fast-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L161)

<a id="rule-b46eb025c8927"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `call_tracker['getsource']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L121)

<a id="rule-4c373daa2216a"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `call_tracker['getsource']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L121)

<a id="rule-67c1fdfba1501"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `call_tracker['sha256']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L122)

<a id="rule-5200862d6ed8e"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `call_tracker['sha256']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L122)

<a id="rule-5ffae6ed61a25"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `result` 等于 `'fast-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L123)

<a id="rule-7c07b9771f64d"></a> `TestHashCallable.test_fast_path_skips_expensive_hashing`。断言要求 `result` 等于 `'fast-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L123)

<a id="rule-06cb4786efbda"></a> `TestHashCallable.test_prefers_wrapper_cute_hash_over_wrapped`。断言要求 `result` 等于 `'wrapper-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L54)

<a id="rule-72c0e4f4816cb"></a> `TestHashCallable.test_prefers_wrapper_cute_hash_over_wrapped`。断言要求 `result` 等于 `'wrapper-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L54)

<a id="rule-41d229213937f"></a> `TestHashCallable.test_returns_cute_hash_from_wrapped_function`。断言要求 `result` 等于 `'inner-hash-456'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L37)

<a id="rule-13a620193584e"></a> `TestHashCallable.test_returns_cute_hash_from_wrapped_function`。断言要求 `result` 等于 `'inner-hash-456'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L37)

<a id="rule-1d5ac9ab1a241"></a> `TestHashCallable.test_returns_cute_hash_when_set_on_function`。断言要求 `result` 等于 `'precomputed-hash-123'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L21)

<a id="rule-15e77e7c141ce"></a> `TestHashCallable.test_returns_cute_hash_when_set_on_function`。断言要求 `result` 等于 `'precomputed-hash-123'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L21)

<a id="rule-82fbd040a4e8e"></a> `TestHashCallable.test_same_function_produces_same_hash`。断言要求 `hash1` 等于 `hash2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L75)

<a id="rule-6af7198b0367c"></a> `TestHashCallable.test_same_function_produces_same_hash`。断言要求 `hash1` 等于 `hash2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L75)

<a id="rule-d644266443a05"></a> `TestHashCallable.test_vec_size_affects_hash`。断言要求 `base_hash` 不等于 `vec16_hash`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L173)

<a id="rule-0d51678c69ec6"></a> `TestHashCallable.test_vec_size_affects_hash`。断言要求 `vec16_hash` 不等于 `vec32_hash`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L174)

<a id="rule-bfb679e4ed88e"></a> `TestHashCallableIntegration.test_repeated_calls_use_cached_hash`。断言要求 `call_count[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L211)

<a id="rule-50a1f15884664"></a> `TestHashCallableIntegration.test_repeated_calls_use_cached_hash`。断言要求 `call_count[0]` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L224)

<a id="rule-3c17fbbaf63bc"></a> `TestHashCallableIntegration.test_repeated_calls_use_cached_hash`。断言要求 `hash1` 等于 `hash2` 等于 `hash3` 等于 `'inductor-generated-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L212)

<a id="rule-1f545199d825a"></a> `TestHashCallableIntegration.test_repeated_calls_use_cached_hash`。断言要求 `hash1` 等于 `hash2` 等于 `hash3` 等于 `'inductor-generated-hash'`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L225)

<a id="rule-e1f46521b20c9"></a> `TestInputsHelperContract.test_hook_is_deterministic_across_helper_instances`。断言要求 `torch.equal(out_a[2], out_b[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L553)

<a id="rule-0c1b4ad2f9ac5"></a> `TestInputsHelperContract.test_hook_replaces_input_2_and_passes_through_rest`。断言要求 `len(output)` 等于 `12`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L505)

<a id="rule-30d0c4abb0958"></a> `TestInputsHelperContract.test_hook_replaces_input_2_and_passes_through_rest`。断言要求 `output[2].dtype` 等于 `original_tse.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L516)

<a id="rule-bd3ae265dbc05"></a> `TestInputsHelperContract.test_hook_replaces_input_2_and_passes_through_rest`。断言要求 `output[2].shape` 等于 `original_tse.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L513)

<a id="rule-ade2c06f8e3dc"></a> `TestInputsHelperContract.test_hook_replaces_input_2_and_passes_through_rest`。断言要求 `output[2]` 对象不同于 `original_tse`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L508)

<a id="rule-bef9ac34793ad"></a> `TestInputsHelperContract.test_hook_replaces_input_2_and_passes_through_rest`。断言要求 `output[i]` 对象是 `inputs[i]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L523)

<a id="rule-45fbe322e08ad"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L820)

<a id="rule-04cbbf846518f"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L857)

<a id="rule-a977118d03ace"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L822)

<a id="rule-7610c3e55e5cc"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L859)

<a id="rule-03c94c0943882"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L821)

<a id="rule-f5bff04bc0a0b"></a> `TestLargeHiddenSize.test_large_hidden_mxfp4`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L858)

<a id="rule-2b54194ac9f4f"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L765)

<a id="rule-b91400c7511e9"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L799)

<a id="rule-5ba49c330e751"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L767)

<a id="rule-e1656ace24bfb"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L801)

<a id="rule-68f4cd04436b8"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L766)

<a id="rule-f5eb2b2073595"></a> `TestLargeHiddenSize.test_large_hidden_nvfp4`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L800)

<a id="rule-3f2d4e0dee885"></a> `TestMoeOutputMemsetInplace.test_cuda_graph_capture`。断言要求 `(x == 0).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2201)

<a id="rule-154a6161ee82a"></a> `TestMoeOutputMemsetInplace.test_zeros_buffer`。断言要求 `(x == 0).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2150)

<a id="rule-899f17c6be214"></a> `TestMoeOutputMemsetInplace.test_zeros_buffer`。断言要求 以下条件不成立（`(x == 0).all()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2139)

<a id="rule-d4545c72ca4f2"></a> `TestMoeOutputMemsetInplace.test_zeros_buffer`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2128)

<a id="rule-179f366f5cfc7"></a> `TestMoeOutputMemsetInplace.test_zeros_buffer`。测试把 `'shape'` 轮换为 `[(1, 7168), (64, 1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2129)

<a id="rule-15db1a500f28a"></a> `TestMoeOutputMemsetInplaceContract.test_passes_current_torch_stream_ptr_to_binding`。断言要求 `captured['hidden_size']` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2262)

<a id="rule-5081c11f5012e"></a> `TestMoeOutputMemsetInplaceContract.test_passes_current_torch_stream_ptr_to_binding`。断言要求 `captured['num_tokens']` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2261)

<a id="rule-7dea978887962"></a> `TestMoeOutputMemsetInplaceContract.test_passes_current_torch_stream_ptr_to_binding`。断言要求 `captured['ptr']` 等于 `x.data_ptr()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2258)

<a id="rule-c0eb923d35cac"></a> `TestMoeOutputMemsetInplaceContract.test_passes_current_torch_stream_ptr_to_binding`。断言要求 `captured['stream_ptr']` 等于 `SENTINEL_STREAM_PTR`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L2263)

<a id="rule-de4d75d8019f8"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 `nonzero_fraction` 至少为 `min_expected_nonzero`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1939)

<a id="rule-e75e647386f9a"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1973)

<a id="rule-7817f21b28fe1"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1911)

<a id="rule-399a1204f4a23"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1920)

<a id="rule-7cd6bb7606967"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1912)

<a id="rule-c1453b264967e"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。断言要求 （`moe_sort_buffers`） 且 （`len(moe_sort_buffers)` 大于 `0`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1875)

<a id="rule-bece346b5d448"></a> `TestMoeSortBufferInitPoisoned.test_wrapper_with_poisoned_moe_sort_buffers`。测试把 `'ep_size,num_tokens'` 轮换为 `[(1, 256), (8, 256), (16, 256), (32, 256), (8, 1280)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1805)

<a id="rule-d0c04adac2bc1"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_3d_input`。测试把 `'batch_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1820)

<a id="rule-425d594a4ea90"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_3d_input`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1823)

<a id="rule-c457bba542dda"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_3d_input`。测试把 `'hidden_size'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1822)

<a id="rule-63418c0686ab8"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_3d_input`。测试把 `'seq_len'` 轮换为 `[16, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1821)

<a id="rule-b6efd04b94163"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_consistency`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1781)

<a id="rule-8d9757133816d"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_consistency`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1783)

<a id="rule-b4edfb03b4594"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_consistency`。测试把 `'hidden_size'` 轮换为 `[512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1782)

<a id="rule-02de5fa94a0a9"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_large_hidden`。测试把 `'batch_size'` 轮换为 `[1, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2034)

<a id="rule-4a6ebe09d1228"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_large_hidden`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2036)

<a id="rule-7c156568239be"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_large_hidden`。测试把 `'hidden_size'` 轮换为 `[16384, 32768]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2035)

<a id="rule-5d182ba88eacd"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_residual_inplace`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2111)

<a id="rule-76c0d211062aa"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_residual_inplace`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L2112)

<a id="rule-e016fbcf571ef"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_global_scale`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1878)

<a id="rule-06041981bf2a4"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_global_scale`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1880)

<a id="rule-d0ff035be7fe2"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_global_scale`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1879)

<a id="rule-a27c539a3856d"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_preallocated_tensors`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1935)

<a id="rule-326722b1526a2"></a> `TestOutputBothSFLayouts.test_both_sf_layouts_with_preallocated_tensors`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1936)

<a id="rule-a61b40f0c88c4"></a> `TestOutputBothSFLayouts.test_mxfp4_both_sf_layouts_basic`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1707)

<a id="rule-d85c00c3c4690"></a> `TestOutputBothSFLayouts.test_mxfp4_both_sf_layouts_basic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1709)

<a id="rule-b9bf443703aad"></a> `TestOutputBothSFLayouts.test_mxfp4_both_sf_layouts_basic`。测试把 `'hidden_size'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1708)

<a id="rule-bda391fd0dccf"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。测试把 `'batch_size'` 轮换为 `[1, 16, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1626)

<a id="rule-00fbda568868b"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1628)

<a id="rule-960a5a587364c"></a> `TestOutputBothSFLayouts.test_nvfp4_both_sf_layouts_basic`。测试把 `'hidden_size'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1627)

<a id="rule-be87a2d87e7a4"></a> `TestRMSNormFP4QuantCuteDSL.test_large_batch`。测试把 `'batch_size,hidden_size'` 轮换为 `[(512, 4096), (1024, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L331)

<a id="rule-47b5eebb524ca"></a> `TestRMSNormFP4QuantCuteDSL.test_large_batch`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L338)

<a id="rule-dacf2df75ebc7"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_2d`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 32, 7, 13, 33, 100, 128, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L193)

<a id="rule-4f95715d92009"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_2d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L199)

<a id="rule-cfc3a7612b340"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_2d`。测试把 `'eps'` 轮换为 `[1e-05, 1e-06]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L200)

<a id="rule-bd924113a7d49"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_2d`。测试把 `'hidden_size'` 轮换为 `[64, 128, 256, 512, 1024, 1536, 2048, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L196)

<a id="rule-1583505bef880"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_3d`。测试把 `'batch_size'` 轮换为 `[1, 4, 3, 7, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L261)

<a id="rule-1d71418261c0e"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_3d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L264)

<a id="rule-e53ea32bd6431"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_3d`。测试把 `'hidden_size'` 轮换为 `[128, 256, 1536, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L263)

<a id="rule-4fa4bba5233ca"></a> `TestRMSNormFP4QuantCuteDSL.test_rmsnorm_fp4quant_3d`。测试把 `'seq_len'` 轮换为 `[16, 64, 128, 37, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L262)

<a id="rule-eba9a74f9aa62"></a> `TestRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 7, 25, 128, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L393)

<a id="rule-dba7fbfdd0815"></a> `TestRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L395)

<a id="rule-4e70d262e1d59"></a> `TestRMSNormFP4QuantMXFP4.test_mxfp4_basic`。测试把 `'hidden_size'` 轮换为 `[128, 256, 512, 1536, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L394)

<a id="rule-02eb65b8439bb"></a> `TestResidualInPlaceUpdate.test_residual_inplace_swizzled_layout`。测试把 `'batch_size'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1545)

<a id="rule-b102c2360977e"></a> `TestResidualInPlaceUpdate.test_residual_inplace_swizzled_layout`。测试把 `'hidden_size'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1546)

<a id="rule-2e0bdbc65b405"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_2d`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1320)

<a id="rule-7fbff4a97b52d"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_2d`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1322)

<a id="rule-6397e1124915c"></a> `TestResidualInPlaceUpdate.test_residual_inplace_update_2d`。测试把 `'hidden_size'` 轮换为 `[256, 512, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1321)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
