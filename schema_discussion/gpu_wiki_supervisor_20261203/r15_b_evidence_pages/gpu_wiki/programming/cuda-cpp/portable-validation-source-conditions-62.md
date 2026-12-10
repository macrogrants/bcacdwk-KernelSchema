# PORTABLE · 输入与测试条件（62）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a6f2baad87481"></a> `test_batch_mla_page_attention`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L502)

<a id="rule-75fae870b7ddb"></a> `test_batch_mla_page_attention`。测试把 `'dtype'` 轮换为 `[torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L506)

<a id="rule-d01403365b11c"></a> `test_batch_mla_page_attention`。测试把 `'kv_len'` 轮换为 `[0, 17, 33, 96, 97, 114, 514, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L499)

<a id="rule-f087654a24419"></a> `test_batch_mla_page_attention`。测试把 `'num_heads'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L501)

<a id="rule-250a0476447c5"></a> `test_batch_mla_page_attention`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L503)

<a id="rule-89a06e0b19d2e"></a> `test_batch_mla_page_attention`。测试把 `'qo_len'` 轮换为 `[1, 3, 5, 7, 9, 11, 13, 15, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L500)

<a id="rule-6d3c72e7ccb39"></a> `test_batch_mla_page_attention`。测试把 `'use_cuda_graph'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L505)

<a id="rule-b2099c4722873"></a> `test_batch_mla_varlen_page_attention`。测试把 `'backend'` 轮换为 `['fa2', 'fa3']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L288)

<a id="rule-45d20c2a4769b"></a> `test_batch_mla_varlen_page_attention`。测试把 `'batch_size'` 轮换为 `[1, 3, 5, 7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L280)

<a id="rule-cbd1f6c1047b8"></a> `test_batch_mla_varlen_page_attention`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L286)

<a id="rule-5757b03e2ed8c"></a> `test_batch_mla_varlen_page_attention`。测试把 `'dtype'` 轮换为 `[torch.half]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L289)

<a id="rule-1265a1ba127f0"></a> `test_batch_mla_varlen_page_attention`。测试把 `'kv_len_0'` 轮换为 `[0, 1, 3, 11]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L281)

<a id="rule-bcdc6590002c0"></a> `test_batch_mla_varlen_page_attention`。测试把 `'kv_len_1'` 轮换为 `[17, 33, 79, 114]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L282)

<a id="rule-b401a7fbf325c"></a> `test_batch_mla_varlen_page_attention`。测试把 `'kv_len_2'` 轮换为 `[514, 2743, 8736]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L283)

<a id="rule-367ddabec1240"></a> `test_batch_mla_varlen_page_attention`。测试把 `'num_heads'` 轮换为 `[16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L285)

<a id="rule-3efeeef91c7d7"></a> `test_batch_mla_varlen_page_attention`。测试把 `'page_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L287)

<a id="rule-fbf166bbb70ec"></a> `test_batch_mla_varlen_page_attention`。测试把 `'qo_len'` 轮换为 `[1, 3, 5, 7, 9, 11, 13, 15, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_deepseek_mla.py#L284)

<a id="rule-37653d0764805"></a> `test_batch_paged_decode_packed_input`。测试把 `'batch_size'` 轮换为 `[1, 19, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L40)

<a id="rule-eaa75748a7158"></a> `test_batch_paged_decode_packed_input`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L45)

<a id="rule-5bdaff1e1a3c7"></a> `test_batch_paged_decode_packed_input`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L43)

<a id="rule-54fef03e54485"></a> `test_batch_paged_decode_packed_input`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L44)

<a id="rule-87eb587aa7366"></a> `test_batch_paged_decode_packed_input`。测试把 `'page_size'` 轮换为 `[1, 5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L41)

<a id="rule-7b74d32159c27"></a> `test_batch_paged_decode_packed_input`。测试把 `'seq_len'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_decode.py#L42)

<a id="rule-cacf10474ea17"></a> `test_batch_paged_prefill_packed_input`。测试把 `'batch_size'` 轮换为 `[1, 19, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L122)

<a id="rule-d01b7aad65996"></a> `test_batch_paged_prefill_packed_input`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L128)

