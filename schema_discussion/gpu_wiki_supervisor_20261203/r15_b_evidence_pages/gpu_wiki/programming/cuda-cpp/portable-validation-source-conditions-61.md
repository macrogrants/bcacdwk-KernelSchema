# PORTABLE · 输入与测试条件（61）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-76dab386864b1"></a> `test_batch_decode_tensor_cores_with_fast_plan`。断言要求 `torch.equal(lse_tensor_cores[:invariant_bs], lse_tensor_cores_invariant)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L476)

<a id="rule-c5bec41660e80"></a> `test_batch_decode_tensor_cores_with_fast_plan`。断言要求 `torch.equal(o_tensor_cores[:invariant_bs], o_tensor_cores_invariant)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L475)

<a id="rule-7d29b61c8bcf9"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'batch_size'` 轮换为 `[5, 12]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L341)

<a id="rule-efe2a668ce20b"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'disable_split_kv'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L345)

<a id="rule-b52f79f144f67"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'fixed_split_size'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L344)

<a id="rule-fb0edbc60b747"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L348)

<a id="rule-83f4b697c0830"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L349)

<a id="rule-a39e79a8726f6"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'invariant_bs'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L342)

<a id="rule-646d02fb591a6"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L350)

<a id="rule-95e436055b708"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'kv_len'` 轮换为 `[4096, 8192, 5000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L343)

<a id="rule-2c458688520b8"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L347)

<a id="rule-be18aee78fa91"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L346)

<a id="rule-2d4e0375dd979"></a> `test_batch_decode_tensor_cores_with_fast_plan`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L351)

<a id="rule-7e5f34d8ea480"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L73)

<a id="rule-a1ab33cf32863"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L85)

<a id="rule-dc338236414fe"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L78)

<a id="rule-c196b1d51241f"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'kv_dtype'` 轮换为 `[torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L84)

<a id="rule-eb5c7617846bc"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L79)

<a id="rule-d5ca4b1c533d2"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L74)

<a id="rule-8cd4fc229c1e1"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L81)

<a id="rule-e63493600c68e"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L76)

<a id="rule-a68445d1089c5"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L77)

<a id="rule-145049e80874b"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L75)

<a id="rule-b0a142d5bdfb8"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L80)

<a id="rule-6ca61157635d4"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'q_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L83)

<a id="rule-bcfc3ca61fb38"></a> `test_batch_decode_with_paged_kv_cache`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L82)

<a id="rule-7a23374e33d7d"></a> `test_batch_decode_with_paged_kv_cache`。分支 `not contiguous_kv`。断言要求 `kv_data.stride(-4)` 不等于 `kv_data.shape[-3] * kv_data.shape[-2] * kv_data.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L120)

<a id="rule-ac28a91416fb5"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L695)

<a id="rule-be4257f3e81d9"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L700)

<a id="rule-da01be5a38975"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L696)

<a id="rule-4e9d5b576b158"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L698)

<a id="rule-0ae4d4480b0b1"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L699)

<a id="rule-c29d867b9c87a"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L697)

<a id="rule-fabbce7fcd277"></a> `test_batch_decode_with_paged_kv_cache_nvfp4`。测试把 `'q_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L701)

<a id="rule-a821fa23f62ab"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L211)

<a id="rule-d9572fb123182"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L223)

<a id="rule-43f06eedcc645"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L216)

<a id="rule-bfd859a8152f7"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'kv_dtype'` 轮换为 `[torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L222)

<a id="rule-56aff0b5ab4d8"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L217)

<a id="rule-21ae00b43827a"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L212)

<a id="rule-95d3c4ce2e8d2"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L219)

<a id="rule-1ef0e83bea005"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L214)

<a id="rule-76355ecbc01f4"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L215)

<a id="rule-65ce576936df9"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L213)

<a id="rule-697eb1fa2a26a"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L218)

<a id="rule-05814da2d4afb"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'q_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L221)

<a id="rule-1f6f750732694"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L220)

<a id="rule-0df7273067114"></a> `test_batch_decode_with_paged_kv_cache_with_fast_plan`。分支 `not contiguous_kv`。断言要求 `kv_data.stride(-4)` 不等于 `kv_data.shape[-3] * kv_data.shape[-2] * kv_data.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L267)

<a id="rule-3f29a86eb1163"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L207)

<a id="rule-0f1c0b532cc86"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L214)

<a id="rule-13db4050dcc6b"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L212)

<a id="rule-4b971e7e776c7"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L213)

<a id="rule-b2e112d1d133a"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L208)

<a id="rule-f0e1f78fd27cc"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L210)

<a id="rule-b6b656868edcf"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L211)

