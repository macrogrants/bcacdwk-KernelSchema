# PORTABLE · 输入与测试条件（86）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-c2a7b5713cefb"></a> `test_mxfp8_grouped_quantize`。断言要求 `out.dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L116)

<a id="rule-d15f894159cc6"></a> `test_mxfp8_grouped_quantize`。断言要求 `out.shape` 等于 `(b, m, padded_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L115)

<a id="rule-a3c459fda6eb6"></a> `test_mxfp8_grouped_quantize`。断言要求 `out_scale.dtype` 等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L118)

<a id="rule-44de5ebde450c"></a> `test_mxfp8_grouped_quantize`。断言要求 `out_scale.shape` 等于 `(b, padded_m // 128, padded_k // 128, 32, 4, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L117)

<a id="rule-f03cc4772aa8d"></a> `test_mxfp8_grouped_quantize`。测试把 `'batch_shape'` 轮换为 `[(1, 120, 64), (2, 128, 128), (3, 256, 160)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L92)

<a id="rule-4709c5c25d0a3"></a> `test_mxfp8_grouped_quantize`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L93)

<a id="rule-2fa5793c8a376"></a> `test_mxfp8_grouped_quantize_cuda_graph`。测试把 `'batch_shape'` 轮换为 `[(2, 128, 256), (3, 256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L201)

<a id="rule-f381c75cb4caa"></a> `test_mxfp8_grouped_quantize_cuda_graph_pool_reuse`。测试把 `'batch_shape'` 轮换为 `[(2, 128, 256), (3, 256, 128)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L239)

<a id="rule-d0e6ac80f1587"></a> `test_mxfp8_grouped_quantize_empty_group`。断言要求 `out.shape` 等于 `(b, m, padded_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L171)

<a id="rule-51f4233a41219"></a> `test_mxfp8_grouped_quantize_empty_group`。断言要求 `out_scale.shape` 等于 `(b, padded_m // 128, padded_k // 128, 32, 4, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L172)

<a id="rule-3912497a9dae9"></a> `test_mxfp8_grouped_quantize_empty_group`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L146)

<a id="rule-32ee3c2967368"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `out_fake.dtype` 等于 `out_real.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L499)

<a id="rule-e8275325e7e0e"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `out_fake.shape` 等于 `out_real.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L498)

<a id="rule-f64b8576f2bbc"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `out_fake.stride()` 等于 `out_real.stride()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L500)

<a id="rule-b07d52b976a37"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `sf_fake.dtype` 等于 `sf_real.dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L502)

<a id="rule-cec72bbc4da77"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `sf_fake.shape` 等于 `sf_real.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L501)

<a id="rule-f98033e986c5e"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。断言要求 `sf_fake.stride()` 等于 `sf_real.stride()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L503)

<a id="rule-9a7cff87955be"></a> `test_mxfp8_grouped_quantize_fake_op_matches_real`。测试把 `'batch_shape'` 轮换为 `[(2, 128, 128), (3, 256, 160)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L470)

<a id="rule-5d731afc78860"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。断言要求 `out.dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L464)

<a id="rule-1b032468db13d"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。断言要求 `out.shape` 等于 `(m, padded_k, b)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L463)

<a id="rule-d6c5a48b332ae"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。断言要求 `out.stride()` 等于 `(padded_k, 1, m * padded_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L465)

<a id="rule-01c6aa3a59230"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。断言要求 `sf.dtype` 等于 `torch.uint8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L467)

<a id="rule-7cf1bf7e1455f"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。断言要求 `sf.shape` 等于 `(32, 4, padded_m // 128, 4, padded_k // 128, b)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L466)

<a id="rule-49ef79377dd52"></a> `test_mxfp8_grouped_quantize_fake_op_metadata`。测试把 `'batch_shape'` 轮换为 `[(1, 120, 64), (2, 128, 128), (3, 256, 160), (4, 200, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L439)

<a id="rule-0840f853f9a89"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `out.dtype` 等于 `torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L422)

<a id="rule-8647870ecb96c"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `out.shape` 等于 `(m, padded_k, b)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L423)