<a id="rule-316e6f184bcfc"></a> `test_batch_paged_prefill_packed_input`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L127)

<a id="rule-0048c504f7735"></a> `test_batch_paged_prefill_packed_input`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L125)

<a id="rule-d5dc2a54c1b95"></a> `test_batch_paged_prefill_packed_input`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L126)

<a id="rule-795b41b532cea"></a> `test_batch_paged_prefill_packed_input`。测试把 `'page_size'` 轮换为 `[1, 5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L123)

<a id="rule-992ab5f48d907"></a> `test_batch_paged_prefill_packed_input`。测试把 `'seq_len'` 轮换为 `[1, 7, 127, 257]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_non_contiguous_prefill.py#L124)

<a id="rule-fe4bdcc820389"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'backend'` 轮换为 `['fa2', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L249)

<a id="rule-6b37eb17eaa82"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'batch_size'` 轮换为 `[12, 17, 30]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L241)

<a id="rule-1cc19f2ad5330"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L247)

<a id="rule-185817c091c09"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'kv_len'` 轮换为 `[54, 397, 1177]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L242)

<a id="rule-ab18108a8c28a"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'num_kv_heads'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L245)

<a id="rule-40976cbdce467"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L246)

<a id="rule-06a31988047ae"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L248)

<a id="rule-e6179e3ad0581"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'qo_len'` 轮换为 `[1, 37, 47]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L243)

<a id="rule-dac16ff668a73"></a> `test_batch_paged_prefill_sliding_window`。测试把 `'window_left'` 轮换为 `[13, 33, 111]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L244)

<a id="rule-001b1c2e71d77"></a> `test_batch_prefill_jit_wellknown_mask_buffers`。断言要求 `o_masked.shape` 等于 `(batch_size * seq_len, num_qo_heads, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L701)

<a id="rule-5fc8c391f4c43"></a> `test_batch_prefill_jit_wellknown_mask_buffers`。断言要求 `o_ragged_masked.shape` 等于 `(batch_size * seq_len, num_qo_heads, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L740)

<a id="rule-b4fb3f6ce5ab1"></a> `test_batch_prefill_jit_wellknown_mask_buffers`。断言要求 以下条件不成立（`torch.allclose(o_masked, o_nomask, rtol=0.01, atol=0.01)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L702)

<a id="rule-f9e00e3eacf04"></a> `test_batch_prefill_jit_wellknown_mask_buffers`。断言要求 以下条件不成立（`torch.allclose(o_ragged_masked, o_ragged_nomask, rtol=0.01, atol=0.01)`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_jit_example.py#L741)

<a id="rule-a819c326a305f"></a> `test_batch_prefill_tensor_cores`。测试把 `'batch_size'` 轮换为 `[3, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L192)

<a id="rule-b598694c326e8"></a> `test_batch_prefill_tensor_cores`。测试把 `'disable_split_kv'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L197)

<a id="rule-b08f6231c6dab"></a> `test_batch_prefill_tensor_cores`。测试把 `'fixed_split_size'` 轮换为 `[2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L196)

<a id="rule-59d95bc9d2001"></a> `test_batch_prefill_tensor_cores`。测试把 `'group_size'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L200)

<a id="rule-1cfe6c5c65ab8"></a> `test_batch_prefill_tensor_cores`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L201)

<a id="rule-2829fa68ad6aa"></a> `test_batch_prefill_tensor_cores`。测试把 `'invariant_bs'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L193)

<a id="rule-3ed4b6343356a"></a> `test_batch_prefill_tensor_cores`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L202)

<a id="rule-7940ac935bbd0"></a> `test_batch_prefill_tensor_cores`。测试把 `'kv_len'` 轮换为 `[4096, 5000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L194)

<a id="rule-bcec949903875"></a> `test_batch_prefill_tensor_cores`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L199)

<a id="rule-317b2d70598bd"></a> `test_batch_prefill_tensor_cores`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L198)

<a id="rule-e98d3893381fc"></a> `test_batch_prefill_tensor_cores`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L203)

