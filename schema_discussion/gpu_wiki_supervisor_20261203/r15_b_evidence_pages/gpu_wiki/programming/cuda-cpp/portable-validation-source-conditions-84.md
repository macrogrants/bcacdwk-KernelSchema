# PORTABLE · 输入与测试条件（84）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-d54c55169cb12"></a> `test_mm_mxfp8`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L192)

<a id="rule-d90941a75ca44"></a> `test_mm_mxfp8`。测试把 `'k'` 轮换为 `[128, 256, 512, 1024, 2048, 2560, 3200]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L191)

<a id="rule-1cd8042844226"></a> `test_mm_mxfp8`。测试把 `'m'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L189)

<a id="rule-84dcee7fd2290"></a> `test_mm_mxfp8`。测试把 `'n'` 轮换为 `[128, 256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L190)

<a id="rule-843bff9e86c38"></a> `test_mm_mxfp8`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L194)

<a id="rule-c295a58b5a75c"></a> `test_mm_mxfp8_find_minimum_cosine_similarity`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L305)

<a id="rule-1dc3be55f9784"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'backend'` 轮换为 `['cutlass', 'cute-dsl', 'trtllm', 'auto']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L220)

<a id="rule-8fd296cb27378"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'input_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L218)

<a id="rule-1c844e354ee28"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L217)

<a id="rule-657434214231d"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'k'` 轮换为 `[4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L216)

<a id="rule-e3429f01d6709"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'m'` 轮换为 `[128, 256, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L214)

<a id="rule-3a348e9a4a8a3"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'n'` 轮换为 `[2688, 5376, 8192, 12288, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L215)

<a id="rule-949dd442f52a4"></a> `test_mm_mxfp8_large_dimensions`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L219)

<a id="rule-6a1f684f76ce8"></a> `test_mm_mxfp8_realistic_model_statistics`。测试把 `'input_std,weight_std'` 轮换为 `[(0.1, 0.02), (0.5, 0.1), (1.0, 1.0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L374)

<a id="rule-1769de60bfb75"></a> `test_mm_mxfp8_realistic_model_statistics`。测试把 `'k'` 轮换为 `[4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L373)

<a id="rule-baf5dfd5ff6a7"></a> `test_mm_mxfp8_realistic_model_statistics`。测试把 `'m'` 轮换为 `[256, 512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L371)

<a id="rule-f8dcdf261a6ab"></a> `test_mm_mxfp8_realistic_model_statistics`。测试把 `'n'` 轮换为 `[4096, 14336]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L372)

<a id="rule-22f93864f344c"></a> `test_mm_mxfp8_scale_1d_tensor_interpretation`。测试把 `'m'` 轮换为 `[128, 256, 512, 1024, 2048, 4096, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L562)

<a id="rule-60a21e2bca5e4"></a> `test_mm_mxfp8_small_m`。测试把 `'m,n,k'` 轮换为 `[(4, 6144, 4096), (8, 6144, 4096), (16, 6144, 4096), (32, 2688, 1856), (32, 1856, 2688), (32, 2688, 4096), (32, 5376, 4096)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_mxfp8.py#L238)

<a id="rule-3926b699775a4"></a> `test_mnnvl_allreduce_custom_communicator`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce_custom_comm.py#L228)

<a id="rule-a4831782fb2eb"></a> `test_mnnvl_allreduce_legacy`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L996)

<a id="rule-cd4ef48e08fce"></a> `test_mnnvl_allreduce_legacy`。测试把 `'fusion'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L995)

<a id="rule-c8a700a5d5d1d"></a> `test_mnnvl_allreduce_legacy`。测试把 `'hidden_size'` 轮换为 `[2048, 4096, 5120, 7168, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L997)

<a id="rule-e3b479d3eb7ba"></a> `test_mnnvl_allreduce_legacy`。测试把 `'seq_lens'` 轮换为 `[[1], [4], [15], [27, 11, 24], [127]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L994)

