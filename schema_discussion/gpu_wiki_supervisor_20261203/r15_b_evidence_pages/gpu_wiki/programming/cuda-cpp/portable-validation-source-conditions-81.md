# PORTABLE · 输入与测试条件（81）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0331bacc7a49b"></a> `test_gemm_varlen_m_tma_gather_matches_cpasync`。测试把 `'B_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L93)

<a id="rule-75c7ed218a7cd"></a> `test_gemm_varlen_m_tma_gather_matches_cpasync`。测试把 `'dynamic_persistent'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L92)

<a id="rule-6b071b4eb6108"></a> `test_gemm_varlen_m_tma_gather_matches_cpasync`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L94)

<a id="rule-2a91f5c17e7ab"></a> `test_gemm_varlen_m_tma_gather_matches_cpasync`。测试把 `'k'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L96)

<a id="rule-bd487a7ba8936"></a> `test_gemm_varlen_m_tma_gather_matches_cpasync`。测试把 `'n'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear_varlen_m.py#L95)

<a id="rule-fcc0a66da6813"></a> `test_gemm_varlen_m_variable_seqlens`。测试把 `'gather_A'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L174)

<a id="rule-c04d47e281461"></a> `test_gemm_varlen_m_variable_seqlens`。测试把 `'k'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L176)

<a id="rule-55455f5fac151"></a> `test_gemm_varlen_m_variable_seqlens`。测试把 `'n'` 轮换为 `[512, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_256x512.py#L175)

<a id="rule-89d03a4db2046"></a> `test_gemma_fused_add_rmsnorm`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L298)

<a id="rule-a37109ce1fd86"></a> `test_gemma_fused_add_rmsnorm`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L302)

<a id="rule-03ba6ef125cb3"></a> `test_gemma_fused_add_rmsnorm`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L300)

<a id="rule-5f76553b40cc6"></a> `test_gemma_fused_add_rmsnorm`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L301)

<a id="rule-178efc1177667"></a> `test_gemma_fused_add_rmsnorm`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L299)

<a id="rule-165adefb4c056"></a> `test_gemma_fused_add_rmsnorm_contiguous_overflow`。断言要求 （`x.is_contiguous()`） 且 （`r.is_contiguous()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L605)

<a id="rule-507489417dbf0"></a> `test_gemma_fused_add_rmsnorm_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, hidden_size=256), dict(batch_size=3, hidden_size=320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_gemma_fused_add_rmsnorm_reference_correctness.py#L12)

<a id="rule-08b6889e0f499"></a> `test_gemma_norm`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L268)

<a id="rule-e7835f3503379"></a> `test_gemma_norm`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L273)

<a id="rule-e564ed9d461cb"></a> `test_gemma_norm`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L270)

<a id="rule-24beb6bd3375f"></a> `test_gemma_norm`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L272)

<a id="rule-aa7cc90e9c133"></a> `test_gemma_norm`。测试把 `'hidden_size'` 轮换为 `[111, 500, 1024, 3072, 3584, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L269)

<a id="rule-5c195c2d52724"></a> `test_gemma_norm`。测试把 `'specify_out'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L271)

<a id="rule-621241a65833e"></a> `test_gemma_rmsnorm_ar_fusion`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_gemma_ar_fusion.py#L161)

<a id="rule-bbd90d828ca24"></a> `test_gemma_rmsnorm_contiguous_overflow`。断言要求 `x.is_contiguous()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L539)

<a id="rule-d52d69c3469a0"></a> `test_gemma_rmsnorm_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=8, hidden_size=256), dict(batch_size=3, hidden_size=320)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_gemma_rmsnorm_reference_correctness.py#L12)

<a id="rule-30dbf0a79bb53"></a> `test_generalized_rope_quantize`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L387)

<a id="rule-84f206ef86799"></a> `test_generalized_rope_quantize`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L385)

<a id="rule-b063593a8221d"></a> `test_generalized_rope_quantize`。测试把 `'num_tokens'` 轮换为 `[1, 19, 128, 199, 899, 2047]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L384)

<a id="rule-0325341cc22c8"></a> `test_generalized_rope_quantize`。测试把 `'quant_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L386)

<a id="rule-4956abcd0da30"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L516)

<a id="rule-8d436e89e98e7"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L514)

<a id="rule-77bf63d28dea2"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD', 'HND']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L517)

<a id="rule-919c9439d4b49"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'num_tokens'` 轮换为 `[1, 19, 128, 199, 899, 2047]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L513)

<a id="rule-2d1a7d5f05a63"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'page_size'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L518)

<a id="rule-3d7aae69424f4"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'quant_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L515)

