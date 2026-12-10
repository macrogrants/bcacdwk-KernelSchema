# PORTABLE · 输入与测试条件（96）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-50f2c604fc8ac"></a> `test_trtllm_batch_decode_mla`。测试把 `'page_size'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L966)

<a id="rule-2b7fe36bff695"></a> `test_trtllm_batch_decode_mla`。测试把 `'q_len_per_request'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L967)

<a id="rule-d9cf888481ebc"></a> `test_trtllm_batch_decode_mla`。测试把 `'scale'` 轮换为 `[1.0, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L964)

<a id="rule-d7cd66936c34a"></a> `test_trtllm_batch_decode_mla`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L973)

<a id="rule-a7c0ea44badff"></a> `test_trtllm_batch_decode_mla`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L974)

<a id="rule-b45a3591a00cc"></a> `test_trtllm_batch_decode_mla_cum_seq_lens_q`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1019)

<a id="rule-65721e3144bd1"></a> `test_trtllm_batch_decode_mla_cum_seq_lens_q`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1020)

<a id="rule-2c573fadf531d"></a> `test_trtllm_batch_decode_mla_cum_seq_lens_q`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1021)

<a id="rule-120ed523a90e0"></a> `test_trtllm_batch_decode_mla_preallocated_out`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1106)

<a id="rule-66b13ae9091e6"></a> `test_trtllm_batch_decode_mla_preallocated_out`。测试把 `'q_len_per_request'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1105)

<a id="rule-fc3a610cf651c"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'backend'` 轮换为 `['trtllm-gen']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1054)

<a id="rule-21bd08929100c"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'batch_size'` 轮换为 `[1, 2, 4, 16, 32, 64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1044)

<a id="rule-4c17c00b50ecc"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1049)

<a id="rule-ac4210fd64ba4"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1053)

<a id="rule-cd54f947a76a0"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'is_varlen'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1052)

<a id="rule-05830909b10be"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'num_attn_heads'` 轮换为 `[128, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1056)

<a id="rule-51ddb3440d26d"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'q_len_per_request'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1050)

<a id="rule-d6bc708419cc2"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'qk_nope_head_dim'` 轮换为 `[128, 192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1055)

<a id="rule-0bc8b28a5b24c"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'scale'` 轮换为 `[1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1048)

<a id="rule-a53a8db11b684"></a> `test_trtllm_batch_decode_mla_sparse`。测试把 `'topk'` 轮换为 `[128, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L1051)

<a id="rule-0237ce2315f68"></a> `test_trtllm_batch_decode_spec`。测试把 `'backend'` 轮换为 `['trtllm-gen']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1530)

<a id="rule-3749b2f5a8c13"></a> `test_trtllm_batch_decode_spec`。测试把 `'enable_pdl'` 轮换为 `[True, False, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1572)

<a id="rule-66b436466abf0"></a> `test_trtllm_batch_decode_spec`。测试把 `'enable_sink'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1573)

<a id="rule-4d9878fb7be95"></a> `test_trtllm_batch_decode_spec`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1531)

<a id="rule-9e10286ea42a6"></a> `test_trtllm_batch_decode_spec`。测试把 `'max_in_kv_len'` 轮换为 `[110]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1574)

<a id="rule-19523dbe55990"></a> `test_trtllm_batch_decode_spec`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1575)

<a id="rule-6d1daa1c366e3"></a> `test_trtllm_batch_decode_spec`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1576)

<a id="rule-05edce5df6b28"></a> `test_trtllm_batch_decode_spec`。测试把 `'window_left'` 轮换为 `[-1, 127]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L1556)

<a id="rule-6e214f968b35d"></a> `test_trtllm_batch_prefill`。测试把 `'batch_size,page_size,num_kv_heads,head_grp_size'` 轮换为 `TRTLLM_BATCH_PREFILL_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L434)

<a id="rule-863c166fff153"></a> `test_trtllm_batch_prefill`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L451)

<a id="rule-7c4fc99966d05"></a> `test_trtllm_batch_prefill`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L443)

<a id="rule-99ef55582ffa6"></a> `test_trtllm_batch_prefill`。测试把 `'enable_sink'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L444)

<a id="rule-d2b3c3f273fcb"></a> `test_trtllm_batch_prefill`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L447)

<a id="rule-3364aceaaa1ad"></a> `test_trtllm_batch_prefill`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L433)

<a id="rule-fdb499fee5810"></a> `test_trtllm_batch_prefill`。测试把 `'max_kv_len'` 轮换为 `[2047]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L446)

<a id="rule-f778ff9a955df"></a> `test_trtllm_batch_prefill`。测试把 `'max_q_len'` 轮换为 `[511]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L445)

<a id="rule-0aab00ee629e8"></a> `test_trtllm_batch_prefill`。测试把 `'non_contiguous_query'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L448)

<a id="rule-9205886f07eb8"></a> `test_trtllm_batch_prefill`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `TRTLLM_BATCH_PREFILL_DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L439)

<a id="rule-cd00ba1a57fc9"></a> `test_trtllm_batch_prefill`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L449)

<a id="rule-4a2a05b28dbbb"></a> `test_trtllm_batch_prefill`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L450)

<a id="rule-aeebbc169ebfe"></a> `test_trtllm_batch_prefill`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L438)

<a id="rule-538c1a028d54a"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'batch_size,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(1, 16, 8, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L522)

<a id="rule-7cb221ad3994b"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L535)

<a id="rule-223bb41d94574"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L536)

<a id="rule-b0bd759021348"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L539)

<a id="rule-b2f71432e1ac4"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L521)

<a id="rule-615e44625e15b"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'max_kv_len'` 轮换为 `[8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L538)

<a id="rule-81d47b53b4ef4"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'max_q_len'` 轮换为 `[8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L537)

<a id="rule-1edf2b70956f4"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('bf16', 'bf16', 'bf16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L529)

<a id="rule-1e18d407c492f"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L540)

<a id="rule-e5d7a9d324a67"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L541)

<a id="rule-a049a00566c1e"></a> `test_trtllm_batch_prefill_bs1`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L528)

<a id="rule-0e9d5508c877a"></a> `test_trtllm_batch_prefill_dynamic_page_size_gqa`。测试把 `'page_size'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L582)

