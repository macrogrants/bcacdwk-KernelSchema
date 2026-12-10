# PORTABLE · 输入与测试条件（39）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f7222d4de8b0a"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'max='` 不属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L160)

<a id="rule-c8503ee344a06"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'min='` 不属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L159)

<a id="rule-eb82aa461d17f"></a> `TestAPILogging.test_level_3_inputs_outputs`。断言要求 `'shape=(3,)'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L152)

<a id="rule-bc41d933c5056"></a> `TestAPILogging.test_level_5_statistics`。断言要求 `'inf_count='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L188)

<a id="rule-f3f9c787af05b"></a> `TestAPILogging.test_level_5_statistics`。断言要求 `'max='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L185)

<a id="rule-8ddda69bd007e"></a> `TestAPILogging.test_level_5_statistics`。断言要求 `'mean='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L186)

<a id="rule-11c35fa8b5597"></a> `TestAPILogging.test_level_5_statistics`。断言要求 `'min='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L184)

<a id="rule-c08c8478ab7ea"></a> `TestAPILogging.test_level_5_statistics`。断言要求 `'nan_count='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L187)

<a id="rule-c5e61c1635774"></a> `TestAPILogging.test_multiple_calls_same_function`。断言要求 `log_contents.count('FlashInfer API Call: test_function')` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L507)

<a id="rule-a7ab3c024e362"></a> `TestAPILogging.test_nested_structures`。断言要求 `'dict'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L448)

<a id="rule-89f38cc889c1e"></a> `TestAPILogging.test_nested_structures`。断言要求 `'list'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L447)

<a id="rule-1d9e0c51df1af"></a> `TestAPILogging.test_nested_structures`。断言要求 `'tuple'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L449)

<a id="rule-18c21589dad97"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'device=cpu'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L414)

<a id="rule-5d6934d2e4685"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'dtype=torch.float32'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L413)

<a id="rule-bc9a76ee37088"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'is_contiguous=True'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L416)

<a id="rule-68a91cdceebb5"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'requires_grad=False'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L415)

<a id="rule-36f68e07ee053"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'shape=(2, 3, 4)'` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L412)

<a id="rule-8ac6de94051f4"></a> `TestAPILogging.test_tensor_metadata`。断言要求 `'stride='` 属于 `log_contents`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logging.py#L417)

<a id="rule-707bb41f4daa9"></a> `TestActivation.test_is_gated`。断言要求 `ActivationType.Geglu.is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L100)

<a id="rule-f3e6336b88bc6"></a> `TestActivation.test_is_gated`。断言要求 `ActivationType.Swiglu.is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L99)

<a id="rule-89eb385897db4"></a> `TestActivation.test_is_gated`。断言要求 `ActivationType.SwigluBias.is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L101)

<a id="rule-ca1f9f105cf77"></a> `TestActivation.test_is_gated`。断言要求 以下条件不成立（`ActivationType.Gelu.is_gated`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L104)

<a id="rule-a1528e29a03ee"></a> `TestActivation.test_is_gated`。断言要求 以下条件不成立（`ActivationType.Identity.is_gated`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L102)

<a id="rule-8da94b4ddda70"></a> `TestActivation.test_is_gated`。断言要求 以下条件不成立（`ActivationType.Relu2.is_gated`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L103)

<a id="rule-b4a55b8b20f69"></a> `TestActivationConfigSingletons.test_singleton_is_gated`。断言要求 `ActivationConfig.swiglu.is_gated`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L410)

<a id="rule-fbf9df61f44d3"></a> `TestActivationConfigSingletons.test_singleton_is_gated`。断言要求 以下条件不成立（`ActivationConfig.identity.is_gated`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L411)

<a id="rule-5481910d6006b"></a> `TestActivationConfigSingletons.test_singletons_exist`。断言要求 `ActivationConfig.geglu` 等于 `ActivationConfig(ActivationType.Geglu)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L405)

<a id="rule-794d3be54f066"></a> `TestActivationConfigSingletons.test_singletons_exist`。断言要求 `ActivationConfig.identity` 等于 `ActivationConfig(ActivationType.Identity)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L407)

<a id="rule-4e237403c8903"></a> `TestActivationConfigSingletons.test_singletons_exist`。断言要求 `ActivationConfig.relu2` 等于 `ActivationConfig(ActivationType.Relu2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L406)

<a id="rule-b6a27e481cbd3"></a> `TestActivationConfigSingletons.test_singletons_exist`。断言要求 `ActivationConfig.swiglu` 等于 `ActivationConfig(ActivationType.Swiglu)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L404)

<a id="rule-077b72fb5ff30"></a> 测试要求 `got == *it` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L208)

