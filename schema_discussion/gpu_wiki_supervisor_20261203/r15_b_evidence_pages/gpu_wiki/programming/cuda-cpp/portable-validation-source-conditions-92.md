# PORTABLE · 输入与测试条件（92）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-62f05a6a06647"></a> `test_single_decode_sliding_window`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L69)

<a id="rule-4332d4bd8f933"></a> `test_single_decode_sliding_window`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L70)

<a id="rule-7fa9b3d6f7e7c"></a> `test_single_decode_sliding_window`。测试把 `'seq_len'` 轮换为 `[1, 3, 19, 99, 199, 1177, 1999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L67)

<a id="rule-7db466ff85568"></a> `test_single_decode_sliding_window`。测试把 `'window_left'` 轮换为 `[3, 13, 23, 37, 43]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L68)

<a id="rule-5de449aeba65d"></a> `test_single_decode_tensor_cores`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L58)

<a id="rule-e2e0d9ebf392b"></a> `test_single_decode_tensor_cores`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L59)

<a id="rule-5bb8893a21737"></a> `test_single_decode_tensor_cores`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L60)

<a id="rule-83ccb1ba7e345"></a> `test_single_decode_tensor_cores`。测试把 `'kv_len'` 轮换为 `[54, 128, 999, 32789]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L56)

<a id="rule-4753c2f607bb8"></a> `test_single_decode_tensor_cores`。测试把 `'num_kv_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L57)

<a id="rule-6daaa0d09d397"></a> `test_single_decode_tensor_cores`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L61)

<a id="rule-349671a2598f1"></a> `test_single_decode_torch_compile_cuda_graph`。断言要求 （`result.returncode` 等于 `0`） 且 （`'PASS'` 属于 `result.stdout`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L966)

<a id="rule-1a1ffc4962087"></a> `test_single_prefill_alibi`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L79)

<a id="rule-a75de98ca3847"></a> `test_single_prefill_alibi`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L78)

<a id="rule-e74055de26870"></a> `test_single_prefill_alibi`。测试把 `'kv_len'` 轮换为 `[1, 17, 81, 987]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L76)

<a id="rule-130053cc08925"></a> `test_single_prefill_alibi`。测试把 `'num_heads'` 轮换为 `[4, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L77)

<a id="rule-208a59966eb9d"></a> `test_single_prefill_alibi`。测试把 `'q_len'` 轮换为 `[1, 17, 81, 987]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L75)

<a id="rule-d233230065b69"></a> `test_single_prefill_logits_soft_cap`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L89)

<a id="rule-262fee614f297"></a> `test_single_prefill_logits_soft_cap`。测试把 `'kv_len'` 轮换为 `[1, 17, 81, 987, 31111]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L87)

<a id="rule-1be71305a9867"></a> `test_single_prefill_logits_soft_cap`。测试把 `'num_heads'` 轮换为 `[4, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L88)

<a id="rule-5cc67aea192ca"></a> `test_single_prefill_logits_soft_cap`。测试把 `'q_len'` 轮换为 `[1, 17, 81, 987]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L86)

<a id="rule-dcdf4b2f514db"></a> `test_single_prefill_logits_soft_cap`。测试把 `'soft_cap'` 轮换为 `[1.0, 30.0, 50.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L90)

<a id="rule-7bc3cadf6c69e"></a> `test_single_prefill_packed_input`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L49)

<a id="rule-ff0c0dd2e6280"></a> `test_single_prefill_packed_input`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L48)

<a id="rule-6946ae69eaad6"></a> `test_single_prefill_packed_input`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L46)

<a id="rule-f7ad5a5ece7a1"></a> `test_single_prefill_packed_input`。测试把 `'num_qo_heads'` 轮换为 `[4, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L47)

<a id="rule-912562aac96b1"></a> `test_single_prefill_packed_input`。测试把 `'seq_len'` 轮换为 `[1, 7, 127, 999, 3579]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L45)

<a id="rule-a5ac6e622550c"></a> `test_single_prefill_sliding_window`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L215)

<a id="rule-55fc73170acf9"></a> `test_single_prefill_sliding_window`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L213)

<a id="rule-b7bde1f00ca36"></a> `test_single_prefill_sliding_window`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L214)

<a id="rule-74873335c17db"></a> `test_single_prefill_sliding_window`。测试把 `'seq_len'` 轮换为 `[99, 199, 1999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L211)

<a id="rule-a32bfb29d87ce"></a> `test_single_prefill_sliding_window`。测试把 `'window_left'` 轮换为 `[43, 233]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L212)

<a id="rule-e4cc6bf4dc9fc"></a> `test_single_prefill_torch_compile_cuda_graph`。断言要求 （`result.returncode` 等于 `0`） 且 （`'PASS'` 属于 `result.stdout`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1348)

<a id="rule-890dd7b7e480c"></a> `test_single_prefill_with_kv_cache`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L159)

<a id="rule-90b801d04ef01"></a> `test_single_prefill_with_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L158)

