# PORTABLE · 输入与测试条件（40）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4d4301adaedc7"></a> `TestBgmvMoeExpand.test_expand_correctness`。测试把 `'num_tokens'` 轮换为 `[1, 4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L321)

<a id="rule-70f5600c0ac1a"></a> `TestBgmvMoeExpand.test_expand_correctness`。测试把 `'rank'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L323)

<a id="rule-2ffe5f600dc88"></a> `TestBgmvMoeShrink.test_shrink_correctness`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L257)

<a id="rule-82405ea88af9e"></a> `TestBgmvMoeShrink.test_shrink_correctness`。测试把 `'hidden_size'` 轮换为 `[768, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L254)

<a id="rule-204a8dad6c897"></a> `TestBgmvMoeShrink.test_shrink_correctness`。测试把 `'num_experts'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L256)

<a id="rule-b49d4922b4a31"></a> `TestBgmvMoeShrink.test_shrink_correctness`。测试把 `'num_tokens'` 轮换为 `[1, 4, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L253)

<a id="rule-aa137dc6fbefe"></a> `TestBgmvMoeShrink.test_shrink_correctness`。测试把 `'rank'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L255)

<a id="rule-eb6f1d4f6230c"></a> `TestBootstrapConfig.test_rank_out_of_range`。测试把 `'rank'` 轮换为 `[-1, 8, 9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/test_config.py#L62)

<a id="rule-b96b32fce91a5"></a> `TestBufferSizeSufficient`。测试把 `'backend'` 轮换为 `['mnnvl', 'trtllm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_negative.py#L177)

<a id="rule-dd5a50bdc4631"></a> `TestCudaSharedMemConfig.test_enum_iteration`。断言要求 `list(CudaSharedMemConfig)` 等于 `expected_values`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L317)

<a id="rule-d9b125234a3a7"></a> `TestCudaSharedMemConfig.test_enum_lookup_by_name`。断言要求 `CudaSharedMemConfig[name]` 等于 `expected_enum`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L329)

<a id="rule-25e3a8374a714"></a> `TestCudaSharedMemConfig.test_enum_lookup_by_value`。断言要求 `CudaSharedMemConfig(value)` 等于 `expected_enum`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L341)

<a id="rule-426bc4e89362e"></a> `TestCudaSharedMemConfig.test_enum_lookup_by_value`。测试把 `'value, expected_enum'` 轮换为 `[(0, CudaSharedMemConfig.BankSizeDefault), (1, CudaSharedMemConfig.BankSizeFourByte), (2, CudaSharedMemConfig.BankSizeEightByte)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L331)

<a id="rule-93f826efe2562"></a> `TestCudaSharedMemConfig.test_enum_names`。断言要求 `enum_member.name` 等于 `expected_name`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L296)

<a id="rule-333982f5eb253"></a> `TestCudaSharedMemConfig.test_enum_values`。断言要求 `enum_member.value` 等于 `expected_value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L284)

<a id="rule-d1422aef779ce"></a> `TestCudaSharedMemConfig.test_enum_values`。测试把 `'enum_member, expected_value'` 轮换为 `[(CudaSharedMemConfig.BankSizeDefault, 0), (CudaSharedMemConfig.BankSizeFourByte, 1), (CudaSharedMemConfig.BankSizeEightByte, 2)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L274)

<a id="rule-c84f08e62ed17"></a> `TestCudaSharedMemConfig.test_string_representation`。断言要求 `str(enum_member)` 等于 `expected_str`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L308)

<a id="rule-d94d57666e9f8"></a> `TestEnumRepr.test_activation_repr`。断言要求 `eval(repr(member))` 等于 `member`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L85)

<a id="rule-784553e57de13"></a> `TestEnumRepr.test_activation_repr`。测试把 `'member'` 轮换为 `list(ActivationType)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L83)

<a id="rule-bd49953e27155"></a> `TestEnumRepr.test_quant_variant_repr`。断言要求 `eval(repr(member))` 等于 `member`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L89)

<a id="rule-20f80d6e6d239"></a> `TestEnumRepr.test_quant_variant_repr`。测试把 `'member'` 轮换为 `list(QuantVariant)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L87)

<a id="rule-286e0c1e34fb6"></a> `TestEnumRepr.test_routing_method_repr`。断言要求 `eval(repr(member))` 等于 `member`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L81)

