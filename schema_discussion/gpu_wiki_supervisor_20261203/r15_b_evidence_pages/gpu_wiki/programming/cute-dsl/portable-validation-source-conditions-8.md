# PORTABLE · 输入与测试条件（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-635c82eabeabd"></a> `TestCLCVarlen.test_varlen_gqa`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 32], [1, 512, 1, 1], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L419)

<a id="rule-a99def97e8e92"></a> `TestCLCVarlen.test_varlen_head_dims`。测试把 `'d'` 轮换为 `[64, 96, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L444)

<a id="rule-57bbeb061f000"></a> `TestCLCVarlen.test_varlen_primes`。测试把 `'seqlens'` 轮换为 `[[127, 131, 251, 193], [1, 3, 7, 13, 31, 61], [509, 127, 251, 67]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L436)

<a id="rule-e7875758c75ab"></a> `TestCLCVarlen.test_varlen_repeatability`。测试把 `'trial'` 轮换为 `range(3)`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L448)

<a id="rule-d81c44beaf1da"></a> `TestCLCVarlen.test_varlen_seqused_splitkv`。测试把 `'num_splits'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L465)

<a id="rule-849fad34d7a8a"></a> `TestCLCVarlen.test_varlen_seqused_splitkv`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 256], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L461)

<a id="rule-4b37a831097ba"></a> `TestCLCVarlen.test_varlen_seqused_splitkv_gqa`。测试把 `'num_splits'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L481)

<a id="rule-a9cf1572a7d47"></a> `TestCLCVarlen.test_varlen_seqused_splitkv_gqa`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 256], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L477)

<a id="rule-1ef7b6f19ae89"></a> `TestCLCVarlen.test_varlen_splitkv`。测试把 `'num_splits'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L457)

<a id="rule-9b7bc970dada7"></a> `TestCLCVarlen.test_varlen_splitkv`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 256], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L453)

<a id="rule-8b170f68e366b"></a> `TestCLCVarlen.test_varlen_splitkv_gqa`。测试把 `'num_splits'` 轮换为 `[2, 3]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L473)

<a id="rule-95cd098d50a70"></a> `TestCLCVarlen.test_varlen_splitkv_gqa`。测试把 `'seqlens'` 轮换为 `[[64, 128, 32, 256], [255, 129, 63, 193]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L469)

<a id="rule-62f1173c06ed8"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1074)

<a id="rule-6908741b24f5e"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。断言要求 `result.dtype` 等于 `torch.bfloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1054)

<a id="rule-086e4264c6045"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1053)

<a id="rule-c3a96850e4a30"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1056)

<a id="rule-1f74d0b5398f4"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1055)

<a id="rule-fa65f88125180"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。测试把 `'activation'` 轮换为 `['silu', 'relu2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1009)

<a id="rule-84574942fab91"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。测试把 `'hidden_size,intermediate_size'` 轮换为 `[(256, 512), (1024, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1003)

<a id="rule-801cd9aa1efd0"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1008)

<a id="rule-ef416f1f87804"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。测试把 `'num_tokens'` 轮换为 `[128, 515, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1007)

<a id="rule-73aa5b793986d"></a> `TestCuteDslFusedMoeFunctional.test_numerical_accuracy`。测试把 `'top_k'` 轮换为 `[1, 2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1006)

<a id="rule-7c42136927f06"></a> `TestCuteDslFusedMoeFunctional.test_with_autotune`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1112)

<a id="rule-bb898979417cd"></a> `TestCuteDslFusedMoeFunctional.test_with_autotune`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1113)

<a id="rule-27574a815dd23"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_after_autotune`。断言要求 `finalized` 等于 `[True]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1521)

<a id="rule-ea81fbabaee73"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_after_autotune`。断言要求 `wrapper_ref()` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1520)

<a id="rule-99fccf21c81f9"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_after_autotune.autotune_and_drop_cuda_graph_wrapper`。断言要求 `any((isinstance(k, tuple) and k[:1] == ('CuteDslMoEWrapper::run',) for k in autotuner.profiling_cache))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1510)

<a id="rule-6a38783cd611d"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_after_autotune.autotune_and_drop_cuda_graph_wrapper`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1506)

<a id="rule-7896a1c923db2"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_before_autotune`。断言要求 `finalized` 等于 `[True]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1421)

<a id="rule-4d34174beab8e"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_before_autotune`。断言要求 `result.shape` 等于 `(target_num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1446)

<a id="rule-d0d5851ce676c"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_before_autotune`。断言要求 `wrapper_ref()` 对象是 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1420)

<a id="rule-51112c15f0308"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_before_autotune`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1447)

<a id="rule-bccc3d78dd3ff"></a> `TestCuteDslMoEWrapper.test_cuda_graph_wrapper_lifetime_before_autotune.warmup_and_drop_cuda_graph_wrapper`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1413)

<a id="rule-2f865535fe359"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1186)

<a id="rule-55cf4c1e9523c"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1167)

<a id="rule-13ed9969a7a4c"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1169)

