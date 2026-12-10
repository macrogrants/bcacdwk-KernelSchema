# PORTABLE · 输入与测试条件（67）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8d791d6380b64"></a> `test_constructor_from_python_int_float_kernel`。断言要求 `out[1]` 等于 `complex(2.5, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L328)

<a id="rule-69e672e2ec585"></a> `test_constructor_from_python_int_float_kernel`。断言要求 `out[2]` 等于 `complex(-7.0, 0.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L329)

<a id="rule-98a299931ee33"></a> `test_constructor_python_complex`。断言要求 `_f64bits_to_complex(cx.value)` 等于 `complex(3.0, 4.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L263)

<a id="rule-e630ea7eebf9b"></a> `test_constructor_same_type_copy_kernel`。断言要求 `out[0]` 等于 `complex(3.0, 4.0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L280)

<a id="rule-57bbcd6825f8d"></a> `test_constructor_two_arg`。断言要求 `_f64bits_to_complex(cx.value)` 等于 `complex(2.5, -1.5)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L269)

<a id="rule-46366663382d0"></a> `test_correctness`。测试把 `'scatter'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_cp_async.py#L65)

<a id="rule-e5b8d27318d64"></a> `test_correctness`。测试把 `'shape'` 轮换为 `_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_cp_async.py#L64)

<a id="rule-c02c03a1c94ba"></a> `test_correctness`。测试把 `'use_task_map'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_cp_async.py#L66)

<a id="rule-8c8a3b8849f08"></a> `test_correctness_dpsk_fp8_fused_moe`。测试把 `'enable_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L551)

<a id="rule-af198ca611a55"></a> `test_correctness_dpsk_fp8_fused_moe`。测试把 `'intermediate_size'` 轮换为 `[2048, 1024, 768, 512, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L506)

<a id="rule-7a808d898b70f"></a> `test_correctness_dpsk_fp8_fused_moe`。测试把 `'seq_len, local_expert_offset, use_bias'` 轮换为 `[(1, 0, False), (4, 0, True), (8, 64, True), (16, 32, True), (64, 128, True), (256, 64, True), (1024, 32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_dpsk_fused_moe_fp8.py#L494)

<a id="rule-ab2a144c6f834"></a> `test_cp_autodispatch_matches_baseline`。测试把 `'seq_lens,H,use_gk'` 轮换为 `DISPATCH_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L253)

<a id="rule-d2a699042ba8f"></a> `test_cp_autodispatch_vs_fla`。测试把 `'T,H'` 轮换为 `[(32768, 4), (65536, 4), (32768, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L294)

<a id="rule-a5d67fa3dc293"></a> `test_cp_autodispatch_with_h0`。测试把 `'seq_lens,H'` 轮换为 `[([32768], 4), ([32768, 256, 32768], 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_intracard_cp.py#L267)

<a id="rule-059f28cfb655d"></a> `test_cp_delta_rule_e2e`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L826)

<a id="rule-b58c8e097f1bc"></a> `test_cp_delta_rule_e2e`。测试把 `'gate_baseline'` 轮换为 `[0.9995, 0.99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L823)

<a id="rule-6644692aefd95"></a> `test_cp_delta_rule_e2e`。测试把 `'num_heads'` 轮换为 `[(1, 1, 1), (2, 2, 8), (4, 1, 1), (16, 16, 64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L824)

<a id="rule-3b6e0d60c8e32"></a> `test_cp_delta_rule_e2e`。测试把 `'seq_lens'` 轮换为 `[[192, 64], [2048], [1025], [9999, 65530]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L825)

<a id="rule-d0b3b104812d9"></a> `test_cp_delta_rule_e2e_with_initial_state`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L755)

<a id="rule-65fa45a88144a"></a> `test_cp_delta_rule_e2e_with_initial_state`。测试把 `'seq_lens'` 轮换为 `[[192, 64], [1025]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L756)

<a id="rule-8f09615beb88f"></a> `test_cp_delta_rule_fixup`。测试把 `'num_heads'` 轮换为 `[1, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L373)

<a id="rule-b3f0979e51cf1"></a> `test_cp_delta_rule_fixup`。测试把 `'seq_lens, cp_chunk_len'` 轮换为 `[([96, 0, 300], 128), ([1], 1), ([2], 1), ([5], 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L374)

<a id="rule-34e4d5e4459da"></a> `test_cp_delta_rule_fixup`。测试把 `'use_initial_state'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L372)

<a id="rule-d36fbabbf8eb5"></a> `test_cp_delta_rule_mn_precompute`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L269)

<a id="rule-96f4f4f0638d4"></a> `test_cp_delta_rule_mn_precompute`。测试把 `'gate_baseline'` 轮换为 `[0.9, 0.99, 0.9995]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L271)

<a id="rule-090b4f195ad6d"></a> `test_cp_delta_rule_mn_precompute`。测试把 `'num_heads'` 轮换为 `[1, 2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L270)