<a id="rule-ff8084ddf4c8f"></a> `TestEnumRepr.test_routing_method_repr`。测试把 `'member'` 轮换为 `list(RoutingMethodType)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L79)

<a id="rule-d90860098f74a"></a> `TestExpressiveness.test_cutedsl_nvfp4`。断言要求 `any((isinstance(c, CuteDslConfig) for c in cfg.backend))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L519)

<a id="rule-5449739a43e32"></a> `TestExpressiveness.test_cutlass_modular_fp8`。断言要求 `any((isinstance(c, CutlassConfig) for c in cfg.backend))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L508)

<a id="rule-d4ff81d6cba0e"></a> `TestExpressiveness.test_expert_parallel`。断言要求 `cfg.experts.local_expert_offset` 等于 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L532)

<a id="rule-2c4a403c82748"></a> `TestExpressiveness.test_expert_parallel`。断言要求 `cfg.experts.local_num_experts` 等于 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L533)

<a id="rule-8a86afaf8f6a6"></a> `TestExpressiveness.test_llama4_routing`。断言要求 `cfg.routing.method` 等于 `RoutingMethodType.Llama4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L546)

<a id="rule-96eb4fcf96511"></a> `TestExpressiveness.test_llama4_routing`。断言要求 `cfg.routing.top_k` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L547)

<a id="rule-58e23c77c6e68"></a> `TestExpressiveness.test_qwen3_renormalize_naive`。断言要求 `cfg.routing.method` 等于 `RoutingMethodType.RenormalizeNaive`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L560)

<a id="rule-008944e3ea8d6"></a> `TestExpressiveness.test_trtllm_bf16`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.BF16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L485)

<a id="rule-72b6b5b82c737"></a> `TestExpressiveness.test_trtllm_fp4_deepseekv3`。断言要求 `cfg.activation.is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L444)

<a id="rule-68698fcc67637"></a> `TestExpressiveness.test_trtllm_fp4_deepseekv3`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.NVFP4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L443)

<a id="rule-f85c17b594af8"></a> `TestExpressiveness.test_trtllm_fp4_deepseekv3`。断言要求 `cfg.routing.method` 等于 `RoutingMethodType.DeepSeekV3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L442)

<a id="rule-02facb0155edd"></a> `TestExpressiveness.test_trtllm_fp8_block_mxfp8`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.MxFp8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L461)

<a id="rule-127abbaff7109"></a> `TestExpressiveness.test_trtllm_fp8_per_tensor`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.FP8PerTensor`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L471)

<a id="rule-44f9523e5b8b4"></a> `TestExpressiveness.test_trtllm_mxint4`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.MxInt4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L495)

<a id="rule-8a712463e3e76"></a> `TestFleetParams.test_validation_rejects_nonpositive`。测试把 `'field,value'` 轮换为 `[('num_experts', 0), ('num_experts', -1), ('max_tokens_per_rank', 0), ('token_hidden_size', 0), ('dtype_bytes', 0)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe_ep/test_config.py#L34)

<a id="rule-166cac74fb872"></a> `TestGroupedMmBf16.test_uniform_distribution`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_bf16.py#L20)

<a id="rule-dfcdb953fbf50"></a> `TestGroupedMmBf16.test_uniform_distribution`。测试把 `'n'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_bf16.py#L21)

<a id="rule-9f2ee93b49e2e"></a> `TestGroupedMmBf16.test_uniform_distribution`。测试把 `'num_experts'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_bf16.py#L18)

<a id="rule-32a8ecd5124e2"></a> `TestGroupedMmBf16.test_uniform_distribution`。测试把 `'tokens_per_expert'` 轮换为 `[32, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_bf16.py#L19)

<a id="rule-afa8b2bba6101"></a> `TestGroupedMmFp4.test_out_dtype`。测试把 `'out_dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp4.py#L258)

<a id="rule-fcd558a40d079"></a> `TestGroupedMmFp4.test_uniform_distribution`。测试把 `'k'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp4.py#L60)

<a id="rule-8492fc8fb45e8"></a> `TestGroupedMmFp4.test_uniform_distribution`。测试把 `'n'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp4.py#L61)

<a id="rule-19fb3e783a04d"></a> `TestGroupedMmFp4.test_uniform_distribution`。测试把 `'num_experts'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp4.py#L58)

<a id="rule-7aeceb52c2866"></a> `TestGroupedMmFp4.test_uniform_distribution`。测试把 `'tokens_per_expert'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp4.py#L59)

<a id="rule-9569bc8851295"></a> `TestGroupedMmFp8.test_alpha_scaling`。测试把 `'alpha_val'` 轮换为 `[0.5, 1.0, 2.0]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L161)

<a id="rule-ce374e3bb5399"></a> `TestGroupedMmFp8.test_non_uniform_distribution`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L54)

<a id="rule-c87f6425a2e72"></a> `TestGroupedMmFp8.test_out_dtype`。测试把 `'out_dtype'` 轮换为 `[torch.float16, torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L139)

<a id="rule-0acba76bf4c85"></a> `TestGroupedMmFp8.test_uniform_distribution`。测试把 `'dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L28)

<a id="rule-e269be30ff2fe"></a> `TestGroupedMmFp8.test_uniform_distribution`。测试把 `'k'` 轮换为 `[256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L26)

<a id="rule-ec392f88e84bd"></a> `TestGroupedMmFp8.test_uniform_distribution`。测试把 `'n'` 轮换为 `[256, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L27)

<a id="rule-b45671ecee179"></a> `TestGroupedMmFp8.test_uniform_distribution`。测试把 `'num_experts'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L24)