<a id="rule-973e674eed687"></a> 测试要求 `got == *it` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L208)

<a id="rule-b3092dbc3f6f0"></a> 测试要求 `got == thread[j]` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L201)

<a id="rule-7ba76a1a6c216"></a> 测试要求 `got == thread[j]` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L201)

<a id="rule-9dcc7cee14f4f"></a> 测试要求 `got == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L215)

<a id="rule-88f58fdf835dc"></a> 测试要求 `got == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L215)

<a id="rule-d58792c798927"></a> 测试要求 `tid == *it` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L171)

<a id="rule-f63aaa4d9c441"></a> 测试要求 `tid == *it` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L171)

<a id="rule-88be50d77de51"></a> 测试要求 `tid == thread[j]` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L166)

<a id="rule-46ea84fc0cbb9"></a> 测试要求 `tid == thread[j]` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L166)

<a id="rule-cdb8773538473"></a> 测试要求 `tid == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/core/array.cu#L176)

<a id="rule-4903cd941c1d9"></a> 测试要求 `tid == x` 为 true。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/core/array.cu#L176)

<a id="rule-960e3d7eb81e3"></a> `TestB12xApiConsistency.test_functional_vs_wrapper_output`。断言要求 `max_diff` 小于 `0.001`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1706)

<a id="rule-4eabd0b8037f5"></a> `TestB12xApiConsistency.test_functional_vs_wrapper_output`。断言要求 `result_functional.shape` 等于 `result_wrapper.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1697)

<a id="rule-c9f6b8c7fc16a"></a> `TestB12xApiConsistency.test_functional_vs_wrapper_output`。断言要求 以下条件不成立（`torch.isnan(result_functional).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1698)

<a id="rule-82848b9f21705"></a> `TestB12xApiConsistency.test_functional_vs_wrapper_output`。断言要求 以下条件不成立（`torch.isnan(result_wrapper).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1699)

<a id="rule-b1e7f3d6de029"></a> `TestB12xFunctional.test_activation_precision_api_validation`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1156)

<a id="rule-d8573fcb352ef"></a> `TestB12xFunctional.test_activation_precision_api_validation`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1163)

<a id="rule-58669230ee68b"></a> `TestB12xFunctional.test_numerical_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1120)

<a id="rule-757afa6fdc5e6"></a> `TestB12xFunctional.test_numerical_accuracy`。断言要求 `result.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1101)

<a id="rule-913476fd26980"></a> `TestB12xFunctional.test_numerical_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1100)

<a id="rule-dc2c66ff7cb4c"></a> `TestB12xFunctional.test_numerical_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1103)

<a id="rule-61253aad7a1d5"></a> `TestB12xFunctional.test_numerical_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1102)

<a id="rule-c0b18974166b9"></a> `TestB12xFunctional.test_numerical_accuracy`。测试把 `'hidden_size,intermediate_size'` 轮换为 `[(256, 512), (1024, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1056)

<a id="rule-d45fa0117e441"></a> `TestB12xFunctional.test_numerical_accuracy`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1061)

<a id="rule-e0430d3c84384"></a> `TestB12xFunctional.test_numerical_accuracy`。测试把 `'num_tokens'` 轮换为 `[128, 515, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1060)

<a id="rule-609b21fb0664f"></a> `TestB12xFunctional.test_numerical_accuracy`。测试把 `'top_k'` 轮换为 `[1, 2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1059)

<a id="rule-d2616f711a150"></a> `TestB12xFunctional.test_w4a16_dynamic_accuracy_with_wide_scale_tile`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1322)

<a id="rule-5bb31112bc591"></a> `TestB12xFunctional.test_w4a16_functional_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1212)

<a id="rule-43a34453e3e83"></a> `TestB12xFunctional.test_w4a16_functional_accuracy`。测试把 `'num_tokens'` 轮换为 `[64, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1165)

<a id="rule-942636c6ca5f9"></a> `TestB12xFunctional.test_w4a16_is_more_accurate_than_w4a4`。断言要求 `a16_mae` 小于 `0.75 * a4_mae`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1381)

<a id="rule-2d5dca6bd1b64"></a> `TestB12xFunctional.test_w4a16_is_more_accurate_than_w4a4`。断言要求 `a16_mse` 小于 `0.5 * a4_mse`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1385)

<a id="rule-13c0deb8991ca"></a> `TestB12xFunctional.test_w4a16_is_more_accurate_than_w4a4`。测试把 `'num_tokens'` 轮换为 `[64, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1327)

<a id="rule-0ce0d195c4f18"></a> `TestB12xFunctional.test_w4a16_static_accuracy_intermediate_not_128_aligned`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1263)

<a id="rule-b157b1fe1fcbd"></a> `TestB12xWrapper.test_w4a16_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1519)

