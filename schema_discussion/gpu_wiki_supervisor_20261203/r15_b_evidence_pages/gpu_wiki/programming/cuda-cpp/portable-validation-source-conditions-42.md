# PORTABLE · 输入与测试条件（42）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a28df41173b7b"></a> `TestNormalizeDimParam.test_unsupported_type`。断言要求 `'Unsupported dimension type:'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L270)

<a id="rule-e7359a7fd8395"></a> `TestNormalizeDimParam.test_unsupported_type`。测试把 `'value'` 轮换为 `['string', [1, 2, 3], {'x': 1, 'y': 2, 'z': 3}, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L257)

<a id="rule-7a3e1f727322d"></a> `TestNormalizeDtypeParam.test_invalid_numba_type`。断言要求 `'Invalid numba type name:'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L130)

<a id="rule-3b544af714af5"></a> `TestNormalizeDtypeParam.test_invalid_numba_type`。测试把 `'dtype'` 轮换为 `['invalid_type', 'not_a_type']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L119)

<a id="rule-bda54048cc7bb"></a> `TestNormalizeDtypeParam.test_invalid_numpy_type`。断言要求 `'Invalid numpy dtype:'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L117)

<a id="rule-374cb479267a5"></a> `TestNormalizeDtypeParam.test_invalid_numpy_type`。测试把 `'dtype'` 轮换为 `['np.invalid_type', 'np.not_a_type']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L106)

<a id="rule-cd7c47cc64d90"></a> `TestNormalizeDtypeParam.test_invalid_string_with_period`。断言要求 `"String with period must start with 'np.'"` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L104)

<a id="rule-ab5fb142f84bc"></a> `TestNormalizeDtypeParam.test_invalid_string_with_period`。测试把 `'dtype'` 轮换为 `['invalid.type', 'numpy.int32', 'something.else']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L92)

<a id="rule-a39e4b3d4e8d3"></a> `TestNormalizeDtypeParam.test_numba_type`。断言要求 `normalize_dtype_param(dtype)` 对象是 `dtype`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L30)

<a id="rule-631cf52110ddf"></a> `TestNormalizeDtypeParam.test_numba_type`。测试把 `'dtype'` 轮换为 `[numba.int32, numba.float32, numba.float64, numba.uint8, numba.complex64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L18)

<a id="rule-9af20191d8784"></a> `TestNormalizeDtypeParam.test_numpy_dtype`。断言要求 `result` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L45)

<a id="rule-1d858b2c25b31"></a> `TestNormalizeDtypeParam.test_numpy_type`。断言要求 `result` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L60)

<a id="rule-75bcef99f5808"></a> `TestNormalizeDtypeParam.test_string_numba_type`。断言要求 `result` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L90)

<a id="rule-333a9d582a8b1"></a> `TestNormalizeDtypeParam.test_string_numba_type`。测试把 `'dtype,expected'` 轮换为 `[('int32', numba.int32), ('float32', numba.float32), ('float64', numba.float64), ('uint8', numba.uint8), ('complex64', numba.complex64)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L77)

<a id="rule-c64fd37e3f14b"></a> `TestNormalizeDtypeParam.test_string_with_np_prefix`。断言要求 `result` 等于 `expected`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L75)

<a id="rule-d0af957be989b"></a> `TestNormalizeDtypeParam.test_unrecognized_format`。断言要求 `'Unrecognized dtype format:'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L145)

<a id="rule-c8ef6a5e73c2a"></a> `TestNormalizeDtypeParam.test_unrecognized_format`。测试把 `'dtype'` 轮换为 `[123, [1, 2, 3], {'type': 'int32'}, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L132)

<a id="rule-91d40aaf48c2a"></a> `TestQuantConfig.test_all_variants_constructible`。断言要求 `QuantConfig(variant=variant).variant` 对象是 `variant`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L292)

<a id="rule-d33c65880ee82"></a> `TestQuantConfig.test_all_variants_constructible`。测试把 `'variant'` 轮换为 `list(QuantVariant)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L290)

<a id="rule-296262dbc1957"></a> `TestQuantConfig.test_default_is_bf16`。断言要求 `QuantConfig().variant` 等于 `QuantVariant.BF16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L285)

