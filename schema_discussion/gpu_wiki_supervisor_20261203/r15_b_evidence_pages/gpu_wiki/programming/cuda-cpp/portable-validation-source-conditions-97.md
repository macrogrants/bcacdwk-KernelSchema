# PORTABLE · 输入与测试条件（97）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-747aee4c55be1"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1167)

<a id="rule-9768f104e9ce5"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1166)

<a id="rule-6a34359bf809c"></a> `test_trtllm_fmha_v2_prefill_chunked_attention`。测试把 `('input_layout', 'page_size')` 轮换为 `[('CONTIGUOUS_Q_KV', None), ('SEPARATE_Q_K_V', None), ('Q_PAGED_KV_NHD', 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L1170)

<a id="rule-46843aa238bd6"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L966)

<a id="rule-7e4ac2e4cf454"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L970)

<a id="rule-b1912cd472fde"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'input_layout'` 轮换为 `['CONTIGUOUS_Q_KV', 'Q_PAGED_KV_NHD', 'Q_PAGED_KV_HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L979)

<a id="rule-83efde58360a6"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'max_seq_len'` 轮换为 `[16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L967)

<a id="rule-389977475f9da"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L969)

<a id="rule-ddbaacbaa62d0"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L968)

<a id="rule-49fdbaa3d5f52"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `('dtype', 'o_dtype')` 轮换为 `[(torch.float16, torch.float16), (torch.bfloat16, torch.bfloat16), (torch.float8_e4m3fn, torch.bfloat16)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L971)

<a id="rule-567d6cf4ab381"></a> `test_trtllm_fmha_v2_prefill_skip_softmax`。测试把 `('skip_softmax_threshold_scale_factor', 'rtol', 'atol')` 轮换为 `[(500.0, 0.02, 0.12), (10000.0, 0.02, 0.2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L982)

<a id="rule-0bd249df2b314"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L854)

<a id="rule-ba812885bc391"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L859)

<a id="rule-1632dbb1786b7"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'head_dim'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L858)

<a id="rule-61355db030e1d"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'max_seq_len'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L855)

<a id="rule-79865ec31813b"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'num_kv_heads'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L857)

<a id="rule-4a07ec47b98c5"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `'num_qo_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L856)

<a id="rule-184e784219efe"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `('causal', 'window_left', 'mask_mode')` 轮换为 `[(True, -1, 'CAUSAL'), (False, -1, 'PADDING'), (True, 127, 'SLIDING_WINDOW'), (True, 1024, 'SLIDING_WINDOW')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L868)

<a id="rule-5ea86e97b846e"></a> `test_trtllm_fmha_v2_prefill_sm120_large_head_dim`。测试把 `('input_layout', 'page_size')` 轮换为 `[('CONTIGUOUS_Q_KV', None), ('Q_PAGED_KV_NHD', 32), ('Q_PAGED_KV_NHD', 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_fmha_v2_prefill.py#L860)

<a id="rule-0c9eba8289d72"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'hidden_size'` 轮换为 `[4096, 7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L342)

<a id="rule-44560747f5008"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'intermediate_size'` 轮换为 `[3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L343)

<a id="rule-b0f95de8bbd7b"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'num_experts'` 轮换为 `[128, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L344)

<a id="rule-c5a3a87a627a6"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'num_tokens'` 轮换为 `[16, 23, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L341)

<a id="rule-1e9d79a0b5b5a"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'quant_mode'` 轮换为 `['NvFP4xNvFP4', 'MxFP4xMxFP8', 'MxFP4xBf16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L340)

<a id="rule-07caac996d4a8"></a> `test_trtllm_fp4_routed_moe_all_tactics_correctness`。测试把 `'top_k'` 轮换为 `[4, 6]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L345)

<a id="rule-ec65353fa24cb"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'hidden_size'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L695)

<a id="rule-8064cc323b6d1"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'intermediate_size'` 轮换为 `[3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L696)

<a id="rule-74a8db552c311"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'num_experts'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L697)

<a id="rule-e7734a1177fab"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'num_tokens'` 轮换为 `[16, 23, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L694)

<a id="rule-6707e08028c96"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'quant_mode'` 轮换为 `['DeepSeekFp8', 'MxFp8']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L693)

<a id="rule-abc5f397974c3"></a> `test_trtllm_fp8_routed_moe_all_tactics_correctness`。测试把 `'top_k'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_moe_autotune_tactics.py#L698)

<a id="rule-b4266a49b437e"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'hidden_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L422)

<a id="rule-1e7baf583fd99"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L423)

<a id="rule-0604b035f757f"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'num_experts'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L424)

<a id="rule-25b6fe0765364"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'num_tokens'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L421)

