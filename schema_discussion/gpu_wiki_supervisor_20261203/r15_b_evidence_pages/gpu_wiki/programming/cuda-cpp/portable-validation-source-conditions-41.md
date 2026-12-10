# PORTABLE · 输入与测试条件（41）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-73b5158c0bfa6"></a> `TestLogitsPipeVsSamplingOps.test_logits_topk`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L651)

<a id="rule-9b46f1aba45df"></a> `TestLogitsPipeVsSamplingOps.test_logits_topk`。测试把 `'neginf_input'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L652)

<a id="rule-a25226d1d0d80"></a> `TestLogitsPipeVsSamplingOps.test_logits_topk`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L650)

<a id="rule-ce10c9a74ecc9"></a> `TestLogitsPipeVsSamplingOps.test_probs_minp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L751)

<a id="rule-7f5f00b6b96f3"></a> `TestLogitsPipeVsSamplingOps.test_probs_minp_sample`。测试把 `'p'` 轮换为 `[0.05, 0.1, 0.2, 0.7, 1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L753)

<a id="rule-0237520d45c44"></a> `TestLogitsPipeVsSamplingOps.test_probs_minp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L752)

<a id="rule-06160cc612550"></a> `TestLogitsPipeVsSamplingOps.test_probs_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L673)

<a id="rule-830a302e5d6a7"></a> `TestLogitsPipeVsSamplingOps.test_probs_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L674)

<a id="rule-86e8b4ed4841c"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L633)

<a id="rule-2386e29a08a70"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L635)

<a id="rule-5ca43a12f3f3b"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L634)

<a id="rule-04f0cf39d8e31"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L708)

<a id="rule-29b726943f1dd"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk_sample`。测试把 `'k'` 轮换为 `[10, 100, 500]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L710)

<a id="rule-5ff67f21cd10b"></a> `TestLogitsPipeVsSamplingOps.test_probs_topk_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L709)

<a id="rule-7b1eea877cbd2"></a> `TestLogitsPipeVsSamplingOps.test_probs_topp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L731)

<a id="rule-0de9d0ca4bd45"></a> `TestLogitsPipeVsSamplingOps.test_probs_topp_sample`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L733)

<a id="rule-441b0f09818de"></a> `TestLogitsPipeVsSamplingOps.test_probs_topp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L732)

<a id="rule-ee9da37856517"></a> `TestLogitsPipeVsSamplingOps.test_sequential_logits_topk_topp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L863)

<a id="rule-b7b5bccf7051e"></a> `TestLogitsPipeVsSamplingOps.test_sequential_logits_topk_topp_sample`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L865)

<a id="rule-e6e9f9597b65a"></a> `TestLogitsPipeVsSamplingOps.test_sequential_logits_topk_topp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L864)

<a id="rule-67ec063783047"></a> `TestLogitsPipeVsSamplingOps.test_sequential_probs_topk_topp_sample`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L801)

<a id="rule-a607bc50259f4"></a> `TestLogitsPipeVsSamplingOps.test_sequential_probs_topk_topp_sample`。测试把 `'p'` 轮换为 `[0.1, 0.5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L803)

<a id="rule-4d2127fbec2fb"></a> `TestLogitsPipeVsSamplingOps.test_sequential_probs_topk_topp_sample`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L802)

<a id="rule-9339a586698de"></a> `TestLogitsPipeVsSamplingOps.test_temperature_softmax`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L589)

<a id="rule-d437739daec79"></a> `TestLogitsPipeVsSamplingOps.test_temperature_softmax`。测试把 `'temperature'` 轮换为 `[1.0, 0.5, 0.1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L591)

<a id="rule-869a190859e37"></a> `TestLogitsPipeVsSamplingOps.test_temperature_softmax`。测试把 `'temperature_arr'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L592)

<a id="rule-f79baf6115d22"></a> `TestLogitsPipeVsSamplingOps.test_temperature_softmax`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L590)