<a id="rule-77f1515a85046"></a> `TestQuantConfig.test_explicit_variant`。断言要求 `QuantConfig(variant=QuantVariant.NVFP4).variant` 等于 `QuantVariant.NVFP4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L288)

<a id="rule-d78e492f897f1"></a> `TestRelu2Activation.test_relu2_cuda_graph`。断言要求 `output.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2552)

<a id="rule-f73acaf882b40"></a> `TestRelu2Activation.test_relu2_cuda_graph`。断言要求 以下条件不成立（`(output == 0).all()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2558)

<a id="rule-5e6a712d43a9b"></a> `TestRelu2Activation.test_relu2_cuda_graph`。断言要求 以下条件不成立（`torch.isnan(output).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2557)

<a id="rule-4f169e701fdc2"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2265)

<a id="rule-ec98c68623861"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2246)

<a id="rule-bdeae445c2fc0"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2248)

<a id="rule-c6463775c174d"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2247)

<a id="rule-10c58b4be97d4"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。测试把 `'hidden_size,intermediate_size'` 轮换为 `[(256, 512), (1024, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2204)

<a id="rule-486471221e14c"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。测试把 `'num_experts'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2209)

<a id="rule-c74480df5e753"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。测试把 `'num_tokens'` 轮换为 `[1, 2, 128, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2208)

<a id="rule-839b454d85380"></a> `TestRelu2Activation.test_relu2_functional_accuracy`。测试把 `'top_k'` 轮换为 `[1, 2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2207)

<a id="rule-706d0b241345f"></a> `TestRelu2Activation.test_relu2_micro_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2434)

<a id="rule-5178ddfa18f1f"></a> `TestRelu2Activation.test_relu2_micro_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2416)

<a id="rule-2bad99d79a45e"></a> `TestRelu2Activation.test_relu2_micro_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2417)

<a id="rule-369ba106d3c0f"></a> `TestRelu2Activation.test_relu2_w4a16_direct_micro_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2488)

<a id="rule-c0dd411aa0ca5"></a> `TestRelu2Activation.test_relu2_w4a16_functional_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2318)

<a id="rule-8504cc924c780"></a> `TestRelu2Activation.test_relu2_w4a16_functional_accuracy`。测试把 `'num_tokens'` 轮换为 `[64, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2270)

<a id="rule-9a0ed2149c448"></a> `TestRelu2Activation.test_relu2_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2379)

<a id="rule-0cc91378f04a4"></a> `TestRelu2Activation.test_relu2_wrapper_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2361)

<a id="rule-b6fd303311399"></a> `TestRelu2Activation.test_relu2_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2362)

<a id="rule-e44e619aa41b7"></a> `TestReprRoundTrip.test_activation_config`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L171)

<a id="rule-ad9378c8fa8ce"></a> `TestReprRoundTrip.test_backend_options_multi`。断言要求 `isinstance(reconstructed.candidates[0], TrtllmFp4Config)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L193)

<a id="rule-fb2c54b39fc9a"></a> `TestReprRoundTrip.test_backend_options_multi`。断言要求 `isinstance(reconstructed.candidates[1], CutlassConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L194)

<a id="rule-d47ae8aa86dda"></a> `TestReprRoundTrip.test_backend_options_multi`。断言要求 `len(reconstructed)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L192)

<a id="rule-d7a549996793e"></a> `TestReprRoundTrip.test_backend_options_single`。断言要求 `isinstance(reconstructed.candidates[0], TrtllmFp8PerTensorConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L200)

<a id="rule-0dd22ebd5c4f7"></a> `TestReprRoundTrip.test_backend_options_single`。断言要求 `len(reconstructed)` 等于 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L199)

<a id="rule-e07670f6e106f"></a> `TestReprRoundTrip.test_execution_config_custom`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L187)

<a id="rule-e62363fd26158"></a> `TestReprRoundTrip.test_execution_config_default`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L181)

<a id="rule-cbcbbdc31fe45"></a> `TestReprRoundTrip.test_expert_config`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L177)

<a id="rule-5d2fc0740ffc4"></a> `TestReprRoundTrip.test_moe_config_full`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L228)

<a id="rule-c5ba7bd2a1983"></a> `TestReprRoundTrip.test_moe_config_minimal`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L208)

<a id="rule-bb31659563e43"></a> `TestReprRoundTrip.test_quant_config`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L166)

<a id="rule-1bab76bb04492"></a> `TestReprRoundTrip.test_quant_config`。测试把 `'variant'` 轮换为 `list(QuantVariant)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L163)