<a id="rule-4135fb8e6d181"></a> `TestGroupedMmFp8.test_uniform_distribution`。测试把 `'tokens_per_expert'` 轮换为 `[32, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_fp8.py#L25)

<a id="rule-2dd3d7c623614"></a> `TestGroupedMmMxfp8.test_out_dtype`。测试把 `'out_dtype'` 轮换为 `[torch.float16, torch.bfloat16, torch.float32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_mxfp8.py#L215)

<a id="rule-1e1103ad98675"></a> `TestGroupedMmMxfp8.test_uniform_distribution`。测试把 `'k'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_mxfp8.py#L42)

<a id="rule-9086d4edece7b"></a> `TestGroupedMmMxfp8.test_uniform_distribution`。测试把 `'n'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_mxfp8.py#L43)

<a id="rule-1335d267417a6"></a> `TestGroupedMmMxfp8.test_uniform_distribution`。测试把 `'num_experts'` 轮换为 `[1, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_mxfp8.py#L40)

<a id="rule-036846c12274b"></a> `TestGroupedMmMxfp8.test_uniform_distribution`。测试把 `'tokens_per_expert'` 轮换为 `[128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/grouped_mm/test_grouped_mm_mxfp8.py#L41)

<a id="rule-1ff4d3c95f1a4"></a> `TestHashability.test_moe_config_as_dict_key`。断言要求 `d[cfg]` 等于 `'value'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L394)

<a id="rule-2dc7a6bbed98d"></a> `TestHashability.test_moe_config_hashable`。断言要求 `isinstance(h, int)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L385)

<a id="rule-3f2111701fbde"></a> `TestHashability.test_routing_config_hashable`。断言要求 `hash(a)` 等于 `hash(b)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L373)

<a id="rule-ee5ce859b0b79"></a> `TestHashability.test_routing_config_hashable`。断言要求 `{a, b}` 等于 `{a}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L374)

<a id="rule-db212ddc7e605"></a> `TestImmutableReplace.test_replace_backend`。断言要求 `len(narrow.backend)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L361)

<a id="rule-e362b0b988ab9"></a> `TestImmutableReplace.test_replace_quant`。断言要求 `cfg.quant.variant` 等于 `QuantVariant.BF16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L352)

<a id="rule-1272b8b260dd0"></a> `TestImmutableReplace.test_replace_quant`。断言要求 `fp8_cfg.quant.variant` 等于 `QuantVariant.DeepSeekFp8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L351)

<a id="rule-b8eabd7e81fd5"></a> `TestLogitsPipeCompilation.test_logits_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L140)

<a id="rule-54b75e1af0eaf"></a> `TestLogitsPipeCompilation.test_logits_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L139)

<a id="rule-5a80e3096cb7c"></a> `TestLogitsPipeCompilation.test_logits_top_k_top_p_joint_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L499)

<a id="rule-399a0453c1c1e"></a> `TestLogitsPipeCompilation.test_logits_top_k_top_p_joint_sample_freq`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L507)