<a id="rule-11d64b952741a"></a> `TestLogitsPipeVsSamplingOps.test_topp`。测试把 `'batch_size'` 轮换为 `[1, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L612)

<a id="rule-47479071f2813"></a> `TestLogitsPipeVsSamplingOps.test_topp`。测试把 `'p'` 轮换为 `[0.1, 0.5, 0.9]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L614)

<a id="rule-ab652b4b50d66"></a> `TestLogitsPipeVsSamplingOps.test_topp`。测试把 `'vocab_size'` 轮换为 `[111, 32000, 128256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_logits_processor.py#L613)

<a id="rule-2ea0fe9803a9f"></a> `TestMNNVLUnsupportedPatterns.test_layout_code_not_supported`。测试把 `'layout_code'` 轮换为 `[QuantizationSFLayout.LINEAR, QuantizationSFLayout.SWIZZLED_128x4, QuantizationSFLayout.SWIZZLED_8x4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_allreduce_negative.py#L84)

<a id="rule-18f8baf8407b9"></a> `TestMicroKernel.test_micro_functional_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1779)

<a id="rule-7bdee6233874e"></a> `TestMicroKernel.test_micro_functional_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1760)

<a id="rule-4f2e6cfd122a7"></a> `TestMicroKernel.test_micro_functional_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1762)

<a id="rule-c1a0f6cd1563f"></a> `TestMicroKernel.test_micro_functional_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1761)

<a id="rule-e4bbb3da522c7"></a> `TestMicroKernel.test_micro_functional_accuracy`。测试把 `'num_experts'` 轮换为 `[256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1727)

<a id="rule-c6ffadad33335"></a> `TestMicroKernel.test_micro_functional_accuracy`。测试把 `'num_tokens'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1725)

<a id="rule-38d1240b5dcd6"></a> `TestMicroKernel.test_micro_functional_accuracy`。测试把 `'top_k'` 轮换为 `[2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1726)

<a id="rule-d924cffa9a7a6"></a> `TestMicroKernel.test_micro_pairs_exceed_local_experts`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2187)

<a id="rule-b5c311a11f747"></a> `TestMicroKernel.test_micro_pairs_exceed_local_experts`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2168)

<a id="rule-67b9e0f765dfe"></a> `TestMicroKernel.test_micro_pairs_exceed_local_experts`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2170)

<a id="rule-e755d7d1ffc2c"></a> `TestMicroKernel.test_micro_pairs_exceed_local_experts`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2169)

<a id="rule-e1c69063feb86"></a> `TestMicroKernel.test_micro_pairs_exceed_local_experts`。测试把 `'num_tokens,top_k,num_experts'` 轮换为 `[(2, 8, 8), (4, 8, 16), (4, 4, 8)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2120)

<a id="rule-bbc5b2cf31ece"></a> `TestMicroKernel.test_micro_single_token_unique_path`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2115)

<a id="rule-2d8727c59132c"></a> `TestMicroKernel.test_micro_single_token_unique_path`。断言要求 `result.shape` 等于 `(1, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2096)

<a id="rule-783d809af3e56"></a> `TestMicroKernel.test_micro_single_token_unique_path`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2098)

<a id="rule-9dec4c7a6449c"></a> `TestMicroKernel.test_micro_single_token_unique_path`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2097)

<a id="rule-5a8ad0ca7235d"></a> `TestMicroKernel.test_micro_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1839)

<a id="rule-d3eb5bff5bcb9"></a> `TestMicroKernel.test_micro_wrapper_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1821)

<a id="rule-7bf39a3b99dc9"></a> `TestMicroKernel.test_micro_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1822)

<a id="rule-c30bb82ae2c43"></a> `TestMicroKernel.test_w4a16_direct_micro_cuda_graph`。断言要求 `output.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2016)

<a id="rule-02709aae9678b"></a> `TestMicroKernel.test_w4a16_direct_micro_cuda_graph`。断言要求 `torch.isfinite(output).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2017)

