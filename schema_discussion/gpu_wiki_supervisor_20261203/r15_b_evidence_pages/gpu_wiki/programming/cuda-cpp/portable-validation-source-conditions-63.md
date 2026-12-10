# PORTABLE · 输入与测试条件（63）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-7b917dce59817"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'page_size'` 轮换为 `[1, 5, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L827)

<a id="rule-6b9e590732030"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'pos_encoding_mode'` 轮换为 `['ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L833)

<a id="rule-b0fc724166eb4"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L835)

<a id="rule-84d8395a5ecbd"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1030)

<a id="rule-c34ee8073b816"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1037)

<a id="rule-68411ef677400"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1036)

<a id="rule-5cc50acb77f6a"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'kv_len'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1031)

<a id="rule-dd37fe94a10f7"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'num_kv_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1034)

<a id="rule-91861740a5ada"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'num_qo_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1035)

<a id="rule-d7627547bf54f"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'page_size'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1033)

<a id="rule-b02e2a4e7ca0c"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'q_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1038)

<a id="rule-5a0ed015f247d"></a> `test_batch_prefill_with_paged_kv_cache_nvfp4`。测试把 `'qo_len'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1032)

<a id="rule-e88cffdb493c3"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L196)

<a id="rule-be127d674d25f"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L639)

<a id="rule-7dbd7f44133d8"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L191)

<a id="rule-bd94e9997c70b"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L645)

<a id="rule-535d260967863"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L195)

<a id="rule-350a47c31567b"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'dtype'` 轮换为 `[torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L197)

<a id="rule-4d5a6564f463e"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L644)

<a id="rule-ad9ee79d934c8"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L640)

<a id="rule-547a5b1420465"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'kv_len'` 轮换为 `[544, 977]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L192)

<a id="rule-0ae7422683be8"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L647)

<a id="rule-65e51b0804004"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'num_heads'` 轮换为 `[4, 32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L194)

<a id="rule-1e849c3f003c9"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L642)

<a id="rule-f711f3e429b3f"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L643)

<a id="rule-f1c7ed84326a2"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L646)

<a id="rule-a97aef39cb6fb"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'qo_len'` 轮换为 `[37, 17, 127, 577]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L641)

<a id="rule-b9e5cdc613902"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'qo_len'` 轮换为 `[377, 177]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L193)

<a id="rule-d26254eea0ed1"></a> `test_batch_prefill_with_ragged_kv_cache`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L648)

<a id="rule-d09e4c872c3e2"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L725)

<a id="rule-a0fc5787c6de8"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L730)

<a id="rule-e15847ddea87a"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L726)

<a id="rule-e5de8ee07a48d"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L732)

<a id="rule-b86d297977b2e"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L728)

<a id="rule-054d23da209ac"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L729)

<a id="rule-89bf9bbe2b812"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA', 'ALIBI']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L731)

<a id="rule-696ee3d503683"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'qo_len'` 轮换为 `[37, 17, 127, 577]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L727)

<a id="rule-b2ff2d07980f1"></a> `test_batch_prefill_with_ragged_kv_cache_custom_mask`。测试把 `'return_lse'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L733)

<a id="rule-b556c28c83c8d"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L129)

<a id="rule-9c415231694e1"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L135)

<a id="rule-55cb2c1613958"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L136)

<a id="rule-2e0d731c94e74"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L134)

<a id="rule-ddd9a41134c70"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'kv_len'` 轮换为 `[54, 97]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L131)

<a id="rule-5e66590bd9a4b"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L132)

<a id="rule-0389f3c8fd5e7"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L133)

<a id="rule-5c45b18b492c4"></a> `test_batch_prefill_with_ragged_kv_cache_fp8`。测试把 `'qo_len'` 轮换为 `[7, 53]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L130)

<a id="rule-5417e11750826"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1168)

<a id="rule-5f01baab3cc7f"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1174)

<a id="rule-2bd758b9a9d59"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1173)

<a id="rule-c09633edbf2df"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'kv_len'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1169)

<a id="rule-9aeaa5fc5c4e9"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'num_kv_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1171)

<a id="rule-9471407e5b61f"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'num_qo_heads'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1172)

<a id="rule-1ca1e0e5dba04"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'q_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1175)

<a id="rule-a635f68e3b829"></a> `test_batch_prefill_with_ragged_kv_cache_nvfp4`。测试把 `'qo_len'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L1170)

<a id="rule-ebad90d0ec543"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L291)

<a id="rule-b8ed6d8c15c06"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L298)

<a id="rule-a4e5786947e22"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L304)

<a id="rule-b91776be4fbde"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L297)

<a id="rule-5a5432eb229b9"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L299)

<a id="rule-3109fb7eae275"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L292)

<a id="rule-d704b62c696d8"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L302)

<a id="rule-c599c534a4855"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L295)

<a id="rule-b8e1f18f143bf"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L296)

<a id="rule-4d2385e93e24e"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 5, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L294)

<a id="rule-98ee3d1e68bec"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L300)

<a id="rule-8b1870a6cfb01"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'qo_len'` 轮换为 `[37, 17, 127, 577]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L293)