<a id="rule-b1d7ed8400a85"></a> `test_batch_prefill_tensor_cores`。测试把 `'qo_len'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_invariant_fa2.py#L195)

<a id="rule-23545e0d62ab8"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L51)

<a id="rule-c59c36606ab2a"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L58)

<a id="rule-7f8c760e16b20"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L64)

<a id="rule-1d3f7b049b5ab"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L57)

<a id="rule-dd23a86a914fa"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L59)

<a id="rule-039b0c130aae2"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L52)

<a id="rule-75966bdc079a4"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L62)

<a id="rule-7345dc26ab7e6"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L55)

<a id="rule-319f3fe2496e9"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L56)

<a id="rule-9b63f27e53c83"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 5, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L54)

<a id="rule-595184c51b743"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L60)

<a id="rule-51689506286ae"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'qo_len'` 轮换为 `[37, 17, 127, 577]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L53)

<a id="rule-d162561e6bde3"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L63)

<a id="rule-88b289e58eb74"></a> `test_batch_prefill_with_paged_kv_cache`。测试把 `'use_cuda_graph'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L61)

<a id="rule-34eeac1a0e91e"></a> `test_batch_prefill_with_paged_kv_cache`。分支 `not contiguous_kv`。断言要求 `kv_data.stride(-4)` 不等于 `kv_data.shape[-3] * kv_data.shape[-2] * kv_data.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L112)

<a id="rule-4acbc043fac54"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L522)

<a id="rule-512f1ccd45137"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L533)

<a id="rule-378f3eb87a056"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L528)

<a id="rule-9e7ed10a46a92"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L529)

<a id="rule-4a09cda226091"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'kv_len'` 轮换为 `[54, 97, 512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L523)

<a id="rule-892b6d2f54089"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'logits_soft_cap'` 轮换为 `[0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L531)

<a id="rule-0b4fafd513143"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L526)

<a id="rule-9a896faca0d70"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L527)

<a id="rule-0de2c5195c520"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'page_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L525)

<a id="rule-1c279891804e9"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L530)

<a id="rule-cb11dee09bd35"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'qo_len'` 轮换为 `[37, 17, 127, 577]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L524)

<a id="rule-3eca1e8c6c857"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。测试把 `'return_lse'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L532)

<a id="rule-7856144a08240"></a> `test_batch_prefill_with_paged_kv_cache_custom_mask`。分支 `not contiguous_kv`。断言要求 `kv_data.stride(-4)` 不等于 `kv_data.shape[-3] * kv_data.shape[-2] * kv_data.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L575)

<a id="rule-e09ed4e0c0cb4"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'batch_size'` 轮换为 `[12, 17]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L34)

<a id="rule-41d39f4bfb481"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L42)

<a id="rule-f9ce45b5c0bf6"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L40)

<a id="rule-21acc4748b70e"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L41)

<a id="rule-ebc356d861644"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'kv_len'` 轮换为 `[54, 97]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L36)

<a id="rule-f2cddb18f3dea"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L38)

<a id="rule-bf3ccaa320e07"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L39)

<a id="rule-8c42b837b1162"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L37)

<a id="rule-e5e2e4114b5b9"></a> `test_batch_prefill_with_paged_kv_cache_fp8_calibration_scale`。测试把 `'qo_len'` 轮换为 `[1, 7, 53]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fp8_prefill.py#L35)

<a id="rule-a772add9551b1"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L819)

<a id="rule-85a861a0c1511"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'causal'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L831)

<a id="rule-7c2dbf225dad2"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L830)

<a id="rule-5e39f821ef0c2"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L832)

<a id="rule-148c2db7b192a"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'kv_len, qo_len, prefix_len_ptr, token_pos_in_items_ptr, token_pos_in_items_len, max_item_len_ptr'` 轮换为 `[(54, 37, 17, list(range(17)) + list(range(19)) + [0], 100, [18]), (97, 81, 16, list(range(80)) + [0], 97, [79])]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L820)

<a id="rule-ed6569d8d5b9a"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L834)

<a id="rule-1ca1a978cbd62"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L828)

<a id="rule-b19d4d4c696a5"></a> `test_batch_prefill_with_paged_kv_cache_multi_item_scoring`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_prefill_kernels.py#L829)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
