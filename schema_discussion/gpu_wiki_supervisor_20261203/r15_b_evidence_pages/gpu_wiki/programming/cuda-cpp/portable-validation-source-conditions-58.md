# PORTABLE · 输入与测试条件（58）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-201a542d1d834"></a> `single_prefill_with_kv_cache`。分支 `is_float8(q)`。断言要求 `q.dtype` 等于 `k.dtype` 等于 `v.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1341)

<a id="rule-bb6eccf483179"></a> `single_prefill_with_kv_cache`。分支 `is_float8(q)`。断言要求 `q.shape[-1]` 等于 `k.shape[-1]` 等于 `v.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1342)

<a id="rule-33c12d92cd4a4"></a> `single_prefill_with_kv_cache`。分支 `is_float8(q)`。断言要求 `window_left` 等于 `-1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/prefill.py#L1340)

<a id="rule-16fc6d6a5a656"></a> `source_uses_gluon`。返回 `True` 的分支条件为 `(非（isinstance(node, ast.Import)）) and (isinstance(node, ast.ImportFrom)) and (module == 'triton.experimental' and any((alias.name == 'gluon' for alias in node.names)))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/inspection.py#L69)

<a id="rule-53fc41a8ac69f"></a> `source_uses_gluon`。返回 `True` 的分支条件为 `(非（isinstance(node, ast.Import)）) and (isinstance(node, ast.ImportFrom)) and (module == 'triton.experimental.gluon' or module.startswith('triton.experimental.gluon.'))`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/inspection.py#L73)

<a id="rule-b9111f81f3d1c"></a> `source_uses_gluon`。返回 `True` 的分支条件为 （`isinstance(node, ast.Import)`） 且 （`any((alias.name == 'triton.experimental.gluon' or alias.name.startswith('triton.experimental.gluon.') for alias in node.names))`）。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/task/source/inspection.py#L63)

<a id="rule-0daaf6a38efba"></a> `supports_tma`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_persistent_gemm.py#L15)

<a id="rule-e855d11ac8ab0"></a> `test`。断言要求 `num_tokens` 不超过 `num_max_tokens_per_rank`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L51)

<a id="rule-d31511306bb0b"></a> `test`。分支 `is_legacy_loaded and num_correctness_tests > 0`。断言要求 `torch.equal(fused_result, baseline_result)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L212)

<a id="rule-380047b7b8fd5"></a> `test.create_inputs`。分支 `not is_bf16xbf16`。断言要求 （`hidden % 128` 等于 `0`） 且 （`intermediate_hidden % 128` 等于 `0`）。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/test_mega_moe.py#L94)

<a id="rule-f2889ea10f91c"></a> `testB12xFusedMoe`。抛出 `ValueError` 的分支条件为 `activation_type` 不属于 `_ACT_STR`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1704)

<a id="rule-e71bf397e3ed3"></a> `testCuteDslFp4BlockScaleMoe`。抛出 `ValueError` 的分支条件为 `activation_type` 不等于 `ActivationType.Swiglu`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1437)

<a id="rule-9fcb539b4810b"></a> `testCutlassFusedMoe`。抛出 `ValueError` 的分支条件为 `(非（variant == 'base'）) and (非（variant == 'fp8'）) and (非（variant == 'nvfp4'）)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L1142)

<a id="rule-d2e91bc6ff588"></a> `testFusedQkRmsnormRope`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/norm.py#L1918)

<a id="rule-b37982f153198"></a> `testTrtllmFp4BlockScaleMoe`。抛出 `ValueError` 的分支条件为 `(非（fp4_mode == 'mxfp4_bf16'）) and (fp4_mode == 'mxfp4_mxfp8') and (num_tokens % 128 != 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe.py#L614)

<a id="rule-415bcbe3b2f65"></a> `test_a_dtype_must_be_bfloat16`。测试把 `'bad_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_bf16_fp4.py#L324)

<a id="rule-548857df9e775"></a> `test_act_mul_and_quant`。测试把 `'intermediate_size'` 轮换为 `[4608]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L43)

