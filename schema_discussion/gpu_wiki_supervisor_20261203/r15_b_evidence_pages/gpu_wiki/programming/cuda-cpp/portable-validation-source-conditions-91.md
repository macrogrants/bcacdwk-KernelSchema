# PORTABLE · 输入与测试条件（91）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-56b6659b7d900"></a> `test_routing_dtype_flexibility`。测试把 `'routing_logits_dtype'` 轮换为 `[pytest.param(torch.bfloat16, id='BF16_logits'), pytest.param(torch.float32, id='FP32_logits')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1350)

<a id="rule-63284d2e67ba1"></a> `test_routing_replay_out`。测试把 `'data_type'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L595)

<a id="rule-984e584ed60a0"></a> `test_routing_replay_out`。测试把 `'n_group'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L593)

<a id="rule-894f24c498014"></a> `test_routing_replay_out`。测试把 `'num_experts'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L591)

<a id="rule-61172c4a04ccc"></a> `test_routing_replay_out`。测试把 `'num_tokens'` 轮换为 `[1, 7, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L590)

<a id="rule-3e690e78504b8"></a> `test_routing_replay_out`。测试把 `'topk'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L592)

<a id="rule-1481881b94b2f"></a> `test_routing_replay_out`。测试把 `'topk_group'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L594)

<a id="rule-17f8fba50c25d"></a> `test_routing_replay_out_extended`。测试把 `'data_type'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L509)

<a id="rule-542a1997bf1ef"></a> `test_routing_replay_out_extended`。测试把 `'n_group'` 轮换为 `[1, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L507)

<a id="rule-812d9f0c375b7"></a> `test_routing_replay_out_extended`。测试把 `'num_experts'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L505)

<a id="rule-95586a081af78"></a> `test_routing_replay_out_extended`。测试把 `'num_tokens'` 轮换为 `[1, 8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L504)

<a id="rule-ce678e9763118"></a> `test_routing_replay_out_extended`。测试把 `'topk'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L506)

<a id="rule-3a73eda9a6120"></a> `test_routing_replay_out_extended`。测试把 `'topk_group'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/model_optimizations/test_dsv3_fused_routing.py#L508)

<a id="rule-9386145afcd1f"></a> `test_sampling`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L179)

<a id="rule-1cece30be9cf9"></a> `test_sampling`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L180)

<a id="rule-bff8e49a6256e"></a> `test_sampling_different_seed_offset_produces_different_results`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1022)

<a id="rule-45df973454bfd"></a> `test_sampling_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L80)

<a id="rule-da19d47562452"></a> `test_sampling_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L79)

<a id="rule-5d5ffad67521a"></a> `test_sampling_freq`。测试把 `'zero_ratio'` 轮换为 `[0.0, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L88)

<a id="rule-b9150c187e2a6"></a> `test_sampling_from_logits`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L192)

<a id="rule-0f238e0e73be6"></a> `test_sampling_from_logits`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L193)

<a id="rule-a7fec7fd00980"></a> `test_sampling_from_logits_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L204)

<a id="rule-f62370885872e"></a> `test_sampling_from_logits_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L203)

<a id="rule-8fdba969ae592"></a> `test_sampling_from_logits_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=64), dict(batch_size=4, vocab_size=96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_sampling_from_logits_reference_correctness.py#L11)

<a id="rule-87bed2e21cd3d"></a> `test_sampling_from_logits_seed_offset_reproducibility`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1001)

<a id="rule-c06e8e5e6d31f"></a> `test_sampling_from_logits_seed_offset_reproducibility`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1002)

<a id="rule-d13882f248bd6"></a> `test_sampling_from_probs_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(batch_size=4, vocab_size=32), dict(batch_size=4, vocab_size=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_sampling_from_probs_reference_correctness.py#L11)

<a id="rule-b64eb963e62e4"></a> `test_sampling_from_probs_seed_offset_reproducibility`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L979)

<a id="rule-ae04031727bcc"></a> `test_sampling_from_probs_seed_offset_reproducibility`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L980)

<a id="rule-5d2f6c444b3c6"></a> `test_sampling_nan_input`。测试把 `'batch_size'` 轮换为 `[1, 4, 19]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1143)

<a id="rule-e3545b796f22c"></a> `test_sampling_nan_input`。测试把 `'vocab_size'` 轮换为 `[111, 32000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1144)

<a id="rule-1c5d6bfb5e7b1"></a> `test_sampling_with_default_device_cuda`。测试把 `'batch_size'` 轮换为 `[1, 19, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1102)

<a id="rule-a8960b46c6448"></a> `test_sampling_with_default_device_cuda`。测试把 `'vocab_size'` 轮换为 `[111, 32000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_sampling.py#L1103)

<a id="rule-74ccaf9911e07"></a> `test_sanitize_expert_ids`。测试把 `'world_size,num_tokens'` 轮换为 `SANITIZE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L524)