<a id="rule-8976db0fa3677"></a> `test_mnnvl_allreduce_quant_unified`。测试把 `'seq_lens,pattern,strategy,dtype,hidden_size,layout_codes'` 轮换为 `MNNVL_QUANT_TEST_CASES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L789)

<a id="rule-4dcce6b7096f4"></a> `test_mnnvl_allreduce_refactored`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L983)

<a id="rule-260d1060afdd4"></a> `test_mnnvl_allreduce_refactored`。测试把 `'fusion'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L982)

<a id="rule-7c5bac65e61b5"></a> `test_mnnvl_allreduce_refactored`。测试把 `'hidden_size'` 轮换为 `[2880, 5120, 7168, 8192, 16384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L984)

<a id="rule-9dbdbd5e081ab"></a> `test_mnnvl_allreduce_refactored`。测试把 `'seq_lens'` 轮换为 `[[1], [4], [15], [27, 11, 24, 256], [127], [998, 2048]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L978)

<a id="rule-09cbfffdab0f7"></a> `test_mnnvl_allreduce_sentinel_patterns`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L1022)

<a id="rule-96a7bbdb70005"></a> `test_mnnvl_allreduce_sentinel_patterns`。测试把 `'fusion'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L1021)

<a id="rule-3b599a6a6cec1"></a> `test_mnnvl_allreduce_sentinel_patterns`。测试把 `'hidden_size'` 轮换为 `[2880, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L1023)

<a id="rule-70d9931ddd914"></a> `test_mnnvl_allreduce_sentinel_patterns`。测试把 `'seq_lens'` 轮换为 `[[4], [16, 64]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L1020)

<a id="rule-40acdc62bf4a9"></a> `test_mnnvl_custom_communicator`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_mnnvl_custom_comm.py#L167)

<a id="rule-aeb4d023621c2"></a> `test_mnnvl_nvfp4_rejects_fp32`。测试把 `'strategy'` 轮换为 `[trtllm_mnnvl_ar.MNNVLAllreduceFusionStrategy.ONESHOT, trtllm_mnnvl_ar.MNNVLAllreduceFusionStrategy.TWOSHOT]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_mnnvl_allreduce.py#L916)

<a id="rule-8e3bcf97a0bfe"></a> `test_moe`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu, ActivationType.SwigluStep]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L387)

<a id="rule-1f6c1263af3b6"></a> `test_moe`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L382)

<a id="rule-0a96401e074de"></a> `test_moe`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L383)

<a id="rule-f75d9a6eb487c"></a> `test_moe`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L386)

<a id="rule-e3d1ac3987334"></a> `test_moe`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L384)

<a id="rule-af179a1a1ba8b"></a> `test_moe`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L385)

<a id="rule-8a45fd29c4ea3"></a> `test_moe_a2a_dispatch_combine`。分支 `enable_real_math`。断言要求 `intermediate_size` 对象不同于 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L1249)

<a id="rule-7d32a7e2ee6c3"></a> `test_moe_alltoall_dispatch_larger_payloads_single_gpu`。测试把 `'world_size,num_tokens,vector_dim,num_payloads'` 轮换为 `LARGER_PAYLOADS_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L471)

<a id="rule-8230240c2b3dd"></a> `test_moe_alltoall_multi_rank_single_gpu`。测试把 `'world_size,input_entry_per_rank,vector_dim,dtype'` 轮换为 `MULTI_RANK_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L162)

<a id="rule-b7b68013ccce8"></a> `test_moe_alltoall_multi_rank_single_gpu`。测试把 `'world_size,num_tokens,vector_dim'` 轮换为 `MULTI_RANK_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L426)

<a id="rule-25ac3f7a59cfb"></a> `test_moe_alltoall_prepare_indices`。测试把 `'ep_rank,ep_size,expert_count,top_k,max_token_count_per_rank,use_real_rank_token_count_cumsum'` 轮换为 `PREPARE_INDICES_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L319)