<a id="rule-f4556e1d1d12b"></a> `TestB12xWrapper.test_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1461)

<a id="rule-4840be1372bfe"></a> `TestB12xWrapper.test_wrapper_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1442)

<a id="rule-37dae3b9cf82e"></a> `TestB12xWrapper.test_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1444)

<a id="rule-287f75795c125"></a> `TestB12xWrapper.test_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1443)

<a id="rule-fb616c91ed236"></a> `TestB12xWrapper.test_wrapper_accuracy`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1404)

<a id="rule-92299d92599d7"></a> `TestB12xWrapper.test_wrapper_accuracy`。测试把 `'num_tokens'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1402)

<a id="rule-c3d8e36008f16"></a> `TestB12xWrapper.test_wrapper_accuracy`。测试把 `'top_k'` 轮换为 `[2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1403)

<a id="rule-d1d1d076de497"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。断言要求 `max_diff` 小于 `0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1608)

<a id="rule-ab437d386912f"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。断言要求 `output.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1587)

<a id="rule-945a54c49fa27"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1626)

<a id="rule-7c1031f6c198c"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。断言要求 以下条件不成立（`(output == 0).all()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1595)

<a id="rule-d3846ca03d560"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。断言要求 以下条件不成立（`torch.isnan(output).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1594)

<a id="rule-d7f8305b80081"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1525)

<a id="rule-bd455929fbae2"></a> `TestB12xWrapper.test_wrapper_cuda_graph`。测试把 `'num_tokens'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1524)

<a id="rule-bc8908b6398ba"></a> `TestBackendOptions.test_empty`。断言要求 `len(opts)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L274)

<a id="rule-971b41c3f9367"></a> `TestBackendOptions.test_empty`。断言要求 `opts.valid_for(100)` 等于 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L275)

<a id="rule-4ff0a2bf9469e"></a> `TestBackendOptions.test_explicit_candidates`。断言要求 `isinstance(opts, BackendOptions)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L239)

<a id="rule-a0dfc25110fdb"></a> `TestBackendOptions.test_explicit_candidates`。断言要求 `len(opts)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L240)

<a id="rule-b949508b86e73"></a> `TestBackendOptions.test_iteration`。断言要求 `any((isinstance(c, CutlassConfig) for c in items))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L270)

<a id="rule-9ed4ed7f941bf"></a> `TestBackendOptions.test_iteration`。断言要求 `any((isinstance(c, TrtllmFp4Config) for c in items))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L269)

<a id="rule-e07ad43562c27"></a> `TestBackendOptions.test_iteration`。断言要求 `len(items)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L268)

<a id="rule-dc127098944b0"></a> `TestBackendOptions.test_multiple_candidates`。断言要求 `len(opts)` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L246)

<a id="rule-aea52148d202d"></a> `TestBackendOptions.test_valid_for_blackwell`。断言要求 `len(valid)` 等于 `3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L263)

<a id="rule-eeca06c4befb2"></a> `TestBackendOptions.test_valid_for_filtering`。断言要求 `isinstance(valid[0], TrtllmFp8BlockConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L255)

<a id="rule-7cf5e69ee999b"></a> `TestBackendOptions.test_valid_for_filtering`。断言要求 `isinstance(valid[1], CutlassConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L256)

<a id="rule-6e24a45593d6c"></a> `TestBackendOptions.test_valid_for_filtering`。断言要求 `len(valid)` 等于 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L254)

<a id="rule-b7809cd9105b2"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'dtype'` 轮换为 `[torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L411)

<a id="rule-d3f9f87a35f51"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'hidden_size'` 轮换为 `[768, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L407)

<a id="rule-abcacb57252f6"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'num_experts'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L409)

<a id="rule-15dd9b7b07b05"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'num_tokens'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L406)

<a id="rule-be3bdfb599b9a"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'rank'` 轮换为 `[16, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L408)

<a id="rule-a74486f09cb6c"></a> `TestBgmvMoeEndToEnd.test_end_to_end`。测试把 `'top_k'` 轮换为 `[2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L410)

<a id="rule-147c1793f7eb5"></a> `TestBgmvMoeExpand.test_expand_correctness`。测试把 `'dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L325)

<a id="rule-d37130ab40b18"></a> `TestBgmvMoeExpand.test_expand_correctness`。测试把 `'hidden_size'` 轮换为 `[768, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L322)

<a id="rule-d80d6a6c9357c"></a> `TestBgmvMoeExpand.test_expand_correctness`。测试把 `'num_experts'` 轮换为 `[8, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_bgmv_moe.py#L324)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