<a id="rule-d15eb1f9bbea5"></a> `test_scale_swizzling`。测试把 `'backend'` 轮换为 `FP4_BACKENDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L182)

<a id="rule-662c6468c3f1c"></a> `test_scale_swizzling`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L186)

<a id="rule-0612e6eeabde1"></a> `test_scale_swizzling`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L183)

<a id="rule-d8df2196e5e24"></a> `test_scale_swizzling`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L185)

<a id="rule-406ae40602de3"></a> `test_scale_swizzling`。测试把 `'shape'` 轮换为 `SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L184)

<a id="rule-80944f073dc82"></a> `test_scaled_fp4_grouped_quantize`。测试把 `'batch_shape'` 轮换为 `BATCH_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1359)

<a id="rule-832d59715dee0"></a> `test_scaled_fp4_grouped_quantize`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1361)

<a id="rule-b0510d7c14b3f"></a> `test_scaled_fp4_grouped_quantize`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1358)

<a id="rule-35e298afdb867"></a> `test_scaled_fp4_grouped_quantize`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1360)

<a id="rule-a8449ca8163bc"></a> `test_scan_array_input`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L44)

<a id="rule-51b2225cd08c6"></a> `test_scan_bool_maximum`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L438)

<a id="rule-4d7cbd6324a8d"></a> `test_scan_iterator_input`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L104)

<a id="rule-f2f92d2743d39"></a> `test_scan_reverse_counting_iterator_input`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L128)

<a id="rule-87c1b1c7b89fa"></a> `test_scan_struct_type`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L152)

<a id="rule-c6c11c9bbfe6d"></a> `test_scan_with_stream`。测试把 `'force_inclusive'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_scan.py#L185)

<a id="rule-5a95d7e0e2be8"></a> `test_segment_gemm`。测试把 `'backend'` 轮换为 `['sm90', 'sm80']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L52)

<a id="rule-41c6f08948a7c"></a> `test_segment_gemm`。测试把 `'batch_size'` 轮换为 `[1, 77, 199]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L44)

<a id="rule-6ebdbbaf3e932"></a> `test_segment_gemm`。测试把 `'column_major'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L49)

<a id="rule-ebff3707b3bb3"></a> `test_segment_gemm`。测试把 `'d_in'` 轮换为 `[128, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L46)

<a id="rule-f527685b94d02"></a> `test_segment_gemm`。测试把 `'d_out'` 轮换为 `[128, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L47)

<a id="rule-835ba4363c3c6"></a> `test_segment_gemm`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L51)

<a id="rule-a36df2d417b2f"></a> `test_segment_gemm`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L50)

<a id="rule-35cc454f857a3"></a> `test_segment_gemm`。测试把 `'num_rows_per_batch'` 轮换为 `[3, 10, 99]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L45)

<a id="rule-ffcebb3f73a0d"></a> `test_segment_gemm`。测试把 `'use_weight_indices'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm.py#L48)

<a id="rule-906e095d789b1"></a> `test_segment_gemm_run_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(device='cuda', total_rows=64, batch_size=2, K=32, N=16), dict(device='cuda', total_rows=48, batch_size=3, K=16, N=32)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_segment_gemm_run_reference_correctness.py#L11)

<a id="rule-b33e4fa143145"></a> `test_segmented_sort_keys`。测试把 `'dtype, num_segments, segment_size'` 轮换为 `DTYPE_SEGMENT_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L106)

<a id="rule-864a80cf26a18"></a> `test_segmented_sort_keys_double_buffer`。测试把 `'dtype, num_segments, segment_size'` 轮换为 `DTYPE_SEGMENT_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L184)

<a id="rule-62c9d2bd06b9b"></a> `test_segmented_sort_pairs`。测试把 `'dtype, num_segments, segment_size'` 轮换为 `DTYPE_SEGMENT_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L144)

<a id="rule-b6d2d5469ceb2"></a> `test_segmented_sort_pairs_double_buffer`。测试把 `'dtype, num_segments, segment_size'` 轮换为 `DTYPE_SEGMENT_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L215)

<a id="rule-b1fcb3baeba23"></a> `test_segmented_sort_variable_segment_sizes`。测试把 `'num_segments'` 轮换为 `[20, 600]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_segmented_sort.py#L257)

<a id="rule-9f9cd40a20a7c"></a> `test_select_all_pass`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L120)

<a id="rule-0a5b3bacca9ae"></a> `test_select_basic`。测试把 `'dtype,num_items'` 轮换为 `select_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L63)

<a id="rule-12b46fef529bd"></a> `test_select_greater_than`。测试把 `'dtype,num_items'` 轮换为 `select_params`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L92)

<a id="rule-01e363f238ab9"></a> `test_select_none_pass`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L147)

<a id="rule-2cb3a31873acd"></a> `test_select_object_api`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L227)

<a id="rule-79206332bd060"></a> `test_select_reuse_object`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L279)

<a id="rule-5323f532cd50d"></a> `test_select_with_iterator`。测试把 `'dtype'` 轮换为 `DTYPE_LIST`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L197)