<a id="rule-14e7e9d88540f"></a> `test_single_prefill_with_kv_cache`。测试把 `'dtype'` 轮换为 `[torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L160)

<a id="rule-476a628ba0c0d"></a> `test_single_prefill_with_kv_cache`。测试把 `'kv_len'` 轮换为 `[5532, 7563]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L155)

<a id="rule-590411602dd69"></a> `test_single_prefill_with_kv_cache`。测试把 `'num_heads'` 轮换为 `[4, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L157)

<a id="rule-5bc1d5d428ab0"></a> `test_single_prefill_with_kv_cache`。测试把 `'qo_len'` 轮换为 `[1832, 3928]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L156)

<a id="rule-776db1e717554"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L112)

<a id="rule-729c880fc4171"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L111)

<a id="rule-9371cdcced5f3"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'kv_len'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L107)

<a id="rule-6ad4b323981bd"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'num_kv_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L109)

<a id="rule-2a7b2e6bdeaf6"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'num_qo_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L110)

<a id="rule-c5d517b3573e6"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'q_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L113)

<a id="rule-9d05ffc7039e8"></a> `test_single_prefill_with_kv_cache_nvfp4`。测试把 `'qo_len'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L108)

<a id="rule-46b73c42f7e13"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L63)

<a id="rule-94a5b1f18354d"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L62)

<a id="rule-c38e599bc14f9"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[501, 2042, 3771, 4932]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L58)

<a id="rule-1f6da5977e576"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L60)

<a id="rule-7a5bb2e1eda5c"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L61)

<a id="rule-00c31b3db096a"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L64)

<a id="rule-5f98cc657e488"></a> `test_sinqle_prefill_with_paged_kv_cache`。测试把 `'qo_len'` 轮换为 `[37, 127, 577, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_single_prefill.py#L59)

<a id="rule-8f9a14c3fc453"></a> `test_sm120_backend_cutovers_are_precision_specific`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=1024, num_topk=8, quant_mode='w4a16')` 等于 `'w4a16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L183)

<a id="rule-0f65d8f319a0a"></a> `test_sm120_backend_cutovers_are_precision_specific`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=16, num_topk=8, quant_mode='w4a16')` 等于 `'w4a16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L175)

<a id="rule-f5d4a99ece6d6"></a> `test_sm120_backend_cutovers_are_precision_specific`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=80, num_topk=8, activation_precision='fp4')` 等于 `'static'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L159)

<a id="rule-41d1d232b3c82"></a> `test_sm120_backend_cutovers_are_precision_specific`。断言要求 `moe_dispatch.select_sm120_moe_backend(num_tokens=81, num_topk=8, activation_precision='fp4')` 等于 `'dynamic'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L167)

<a id="rule-f9343c66e8d52"></a> `test_sm90_tma_non_aligned_seqlen_matches_sdpa`。测试把 `'enable_persist_dkdv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L194)

<a id="rule-bf8da422cbbe7"></a> `test_sm90_tma_persist_dkdv_causal_matches_sdpa`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L165)

<a id="rule-cf69e8cd6f858"></a> `test_sm90_tma_split_launch_matches_fused`。测试把 `'enable_persist_dkdv'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L263)

<a id="rule-9110d93e21839"></a> `test_sm90_tma_split_launch_matches_sdpa`。测试把 `('dtype', 'enable_persist_dkdv', 'causal', 'N')` 轮换为 `[(torch.float16, False, False, 129), (torch.bfloat16, True, True, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L223)

<a id="rule-a22159729ec2a"></a> `test_sm_constraint_gemm`。测试把 `'EPILOGUE_SUBTILE'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L30)

<a id="rule-17230ef2e2da5"></a> `test_sm_constraint_gemm`。测试把 `'K'` 轮换为 `[128, 512, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L23)

<a id="rule-0802e1e905827"></a> `test_sm_constraint_gemm`。测试把 `'M'` 轮换为 `[128, 512, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L21)

<a id="rule-f66eeec359ffc"></a> `test_sm_constraint_gemm`。测试把 `'N'` 轮换为 `[128, 512, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L22)

<a id="rule-43d397202de07"></a> `test_sm_constraint_gemm`。测试把 `'alpha'` 轮换为 `[0.5, 1.0, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L24)

<a id="rule-25583c8970f07"></a> `test_sm_constraint_gemm`。测试把 `'beta'` 轮换为 `[0.0, 0.5, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L25)

<a id="rule-323574ef8ade5"></a> `test_sm_constraint_gemm`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float16, torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L27)