<a id="rule-e3d079c028269"></a> `TestReprRoundTrip.test_routing_config_full`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L161)

<a id="rule-a1bb1b8dd9b1d"></a> `TestReprRoundTrip.test_routing_config_minimal`。断言要求 `_eval_repr(cfg)` 等于 `cfg`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L150)

<a id="rule-3c75b87d2c9af"></a> `TestScanOp.test_invalid_operators`。测试把 `'op'` 轮换为 `['unsupported_op', 123, [1, 2, 3], {'op': '+'}, None]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_scan_op.py#L119)

<a id="rule-45e16cdcbb3d5"></a> `TestSelectiveStateUpdate.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L170)

<a id="rule-0f8f60c46757b"></a> `TestSelectiveStateUpdate.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_BASE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L171)

<a id="rule-42be07455584f"></a> `TestSelectiveStateUpdateDisableStateUpdate.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L282)

<a id="rule-c5a751fd97770"></a> `TestSelectiveStateUpdateDstIndices.test_dst_different_from_src`。测试把 `'algorithm'` 轮换为 `['simple']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L91)

<a id="rule-330d980edc37e"></a> `TestSelectiveStateUpdateDstIndices.test_dst_different_from_src`。测试把 `'batch'` 轮换为 `[1, 4, 32, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L92)

<a id="rule-d5bcc7a54e4f5"></a> `TestSelectiveStateUpdateDstIndices2D.test_2d_indices_seqlen1`。测试把 `'algorithm'` 轮换为 `['simple']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L177)

<a id="rule-53201ff98b707"></a> `TestSelectiveStateUpdateDstIndices2D.test_2d_indices_seqlen1`。测试把 `'batch'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L178)

<a id="rule-ff7ba81761248"></a> `TestSelectiveStateUpdateInt16.test_output_correctness`。测试把 `'algorithm'` 轮换为 `[a for a in _get_algorithms() if a != 'horizontal']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L592)

<a id="rule-1114f3b42aadd"></a> `TestSelectiveStateUpdateInt16.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(b, nh, d, ds, torch.int16, wd, uo) for b, nh, d, ds, wd, uo in _INT16_PARAMS]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L595)

<a id="rule-4c5fa561f24e7"></a> `TestSelectiveStateUpdateInt32Indices.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L443)

<a id="rule-dfc350b143948"></a> `TestSelectiveStateUpdateInt32Indices.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L444)

<a id="rule-532266600c517"></a> `TestSelectiveStateUpdateMTP.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_BASE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L190)

<a id="rule-82d335575ca28"></a> `TestSelectiveStateUpdateMTPDisableStateUpdate.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, 4, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L347)

<a id="rule-17b63fb87cfb7"></a> `TestSelectiveStateUpdateMTPInt16.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(b, nh, d, ds, cs, torch.int16, wd, uo) for b, nh, d, ds, cs, wd, uo in _INT16_MTP_PARAMS]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L908)

<a id="rule-7df1e7e729207"></a> `TestSelectiveStateUpdateMTPInt16IntermediateStates.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_INT16_INTERMEDIATE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L1049)

<a id="rule-e3f9eb68be4e1"></a> `TestSelectiveStateUpdateMTPInt32Indices.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, 4, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L660)

<a id="rule-1d4c1706d3c40"></a> `TestSelectiveStateUpdateMTPLargeBatch.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_LARGE_BATCH_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L761)

<a id="rule-c6dae9837d5ed"></a> `TestSelectiveStateUpdateMTPNonContiguous.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, 4, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L607)

<a id="rule-27f0675b4faf4"></a> `TestSelectiveStateUpdateMTPStochasticRounding.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_SR_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L1295)

<a id="rule-5d50764ddb243"></a> `TestSelectiveStateUpdateMTPStochasticRoundingWithIntermediateStates.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_SR_INTERMEDIATE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L1416)

<a id="rule-3ed4c38d24ad4"></a> `TestSelectiveStateUpdateMTPVariousNgroups.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor,ngroups'` 轮换为 `_NGROUPS_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L700)