<a id="rule-ed01896614b1b"></a> `test_select_with_struct`。测试把 `'dtype'` 轮换为 `[np.int32, np.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_select.py#L328)

<a id="rule-2c1293a6bf564"></a> `test_sequence_boundary_isolation`。断言要求 `diff_s0` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L671)

<a id="rule-c68ef38fe8110"></a> `test_sequence_boundary_isolation`。断言要求 `diff_s2` 等于 `0.0`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L677)

<a id="rule-677b95fafa36c"></a> `test_show_config_cmd_mocked`。断言要求 `'Downloaded 1/2 cubins'` 属于 `out`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/cli/test_cli_cmds.py#L58)

<a id="rule-666b0b6289434"></a> `test_sigmoid_routing`。测试把 `'activation_type'` 轮换为 `[pytest.param(ActivationType.Swiglu, id='Swiglu'), pytest.param(ActivationType.Geglu, id='Geglu')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L132)

<a id="rule-d3867363ac96f"></a> `test_sigmoid_routing`。测试把 `'hidden_size'` 轮换为 `[1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L51)

<a id="rule-f3207a16322ce"></a> `test_sigmoid_routing`。测试把 `'intermediate_size'` 轮换为 `[1024, 768, 512, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L52)

<a id="rule-acd41a9edef88"></a> `test_sigmoid_routing`。测试把 `'num_tokens'` 轮换为 `[8, 768, 3072]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L50)

<a id="rule-7ca0b560c4339"></a> `test_sign_sensitivity_kernel`。断言要求 `out[i]` 等于 `c`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L634)

<a id="rule-be3c179f83dba"></a> `test_silu_and_mul_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(num_tokens=8, hidden_size=2 * 128), dict(num_tokens=5, hidden_size=2 * 96)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_silu_and_mul_reference_correctness.py#L12)

<a id="rule-cf6c2ef9483ee"></a> `test_silu_and_mul_scaled_nvfp4_experts_quantize`。测试把 `'batch_shape'` 轮换为 `BATCH_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1406)

<a id="rule-c2b815ae63ecd"></a> `test_silu_and_mul_scaled_nvfp4_experts_quantize`。测试把 `'device'` 轮换为 `CUDA_DEVICES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1413)

<a id="rule-be434e78f61b8"></a> `test_silu_and_mul_scaled_nvfp4_experts_quantize`。测试把 `'dtype'` 轮换为 `DTYPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1405)

<a id="rule-276df895a533d"></a> `test_silu_and_mul_scaled_nvfp4_experts_quantize`。测试把 `'nvfp4_4over6_config'` 轮换为 `NVFP4_DEFAULT_4OVER6_CONFIGS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1408)

<a id="rule-0bee68c14fe5f"></a> `test_silu_and_mul_scaled_nvfp4_experts_quantize`。测试把 `'seed'` 轮换为 `SEEDS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1407)

<a id="rule-12d44e1252de4"></a> `test_single_decode_alibi`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L59)

<a id="rule-8ee797938161c"></a> `test_single_decode_alibi`。测试把 `'num_heads'` 轮换为 `[4, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L58)

<a id="rule-83a2c6defc328"></a> `test_single_decode_alibi`。测试把 `'seq_len'` 轮换为 `[1, 9, 81, 729]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_alibi.py#L57)

<a id="rule-89493054b043f"></a> `test_single_decode_logits_soft_cap`。测试把 `'head_dim'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L69)

<a id="rule-b49fd06d9e665"></a> `test_single_decode_logits_soft_cap`。测试把 `'num_heads'` 轮换为 `[4, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L68)

<a id="rule-2abb6f8b5367f"></a> `test_single_decode_logits_soft_cap`。测试把 `'seq_len'` 轮换为 `[1, 9, 81, 729, 33001]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L67)

<a id="rule-844036d98e487"></a> `test_single_decode_logits_soft_cap`。测试把 `'soft_cap'` 轮换为 `[1.0, 30.0, 50.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_logits_cap.py#L70)

<a id="rule-27c5e93df92e9"></a> `test_single_decode_prefill_sliding_window_match`。测试把 `'head_dim'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L191)

<a id="rule-837394df5adfe"></a> `test_single_decode_prefill_sliding_window_match`。测试把 `'num_kv_heads'` 轮换为 `[1, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L189)

<a id="rule-3a07d5c95bb49"></a> `test_single_decode_prefill_sliding_window_match`。测试把 `'num_qo_heads'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L190)

<a id="rule-c5ee74430a6f5"></a> `test_single_decode_prefill_sliding_window_match`。测试把 `'seq_len'` 轮换为 `[1, 3, 19, 99, 199, 1999]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L187)

<a id="rule-e5f6550fd7e9a"></a> `test_single_decode_prefill_sliding_window_match`。测试把 `'window_left'` 轮换为 `[3, 13, 23, 43]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L188)

<a id="rule-4b239821de61f"></a> `test_single_decode_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(kv_len=256, num_qo_heads=32, num_kv_heads=8, head_dim=128), dict(kv_len=96, num_qo_heads=16, num_kv_heads=4, head_dim=64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_single_decode_reference_correctness.py#L12)

<a id="rule-04a0f6b3240a1"></a> `test_single_decode_sliding_window`。测试把 `'head_dim'` 轮换为 `[64, 128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_sliding_window.py#L71)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