<a id="rule-e28dcdd502d29"></a> `TestMicroKernel.test_w4a16_direct_micro_cuda_graph`。断言要求 以下条件不成立（`(output == 0).all()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2018)

<a id="rule-d4776fef0cf6c"></a> `TestMicroKernel.test_w4a16_direct_micro_functional_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1893)

<a id="rule-8cf440625321f"></a> `TestMicroKernel.test_w4a16_direct_micro_functional_accuracy`。测试把 `'num_tokens'` 轮换为 `[1, 2, 4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1844)

<a id="rule-64e4913a3d6eb"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.block_expert_ids.numel()` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2052)

<a id="rule-fe57d1301742d"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.expert_offsets.numel()` 等于 `workspace.route_num_experts + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2053)

<a id="rule-2862eb5130094"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.fc1_c_tmp.numel()` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2049)

<a id="rule-2a613612f4112"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.fc2_c_tmp.numel()` 大于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2050)

<a id="rule-4afeb1136afd0"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.intermediate_cache13.numel()` 至少为 `routed_rows * max(hidden_size, 2 * intermediate_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2042)

<a id="rule-eb2fde21f2b3c"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.intermediate_cache2.shape` 等于 `(workspace.routed_rows_capacity, intermediate_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2045)

<a id="rule-da59776685ebd"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.packed_route_indices.numel()` 至少为 `routed_rows`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2051)

<a id="rule-f3afca89fef10"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.quant_mode` 等于 `'w4a16'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2040)

<a id="rule-10fc57a74a186"></a> `TestMicroKernel.test_w4a16_direct_micro_workspace_capacity`。断言要求 `workspace.routed_rows_capacity` 至少为 `routed_rows`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L2041)

<a id="rule-2fd9773196713"></a> `TestMicroKernel.test_w4a16_direct_micro_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_b12x_fused_moe.py#L1952)

<a id="rule-4cd225b84a39d"></a> `TestMoEConfigDictProtocol.test_getitem`。断言要求 `cfg['routing']` 对象是 `routing`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L322)

<a id="rule-2e84c029aea57"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'activation'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L311)

<a id="rule-0b80873325565"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'backend'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L312)

<a id="rule-0beb733892c9a"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'execution'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L313)

<a id="rule-3477c4f28b125"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'experts'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L310)

<a id="rule-8b951a3d4d248"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'quant'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L309)

<a id="rule-ba23a24cb7980"></a> `TestMoEConfigDictProtocol.test_keys`。断言要求 `'routing'` 属于 `keys`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L308)

<a id="rule-deb1746fda7d0"></a> `TestMoEConfigDictProtocol.test_unpack`。断言要求 `isinstance(d['backend'], BackendOptions)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L332)

<a id="rule-a21c1236208e7"></a> `TestMoEConfigDictProtocol.test_unpack`。断言要求 `isinstance(d['routing'], RoutingConfig)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L331)

<a id="rule-c78617bd20f8f"></a> `TestMoELayerMVPValidation.test_non_nvfp4_quant_rejected`。测试把 `'variant'` 轮换为 `[v for v in QuantVariant if v is not QuantVariant.NVFP4]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L581)

<a id="rule-f42443231059c"></a> `TestMoELayerMVPValidation.test_non_swiglu_activation_rejected`。测试把 `'act'` 轮换为 `[a for a in ActivationType if a is not ActivationType.Swiglu]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_unified_moe.py#L592)

<a id="rule-6f8d4bf9eb2b7"></a> `TestNormalizeDimParam.test_2d_tuple`。断言要求 `isinstance(result, dim3)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L194)

<a id="rule-71ff45b818135"></a> `TestNormalizeDimParam.test_2d_tuple`。断言要求 `result.x` 等于 `expected.x`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L195)

<a id="rule-c5be945a8e082"></a> `TestNormalizeDimParam.test_2d_tuple`。断言要求 `result.y` 等于 `expected.y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L196)

