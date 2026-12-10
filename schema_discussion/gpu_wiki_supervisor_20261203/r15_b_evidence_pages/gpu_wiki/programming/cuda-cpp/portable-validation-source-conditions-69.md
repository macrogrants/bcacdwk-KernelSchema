# PORTABLE · 输入与测试条件（69）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-5739a126d14c8"></a> `test_decode_pretranspose_pool_noncontiguous_state`。测试把 `'page_gap'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_pretranspose_noncontiguous_pool.py#L36)

<a id="rule-74583cc93c55d"></a> `test_deepep_input_fromat_group_gemm_blockwise_fp8`。测试把 `'actual_m'` 轮换为 `[30]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L176)

<a id="rule-ecfbd5ceb0dd1"></a> `test_deepep_input_fromat_group_gemm_blockwise_fp8`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L179)

<a id="rule-59a7f9b836c7a"></a> `test_deepep_input_fromat_group_gemm_blockwise_fp8`。测试把 `'m'` 轮换为 `[1280]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L177)

<a id="rule-7e06c263afebe"></a> `test_deepep_input_fromat_group_gemm_blockwise_fp8`。测试把 `'n'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L178)

<a id="rule-59686ef89bf4a"></a> `test_deepep_input_fromat_group_gemm_blockwise_fp8`。测试把 `'num_group'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_group_gemm_blockwise.py#L175)

<a id="rule-f075f01f2527c"></a> `test_deepseek_ngroup1_block_per_token_routing`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu, id='Swiglu'), pytest.param(ActivationType.Relu2, id='Relu2')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1197)

<a id="rule-96cec4e28c0bf"></a> `test_deepseek_ngroup1_block_per_token_routing`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1096)

<a id="rule-7c684394229b3"></a> `test_deepseek_ngroup1_block_per_token_routing`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1097)

<a id="rule-44b13efc76361"></a> `test_deepseek_ngroup1_block_per_token_routing`。测试把 `'num_tokens'` 轮换为 `[8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1095)

<a id="rule-f41e383fcc516"></a> `test_deepseekv3_routing`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L164)

<a id="rule-9fb6efd1dfded"></a> `test_deepseekv3_routing`。测试把 `'intermediate_size'` 轮换为 `[2688, 2048, 1024, 768, 512, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L165)

<a id="rule-246151d6384a0"></a> `test_deepseekv3_routing`。测试把 `'num_tokens'` 轮换为 `[8, 768, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L163)

<a id="rule-e73863f1aa57e"></a> `test_deepseekv3_routing`。测试把 `'routing_logits_dtype'` 轮换为 `[pytest.param(torch.float32, id='FP32_logits')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L333)

<a id="rule-7713f66d83c38"></a> `test_derive_tensor_split_pairs_matches_eager_signature`。断言要求 `derived[name]` 等于 `unified`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L540)

<a id="rule-e9466ab06ad7d"></a> `test_derive_tensor_split_pairs_matches_eager_signature`。断言要求 `name` 属于 `derived`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L539)

<a id="rule-b4aa99cd5f85c"></a> `test_derive_tensor_split_pairs_matches_eager_signature`。断言要求 `unified` 属于 `params`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_cache.py#L544)

<a id="rule-b4db479db1a1b"></a> `test_determinism`。断言要求 `diff_12` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L578)

<a id="rule-981be3fba4c28"></a> `test_determinism`。断言要求 `diff_13` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L579)

<a id="rule-58514bbf548ea"></a> `test_device_histogram_basic_use`。测试把 `'dtype,num_samples'` 轮换为 `dtype_size_pairs`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_histogram.py#L93)

<a id="rule-bef2f4d3c5e52"></a> `test_device_reduce`。测试把 `'dtype,num_items,op'` 轮换为 `reduce_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_reduce.py#L71)

<a id="rule-93ebe067d2fc5"></a> `test_device_sum_map_mul2_cp_array_it`。测试把 `'value_type_name_pair'` 轮换为 `[('int32', 'int32'), ('int64', 'int32'), ('int32', 'int64')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_reduce.py#L294)

<a id="rule-aa3ab6759f36d"></a> `test_device_sum_map_mul_map_mul_count_it`。测试把 `('fac_out', 'fac_mid', 'vtn_out', 'vtn_mid', 'vtn_inp')` 轮换为 `[(3, 2, 'int32', 'int32', 'int32'), (2, 2, 'float64', 'float32', 'int16')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_reduce.py#L258)

<a id="rule-2623ae939f903"></a> `test_different_decay_values`。断言要求 `diff` 大于 `0.0001`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_lightning_attn.py#L262)

<a id="rule-100b3cdb8f390"></a> `test_different_heads`。测试把 `'H'` 轮换为 `[8, 16, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L142)

<a id="rule-49d1374547448"></a> `test_download_cubin_cmd_mocked`。断言要求 `'All cubin download tasks completed successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L102)

<a id="rule-ff5e38b1cb7f1"></a> `test_download_cubin_flag_mocked`。断言要求 `'All cubin download tasks completed successfully'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L75)