<a id="rule-acb7806570ef9"></a> `test_moe_alltoall_single_gpu`。测试把 `'input_entry_count,output_entry_count,vector_dim,send_recv_count,dtype'` 轮换为 `SINGLE_GPU_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L105)

<a id="rule-2163e84121202"></a> `test_moe_alltoall_single_gpu`。测试把 `'num_tokens,vector_dim,num_experts,top_k'` 轮换为 `SINGLE_GPU_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L197)

<a id="rule-c9d4eec6a15eb"></a> `test_moe_bf16_mxfp4`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1684)

<a id="rule-327c8413ad386"></a> `test_moe_bf16_mxfp4`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1675)

<a id="rule-fca52244b1a19"></a> `test_moe_bf16_mxfp4`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1676)

<a id="rule-832291bd5cf7d"></a> `test_moe_bf16_mxfp4`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1679)

<a id="rule-8da65cbed6c26"></a> `test_moe_bf16_mxfp4`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1677)

<a id="rule-d93f6e3bfb054"></a> `test_moe_bf16_mxfp4`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1678)

<a id="rule-edcf760ef0d53"></a> `test_moe_bf16_mxfp4`。测试把 `('alpha', 'beta', 'limit')` 轮换为 `[(None, None, None), (0.5, 0.0, 7.0), (1.702, 1.0, 7.0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1680)

<a id="rule-36c2e7a41f4f3"></a> `test_moe_bf16_mxfp4_hopper_activations`。测试把 `'batch_size,hidden_size,num_experts,top_k,intermediate_size,alpha,beta,limit'` 轮换为 `W4A16_ACTIVATION_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2837)

<a id="rule-8f7e0ad90e3e8"></a> `test_moe_bf16_mxfp4_hopper_correctness`。测试把 `'batch_size,hidden_size,num_experts,top_k,intermediate_size'` 轮换为 `W4A16_CORRECTNESS_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2796)

<a id="rule-3ef52c943fbfc"></a> `test_moe_bf16_mxfp4_hopper_coverage`。测试把 `'batch_size,hidden_size,num_experts,top_k,intermediate_size'` 轮换为 `W4A16_COVERAGE_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2813)

<a id="rule-2ecd648991b87"></a> `test_moe_combine_multi_rank_single_gpu`。测试把 `'world_size,num_tokens,vector_dim,top_k,dtype,payload_in_workspace,quant_mode,sf_layout,use_lora'` 轮换为 `[(*x, *y, False) for x, y in itertools.product(COMBINE_PARAMS, QUANT_PARAMS)] + LORA_COMBINE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L630)

<a id="rule-5651a1dbd2130"></a> `test_moe_expert_parallel`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L808)

<a id="rule-a129a3f95f51a"></a> `test_moe_expert_parallel`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L809)

<a id="rule-044fca8128255"></a> `test_moe_expert_parallel`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L812)

<a id="rule-aa3d0b2b4219f"></a> `test_moe_expert_parallel`。测试把 `'num_experts'` 轮换为 `EP_NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L810)

<a id="rule-ce4a3b1cf7067"></a> `test_moe_expert_parallel`。测试把 `'top_k'` 轮换为 `EP_TOP_K`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L811)

<a id="rule-1a24bf4d3f5fc"></a> `test_moe_finalize_allreduce_unified_api`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L256)

<a id="rule-ef0ea139d5094"></a> `test_moe_finalize_allreduce_unified_api`。测试把 `'seq_len,top_k,use_shared_expert'` 轮换为 `[(1, 8, True), (16, 8, True), (16, 8, False), (128, 4, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L257)

<a id="rule-6fa005a4459d1"></a> `test_moe_finalize_allreduce_unified_api`。测试把 `'weight_bias'` 轮换为 `[0.0, 1.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L266)

<a id="rule-06faac154e5f5"></a> `test_moe_finalize_allreduce_unified_api`。测试把 `'world_size'` 轮换为 `[2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_fusion_moe_unified_api.py#L255)

<a id="rule-8e9a8dbaea8d1"></a> `test_moe_fp8`。测试把 `'activation_type'` 轮换为 `[ActivationType.Swiglu, ActivationType.SwigluStep]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L541)