<a id="rule-8e4b7bd21258a"></a> `test_generalized_rope_quantize_append_kv_cache`。测试把 `'rope_idtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L519)

<a id="rule-93ca881c9d80e"></a> `test_get_graph_buffer_ipc_meta`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L244)

<a id="rule-27403b9403f02"></a> `test_gpt2_generation`。测试把 `'model_name'` 轮换为 `['gpt2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L141)

<a id="rule-5c688cee1ffe0"></a> `test_gpt2_generation`。测试把 `'optimized'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L137)

<a id="rule-d22b4e8e52530"></a> `test_gpt2_generation`。测试把 `'rotary'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L139)

<a id="rule-210cbbd5b05e6"></a> `test_gpt2_generation_cg`。测试把 `'model_name'` 轮换为 `['gpt2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L281)

<a id="rule-f10fcafe2ac9e"></a> `test_gpt2_generation_cg`。测试把 `'rotary'` 轮换为 `[None, 'interleaved', 'contiguous']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L279)

<a id="rule-39a3efe32c5eb"></a> `test_gpt2_generation_cg`。测试把 `'seqlen,maxlen'` 轮换为 `[(10, 20), (30, 150), (3000, 3400), (14000, 15000)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L277)

<a id="rule-34ca21b5c27ee"></a> `test_gpt2_multiple_token_generation`。测试把 `'model_name'` 轮换为 `['gpt2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L344)

<a id="rule-cdcf0ed5bcd92"></a> `test_gpt2_multiple_token_generation`。测试把 `'optimized'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L342)

<a id="rule-9df9224a0e6b5"></a> `test_gpt2_non_optimized`。测试把 `'model_name'` 轮换为 `['gpt2', 'gpt2-medium']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L30)

<a id="rule-a5938c79329cc"></a> `test_gpt2_optimized`。测试把 `'model_name'` 轮换为 `['gpt2', 'gpt2-medium']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L80)

<a id="rule-b79664864fb7c"></a> `test_gpt2_shard_unshard`。测试把 `'n_heads_q_kv'` 轮换为 `[(8, 8), (8, 4), (8, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L452)

<a id="rule-3180a32f4700e"></a> `test_gpt2_speculative_decoding`。测试把 `'cg'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L385)

<a id="rule-f05c16d6facac"></a> `test_gpt2_speculative_decoding`。测试把 `'model_name'` 轮换为 `['gpt2-xl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L390)

<a id="rule-7fa2619105804"></a> `test_gpt2_speculative_decoding`。测试把 `'optimized'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L387)

<a id="rule-e55d8440afdec"></a> `test_gpt2_state_dict`。测试把 `'model_name'` 轮换为 `['gpt2', 'gpt2-medium']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt.py#L18)

<a id="rule-e965fed441fa6"></a> `test_gpt_neox_optimized`。测试把 `'model_name'` 轮换为 `['EleutherAI/pythia-1b', 'EleutherAI/pythia-2.8b', 'EleutherAI/gpt-neox-20b', 'togethercomputer/RedPajama-INCITE-7B-Base']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_neox.py#L27)

<a id="rule-bab5e0becc2bf"></a> `test_gpt_parallel`。测试把 `'dim'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L28)

<a id="rule-3414d669b9002"></a> `test_gpt_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L20)

<a id="rule-9042cd8143269"></a> `test_gpt_parallel`。测试把 `'has_pos_emb'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L26)

<a id="rule-9fe0f7bb4e416"></a> `test_gpt_parallel`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L24)

<a id="rule-61cff89aeb9d3"></a> `test_gpt_parallel`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_parallel.py#L22)

<a id="rule-2af424e04c78e"></a> `test_gptj_generation`。测试把 `'model_name'` 轮换为 `['EleutherAI/gpt-j-6B']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L86)

<a id="rule-1af5b4073586e"></a> `test_gptj_optimized`。测试把 `'model_name'` 轮换为 `['EleutherAI/gpt-j-6B', 'togethercomputer/GPT-JT-6B-v1']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L26)

<a id="rule-fcf44bce22fd8"></a> `test_gptj_state_dict`。测试把 `'model_name'` 轮换为 `['EleutherAI/gpt-j-6B']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gptj.py#L15)

<a id="rule-02c2b53bf16bd"></a> `test_gptj_state_dict`。测试把 `'model_name'` 轮换为 `['EleutherAI/gpt-neox-20b']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/models/test_gpt_neox.py#L14)

<a id="rule-3d25425cc55a7"></a> `test_green_ctx_creation`。测试把 `'device'` 轮换为 `['cuda:0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L7)

<a id="rule-6344e575dd81d"></a> `test_green_ctx_creation`。测试把 `'min_count'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L9)

<a id="rule-43eed6db59913"></a> `test_green_ctx_creation`。测试把 `'num_groups'` 轮换为 `[1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L8)

<a id="rule-8c085de21b35d"></a> `test_green_ctx_kernel_execution`。测试把 `'device'` 轮换为 `['cuda:0']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L41)

