# SM100 · 输入与测试条件（30）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0a39b3c502dc7"></a> `chunk_gated_delta_rule_fwd_h`。断言要求 `K_dim` 等于 `128`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L2104)

<a id="rule-30f038df93a7c"></a> `chunk_gated_delta_rule_fwd_h`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L2095)

<a id="rule-9da7949db5152"></a> `chunk_gated_delta_rule_fwd_h`。分支 `is_varlen`。断言要求 `B` 等于 `1`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L2115)

<a id="rule-968b9c4139153"></a> `chunk_gla_fwd_o`。分支 `is_varlen`。断言要求 （`cu_seqlens` 对象不同于 `None`） 且 （`chunk_indices` 对象不同于 `None`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1806)

<a id="rule-24a000473c0a7"></a> `chunk_gla_fwd_o`。分支 `is_varlen`。断言要求 （`h.dim()` 等于 `5`） 且 （`h.shape[0]` 等于 `1`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1810)

<a id="rule-7a54070efa9f0"></a> `chunk_gla_fwd_o`。分支 `is_varlen`。断言要求 （`q.dim()` 等于 `4`） 且 （`q.shape[0]` 等于 `1`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1809)

<a id="rule-cadb117cacfa0"></a> `chunk_kda_bwd_wy_dqkg_fused`。断言要求 `cu_seqlens.dtype` 等于 `torch.int32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L3035)

<a id="rule-3113f2da2271f"></a> `chunk_kda_bwd_wy_dqkg_fused`。断言要求 （`cu_seqlens` 对象不同于 `None`） 且 （`chunk_indices` 对象不同于 `None`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L3033)

<a id="rule-d7ba0f01dc279"></a> `main`。断言要求 （`HV` 至少为 `H`） 且 （`HV % H` 等于 `0`）。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1886)

<a id="rule-7ed992d3ad465"></a> `test_blockscaled_mxfp8_major_modes`。测试把 `'a_major'` 轮换为 `['k', 'm']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L614)

<a id="rule-a6ae53674b47d"></a> `test_blockscaled_mxfp8_major_modes`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L615)

<a id="rule-d1b316e50d740"></a> `test_blockscaled_mxfp8_strided_sf`。测试把 `'rk_pad'` 轮换为 `[1, 3, 5]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L811)

<a id="rule-6de67f94da0fc"></a> `test_blockscaled_mxfp8_varlen_k`。测试把 `'seqlens_k'` 轮换为 `[[128, 128, 128], [128, 256, 128], [96, 160, 128], [32, 256, 64, 128]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L759)

<a id="rule-bf3e658ef90e2"></a> `test_blockscaled_mxfp8_varlen_m_nonaligned`。测试把 `'b_major'` 轮换为 `['k', 'n']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L693)

<a id="rule-10ebe530dd10a"></a> `test_blockscaled_mxfp8_varlen_m_nonaligned`。测试把 `'seqlens_m'` 轮换为 `[[128, 128, 128], [100, 200, 150], [30, 300, 64, 200], [1, 128, 127, 129]]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L694)

<a id="rule-afaad3dd426aa"></a> `test_mxfp8_interface`。测试把 `'batched'` 轮换为 `[False, True]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L569)

<a id="rule-4e958f2e51b29"></a> `test_mxfp8_interface`。测试把 `'shape_mnk'` 轮换为 `[(256, 256, 256), (512, 256, 256), (128, 128, 256)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L568)

<a id="rule-d275028a06423"></a> `test_scale_layout_matches_cublas`。测试把 `'mn,sf_k,l'` 轮换为 `[(128, 4, 1), (256, 16, 1), (384, 12, 2), (512, 8, 1)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_gemm_sm100_blockscaled.py#L444)

<a id="rule-c9a5513964387"></a> `test_tgv_gemm_sm100_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(device='cuda', M=16, N=1024, K=1024), dict(device='cuda', M=8, N=2048, K=1024)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_tgv_gemm_sm100_reference_correctness.py#L12)

[返回SM100 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-d9935fe34)