<a id="rule-175473450b3fc"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `out.stride()` 等于 `(padded_k, 1, m * padded_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L424)

<a id="rule-240e1abf7ac06"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `sf.element_size()` 等于 `sfa_oracle.element_size()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L436)

<a id="rule-a3872692f861b"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `sf.shape` 等于 `tuple(sfa_oracle.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L431)

<a id="rule-b8674ee6bb2e0"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。断言要求 `sf.stride()` 等于 `tuple(sfa_oracle.stride())`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L432)

<a id="rule-14391c9a44ce1"></a> `test_mxfp8_grouped_quantize_matches_gemm_sfa_layout`。测试把 `'batch_shape'` 轮换为 `[(2, 256, 512), (3, 200, 160), (4, 128, 2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L382)

<a id="rule-545ff25da5361"></a> `test_mxfp8_grouped_quantize_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(B=2, M=128, K=4096), dict(B=3, M=256, K=2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp8_grouped_quantize_reference_correctness.py#L29)

<a id="rule-5cdb5cf6ac82f"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'fp8_dtype'` 轮换为 `[torch.float8_e4m3fn, torch.float8_e5m2]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L247)

<a id="rule-4b0896b90645f"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'group_size'` 轮换为 `[1, 2, 4, 8]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L246)

<a id="rule-a16688e58103c"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'k'` 轮换为 `[128, 256, 512, 2880, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L245)

<a id="rule-c477e0b96ea87"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'m'` 轮换为 `[4, 128, 256, 512, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L243)

<a id="rule-54082d8d4fbb7"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'n'` 轮换为 `[128, 256, 512, 2879, 4096, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L244)

<a id="rule-a680176cb9bad"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。测试把 `'out_dtype'` 轮换为 `[torch.bfloat16, torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L248)

<a id="rule-3dc2d79ea83af"></a> `test_mxfp8_output`。测试把 `'batch_size,seq_len'` 轮换为 `[(1, 768), (2, 1920)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L584)

<a id="rule-1b0c525d736e8"></a> `test_mxfp8_output`。测试把 `'mode'` 轮换为 `['gate_residual_gamma_beta', 'residual_scale_shift']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L583)

<a id="rule-2c51b2bb96749"></a> `test_mxfp8_quantize_alignment_torch_device`。断言要求 `a_fp8.shape[1]` 等于 `padded_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L565)

<a id="rule-774729bdfa0d2"></a> `test_mxfp8_quantize_alignment_torch_device`。断言要求 `torch.all(paddings == 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L569)

<a id="rule-5baacfa7aa042"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'alignment'` 轮换为 `[64, 128]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L548)

<a id="rule-2179b5ef63cde"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L549)

<a id="rule-8282602c93001"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L546)

<a id="rule-3a9b1bb9d38c6"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L547)

<a id="rule-3a0981cc28a35"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'k'` 轮换为 `[1568]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L545)

<a id="rule-e43f76ca3cab0"></a> `test_mxfp8_quantize_alignment_torch_device`。测试把 `'m'` 轮换为 `[1, 2, 16, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L544)

<a id="rule-aed66cf30b0c7"></a> `test_mxfp8_quantize_all_zeros`。断言要求 `(a_fp8.float() == 0).all()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L639)