<a id="rule-33836f5b727c7"></a> `test_act_mul_and_quant`。测试把 `'num_batch'` 轮换为 `[128 * 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L42)

<a id="rule-325d095a54213"></a> `test_act_mul_and_quant`。测试把 `'use_output'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_act.py#L44)

<a id="rule-183f2a69c8c6e"></a> `test_against_fla`。返回 `True` 的分支条件为 以下条件不成立（`HAS_FLA`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L351)

<a id="rule-b006d00b01604"></a> `test_against_fla_with_state`。返回 `True` 的分支条件为 以下条件不成立（`HAS_FLA`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L390)

<a id="rule-661f69a8b32fc"></a> `test_algorithms_produce_same_topk_set`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1424)

<a id="rule-1d92258b9d317"></a> `test_algorithms_with_large_k`。测试把 `'algo'` 轮换为 `['auto', 'multi_cta', 'filtered']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_topk.py#L1451)

<a id="rule-fde973f405e0a"></a> `test_all_gather_matmul`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_all_gather_matmul.py#L85)

<a id="rule-4c91af3c2ef14"></a> `test_all_gemm`。断言要求 `testcase` 不等于 `'interleaved'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L350)

<a id="rule-ea38402989889"></a> `test_all_gemm`。断言要求 `testcase` 不等于 `'interleaved'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L350)

<a id="rule-4233172dec8f7"></a> `test_all_gemm`。断言要求 `testcase` 不等于 `'interleaved'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L350)

<a id="rule-28b5f18f25139"></a> `test_all_gemm`。返回 `False` 的分支条件为 以下条件不成立（`passed`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/python/cutlass/gemm/gemm_testbed.py#L421)

<a id="rule-e1b61706a1f01"></a> `test_all_gemm`。返回 `False` 的分支条件为 以下条件不成立（`passed`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/python/cutlass/gemm/gemm_testbed.py#L421)

<a id="rule-9f4410f162b17"></a> `test_all_gemm`。返回 `False` 的分支条件为 以下条件不成立（`passed`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/python/cutlass/gemm/gemm_testbed.py#L421)

<a id="rule-f6c9604bdf9f5"></a> `test_allreduce_rmsnorm_group_fp8_quant`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_group_fp8_quant.py#L381)

<a id="rule-9e39a5c8df81b"></a> `test_allreduce_rmsnorm_group_fp8_quant`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion_group_fp8_quant.py#L380)

<a id="rule-44a9473be3adb"></a> `test_allreduce_unified`。测试把 `'backend'` 轮换为 `['auto', 'trtllm', 'mnnvl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_unified_api.py#L291)

<a id="rule-c43f255cb5b62"></a> `test_allreduce_unified`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_unified_api.py#L289)

<a id="rule-c82768a837ba4"></a> `test_allreduce_unified`。测试把 `'fusion'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_unified_api.py#L288)