<a id="rule-472bc25a6f8b2"></a> `test_trtllm_batch_prefill_dynamic_page_size_gqa`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L583)

<a id="rule-75d61ccea86bf"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'batch_size,page_size,num_kv_heads,head_grp_size'` 轮换为 `[(4, 16, 2, 1), (4, 32, 4, 5), (128, 16, 2, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L611)

<a id="rule-3784c3236b69a"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'enable_pdl'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L629)

<a id="rule-9696cf290c868"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'enable_sink'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L630)

<a id="rule-78d7011c1cdf2"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'head_dim'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L633)

<a id="rule-c1471dc5191a9"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'kv_layout'` 轮换为 `['HND', 'NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L610)

<a id="rule-46f98b7eb33f4"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'max_kv_len'` 轮换为 `[511, 2047]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L632)

<a id="rule-942b0122d2da3"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'max_q_len'` 轮换为 `[1, 255, 511]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L631)

<a id="rule-ef6eca7a07515"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'non_contiguous_query'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L634)

<a id="rule-eb0d5920871e6"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'q_dtype,kv_dtype,o_dtype'` 轮换为 `[('bf16', 'bf16', 'bf16'), ('fp16', 'fp16', 'fp16'), ('fp8', 'fp8', 'fp8'), ('fp8', 'fp8', 'bf16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L620)

<a id="rule-77ddd94378fc0"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L635)

<a id="rule-b58a5129148df"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'uses_shared_paged_kv_idx'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L636)

<a id="rule-5d371f6e6b1fe"></a> `test_trtllm_batch_prefill_head_dim_512`。测试把 `'window_left'` 轮换为 `[-1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L619)

<a id="rule-775374036f6f9"></a> `test_trtllm_batch_prefill_lse_contract`。测试把 `'provide_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L496)

<a id="rule-f59366f37c2c7"></a> `test_trtllm_batch_prefill_lse_contract`。测试把 `'return_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L495)

<a id="rule-a067e576c2c5b"></a> `test_trtllm_custom_allreduce`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce.py#L276)

<a id="rule-a8ae339c685b6"></a> `test_trtllm_custom_allreduce`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce.py#L275)

<a id="rule-2b7b414882349"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1313)

<a id="rule-da48688ac8b10"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'chunked_attention_size'` 轮换为 `[64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1321)

<a id="rule-725d5fbc91d96"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1319)

<a id="rule-a8d1969a38f19"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1318)

<a id="rule-87f4b33aabfc1"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'max_kv_len'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1314)

<a id="rule-046248b78da64"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'max_new_tokens'` 轮换为 `[64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1315)

<a id="rule-85d263422a005"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1317)

<a id="rule-e6b60f1ea13b7"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1316)

<a id="rule-32123b7e43719"></a> `test_trtllm_fmha_v2_chunked_prefill_chunked_attention`。测试把 `'page_size'` 轮换为 `[32, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1320)

<a id="rule-a1efb7afe5305"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'batch_size'` 轮换为 `[1, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L779)

<a id="rule-df8470ce653c2"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L783)

<a id="rule-0fa140758c0f3"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'logits_soft_cap'` 轮换为 `[0.0, 30.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L816)

<a id="rule-e1b3751cf89a4"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'max_seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L780)

<a id="rule-7f79e1c4738db"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L782)

<a id="rule-a8c94edec1d8f"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L781)

<a id="rule-fb73f0d41c81d"></a> `test_trtllm_fmha_v2_prefill`。测试把 `'pos_encoding_mode'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L815)

<a id="rule-d3917cf96f47e"></a> `test_trtllm_fmha_v2_prefill`。测试把 `('causal', 'window_left', 'mask_mode')` 轮换为 `[(True, -1, 'CAUSAL'), (True, 127, 'SLIDING_WINDOW'), (True, 512, 'SLIDING_WINDOW')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L807)

<a id="rule-7f70ee8387ff2"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'batch_size'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1030)

<a id="rule-84a4c4ef8e090"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1035)

<a id="rule-eed1358c9e7fd"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1034)

<a id="rule-7ea141e73faeb"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'max_seq_len'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1031)

<a id="rule-3dbaa9210c1a0"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1033)

<a id="rule-e26baf3415965"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1032)

<a id="rule-16c0dd1667712"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `'pos_encoding_mode'` 轮换为 `[None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1044)

<a id="rule-7f74ebcc4914a"></a> `test_trtllm_fmha_v2_prefill_attention_sinks`。测试把 `('causal', 'window_left', 'mask_mode')` 轮换为 `[(True, -1, 'CAUSAL'), (True, 127, 'SLIDING_WINDOW'), (True, 512, 'SLIDING_WINDOW')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1036)

<a id="rule-b54fadc012ae4"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1164)

<a id="rule-784f017747c49"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'chunked_attention_size'` 轮换为 `[64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1178)

<a id="rule-ac9d4e0c20265"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1169)

<a id="rule-a4746c1ac5556"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1168)

<a id="rule-61510e333b284"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'max_seq_len'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1165)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