<a id="rule-e1553512127f1"></a> `test_mxfp8_quantize_all_zeros`。断言要求 以下条件不成立（`torch.isnan(a_fp8.float()).any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L636)

<a id="rule-6c9b76fba97ef"></a> `test_mxfp8_quantize_all_zeros`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L621)

<a id="rule-69c04194a25d3"></a> `test_mxfp8_quantize_all_zeros`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L619)

<a id="rule-0cda60aba17b5"></a> `test_mxfp8_quantize_all_zeros`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L620)

<a id="rule-7ed9ba355b735"></a> `test_mxfp8_quantize_denormal_inputs`。断言要求 `inf_count` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L612)

<a id="rule-ddb3cd004cf5a"></a> `test_mxfp8_quantize_denormal_inputs`。断言要求 `nan_count` 等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L608)

<a id="rule-3effe2ebcc7eb"></a> `test_mxfp8_quantize_denormal_inputs`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L585)

<a id="rule-94e2aebc56b87"></a> `test_mxfp8_quantize_denormal_inputs`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L583)

<a id="rule-e11bf5abcbc15"></a> `test_mxfp8_quantize_denormal_inputs`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L584)

<a id="rule-8378bd02eb7dc"></a> `test_mxfp8_quantize_denormal_inputs`。测试把 `'k'` 轮换为 `[128, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L582)

<a id="rule-518c8286f34bb"></a> `test_mxfp8_quantize_denormal_inputs`。测试把 `'m'` 轮换为 `[1, 3, 128, 2048]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L581)

<a id="rule-6bf1f5f007ed2"></a> `test_mxfp8_quantize_extreme_scale_inputs`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L735)

<a id="rule-685a9fc051b6e"></a> `test_mxfp8_quantize_extreme_scale_inputs`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L733)

<a id="rule-0d43af9ba2fe8"></a> `test_mxfp8_quantize_extreme_scale_inputs`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L734)

<a id="rule-69a8832817590"></a> `test_mxfp8_quantize_layout_backend_parity`。断言要求 `a_fp8_cuda.shape` 等于 `a_fp8_cute.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L917)

<a id="rule-d508d04ebfbfd"></a> `test_mxfp8_quantize_layout_backend_parity`。断言要求 `a_sf_cuda.shape` 等于 `a_sf_cute.shape`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L935)

<a id="rule-a737e4b1ce3c9"></a> `test_mxfp8_quantize_layout_backend_parity`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L898)

<a id="rule-5dbde681c716c"></a> `test_mxfp8_quantize_layout_backend_parity`。测试把 `'k'` 轮换为 `[128, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L897)

<a id="rule-380371fac0dea"></a> `test_mxfp8_quantize_layout_backend_parity`。测试把 `'m'` 轮换为 `[1, 3, 16, 64, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L896)

<a id="rule-d46b188c6da3e"></a> `test_mxfp8_quantize_layout_backend_parity`。测试把 `'sf_layout'` 轮换为 `MXFP8_SF_LAYOUTS`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L899)

<a id="rule-43aaa60735818"></a> `test_mxfp8_quantize_mixed_magnitude`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L648)

<a id="rule-9910debf2580f"></a> `test_mxfp8_quantize_mixed_magnitude`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L646)

<a id="rule-f09b9fda93ea9"></a> `test_mxfp8_quantize_mixed_magnitude`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L647)

<a id="rule-7078cd55e313d"></a> `test_mxfp8_quantize_reference_correctness`。测试把 `'shape_kwargs'` 轮换为 `[dict(M=128, K=4096), dict(M=32, K=2048)]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/trace/test_mxfp8_quantize_reference_correctness.py#L13)

<a id="rule-958afb5e92689"></a> `test_mxfp8_quantize_single_denormal_in_block`。断言要求 以下条件不成立（`nan_mask.any()`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L726)

<a id="rule-7d60fb8936780"></a> `test_mxfp8_quantize_single_denormal_in_block`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L696)

<a id="rule-efa150f938def"></a> `test_mxfp8_quantize_single_denormal_in_block`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L694)

<a id="rule-5c3e811d13b85"></a> `test_mxfp8_quantize_single_denormal_in_block`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L695)

<a id="rule-1cde2f726157b"></a> `test_mxfp8_quantize_torch`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L62)

<a id="rule-09c0ad7270cd9"></a> `test_mxfp8_quantize_torch`。测试把 `'device'` 轮换为 `['cuda', 'cpu']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L61)