<a id="rule-8e960816b5081"></a> `test_dropout_layer_norm_eval`。测试把 `'hidden_size'` 轮换为 `[768, 1024, 1280, 1536, 1600, 2048, 2560, 3072, 4096, 5120]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L176)

<a id="rule-ffd14eaee8182"></a> `test_dropout_layer_norm_eval`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L170)

<a id="rule-46cc493a01a3f"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L956)

<a id="rule-2bfae8a4cd604"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L952)

<a id="rule-b32f37478d163"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'has_x1'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L954)

<a id="rule-07f4f1887315d"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L966)

<a id="rule-dfef03ecf2bf7"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'is_rms_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L948)

<a id="rule-4579ceb9001be"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'tied_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L950)

<a id="rule-9675ae752a096"></a> `test_dropout_layer_norm_parallel_residual_prenorm_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L958)

<a id="rule-988ebb4bcf0f4"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L747)

<a id="rule-1ac0e88f5699d"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L743)

<a id="rule-c0037bf77cc4a"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'has_x1'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L745)

<a id="rule-ee1afaa55063a"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L757)

<a id="rule-4cf1480758f57"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'is_rms_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L739)

<a id="rule-22e57d1a8f40b"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'tied_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L741)

<a id="rule-a7b08366ea743"></a> `test_dropout_layer_norm_parallel_residual_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L749)

<a id="rule-0b49f2622780e"></a> `test_dropout_layer_norm_prenorm_eval`。测试把 `'hidden_size'` 轮换为 `[768, 1024, 1280, 1536, 1600, 2048, 2560, 3072, 4096, 5120]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L370)

<a id="rule-524afb64d8f0c"></a> `test_dropout_layer_norm_prenorm_eval`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L364)

<a id="rule-fceff60440b87"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L221)

<a id="rule-48d931af97785"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'has_colscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L218)

<a id="rule-124bc9ad42426"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L220)

<a id="rule-321b0082d7ea3"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'has_rowscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L219)

<a id="rule-2215344e4e912"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L234)

<a id="rule-5bf39ac9ddfe7"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'is_rms_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L217)

<a id="rule-40cd83cb5c352"></a> `test_dropout_layer_norm_prenorm_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L222)

<a id="rule-1c62891b47505"></a> `test_dropout_layer_norm_subset_prenorm_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L575)

<a id="rule-8de1f591d3e30"></a> `test_dropout_layer_norm_subset_prenorm_training`。测试把 `'has_colscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L573)

<a id="rule-604d4e3b70445"></a> `test_dropout_layer_norm_subset_prenorm_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L574)

<a id="rule-cded6eff11f5a"></a> `test_dropout_layer_norm_subset_prenorm_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L587)

<a id="rule-d50ec633a036a"></a> `test_dropout_layer_norm_subset_prenorm_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L576)

<a id="rule-a713ad946444e"></a> `test_dropout_layer_norm_subset_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L418)

<a id="rule-107f1872abf57"></a> `test_dropout_layer_norm_subset_training`。测试把 `'has_colscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L416)

<a id="rule-ff34e88ffc318"></a> `test_dropout_layer_norm_subset_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L417)

<a id="rule-7b55b0fb6c8f9"></a> `test_dropout_layer_norm_subset_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L430)

<a id="rule-f175ebd9e081d"></a> `test_dropout_layer_norm_subset_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L419)

<a id="rule-e7d4ec4c0c257"></a> `test_dropout_layer_norm_training`。测试把 `'dropout_p'` 轮换为 `[0.37, 0.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L37)

<a id="rule-f132890183d85"></a> `test_dropout_layer_norm_training`。测试把 `'has_colscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L31)

<a id="rule-21e40a5f348a7"></a> `test_dropout_layer_norm_training`。测试把 `'has_residual'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L35)

<a id="rule-de2a1dc2766ca"></a> `test_dropout_layer_norm_training`。测试把 `'has_rowscale'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L33)

<a id="rule-27f83293b1b40"></a> `test_dropout_layer_norm_training`。测试把 `'hidden_size'` 轮换为 `[192, 256, 384, 768, 1024, 1280, 1536, 1600, 2048, 2560, 3000, 3072, 4096, 5120, 6144]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L47)