<a id="rule-0ebaa87fd17f4"></a> `TestSelectiveStateUpdateMTPWithIntermediateStates.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_INTERMEDIATE_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L500)

<a id="rule-e3ca03655768f"></a> `TestSelectiveStateUpdateMTPWithZ.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,cache_steps,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, 4, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_mtp.py#L317)

<a id="rule-8e0809749c0d9"></a> `TestSelectiveStateUpdateNonContiguous.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L390)

<a id="rule-e65f55b4f47a9"></a> `TestSelectiveStateUpdateNonContiguous.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L391)

<a id="rule-9b8facecb8491"></a> `TestSelectiveStateUpdateNumAcceptedTokens.test_num_accepted_selects_initial_state`。测试把 `'algorithm'` 轮换为 `['simple']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L458)

<a id="rule-dcf3e4fb70075"></a> `TestSelectiveStateUpdateNumAcceptedTokens.test_num_accepted_selects_initial_state`。测试把 `'n_seqs'` 轮换为 `[4, 8, 16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L459)

<a id="rule-8e5eea67d0cdd"></a> `TestSelectiveStateUpdateNumAcceptedTokens.test_num_accepted_selects_initial_state`。测试把 `'num_accepted_dtype'` 轮换为 `[torch.int32, torch.int64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L460)

<a id="rule-f70d2d775245e"></a> `TestSelectiveStateUpdateStochasticRounding.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms_no_horizontal()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L746)

<a id="rule-45b03d5f2434b"></a> `TestSelectiveStateUpdateStochasticRounding.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `_SR_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L747)

<a id="rule-b23dd445729e7"></a> `TestSelectiveStateUpdateVariousNgroups.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L837)

<a id="rule-2292f56ff4428"></a> `TestSelectiveStateUpdateVariousNgroups.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor,ngroups'` 轮换为 `_NGROUPS_PARAMS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L838)

<a id="rule-5d70f7d3ce92d"></a> `TestSelectiveStateUpdateVarlen.test_varlen_uniform`。测试把 `'algorithm'` 轮换为 `['simple']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L258)

<a id="rule-a69f808ef25d3"></a> `TestSelectiveStateUpdateVarlen.test_varlen_uniform`。测试把 `'n_seqs,max_seqlen'` 轮换为 `[(1, 1), (1, 4), (4, 1), (4, 2), (4, 4), (16, 2), (16, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L259)

<a id="rule-4ceb51c8ca5c6"></a> `TestSelectiveStateUpdateVarlen.test_varlen_variable_lengths`。测试把 `'algorithm'` 轮换为 `['simple']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L358)

<a id="rule-cee7e9f50d8ad"></a> `TestSelectiveStateUpdateVarlen.test_varlen_variable_lengths`。测试把 `'n_seqs'` 轮换为 `[4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_varlen.py#L359)

<a id="rule-7e6b2855dc415"></a> `TestSelectiveStateUpdateWithZ.test_output_correctness`。测试把 `'algorithm'` 轮换为 `_get_algorithms()`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L231)

<a id="rule-33b7d1c2e664a"></a> `TestSelectiveStateUpdateWithZ.test_output_correctness`。测试把 `'batch,nheads,dim,dstate,state_dtype,weight_dtype,use_out_tensor'` 轮换为 `[(64, 64, 64, 128, torch.bfloat16, torch.float32, True)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_selective_state_update_stp.py#L232)

<a id="rule-9d4cc76bbc50a"></a> 测试要求 `output_host[reference_offset]` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/layout/tensor_nhwc.cu#L156)

<a id="rule-9ed955dacf05b"></a> 测试要求 `output_host[reference_offset]` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/layout/tensor_nhwc.cu#L156)

<a id="rule-39dc665af319f"></a> 测试要求 `output_host[reference_offset]` 等于 `reference_offset`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/layout/tensor_nhwc.cu#L156)

<a id="rule-80f6768f70010"></a> 测试要求 `(status == NIXL_SUCCESS) &#124;&#124; (status == NIXL_IN_PROG)` 为 true。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L409)

<a id="rule-d632207e015ea"></a> 测试要求 `(status == NIXL_SUCCESS) &#124;&#124; (status == NIXL_IN_PROG)` 为 true。 [原条件](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L413)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