<a id="rule-7c398defcac78"></a> `test_mxfp8_quantize_torch`。测试把 `'dtype'` 轮换为 `[torch.float16, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L59)

<a id="rule-70f17b6b2aebb"></a> `test_mxfp8_quantize_torch`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L60)

<a id="rule-50effc9c12b54"></a> `test_mxfp8_quantize_torch`。测试把 `'k'` 轮换为 `[128, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L58)

<a id="rule-e822bd2097ea8"></a> `test_mxfp8_quantize_torch`。测试把 `'m'` 轮换为 `[1, 3, 16, 64, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L57)

<a id="rule-eb4082d4df65b"></a> `test_mxfp8_quantize_torch_device`。测试把 `'backend'` 轮换为 `['cuda', 'cute-dsl']`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L525)

<a id="rule-0569f4739f274"></a> `test_mxfp8_quantize_torch_device`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L523)

<a id="rule-b7169c3bf1d69"></a> `test_mxfp8_quantize_torch_device`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L524)

<a id="rule-553276e0d0885"></a> `test_mxfp8_quantize_torch_device`。测试把 `'k'` 轮换为 `[128, 512, 1024, 8192]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L522)

<a id="rule-9c547bc49d371"></a> `test_mxfp8_quantize_torch_device`。测试把 `'m'` 轮换为 `[1, 2, 3, 16, 64, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L521)

<a id="rule-ce8b2e228b63d"></a> `test_mxfp8_quantize_torch_host`。测试把 `'dtype'` 轮换为 `[torch.half, torch.bfloat16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L508)

<a id="rule-e2cdcebc01b5f"></a> `test_mxfp8_quantize_torch_host`。测试把 `'is_sf_swizzled_layout'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L509)

<a id="rule-2695edb6c2a11"></a> `test_mxfp8_quantize_torch_host`。测试把 `'k'` 轮换为 `[512, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L507)

<a id="rule-b8b4671013723"></a> `test_mxfp8_quantize_torch_host`。测试把 `'m'` 轮换为 `[1, 2, 16, 1024]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L506)

<a id="rule-07e6d787a6618"></a> `test_neox_correctness`。测试把 `'batch_size,ppf,pph,ppw'` 轮换为 `NEOX_SHAPES`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L362)

<a id="rule-7d794edca7613"></a> `test_nested_output_zip_iterator_with_scan`。测试把 `'dtype_map'` 轮换为 `[{'x': np.float32, 'y': np.float32}, {'x': np.float64, 'y': np.float32}]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L383)

<a id="rule-1359c75414220"></a> `test_nested_output_zip_iterator_with_scan`。测试把 `'num_items'` 轮换为 `[10, 1000]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/tests/compute/test_zip_iterator.py#L382)

<a id="rule-3337f8ff8a8dd"></a> `test_non_compact_state_stride`。测试把 `('H', 'D')` 轮换为 `[pytest.param(8, 64, id='H8-D64'), pytest.param(16, 128, id='H16-D128')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L662)

<a id="rule-f64a54fd2c17e"></a> `test_non_contiguous_gate_stride`。测试把 `'H, D'` 轮换为 `[pytest.param(8, 64, id='H8-D64'), pytest.param(16, 128, id='H16-D128')]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L750)

<a id="rule-c1619eeb66fcb"></a> `test_norm`。测试把 `'batch_size'` 轮换为 `[1, 19, 99, 989]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L102)

<a id="rule-e337a60872186"></a> `test_norm`。测试把 `'contiguous'` 轮换为 `[True, False]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L107)

<a id="rule-9805262a2e09a"></a> `test_norm`。测试把 `'dtype'` 轮换为 `[torch.float16]`；这些是定义中的参数组合，是否在该设备执行另核。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L104)

[返回PORTABLE 专题](launch-and-data-movement.md#validation) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-validation-guide.md#category-ad8ee0625)