<a id="rule-297c554d31795"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'routing_method_type'` 轮换为 `[RoutingMethodType.Renormalize]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L426)

<a id="rule-f05ab6d99019c"></a> `test_trtllm_gen_bf16_routed_fused_moe`。测试把 `'top_k'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L425)

<a id="rule-fd435f5e291d3"></a> `test_trtllm_gen_fp8_mxfp8_routed_activation_parity`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu.value, id='Swiglu'), pytest.param(ActivationType.Relu2.value, id='Relu2')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L660)

<a id="rule-5358e9382626a"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'hidden_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L273)

<a id="rule-1037c425c33ce"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L274)

<a id="rule-6e3b44c79cd65"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'num_experts'` 轮换为 `[8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L275)

<a id="rule-c44414953bbe0"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'num_tokens'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L272)

<a id="rule-8e68c21c3dab2"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'routing_method_type'` 轮换为 `[RoutingMethodType.Renormalize]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L277)

<a id="rule-5c7e039a251e6"></a> `test_trtllm_gen_fp8_routed_fused_moe`。测试把 `'top_k'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L276)

<a id="rule-51d8eae0e1a53"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L552)

<a id="rule-43a16a3d12243"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L553)

<a id="rule-b620bbf16cfb6"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'num_experts'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L554)

<a id="rule-6aee8dd80f203"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'num_tokens'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L551)

<a id="rule-8a683bd5cee34"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'routing_method_type'` 轮换为 `[RoutingMethodType.Renormalize]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L556)

<a id="rule-f27ad82ca41a9"></a> `test_trtllm_gen_mxint4_routed_fused_moe`。测试把 `'top_k'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L555)

<a id="rule-5d59d8e491a03"></a> `test_trtllm_gen_prefill`。测试把 `'backend'` 轮换为 `['trtllm-native', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L679)

<a id="rule-2deb081dcda15"></a> `test_trtllm_gen_prefill`。测试把 `'batch_size'` 轮换为 `[4, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L683)

<a id="rule-cd543505ac98b"></a> `test_trtllm_gen_prefill`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L688)

<a id="rule-741f505b88161"></a> `test_trtllm_gen_prefill`。测试把 `'enable_sink'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L690)

<a id="rule-d004053a6c263"></a> `test_trtllm_gen_prefill`。测试把 `'head_grp_size'` 轮换为 `[1, 5, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L687)

<a id="rule-edf62dc78d1f5"></a> `test_trtllm_gen_prefill`。测试把 `'mla_dimensions'` 轮换为 `[deepseek_mla_dimensions, smaller_mla_dimensions]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L680)

<a id="rule-ed636a40ec153"></a> `test_trtllm_gen_prefill`。测试把 `'num_kv_heads'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L686)

<a id="rule-7ea0eabea9ab4"></a> `test_trtllm_gen_prefill`。测试把 `'s_kv'` 轮换为 `[32, 64, 87]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L685)