<a id="rule-8c8cb43caa441"></a> `test_dropout_layer_norm_training`。测试把 `'is_rms_norm'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L30)

<a id="rule-36e7ca27346b6"></a> `test_dropout_layer_norm_training`。测试把 `'weight_dtype'` 轮换为 `[torch.float32, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/ops/test_dropout_layer_norm.py#L39)

<a id="rule-0976fd66c717a"></a> `test_dsv3_fused_routing_op`。测试把 `'bias_type'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L427)

<a id="rule-7706c7037a975"></a> `test_dsv3_fused_routing_op`。测试把 `'data_type'` 轮换为 `[torch.float32, torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L426)

<a id="rule-329b98ce79541"></a> `test_dsv3_fused_routing_op`。测试把 `'n_group'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L424)

<a id="rule-f68b55d78ae9a"></a> `test_dsv3_fused_routing_op`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L422)

<a id="rule-dae2268c88cd5"></a> `test_dsv3_fused_routing_op`。测试把 `'num_tokens'` 轮换为 `[1, 8, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L421)

<a id="rule-acd89a57f3235"></a> `test_dsv3_fused_routing_op`。测试把 `'topk'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L423)

<a id="rule-29920e3eba183"></a> `test_dsv3_fused_routing_op`。测试把 `'topk_group'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L425)

<a id="rule-da81467932b34"></a> `test_dsv3_router_gemm_op`。测试把 `'launch_with_pdl'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_router_gemms.py#L22)

<a id="rule-4051bc40bd3d7"></a> `test_dsv3_router_gemm_op`。测试把 `'num_tokens'` 轮换为 `[1, 2, 3, 5, 8, 13, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_router_gemms.py#L13)

<a id="rule-c2d19b30f9056"></a> `test_dyn_block_kernel_routing`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L995)

<a id="rule-bcd5f06ee3ffd"></a> `test_dyn_block_kernel_routing`。测试把 `'hidden_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L950)

<a id="rule-4d11080140f7c"></a> `test_dyn_block_kernel_routing`。测试把 `'intermediate_size'` 轮换为 `[512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L951)

<a id="rule-80394e393c66e"></a> `test_dyn_block_kernel_routing`。测试把 `'moe_impl'` 轮换为 `[pytest.param(FP8BlockScaleMoe(fp8_quantization_type=QuantMode.FP8_BLOCK_SCALE_DEEPSEEK), id='FP8_Block_DeepSeek')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L952)

<a id="rule-80ca2edb9fcd3"></a> `test_dyn_block_kernel_routing`。测试把 `'num_tokens'` 轮换为 `[5, 8, 12, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L945)

<a id="rule-2bff33f4861ce"></a> `test_e2m1_dequantization`。测试把 `'backend'` 轮换为 `FP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L274)

<a id="rule-a71c5c925fff6"></a> `test_e2m1_dequantization`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L277)

<a id="rule-fa8fcf1fafeb9"></a> `test_e2m1_dequantization`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L276)

<a id="rule-3b7e0c2cc2110"></a> `test_e2m1_dequantization`。测试把 `'sf_use_ue8m0'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L278)

<a id="rule-15385fe200703"></a> `test_e2m1_dequantization`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L275)

<a id="rule-95d962865f85a"></a> `test_embedding_parallel`。测试把 `'dim'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L23)

<a id="rule-1665657984aa3"></a> `test_embedding_parallel`。测试把 `'dtype'` 轮换为 `[torch.float16] + ([torch.bfloat16] if is_sm8x else [])`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L15)

<a id="rule-bb61ac5b9d13d"></a> `test_embedding_parallel`。测试把 `'has_pos_emb'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L21)

<a id="rule-171e9311b5006"></a> `test_embedding_parallel`。测试把 `'sequence_parallel'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L19)

<a id="rule-de1c731d4d200"></a> `test_embedding_parallel`。测试把 `'world_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/modules/test_embedding_parallel.py#L17)

<a id="rule-505933be08cd8"></a> `test_export_compile_commands_mocked`。断言要求 `'Successfully exported 2 compile commands'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L259)

<a id="rule-661fc4546f179"></a> `test_export_compile_commands_mocked`。断言要求 `commands[0]['file']` 等于 `'kernel_a.cu'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L269)

<a id="rule-1f9f086c88a5b"></a> `test_export_compile_commands_mocked`。断言要求 `commands[1]['file']` 等于 `'kernel_b.cu'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L270)

<a id="rule-737572e4414cd"></a> `test_export_compile_commands_mocked`。断言要求 `len(commands)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L268)

<a id="rule-7ff522dedd5e2"></a> `test_export_compile_commands_mocked`。断言要求 `output_file.exists()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L260)

<a id="rule-67d79846dc5d0"></a> `test_export_compile_commands_no_modules`。断言要求 `'No modules found'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L313)

<a id="rule-fa8111b7bf60c"></a> `test_export_compile_commands_no_modules`。断言要求 以下条件不成立（`output_file.exists()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L315)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