<a id="rule-a98a032e52924"></a> `test_moe_fp8`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L535)

<a id="rule-043a3dd5e7031"></a> `test_moe_fp8`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L536)

<a id="rule-942d5d191fb72"></a> `test_moe_fp8`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L539)

<a id="rule-27209f4cda33c"></a> `test_moe_fp8`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L537)

<a id="rule-69d9849947936"></a> `test_moe_fp8`。测试把 `'otype, wtype'` 轮换为 `[(torch.float16, torch.float8_e4m3fn)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L540)

<a id="rule-f13d16ed53960"></a> `test_moe_fp8`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L538)

<a id="rule-8374e9673ff7f"></a> `test_moe_fp8_block_scaling`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1320)

<a id="rule-f7b19aca194da"></a> `test_moe_fp8_block_scaling`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1229)

<a id="rule-f26860ee53363"></a> `test_moe_fp8_block_scaling`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1230)

<a id="rule-2f8e56fce7e3d"></a> `test_moe_fp8_block_scaling`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1233)

<a id="rule-d55c0ed21843f"></a> `test_moe_fp8_block_scaling`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1231)

<a id="rule-9525ab373d3f3"></a> `test_moe_fp8_block_scaling`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1232)

<a id="rule-c2f0731c50432"></a> `test_moe_gelu_tanh`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L486)

<a id="rule-d801449b4c185"></a> `test_moe_gelu_tanh`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L487)

<a id="rule-53a57915572c0"></a> `test_moe_gelu_tanh`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L490)

<a id="rule-14353e6fc2432"></a> `test_moe_gelu_tanh`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L488)

<a id="rule-ef2120100a51b"></a> `test_moe_gelu_tanh`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L489)

<a id="rule-4300b9745a390"></a> `test_moe_local_gather`。测试把 `'ep_rank,ep_size,expert_count,top_k,max_token_count_per_rank'` 轮换为 `LOCAL_GATHER_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_alltoall.py#L428)

<a id="rule-2538a8209dcf8"></a> `test_moe_lora_delta`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu, id='Swiglu')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1972)

<a id="rule-bf50178342958"></a> `test_moe_lora_delta`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1913)

<a id="rule-8d19719afa06a"></a> `test_moe_lora_delta`。测试把 `'intermediate_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1914)

<a id="rule-7f6f7f2c563e0"></a> `test_moe_lora_delta`。测试把 `'num_tokens'` 轮换为 `[8, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1912)

<a id="rule-d4c72927ee67d"></a> `test_moe_mxfp8_mxfp4`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1429)

<a id="rule-d024b5b69bcc5"></a> `test_moe_mxfp8_mxfp4`。测试把 `'batch_size'` 轮换为 `BATCH_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1419)

<a id="rule-fbf1afe9a6fd3"></a> `test_moe_mxfp8_mxfp4`。测试把 `'hidden_size'` 轮换为 `HIDDEN_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1420)

<a id="rule-dda34df5936ed"></a> `test_moe_mxfp8_mxfp4`。测试把 `'intermediate_size'` 轮换为 `INTERMEDIATE_SIZES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1423)

<a id="rule-7646ba4d4994f"></a> `test_moe_mxfp8_mxfp4`。测试把 `'num_experts'` 轮换为 `NUM_EXPERTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1421)

<a id="rule-020cc1019fa2b"></a> `test_moe_mxfp8_mxfp4`。测试把 `'otype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1424)

<a id="rule-f9548a7afea5f"></a> `test_moe_mxfp8_mxfp4`。测试把 `'top_k'` 轮换为 `TOP_K_VALUES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1422)

<a id="rule-5958123fa447d"></a> `test_moe_mxfp8_mxfp4`。测试把 `('alpha', 'beta', 'limit')` 轮换为 `[(None, None, None), (0.5, 0.0, 7.0), (1.702, 1.0, 7.0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1425)

<a id="rule-0f3d101f9c664"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。在当前调用的 device 上查询实际 compute capability，由后续比较或分发选分支；返回的是运行设备的 major/minor。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2484)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