<a id="rule-fc80e71917993"></a> `test_sm_constraint_gemm`。测试把 `'num_sms'` 轮换为 `[1, 16, 64, 128, 132, 133]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_sm_constraint_gemm.py#L26)

<a id="rule-8c75a2eaaa3e7"></a> `test_smem_roundtrip_complex64`。测试把 `'batch'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L173)

<a id="rule-87e34f3a3c4e1"></a> `test_softmax`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L35)

<a id="rule-ba7b0d1aa003a"></a> `test_softmax`。测试把 `'M'` 轮换为 `[1, 199]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L30)

<a id="rule-03cd731716375"></a> `test_softmax`。测试把 `'N'` 轮换为 `[192, 256, 760, 1024, 1128, 4096, 32768, 131072, 262144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L26)

<a id="rule-72380fc99a232"></a> `test_softmax`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L41)

<a id="rule-747642a0ed486"></a> `test_softmax`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L43)

<a id="rule-8dc18bc859a77"></a> `test_softmax`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L24)

<a id="rule-bdb252f94e722"></a> `test_softmax`。测试把 `'neg_inf_input'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L53)

<a id="rule-09556d4236a4e"></a> `test_softmax`。测试把 `'temperature'` 轮换为 `[1.0, 0.5, 0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L51)

<a id="rule-df7e8b307f04f"></a> `test_softmax`。测试把 `'temperature_arr'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L52)

<a id="rule-fe84117ecdb08"></a> `test_softmax`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L31)

<a id="rule-950498a59a0c0"></a> `test_softmax`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L42)

<a id="rule-a3cd63587304b"></a> `test_softmax_extreme_values`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L76)

<a id="rule-f746f2107959c"></a> `test_softmax_extreme_values`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L77)

<a id="rule-09864bfe9f96d"></a> `test_softmax_numerical_stability`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_softmax.py#L104)

<a id="rule-c65b2b81c71b5"></a> `test_softmax_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, vocab_size=128), dict(batch_size=3, vocab_size=257)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_softmax_reference_correctness.py#L12)

<a id="rule-d9d458196e002"></a> `test_spec_decode_gate_modes`。测试把 `'gate_mode'` 轮换为 `[pytest.param('precomputed', id='precomputed'), pytest.param('softplus', id='softplus'), pytest.param('lower_bound', id='lower_bound')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1135)

<a id="rule-3d10164df15e3"></a> `test_spec_decode_nat_gate_modes`。测试把 `'gate_mode'` 轮换为 `['precomputed', 'softplus', 'lower_bound']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1775)

<a id="rule-eed392a889811"></a> `test_spec_decode_nat_heterogeneous`。测试把 `'D'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1597)

<a id="rule-16e4daf42160e"></a> `test_spec_decode_padded_cuda_graph`。测试把 `'D'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L1233)

<a id="rule-29f67c6342766"></a> `test_split_device_green_ctx_by_sm_count_alignment`。测试把 `'device'` 轮换为 `['cuda:0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L167)

<a id="rule-ecc04e1e83210"></a> `test_split_device_green_ctx_by_sm_count_alignment`。测试把 `'sm_counts'` 轮换为 `[[1, 2, 3, 4], [7, 8, 9, 10], [15, 16, 17, 18]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L168)

<a id="rule-7c67052d06a0f"></a> `test_split_device_green_ctx_by_sm_count_creation`。测试把 `'device'` 轮换为 `['cuda:0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L80)

<a id="rule-973f662ba654c"></a> `test_split_device_green_ctx_by_sm_count_creation`。测试把 `'sm_counts'` 轮换为 `[[16, 16, 16], [8, 16, 24], [32], [8, 8, 8, 8]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L81)

<a id="rule-7661ca95e242b"></a> `test_split_device_green_ctx_by_sm_count_kernel_execution`。测试把 `'device'` 轮换为 `['cuda:0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L123)

<a id="rule-b5a53607ad193"></a> `test_split_device_green_ctx_by_sm_count_kernel_execution`。测试把 `'sm_counts'` 轮换为 `[[16, 16, 16], [8, 16, 24], [32]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L124)

<a id="rule-eb3bdbafa1b97"></a> `test_ss_mask0`。断言要求 `rel_active` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L294)

<a id="rule-c6dcd1556c423"></a> `test_ss_mask0`。断言要求 `zero_max` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L295)

<a id="rule-4c47f6c0a4ca1"></a> `test_ss_mask1`。断言要求 `rel_active` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L317)

<a id="rule-86313ea8a0b6f"></a> `test_ss_mask1`。断言要求 `zero_max` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L318)

<a id="rule-eb16c7240659f"></a> `test_ss_no_mask`。断言要求 `rel` 小于 `0.02`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L262)

<a id="rule-f0b01634d0ad0"></a> `test_static_config_flags_live_on_package_init`。断言要求 `name` 属于 `vars(quack.cache)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L80)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