<a id="rule-21d2d6bae5ccf"></a> `test_trtllm_gen_prefill`。测试把 `'s_qo'` 轮换为 `[32, 64, 87]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L684)

<a id="rule-4e71f6a76bab4"></a> `test_trtllm_gen_prefill`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L689)

<a id="rule-598b1740bc357"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'backend'` 轮换为 `['trtllm-native', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1018)

<a id="rule-60667f7cbf482"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'batch_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1022)

<a id="rule-8562fd6e46531"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1027)

<a id="rule-602e029ce462d"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'head_grp_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1026)

<a id="rule-e5cd30dd001a2"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'mla_dimensions'` 轮换为 `[deepseek_mla_dimensions, smaller_mla_dimensions]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1019)

<a id="rule-7233d9bae9581"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'num_kv_heads'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1025)

<a id="rule-21e74510886a1"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'s_kv'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1024)

<a id="rule-0b14c3c341973"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'s_qo'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1023)

<a id="rule-dd5df31956255"></a> `test_trtllm_gen_prefill_bs1`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1028)

<a id="rule-5f462cdea365b"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'backend'` 轮换为 `['cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L860)

<a id="rule-4f8e000a2c119"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'batch_size'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L864)

<a id="rule-6dcee32ff5f5d"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L869)

<a id="rule-86b5ea49e32dc"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'head_grp_size'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L868)

<a id="rule-755bd8a1a665f"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'mla_dimensions'` 轮换为 `[deepseek_mla_dimensions, smaller_mla_dimensions]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L861)

<a id="rule-ef11992bb1091"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'num_kv_heads'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L867)

<a id="rule-3d476308beb2f"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'s_kv'` 轮换为 `[8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L866)

<a id="rule-a9e4e88c83166"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'s_qo'` 轮换为 `[8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L865)

<a id="rule-38b5da3f648dc"></a> `test_trtllm_gen_prefill_fp8`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L870)

<a id="rule-329fc9837db77"></a> `test_trtllm_gen_prefill_glm5`。测试把 `'batch_size'` 轮换为 `[4, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1106)

<a id="rule-f0c783e5140e9"></a> `test_trtllm_gen_prefill_glm5`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1109)

<a id="rule-31fd2a316fe4d"></a> `test_trtllm_gen_prefill_glm5`。测试把 `'s_kv'` 轮换为 `[64, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1108)

<a id="rule-32e7587a00a3a"></a> `test_trtllm_gen_prefill_glm5`。测试把 `'s_qo'` 轮换为 `[32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1107)

<a id="rule-21d34fa41434b"></a> `test_trtllm_gen_prefill_glm5`。测试把 `'skips_softmax'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L1110)

<a id="rule-d967b2b9e1a57"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'hidden_size'` 轮换为 `[1024, 2048, 3072, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L57)

<a id="rule-d5f6e45337841"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[1024, 2048, 3072, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L58)

<a id="rule-7eaf3c05d38b0"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'num_experts'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L59)

<a id="rule-26d867df89561"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'num_tokens'` 轮换为 `[1, 8, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L56)

<a id="rule-c6b25d8860cc3"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'quant_mode'` 轮换为 `['NvFP4xNvFP4', 'MxFP4xMxFP8', 'MxFP4xBf16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L69)

<a id="rule-1fc11808bdbcf"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'routing_format'` 轮换为 `['packed', 'unpacked']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L70)

<a id="rule-c3a9da41fdf1e"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'routing_method_type'` 轮换为 `[RoutingMethodType.Renormalize, RoutingMethodType.RenormalizeNaive, RoutingMethodType.TopK]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L61)

<a id="rule-8fc11b6813c2d"></a> `test_trtllm_gen_routed_fused_moe`。测试把 `'top_k'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_routed_fused_moe.py#L60)

<a id="rule-f49d00f5bcc8e"></a> `test_trtllm_gen_sparse_mla_dsv4`。测试把 `'p'` 轮换为 `TESTCASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_sparse_mla_dsv4.py#L817)

<a id="rule-8912876bbd6a2"></a> `test_trtllm_moe_allreduce_fusion`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L449)

<a id="rule-c0e37d6beb3e8"></a> `test_trtllm_moe_allreduce_fusion`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L448)

<a id="rule-0b300f088868d"></a> `test_trtllm_moe_finalize_allreduce_fusion`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L290)

<a id="rule-ee7b47200e9ef"></a> `test_trtllm_moe_finalize_allreduce_fusion`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion_finalize.py#L289)

<a id="rule-ee96730898ec9"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L218)

<a id="rule-3f21019b71b97"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。测试把 `'causal'` 轮换为 `[False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L217)

<a id="rule-de5836b7c434c"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L221)

<a id="rule-b0a7b762f3a3b"></a> `test_trtllm_ragged_dit_qk_bf16_v_fp8`。测试把 `'num_heads'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L220)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