<a id="rule-2c152da021780"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1168)

<a id="rule-b94cae8d5b6f6"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1128)

<a id="rule-e62694a66a481"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。测试把 `'num_tokens'` 轮换为 `[128, 256, 512]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1126)

<a id="rule-3bd11be859084"></a> `TestCuteDslMoEWrapper.test_wrapper_accuracy`。测试把 `'top_k'` 轮换为 `[2, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1127)

<a id="rule-e11c8d17a2d9a"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。断言要求 `max_diff` 小于 `0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1276)

<a id="rule-1ca7061e69083"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。断言要求 `output.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1255)

<a id="rule-7151b42a3db6b"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1294)

<a id="rule-15366411c5c87"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。断言要求 以下条件不成立（`(output == 0).all()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1263)

<a id="rule-623df83f32b80"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。断言要求 以下条件不成立（`torch.isnan(output).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1262)

<a id="rule-a1a79e9052d1d"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。测试把 `'num_experts'` 轮换为 `[256, 384]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1191)

<a id="rule-599d983474a39"></a> `TestCuteDslMoEWrapper.test_wrapper_cuda_graph`。测试把 `'num_tokens'` 轮换为 `[64, 128, 256]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1190)

<a id="rule-7beeea37a1c35"></a> `TestCuteDslMoEWrapper.test_wrapper_with_autotune`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1361)

<a id="rule-efda5e4af0a3c"></a> `TestCuteDslMoEWrapper.test_wrapper_with_autotune`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1342)

<a id="rule-dba69b97ca5fd"></a> `TestCuteDslMoEWrapper.test_wrapper_with_autotune`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1343)

<a id="rule-eb10a01149c03"></a> `TestCuteDslMoEWrapper.test_wrapper_with_autotune`。测试把 `'activation'` 轮换为 `['silu', 'relu2']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1298)

<a id="rule-7cd5ec78dcc55"></a> `TestExpertParallelism.test_functional_with_ep`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1760)

<a id="rule-adf9ce34d32c0"></a> `TestExpertParallelism.test_functional_with_ep`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1738)

<a id="rule-497e33f8e5b01"></a> `TestExpertParallelism.test_functional_with_ep`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1740)

<a id="rule-66922965cb0ce"></a> `TestExpertParallelism.test_functional_with_ep`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1739)

<a id="rule-123e2db25d59a"></a> `TestExpertParallelism.test_functional_with_ep`。测试把 `'ep_size'` 轮换为 `[8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1698)

<a id="rule-d5876270341b3"></a> `TestExpertParallelism.test_wrapper_with_ep`。断言要求 `passed`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1693)

<a id="rule-6e8d71b9ab452"></a> `TestExpertParallelism.test_wrapper_with_ep`。断言要求 `result.shape` 等于 `(num_tokens, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1671)

<a id="rule-bdd79e4f2c091"></a> `TestExpertParallelism.test_wrapper_with_ep`。断言要求 以下条件不成立（`torch.isinf(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1673)

<a id="rule-0348016908e13"></a> `TestExpertParallelism.test_wrapper_with_ep`。断言要求 以下条件不成立（`torch.isnan(result).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1672)

<a id="rule-20700a31814de"></a> `TestExpertParallelism.test_wrapper_with_ep`。测试把 `'ep_rank'` 轮换为 `[0, -1]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1617)

<a id="rule-e05b3084e0c9b"></a> `TestExpertParallelism.test_wrapper_with_ep`。测试把 `'ep_size'` 轮换为 `[1, 8, 32]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L1616)

<a id="rule-d316dfb6855fa"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。测试把 `'batch_size'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L688)

<a id="rule-01532ca161b46"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。测试把 `'batch_size'` 轮换为 `[1, 16, 64]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L727)

<a id="rule-af23d744431aa"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L689)

<a id="rule-c48ab15abc3ae"></a> `TestFusedVsSeparateFP4Quantize.test_global_scale_value_consistency`。测试把 `'hidden_size'` 轮换为 `[256, 1024, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L728)

<a id="rule-782bc38950945"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L592)

<a id="rule-045a795f9016a"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L634)

<a id="rule-d9e981d49847b"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L594)

<a id="rule-afe9199c703c6"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L636)

<a id="rule-1cb4ab173d296"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'hidden_size'` 轮换为 `[128, 256, 512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L593)

<a id="rule-eecee41b93c15"></a> `TestFusedVsSeparateFP4Quantize.test_mxfp4_fused_matches_separate`。测试把 `'hidden_size'` 轮换为 `[128, 256, 512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L635)

<a id="rule-875831450fd9e"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L484)

<a id="rule-13ebdfc0ddf6c"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'batch_size'` 轮换为 `[1, 4, 16, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L528)

<a id="rule-6990401af2a89"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L486)

<a id="rule-76da7d5792a12"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L530)

<a id="rule-6bb2c4b6be53c"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'hidden_size'` 轮换为 `[64, 256, 512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L485)

<a id="rule-deb1c373dc29b"></a> `TestFusedVsSeparateFP4Quantize.test_nvfp4_fused_matches_separate`。测试把 `'hidden_size'` 轮换为 `[64, 256, 512, 1024, 2048, 4096]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L529)