<a id="rule-d8d98856c24c2"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L303)

<a id="rule-06b0a0feb63a9"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。测试把 `'use_cuda_graph'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L301)

<a id="rule-e16b4543bf67d"></a> `test_batch_prefill_with_tuple_paged_kv_cache`。分支 `not contiguous_kv`。断言要求 `kv_data[i].stride(-4)` 不等于 `kv_data[i].shape[-3] * kv_data[i].shape[-2] * kv_data[i].shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L356)

<a id="rule-1a0dcbeac2642"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'batch_size'` 轮换为 `[1, 19, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L79)

<a id="rule-8cd72f52182b3"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L84)

<a id="rule-a96a3f0dc894c"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L83)

<a id="rule-5a0c76975b697"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L81)

<a id="rule-8bedc32e501c7"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L82)

<a id="rule-a0c7c82290c34"></a> `test_batch_ragged_prefill_packed_input`。测试把 `'seq_len'` 轮换为 `[1, 7, 127, 257]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L80)

<a id="rule-3504372c09b04"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'backend'` 轮换为 `['fa2', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L357)

<a id="rule-a92d20e1196dc"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L350)

<a id="rule-b21fa6a461bdf"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L356)

<a id="rule-0e81fca286f37"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'kv_len'` 轮换为 `[54, 397]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L351)

<a id="rule-66a62f125d71b"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L354)

<a id="rule-b8831e80c00bf"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L355)

<a id="rule-c1d9138f21790"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'qo_len'` 轮换为 `[37, 47]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L352)

<a id="rule-f2002d81ca5b9"></a> `test_batch_ragged_prefill_sliding_window`。测试把 `'window_left'` 轮换为 `[13, 33]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L353)

<a id="rule-812b78a781a92"></a> `test_bert_dense_seq_output`。测试把 `'has_key_padding_mask'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L203)

<a id="rule-c7f0f0a278e43"></a> `test_bert_dense_seq_output`。测试把 `'last_layer_subset'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L201)

<a id="rule-ac733c34a2ef0"></a> `test_bert_dense_seq_output`。测试把 `'model_name'` 轮换为 `['bert-base-uncased', 'bert-large-uncased']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L205)

<a id="rule-497efe316ea9c"></a> `test_bert_non_optimized`。测试把 `'model_name'` 轮换为 `['bert-base-uncased']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L52)

<a id="rule-a0f90a5ff4855"></a> `test_bert_optimized`。测试把 `'model_name'` 轮换为 `['bert-base-uncased', 'bert-large-uncased']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L98)

<a id="rule-4554c32902da1"></a> `test_bert_state_dict`。测试把 `'model_name'` 轮换为 `['bert-base-uncased', 'bert-large-uncased']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bert.py#L21)

<a id="rule-891e9e55448af"></a> `test_bf16_long_seq_regression_across_algorithms`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1530)

<a id="rule-0ac26b9b7845b"></a> `test_bf16_long_seq_transform_regression_filtered`。测试把 `'transform_mode'` 轮换为 `['page_table', 'ragged']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1793)

<a id="rule-bb6a5ac5b86bd"></a> `test_bf16_moe_all_supported_tile_n_inference_succeed`。测试把 `'top_k,num_experts'` 轮换为 `[(2, 8), (4, 16), (8, 128), (10, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L172)

<a id="rule-b544607abce5e"></a> `test_bf16_moe_all_supported_tile_n_inference_succeed`。测试把 `'tune_num_tokens,infer_num_tokens'` 轮换为 `[(256, 500)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L181)

<a id="rule-943663ea8e886"></a> `test_bf16_moe_invalid_tactic_raises_runtime_error`。测试把 `'invalid_tactic'` 轮换为 `[[4096, 0], [32, 10000000], [32]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_trtllm_fused_moe_autotuner_integration.py#L472)

<a id="rule-8719febc95854"></a> `test_bigcode_generation`。测试把 `'model_name'` 轮换为 `['bigcode/starcoderbase-1b', 'WizardLM/WizardCoder-1B-V1.0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bigcode.py#L87)

<a id="rule-3bd68f7b912ec"></a> `test_bigcode_optimized`。测试把 `'model_name'` 轮换为 `['bigcode/starcoderbase-1b', 'WizardLM/WizardCoder-1B-V1.0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bigcode.py#L27)

<a id="rule-53827b98b5ecc"></a> `test_bigcode_state_dict`。测试把 `'model_name'` 轮换为 `['bigcode/starcoderbase-1b', 'WizardLM/WizardCoder-1B-V1.0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_bigcode.py#L14)

<a id="rule-b9479ae6a1592"></a> `test_binary_search_with_duplicates`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_binary_search.py#L80)

<a id="rule-a73d518d4e6e9"></a> `test_binary_transform_well_known_plus`。测试把 `'dtype'` 轮换为 `[np.int32, np.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_transform.py#L288)

<a id="rule-637970b15ab9d"></a> `test_block_load`。测试把 `'T'` 轮换为 `[types.int8, types.int16, types.uint32, types.uint64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_block_load.py#L18)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