<a id="rule-fd4dcccd830b7"></a> `test_green_ctx_kernel_execution`。测试把 `'min_count'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L43)

<a id="rule-1386e3621e0c1"></a> `test_green_ctx_kernel_execution`。测试把 `'num_groups'` 轮换为 `[1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_green_ctx.py#L42)

<a id="rule-80e8099057c71"></a> `test_group_gemm1`。测试把 `'actual_m'` 轮换为 `[30]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L51)

<a id="rule-5700bfb23ed8b"></a> `test_group_gemm1`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L54)

<a id="rule-585f7331b9d18"></a> `test_group_gemm1`。测试把 `'m'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L52)

<a id="rule-d5a90a45df67e"></a> `test_group_gemm1`。测试把 `'n'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L53)

<a id="rule-cb973a2f89fd1"></a> `test_group_gemm1`。测试把 `'num_group'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L50)

<a id="rule-eeea84e8447f1"></a> `test_group_gemm_nvfp4`。测试把 `'group_size'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L108)

<a id="rule-949b40932c52e"></a> `test_group_gemm_nvfp4`。测试把 `'k'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L107)

<a id="rule-14997683a497e"></a> `test_group_gemm_nvfp4`。测试把 `'m'` 轮换为 `[4, 128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L105)

<a id="rule-5298265ea5682"></a> `test_group_gemm_nvfp4`。测试把 `'n'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L106)

<a id="rule-135bd563112b1"></a> `test_group_gemm_nvfp4`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L109)

<a id="rule-2e8de7f993bdc"></a> `test_group_gemm_pertensor_fp8`。测试把 `'actual_m'` 轮换为 `[8, 16, 32, 64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_pertensor.py#L48)

<a id="rule-777c778981bdb"></a> `test_group_gemm_pertensor_fp8`。测试把 `'k'` 轮换为 `[7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_pertensor.py#L51)

<a id="rule-1ab93abbb9221"></a> `test_group_gemm_pertensor_fp8`。测试把 `'m'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_pertensor.py#L49)

<a id="rule-612c16192c3f2"></a> `test_group_gemm_pertensor_fp8`。测试把 `'n'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_pertensor.py#L50)

<a id="rule-7062bd78522d4"></a> `test_group_gemm_pertensor_fp8`。测试把 `'num_group'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_pertensor.py#L47)

<a id="rule-674defa80dedf"></a> `test_h_against_fla`。测试把 `'B'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L71)

<a id="rule-8ede9c4dfc377"></a> `test_h_against_fla`。测试把 `'H'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L72)

<a id="rule-da38c54ab71be"></a> `test_h_against_fla`。测试把 `'K'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L74)

<a id="rule-0bd214f2c66f5"></a> `test_h_against_fla`。测试把 `'T'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L73)

<a id="rule-ae23f126b61c0"></a> `test_h_against_fla`。测试把 `'V'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L75)

<a id="rule-aa480d8efafd9"></a> `test_h_against_fla`。测试把 `'use_gk'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L76)

<a id="rule-79b3ea3e2c44e"></a> `test_h_against_fla`。测试把 `'use_h0'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_chunk_delta_h.py#L77)

<a id="rule-b06ca36d74aff"></a> `test_hadamard_transform_correctness`。测试把 `'N'` 轮换为 `POWER_OF_2_DIMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L45)

<a id="rule-9738a0048d37e"></a> `test_hadamard_transform_correctness`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L44)

<a id="rule-cfdf1fe3e9276"></a> `test_hadamard_transform_non_power_of_two`。测试把 `'N'` 轮换为 `[24, 137, 1000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L67)

<a id="rule-048c105149330"></a> `test_hadamard_transform_non_power_of_two`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/transform/test_hadamard.py#L66)

<a id="rule-b0f4da01991aa"></a> `test_head_counts`。测试把 `'H'` 轮换为 `[1, 2, 4, 8, 16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L548)

<a id="rule-6520f5a6ad406"></a> `test_heuristic_func`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_decorators.py#L393)

<a id="rule-47fe0f17698c4"></a> `test_init_fi_trace_roundtrip`。测试把 `'func,template,label'` 轮换为 `_INIT_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_template_init.py#L288)

<a id="rule-830b7d1f172c7"></a> `test_init_kv_cache_invariants`。测试把 `'func,template,label'` 轮换为 `_INIT_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_template_init.py#L244)

<a id="rule-66a769b9f523e"></a> `test_init_signature_is_keyword_only`。测试把 `'func,template,label'` 轮换为 `_INIT_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_template_init.py#L198)

<a id="rule-718e5324c6b8b"></a> `test_init_smoke_cpu`。测试把 `'func,template,label'` 轮换为 `_INIT_PAIRS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_template_init.py#L221)

<a id="rule-decf0254e5257"></a> `test_int64_indices_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1057)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