<a id="rule-4e9307cfe9235"></a> `test_allreduce_unified`。测试把 `'hidden_size'` 轮换为 `[2880, 7168]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_unified_api.py#L290)

<a id="rule-53f55a0ce28a6"></a> `test_allreduce_unified`。测试把 `'seq_lens'` 轮换为 `[[1], [4], [15], [27, 11, 24, 256], [127], [998, 2048]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_unified_api.py#L284)

<a id="rule-b40befed5e733"></a> `test_alltoall_correctness`。测试把 `'cp_size,batch_size,head_dim,stats_dim,dtype'` 轮换为 `CORRECTNESS_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_dcp_alltoall.py#L216)

<a id="rule-9833e6e0d03a9"></a> `test_append_mla_paged_kv_cache`。测试把 `'kv_len'` 轮换为 `kv_len_configs`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_page.py#L27)

<a id="rule-81dcbfa8b5403"></a> `test_append_mla_paged_kv_cache`。测试把 `'page_size'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_mla_page.py#L28)

<a id="rule-63f366e6324d9"></a> `test_append_paged_kv_cache`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_page.py#L7)

<a id="rule-16a39988cf269"></a> `test_apply_llama31_rope_inplace_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_llama31_rope_inplace_reference_correctness.py#L14)

<a id="rule-a13e7a15a4a1e"></a> `test_apply_llama31_rope_pos_ids_inplace_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_llama31_rope_pos_ids_inplace_reference_correctness.py#L15)

<a id="rule-e07cd084b2d4f"></a> `test_apply_llama31_rope_pos_ids_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_llama31_rope_pos_ids_reference_correctness.py#L15)

<a id="rule-07fd4fa5e7e85"></a> `test_apply_llama31_rope_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_llama31_rope_reference_correctness.py#L14)

<a id="rule-1a6c26105abb0"></a> `test_apply_rope_inplace_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_inplace_reference_correctness.py#L14)

<a id="rule-b39cbcd9a5406"></a> `test_apply_rope_pos_ids_inplace_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_pos_ids_inplace_reference_correctness.py#L15)

<a id="rule-48b20a41edebb"></a> `test_apply_rope_pos_ids_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_pos_ids_reference_correctness.py#L15)

<a id="rule-34135ee113e81"></a> `test_apply_rope_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[_ROPE_KWARGS, dict(nnz=12, batch_size=3, num_q_heads=6, num_k_heads=3, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_apply_rope_reference_correctness.py#L14)

<a id="rule-206c68798b1dd"></a> `test_apply_rotary_empty`。测试把 `'inplace'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L861)

<a id="rule-66e7057d51457"></a> `test_arithmetic_complex_complex`。断言要求 `out[0]` 等于 `a + b`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L359)

<a id="rule-d8132dec866f8"></a> `test_arithmetic_complex_complex`。断言要求 `out[1]` 等于 `a - b`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L360)

<a id="rule-66cfa311859f6"></a> `test_arithmetic_complex_complex`。断言要求 `out[2]` 等于 `a * b`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L361)

<a id="rule-23247a7a5e61e"></a> `test_arithmetic_complex_complex`。断言要求 `out[3]` 等于 `-a`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L362)

<a id="rule-020467d6bedb4"></a> `test_arithmetic_random_sweep`。断言要求 `abs(complex(out[i]) - expected)` 小于 `0.0001`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L425)

<a id="rule-09a17fb6ab4a3"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[0]` 等于 `a + 5.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L380)

<a id="rule-8ce68b5299338"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[1]` 等于 `5.0 + a`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L381)

<a id="rule-8f6aad3a3eed5"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[2]` 等于 `a - 5.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L382)

<a id="rule-550eda606aef3"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[3]` 等于 `5.0 - a`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L383)

<a id="rule-e656d323ac3bd"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[4]` 等于 `a * 2.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L384)

<a id="rule-54a7ce3a61326"></a> `test_arithmetic_with_float32_both_directions`。断言要求 `out[5]` 等于 `2.0 * a`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L385)

<a id="rule-ad3bcadb2f23c"></a> `test_arithmetic_with_python_scalar`。断言要求 `out[0]` 等于 `a + 7.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L398)

<a id="rule-077fcad3e22fa"></a> `test_arithmetic_with_python_scalar`。断言要求 `out[1]` 等于 `a * 3.0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L399)

<a id="rule-42820417e21d4"></a> `test_attention_decode_bf16`。测试把 `'block_size'` 轮换为 `[64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L72)

<a id="rule-4be2f02028c43"></a> `test_attention_decode_bf16`。测试把 `'head_dim'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L74)

<a id="rule-49cf7d2c22f15"></a> `test_attention_decode_bf16`。测试把 `'kv_head_q_head'` 轮换为 `[(1, 4), (1, 8), (2, 16), (4, 32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L73)

<a id="rule-8739d1f6726e5"></a> `test_attention_decode_bf16`。测试把 `'max_seq_kv'` 轮换为 `[1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L71)

<a id="rule-321378eae23d7"></a> `test_attention_decode_bf16`。测试把 `'new_kv_included'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L75)

<a id="rule-d03d4bd0b0161"></a> `test_attention_decode_bf16`。测试把 `'num_batch'` 轮换为 `[1, 16, 200]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L69)

<a id="rule-9ba1e36966302"></a> `test_attention_decode_bf16`。测试把 `'num_seq_q'` 轮换为 `[1, 2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L70)