<a id="rule-03b1612504c0e"></a> `test_cp_delta_rule_mn_precompute`。测试把 `'seq_lens, cp_chunk_len'` 轮换为 `[([64, 192], 64), ([128, 200], 128), ([1024, 3000], 1024), ([96, 64, 192], 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L272)

<a id="rule-ed87112e1e662"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill`。测试把 `'chunk_len'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L488)

<a id="rule-2575a893171b2"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L487)

<a id="rule-5570a21d91865"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill`。测试把 `'gate_baseline'` 轮换为 `[0.9, 0.9995]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L489)

<a id="rule-44c1ace7cdd49"></a> `test_cp_delta_rule_prefill_varlen_matches_non_cp_prefill_unequal_heads`。测试把 `'num_q_heads, num_k_heads, num_v_heads'` 轮换为 `[(4, 1, 1), (1, 1, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L597)

<a id="rule-82b05ff730f12"></a> `test_cp_delta_rule_public_wrapper_matches_non_cp_prefill`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L922)

<a id="rule-dbd802ca75044"></a> `test_cp_delta_rule_public_wrapper_matches_non_cp_prefill`。测试把 `'seq_lens'` 轮换为 `[[128], [256, 64]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L923)

<a id="rule-8415e141a1b06"></a> `test_cp_delta_rule_t_precompute`。测试把 `'dtype'` 轮换为 `['float16', 'bfloat16']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L177)

<a id="rule-f2362b779714c"></a> `test_cp_delta_rule_t_precompute`。测试把 `'gate_baseline'` 轮换为 `[1.0, 0.9, 0.9995]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L179)

<a id="rule-537e0d36a862c"></a> `test_cp_delta_rule_t_precompute`。测试把 `'seq_lens'` 轮换为 `[[128], [192, 64], [2048], [1025], [9999, 6553]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_cp_delta_rule.py#L178)

<a id="rule-edb49a554d0df"></a> `test_cross_entropy`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L35)

<a id="rule-23bc54a8e9514"></a> `test_cross_entropy`。测试把 `'M'` 轮换为 `[1, 289]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L25)

<a id="rule-d4b2eecbb0f68"></a> `test_cross_entropy`。测试把 `'N'` 轮换为 `[192, 668, 1024, 1128, 4096, 32768, 128256, 262144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L20)

<a id="rule-f0602f4d5250f"></a> `test_cross_entropy`。测试把 `'has_weight'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L26)

<a id="rule-353f2d1e8d39a"></a> `test_cross_entropy`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L18)

<a id="rule-fb8d2a670ff00"></a> `test_cross_entropy`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L27)

<a id="rule-c64d336a06928"></a> `test_cross_entropy_edge_targets`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L180)

<a id="rule-33e4f3dd33265"></a> `test_cross_entropy_extreme_values`。测试把 `'input_dtype'` 轮换为 `[torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L130)

<a id="rule-be1845a4fad65"></a> `test_cross_entropy_extreme_values`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L131)

<a id="rule-a60826f434702"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'M'` 轮换为 `[1, 77, 289]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L235)

<a id="rule-c704f351777c0"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'N'` 轮换为 `[192, 1024, 32768, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L234)

<a id="rule-44309c48d9384"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'has_weight'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L236)

<a id="rule-6bf62d4385f16"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'inplace_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L237)

<a id="rule-e73fbf502e2e0"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L233)

<a id="rule-dbd9f904b8082"></a> `test_cross_entropy_fwd_with_grad`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L238)

<a id="rule-4ab8859112298"></a> `test_cross_entropy_ignore_index_edge_cases`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L201)

<a id="rule-77cb2a4f978cb"></a> `test_cross_entropy_loss`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.float32] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L11)

<a id="rule-e216679edf19a"></a> `test_cross_entropy_loss`。测试把 `'inplace_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L17)

<a id="rule-0fe6b5a93ce41"></a> `test_cross_entropy_loss`。测试把 `'logit_scale'` 轮换为 `[1.0, 0.7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L22)

<a id="rule-bc78ab5358571"></a> `test_cross_entropy_loss`。测试把 `'lse_square_scale'` 轮换为 `[0.0, 0.01]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L19)

<a id="rule-bfd0c4177fd5a"></a> `test_cross_entropy_loss`。测试把 `'precompute_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L15)

<a id="rule-5c9a1c955a8dc"></a> `test_cross_entropy_loss`。测试把 `'return_z_loss'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L20)

<a id="rule-c6f31a719ec94"></a> `test_cross_entropy_loss`。测试把 `'smoothing'` 轮换为 `[0.0, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L24)

<a id="rule-3ecbbd9cd4178"></a> `test_cross_entropy_loss`。测试把 `'vocab_size'` 轮换为 `[50257, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy.py#L26)

<a id="rule-3d5f409fdbe57"></a> `test_cross_entropy_loss_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.float32] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L14)

<a id="rule-432ad1ace782d"></a> `test_cross_entropy_loss_parallel`。测试把 `'inplace_backward'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L20)

<a id="rule-be97f9975dc55"></a> `test_cross_entropy_loss_parallel`。测试把 `'logit_scale'` 轮换为 `[1.0, 0.7]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L24)