<a id="rule-fc1f011e77f24"></a> `TestNormalizeDimParam.test_2d_tuple`。断言要求 `result.z` 等于 `expected.z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L197)

<a id="rule-e02e2bf786178"></a> `TestNormalizeDimParam.test_2d_tuple`。测试把 `'dim_tuple,expected'` 轮换为 `[((2, 3), dim3(2, 3, 1)), ((10, 20), dim3(10, 20, 1)), ((256, 128), dim3(256, 128, 1))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L183)

<a id="rule-72f67a3307932"></a> `TestNormalizeDimParam.test_2d_tuple_negative`。断言要求 `'Dimension values must be non-negative'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L211)

<a id="rule-91fce41375ca7"></a> `TestNormalizeDimParam.test_2d_tuple_negative`。测试把 `'dim_tuple'` 轮换为 `[(2, -3), (-10, 20), (-1, -1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L199)

<a id="rule-5846f66e19c9f"></a> `TestNormalizeDimParam.test_3d_tuple`。断言要求 `isinstance(result, dim3)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L224)

<a id="rule-35303a658929d"></a> `TestNormalizeDimParam.test_3d_tuple`。断言要求 `result.x` 等于 `expected.x`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L225)

<a id="rule-58014f45fc301"></a> `TestNormalizeDimParam.test_3d_tuple`。断言要求 `result.y` 等于 `expected.y`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L226)

<a id="rule-1214228a51af3"></a> `TestNormalizeDimParam.test_3d_tuple`。断言要求 `result.z` 等于 `expected.z`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L227)

<a id="rule-5c9b1f096cba8"></a> `TestNormalizeDimParam.test_3d_tuple`。测试把 `'dim_tuple,expected'` 轮换为 `[((2, 3, 4), dim3(2, 3, 4)), ((10, 20, 30), dim3(10, 20, 30)), ((256, 128, 64), dim3(256, 128, 64))]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L213)

<a id="rule-9d661403d845e"></a> `TestNormalizeDimParam.test_3d_tuple_negative`。断言要求 `'Dimension values must be non-negative'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L241)

<a id="rule-245be6964ee4d"></a> `TestNormalizeDimParam.test_3d_tuple_negative`。测试把 `'dim_tuple'` 轮换为 `[(2, 3, -4), (10, -20, 30), (-1, -1, -1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L229)

<a id="rule-fd8062f09f011"></a> `TestNormalizeDimParam.test_dim3_instance`。断言要求 `normalize_dim_param(dim)` 对象是 `dim`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L152)

<a id="rule-bc1d318f246a9"></a> `TestNormalizeDimParam.test_invalid_tuple_length`。断言要求 `'Tuple dimension must have 2 or 3 elements'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L255)

<a id="rule-ebe68448840a6"></a> `TestNormalizeDimParam.test_invalid_tuple_length`。测试把 `'dim_tuple'` 轮换为 `[(), (1,), (1, 2, 3, 4)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L243)

<a id="rule-fa578a6a58fd7"></a> `TestNormalizeDimParam.test_negative_integer`。断言要求 `'Dimension value must be non-negative'` 属于 `str(excinfo.value)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L181)

<a id="rule-8884dbe5026d2"></a> `TestNormalizeDimParam.test_negative_integer`。测试把 `'value'` 轮换为 `[-1, -10]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L170)

<a id="rule-8a0a6077f17ac"></a> `TestNormalizeDimParam.test_positive_integer`。断言要求 `isinstance(result, dim3)`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L165)

<a id="rule-de3cf41e0d123"></a> `TestNormalizeDimParam.test_positive_integer`。断言要求 `result.x` 等于 `value`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L166)

<a id="rule-26e4f9087f054"></a> `TestNormalizeDimParam.test_positive_integer`。断言要求 `result.y` 等于 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L167)

<a id="rule-b076351c0102e"></a> `TestNormalizeDimParam.test_positive_integer`。断言要求 `result.z` 等于 `1`。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L168)

<a id="rule-9b0a8646206f0"></a> `TestNormalizeDimParam.test_positive_integer`。测试把 `'value'` 轮换为 `[1, 10, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/coop/test_common.py#L154)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