<a id="rule-a98ef17ca07bd"></a> `TestGetMaxNumPermutedTokens.test_consistent_with_get_max_num_tiles`。断言要求 `permuted` 等于 `tiles * tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L814)

<a id="rule-271dcfaf85ada"></a> `TestGetMaxNumPermutedTokens.test_consistent_with_get_max_num_tiles`。测试把 `'num_tokens,top_k,num_local_experts,tile_size'` 轮换为 `TestGetMaxNumTiles._DEEPSEEK_V3_SHAPES + TestGetMaxNumTiles._GENERIC_MOE_SHAPES + TestGetMaxNumTiles._EDGE_CASE_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L789)

<a id="rule-e5bb6bf62aea6"></a> `TestGetMaxNumTiles._worst_case_actual_tile_count`。断言要求 `sum(per_expert)` 等于 `num_expanded_tokens`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L608)

<a id="rule-36993f321307e"></a> `TestGetMaxNumTiles.test_below_or_at_local_experts_threshold`。断言要求 `get_max_num_tiles(2, 8, 32, 128)` 等于 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L742)

<a id="rule-fdcd1235730a6"></a> `TestGetMaxNumTiles.test_below_or_at_local_experts_threshold`。断言要求 `get_max_num_tiles(2, 8, 32, 256)` 等于 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L744)

<a id="rule-29d470f948faf"></a> `TestGetMaxNumTiles.test_below_or_at_local_experts_threshold`。断言要求 `get_max_num_tiles(4, 8, 32, 128)` 等于 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L743)

<a id="rule-5ab3d1c274bb2"></a> `TestGetMaxNumTiles.test_matches_trtllm_compact_formula`。断言要求 `actual` 等于 `expected`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L693)

<a id="rule-439b8859ea93b"></a> `TestGetMaxNumTiles.test_matches_trtllm_compact_formula`。测试把 `'num_tokens,top_k,num_local_experts,tile_size'` 轮换为 `_DEEPSEEK_V3_SHAPES + _GENERIC_MOE_SHAPES + _EDGE_CASE_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L666)

<a id="rule-9e2e50b2edb1c"></a> `TestGetMaxNumTiles.test_monotonic_in_num_tokens`。断言要求 `cur` 至少为 `prev`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L776)

<a id="rule-fb2e7fc07f0cc"></a> `TestGetMaxNumTiles.test_worst_case_construction_is_tight`。断言要求 `bound` 等于 `worst_case`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L721)

<a id="rule-785e0f53ea8cf"></a> `TestGetMaxNumTiles.test_worst_case_construction_is_tight`。测试把 `'num_tokens,top_k,num_local_experts,tile_size'` 轮换为 `_DEEPSEEK_V3_SHAPES + _GENERIC_MOE_SHAPES + _EDGE_CASE_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L700)

<a id="rule-8f10f2ccd0339"></a> `TestGetMaxNumTiles.test_zero_tokens`。断言要求 `get_max_num_tiles(0, 8, 32, 128)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L733)

<a id="rule-3a3a1a8fa7643"></a> `TestGetMaxNumTiles.test_zero_tokens`。断言要求 `get_max_num_tiles(0, 8, 32, 256)` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_cute_dsl_fused_moe.py#L734)

<a id="rule-36f271850454c"></a> `TestHashCallable.test_closure_values_affect_hash`。断言要求 `hash1` 不等于 `hash2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L179)

<a id="rule-cf9a8cbbcafd8"></a> `TestHashCallable.test_closure_values_affect_hash`。断言要求 `hash1` 不等于 `hash2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L192)

<a id="rule-939ea0afbdbed"></a> `TestHashCallable.test_different_functions_produce_different_hashes`。断言要求 `hash_a` 不等于 `hash_b`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L88)

<a id="rule-bee1919731dd6"></a> `TestHashCallable.test_different_functions_produce_different_hashes`。断言要求 `hash_a` 不等于 `hash_b`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L88)

<a id="rule-bb1c5027dc1a0"></a> `TestHashCallable.test_fallback_to_source_hashing`。断言要求 `isinstance(result, str)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L64)

<a id="rule-af8b69348171d"></a> `TestHashCallable.test_fallback_to_source_hashing`。断言要求 `isinstance(result, str)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L64)

<a id="rule-b16713c6930fd"></a> `TestHashCallable.test_fallback_to_source_hashing`。断言要求 `len(result)` 等于 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L65)

<a id="rule-92a2e2c209d2a"></a> `TestHashCallable.test_fallback_to_source_hashing`。断言要求 `len(result)` 等于 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_utils.py#L65)

<a id="rule-c3c13e3ad2cee"></a> `TestHashCallable.test_fast_path_on_wrapped_skips_expensive_hashing`。断言要求 `call_tracker['getsource']` 等于 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_utils.py#L159)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