<a id="rule-8e6697380c245"></a> `test_attention_decode_bf16`。测试把 `'splitk'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_decode_bf16.py#L76)

<a id="rule-dca668fac71a3"></a> `test_attention_prefill`。断言要求 `o_ret.data_ptr()` 等于 `o_buffer.data_ptr()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L288)

<a id="rule-935dec57e883b"></a> `test_attention_prefill`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `BASIC_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L235)

<a id="rule-58819c1986985"></a> `test_attention_prefill`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L237)

<a id="rule-814f0ba55305d"></a> `test_attention_prefill`。测试把 `'num_kv_heads'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L236)

<a id="rule-f2adcec482b2f"></a> `test_attention_prefill_alibi`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `ALIBI_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1329)

<a id="rule-54dab60d16b2b"></a> `test_attention_prefill_alibi`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1330)

<a id="rule-7c022fe27482e"></a> `test_attention_prefill_attention_sink`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `FUSION_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L677)

<a id="rule-0a4dfd0af11b2"></a> `test_attention_prefill_attention_sink`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L678)

<a id="rule-2335aacdf974e"></a> `test_attention_prefill_attention_sink_mha`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `SINK_MHA_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1207)

<a id="rule-2e945cba011ed"></a> `test_attention_prefill_attention_sink_mha`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1208)

<a id="rule-e68ec4622c10b"></a> `test_attention_prefill_bf16`。测试把 `'num_batch'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L124)

<a id="rule-0f83073be99dc"></a> `test_attention_prefill_bf16`。测试把 `'num_dim_qk'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L129)

<a id="rule-2665ebd2840ba"></a> `test_attention_prefill_bf16`。测试把 `'num_dim_v'` 轮换为 `[128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L130)

<a id="rule-6df040f62cea9"></a> `test_attention_prefill_bf16`。测试把 `'num_head_kv'` 轮换为 `[1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L128)

<a id="rule-b54ae195b0202"></a> `test_attention_prefill_bf16`。测试把 `'num_head_q'` 轮换为 `[4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L127)

<a id="rule-200dfd6d51aef"></a> `test_attention_prefill_bf16`。测试把 `'num_seq_kv'` 轮换为 `[2007, 3907]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L126)

<a id="rule-0a6445a7c72c4"></a> `test_attention_prefill_bf16`。测试把 `'num_seq_q'` 轮换为 `[2007, 3907]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L125)

<a id="rule-2545b8e8dfed9"></a> `test_attention_prefill_bf16`。测试把 `'use_output'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_attention_prefill_bf16.py#L131)

<a id="rule-24b5d27928912"></a> `test_attention_prefill_fp16`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `FP16_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L740)

<a id="rule-16b7b409d82f9"></a> `test_attention_prefill_fp16`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L741)

<a id="rule-55dab902f6b25"></a> `test_attention_prefill_head_dim_64`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `HEAD64_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L924)

<a id="rule-5f681e3ffdf99"></a> `test_attention_prefill_head_dim_64`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L925)

<a id="rule-4ccc2c053a08f"></a> `test_attention_prefill_logits_transform`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `FUSION_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L449)

<a id="rule-085ec054fb5a1"></a> `test_attention_prefill_logits_transform`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L450)

<a id="rule-92bd19d13c6e1"></a> `test_attention_prefill_output_transform`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `FUSION_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L392)

<a id="rule-05e4f4fd1ecdd"></a> `test_attention_prefill_output_transform`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L393)

<a id="rule-86f127cd8575c"></a> `test_attention_prefill_rpe`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `RPE_SHAPE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1461)

<a id="rule-f411cdb91d39b"></a> `test_attention_prefill_rpe`。测试把 `'causal'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L1462)

<a id="rule-b4e2221b3c76e"></a> `test_attention_prefill_sigmoid_bias`。测试把 `'batch_size,qo_len,kv_len'` 轮换为 `[(1, 128, 128), (9, 256, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_modular_fmha_prefill.py#L502)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