<a id="rule-d3f4314a55ab5"></a> `TestLogitsPipeCompilation.test_logits_top_k_top_p_joint_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L498)

<a id="rule-2a2fb3e1bf4b0"></a> `TestLogitsPipeCompilation.test_probs_min_p_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L340)

<a id="rule-89ef62ae6a2db"></a> `TestLogitsPipeCompilation.test_probs_min_p_sample_freq`。测试把 `'p'` 轮换为 `[0.05, 0.1, 0.2, 0.7, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L348)

<a id="rule-5e85453106999"></a> `TestLogitsPipeCompilation.test_probs_min_p_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L339)

<a id="rule-66a2dce6b0460"></a> `TestLogitsPipeCompilation.test_probs_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L77)

<a id="rule-5e4a1189182ac"></a> `TestLogitsPipeCompilation.test_probs_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L76)

<a id="rule-630319b172fc7"></a> `TestLogitsPipeCompilation.test_probs_sample_freq`。测试把 `'zero_ratio'` 轮换为 `[0.0, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L85)

<a id="rule-3a956ea16ea8a"></a> `TestLogitsPipeCompilation.test_probs_top_k_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L195)

<a id="rule-525f11c49a310"></a> `TestLogitsPipeCompilation.test_probs_top_k_sample_freq`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L203)

<a id="rule-11ee7b205e502"></a> `TestLogitsPipeCompilation.test_probs_top_k_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L194)

<a id="rule-320f8f491d5e0"></a> `TestLogitsPipeCompilation.test_probs_top_k_top_p_joint_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L414)

<a id="rule-ff861506bfdb9"></a> `TestLogitsPipeCompilation.test_probs_top_k_top_p_joint_sample_freq`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L422)

<a id="rule-b64b945b2f04b"></a> `TestLogitsPipeCompilation.test_probs_top_k_top_p_joint_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L413)

<a id="rule-d6c1dafe694b1"></a> `TestLogitsPipeCompilation.test_probs_top_p_sample_freq`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L268)

<a id="rule-62ca4c0c080fb"></a> `TestLogitsPipeCompilation.test_probs_top_p_sample_freq`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L276)

<a id="rule-a7468a36bdedc"></a> `TestLogitsPipeCompilation.test_probs_top_p_sample_freq`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L267)

<a id="rule-3c5a809ea5360"></a> `TestLogitsPipeCompilation.test_temperature_softmax`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L51)

<a id="rule-5fd9b72a6c93b"></a> `TestLogitsPipeCompilation.test_temperature_softmax`。测试把 `'distribution'` 轮换为 `[normal_distribution(1), normal_distribution(5), gumbel_distribution(0.1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L53)

<a id="rule-7a2590176ddef"></a> `TestLogitsPipeCompilation.test_temperature_softmax`。测试把 `'temperature'` 轮换为 `[1.0, 0.5, 0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L61)

<a id="rule-d0fa4ae0f62aa"></a> `TestLogitsPipeCompilation.test_temperature_softmax`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L52)

<a id="rule-aae0380f63b7a"></a> `TestLogitsPipeVsSamplingOps.test_joint_logits_topk_topp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L834)

<a id="rule-850a2d265ee42"></a> `TestLogitsPipeVsSamplingOps.test_joint_logits_topk_topp_sample`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L836)

<a id="rule-79efd397769e1"></a> `TestLogitsPipeVsSamplingOps.test_joint_logits_topk_topp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L835)

<a id="rule-8c7fb57f07131"></a> `TestLogitsPipeVsSamplingOps.test_joint_probs_topk_topp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L771)

<a id="rule-5563a846f94b0"></a> `TestLogitsPipeVsSamplingOps.test_joint_probs_topk_topp_sample`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L773)

<a id="rule-abdc57ebcb64d"></a> `TestLogitsPipeVsSamplingOps.test_joint_probs_topk_topp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L772)

<a id="rule-abd099c72fcee"></a> `TestLogitsPipeVsSamplingOps.test_logits_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L690)

<a id="rule-0f101b2c57bd0"></a> `TestLogitsPipeVsSamplingOps.test_logits_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L691)

<a id="rule-12d15544e4cca"></a> `TestLogitsPipeVsSamplingOps.test_logits_topk`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L649)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