<a id="rule-44b145537872c"></a> `test_batch_decode_with_prefill_with_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L209)

<a id="rule-de63f7ce83259"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L370)

<a id="rule-dc03e4f058c52"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L382)

<a id="rule-a22ec70608f9f"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L375)

<a id="rule-d355aa6967b48"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'kv_dtype'` 轮换为 `[torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L381)

<a id="rule-8f7cbfcdc5f6f"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L376)

<a id="rule-be912755b36b2"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L371)

<a id="rule-41fd608d6b495"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L378)

<a id="rule-2b717825d96a2"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L373)

<a id="rule-7bf444c284876"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L374)

<a id="rule-b3f3ae553b4e0"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L372)

<a id="rule-1d0ed2dd5a012"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L377)

<a id="rule-0dfc5686d7fa2"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'q_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L380)

<a id="rule-111f30126d59a"></a> `test_batch_decode_with_tuple_paged_kv_cache`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L379)

<a id="rule-c274182acbdb5"></a> `test_batch_decode_with_tuple_paged_kv_cache`。分支 `not contiguous_kv`。断言要求 `kv_data[i].stride(-4)` 不等于 `kv_data[i].shape[-3] * kv_data[i].shape[-2] * kv_data[i].shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L420)

<a id="rule-1bc1a3d0edea2"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L479)

<a id="rule-d38061995f742"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L483)

<a id="rule-d804556c03bf4"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L484)

<a id="rule-e410ce6d48afb"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L485)

<a id="rule-4e7b90c3e3ecc"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'kv_len'` 轮换为 `[54, 97, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L480)

<a id="rule-d7bd68a441a2c"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L482)

<a id="rule-adfe8a3705194"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L481)

<a id="rule-bc73322c435bf"></a> `test_batch_fast_decode_tensor_cores_cuda_graph`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_tensor_cores_decode.py#L486)

<a id="rule-32206293e8e7f"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。断言要求 `max_diff` 小于 `0.015`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L921)

<a id="rule-963d2f61c2d7c"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。断言要求 `o_bf16.shape` 等于 `o_fp8.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L911)

<a id="rule-e76268729f2c0"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'batch_size'` 轮换为 `[1, 4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L809)

<a id="rule-46c8b1c958695"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L814)

<a id="rule-430e9eeab3c5c"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'kv_len'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L810)

<a id="rule-ca25e60c8fbdb"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'num_heads'` 轮换为 `[16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L813)

<a id="rule-601e8e3cb2fdd"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'page_size'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L812)

<a id="rule-a4538b32fd31c"></a> `test_batch_mla_fp8_kv_matches_bf16_reference`。测试把 `'qo_len'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L811)

<a id="rule-c902b6f345071"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。断言要求 `diff.max().item()` 小于 `0.05`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1042)

<a id="rule-f5137ad6df2ea"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。测试把 `'ckv_magnitude'` 轮换为 `[0.01, 0.1, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L927)

<a id="rule-b693487eb627d"></a> `test_batch_mla_fp8_kv_scale_sensitivity`。测试把 `'kpe_magnitude'` 轮换为 `[0.01, 0.1, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L928)

<a id="rule-37efb6f461e76"></a> `test_batch_mla_fp8_kv_zero_kv_gives_zero_output`。断言要求 `o.abs().max().item()` 等于 `0.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L1122)

<a id="rule-d9accb92771a6"></a> `test_batch_mla_oob_kv_nan`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L422)

<a id="rule-116fc99d0d848"></a> `test_batch_mla_oob_kv_nan`。测试把 `'batch_size'` 轮换为 `[1, 2, 3, 4, 5, 6, 7, 157]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L416)

<a id="rule-6abb2dfba5dfe"></a> `test_batch_mla_oob_kv_nan`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L420)

<a id="rule-ebd5c6919013c"></a> `test_batch_mla_oob_kv_nan`。测试把 `'dtype'` 轮换为 `[torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L423)

<a id="rule-8a7f1f06fbe56"></a> `test_batch_mla_oob_kv_nan`。测试把 `'kv_len'` 轮换为 `[17, 33, 75, 197]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L417)

<a id="rule-b1babcc57752c"></a> `test_batch_mla_oob_kv_nan`。测试把 `'num_heads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L419)

<a id="rule-f820129858a44"></a> `test_batch_mla_oob_kv_nan`。测试把 `'page_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L421)

<a id="rule-7ad2669217626"></a> `test_batch_mla_oob_kv_nan`。测试把 `'qo_len'` 轮换为 `[3, 7, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L418)

<a id="rule-6ade5334c2f48"></a> `test_batch_mla_page_attention`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L504)

<a id="rule-3a3969da0ef94"></a> `test_batch_mla_page_attention`。测试把 `'batch_size'` 轮换为 `[1, 3, 5, 7, 157]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L498)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