<a id="rule-b0828a9a52305"></a> `test_cross_entropy_loss_parallel`。测试把 `'lse_square_scale'` 轮换为 `[0.01]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L23)

<a id="rule-6e6a8c384b3de"></a> `test_cross_entropy_loss_parallel`。测试把 `'precompute_lse'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L18)

<a id="rule-dd9a12a64c54a"></a> `test_cross_entropy_loss_parallel`。测试把 `'smoothing'` 轮换为 `[0.0, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L26)

<a id="rule-a794cebc80426"></a> `test_cross_entropy_loss_parallel`。测试把 `'vocab_size'` 轮换为 `[50264, 256 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L28)

<a id="rule-67367f4812ca7"></a> `test_cross_entropy_loss_parallel`。测试把 `'world_size'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/losses/test_cross_entropy_parallel.py#L31)

<a id="rule-b17ed860c7a3d"></a> `test_cross_entropy_lse_partial`。测试把 `'M'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L95)

<a id="rule-44f87a34259e6"></a> `test_cross_entropy_lse_partial`。测试把 `'N'` 轮换为 `[128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L94)

<a id="rule-50525a537d92d"></a> `test_cross_entropy_lse_partial`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L93)

<a id="rule-faa61c8c0a3cb"></a> `test_cross_entropy_lse_partial`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L96)

<a id="rule-0a8ffb08f4b96"></a> `test_cross_entropy_numerical_stability`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L161)

<a id="rule-279b157eb9c45"></a> `test_cross_entropy_weight_reduction`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L347)

<a id="rule-4e53c9819cd27"></a> `test_cross_entropy_weight_reduction`。测试把 `'M'` 轮换为 `[77, 289]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L342)

<a id="rule-fa15728b0be3d"></a> `test_cross_entropy_weight_reduction`。测试把 `'N'` 轮换为 `[1024, 32768, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L341)

<a id="rule-43df9881e7f8d"></a> `test_cross_entropy_weight_reduction`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L340)

<a id="rule-3d7873202efd7"></a> `test_cross_entropy_weight_reduction`。测试把 `'reduction'` 轮换为 `['none', 'mean', 'sum']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L343)

<a id="rule-0c10a3b163bb6"></a> `test_cross_entropy_weight_reduction`。测试把 `'use_compile'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cross_entropy.py#L344)

<a id="rule-42ad26571d6a8"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'batch_size'` 轮换为 `[12, 17, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L508)

<a id="rule-6df2267f60cdd"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'contiguous_kv'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L518)

<a id="rule-a28fec523a9de"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L513)

<a id="rule-76bb78142f7a0"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'kv_dtype'` 轮换为 `[torch.float16, torch.float8_e4m3fn]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L517)

<a id="rule-1aeafb277adff"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'kv_layout'` 轮换为 `['NHD']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L514)

<a id="rule-182731d984a12"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `[54, 2048, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L509)

<a id="rule-22f0764f044ea"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'num_kv_heads'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L511)

<a id="rule-941a035353dee"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'num_qo_heads'` 轮换为 `[4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L512)

<a id="rule-005c1837daf39"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L510)

<a id="rule-46c9cb1e93e50"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'pos_encoding_mode'` 轮换为 `['NONE', 'ROPE_LLAMA']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L515)

<a id="rule-6c15951f8c735"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。测试把 `'q_dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L516)

<a id="rule-f40c8a78b8fe6"></a> `test_cuda_graph_batch_decode_with_paged_kv_cache`。分支 `not contiguous_kv`。断言要求 `kv_data.stride(-4)` 不等于 `kv_data.shape[-3] * kv_data.shape[-2] * kv_data.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_batch_decode_kernels.py#L550)

<a id="rule-44a3cea48ffdd"></a> `test_cudnn_decode`。测试把 `'batch_size'` 轮换为 `[8, 16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L9)

<a id="rule-0e5a1bb5d9e9a"></a> `test_cudnn_decode`。测试把 `'is_cuda_graph_compatible'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L14)

<a id="rule-bb22f93c23f1f"></a> `test_cudnn_decode`。测试把 `'num_kv_heads'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L12)

<a id="rule-2daebe27e62c7"></a> `test_cudnn_decode`。测试把 `'num_qo_heads'` 轮换为 `[32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L13)

<a id="rule-7313084d497eb"></a> `test_cudnn_decode`。测试把 `'page_size'` 轮换为 `[16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L11)

<a id="rule-33fc9fa8235b6"></a> `test_cudnn_decode`。测试把 `'s_kv'` 轮换为 `[512, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_decode.py#L10)

<a id="rule-62732d7d35c1d"></a> `test_cudnn_prefill`。测试把 `'batch_size'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L10)

<a id="rule-f5e56d7b84348"></a> `test_cudnn_prefill`。测试把 `'causal'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L16)

<a id="rule-3971fb8d45b29"></a> `test_cudnn_prefill`。测试把 `'is_cuda_graph_compatible'` 轮换为 `[True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cudnn_prefill.py#L18)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
