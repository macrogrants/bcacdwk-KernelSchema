# PORTABLE · 输入与测试条件（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0af065d7cac3f"></a> `apply_rotary_emb_qkv_`。断言要求 `num_heads_q` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L774)

<a id="rule-77a8cb01434f0"></a> `apply_rotary_emb_qkv_`。断言要求 `qkv.dim()` 等于 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L773)

<a id="rule-0aa9fc8803355"></a> `assert_bwd_matches_reference`。断言要求 `cute_dk_err` 不超过 `bwd_rtol * pt_dk_err + dk_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L199)

<a id="rule-4320ec92c9b65"></a> `assert_bwd_matches_reference`。断言要求 `cute_dq_err` 不超过 `bwd_rtol * pt_dq_err + dq_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L198)

<a id="rule-d4e6dfbca02a8"></a> `assert_bwd_matches_reference`。断言要求 `cute_dv_err` 不超过 `bwd_rtol * pt_dv_err + dv_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L200)

<a id="rule-78438833ee975"></a> `assert_bwd_matches_reference`。断言要求 以下条件不成立（`torch.isnan(dk_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L172)

<a id="rule-37a0fe61856c7"></a> `assert_bwd_matches_reference`。断言要求 以下条件不成立（`torch.isnan(dq_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L171)

<a id="rule-56faa79194820"></a> `assert_bwd_matches_reference`。断言要求 以下条件不成立（`torch.isnan(dv_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L173)

<a id="rule-62ec0f57a8961"></a> `assert_fwd_matches_reference`。断言要求 `cute_error` 不超过 `rtol * pt_error + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L153)

<a id="rule-8ac5f62bf2a28"></a> `assert_fwd_matches_reference`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape` 等于 `out_pt.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L134)

<a id="rule-1ade0ec06fc96"></a> `assert_fwd_matches_reference`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L137)

<a id="rule-23fcd830236c8"></a> `assert_fwd_matches_reference`。断言要求 `torch.isfinite(out_ref_fp32).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L138)

<a id="rule-dbd98bfa989f1"></a> `assert_fwd_matches_reference`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L135)

<a id="rule-c341d5ee9fe18"></a> `assert_fwd_matches_reference`。断言要求 以下条件不成立（`torch.isnan(out_ref_fp32).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L136)

<a id="rule-061d6fbea7c92"></a> `attention_ref`。断言要求 `v` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L352)

<a id="rule-68574cb6ebc76"></a> `attention_ref`。断言要求 （`has_qk`） 或 （`qv` 对象不同于 `None`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L354)

<a id="rule-76c95b889dffc"></a> `benchmark_backward`。抛出 `RuntimeError` 的分支条件为 `(非（grad is None）) and (grad.shape != y.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark.py#L52)

<a id="rule-a7d62ca89fa5c"></a> `benchmark_combined`。抛出 `RuntimeError` 的分支条件为 `(非（grad is None）) and (grad.shape != y.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark.py#L94)

<a id="rule-7c1ed4d16563b"></a> `bitonic_merge`。分支 `const_expr(n > 1)`。断言要求 `n` 等于 `2 ** num_levels`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L26)

<a id="rule-737b20c8b7f15"></a> `bitonic_sort`。断言要求 `n` 不超过 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L55)

<a id="rule-3a1ae739b0d15"></a> `bitonic_sort`。分支 `const_expr(n > 1)；非（const_expr(n in [2, 4, 8, 16, 32, 64])）`。断言要求 `n % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L60)

<a id="rule-c8b017cfe9388"></a> `bitonic_topk`。断言要求 `arr.element_type` 属于 `[Float32, Int32]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L106)

<a id="rule-0110661d4ecc7"></a> `bitonic_topk`。断言要求 `k` 等于 `1 << int(math.log2(k))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L108)

<a id="rule-fcd51b586d845"></a> `bitonic_topk`。断言要求 `n % k` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L109)

<a id="rule-0dedfb9b17d0c"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。抛出 `ValueError` 的分支条件为 `major` 不等于 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L433)

<a id="rule-c6d4c890a3ceb"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。抛出 `ValueError` 的分支条件为 `n % 128` 不等于 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L428)

<a id="rule-2f3bf9cc8c7af"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。抛出 `ValueError` 的分支条件为 （`generate_sfc`） 且 （`global_scale` 对象是 `None`）。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L468)

<a id="rule-8acc65491632a"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。断言要求 `a.device.type` 等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L413)

<a id="rule-f4a6c75f9afa2"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。断言要求 `b.device.type` 等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L414)

<a id="rule-40e61143c5e93"></a> `blockscaled_contiguous_grouped_gemm_finalize_fusion_nvfp4`。抛出 `ValueError` 的分支条件为 `major` 不等于 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L386)

<a id="rule-a8509db7906ff"></a> `blockscaled_contiguous_grouped_gemm_finalize_fusion_nvfp4`。断言要求 `a.device.type` 等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L369)

<a id="rule-e1d199857ed44"></a> `blockscaled_contiguous_grouped_gemm_finalize_fusion_nvfp4`。断言要求 `b.device.type` 等于 `'cuda'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L370)

<a id="rule-c24fbbef7c014"></a> `check_combine_results`。断言要求 `torch.allclose(lse, lse_ref, atol=1e-05, rtol=1e-05)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L39)

<a id="rule-0c205a1d3daf7"></a> `check_combine_results`。断言要求 （`(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item()`） 或 （`torch.allclose(out, out_pt, atol=1e-05, rtol=1e-05)`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_combine.py#L40)

<a id="rule-3087edbadce04"></a> `check_output`。断言要求 `(out - out_ref).abs().max().item()` 不超过 `2 * (out_pt - out_ref).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L84)

<a id="rule-bd6150a7fe856"></a> `check_output`。分支 `assert_clc and _captured_schedulers；causal or is_local`。断言要求 `sched_cls` 对象是 `SingleTileLPTScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L70)

<a id="rule-847cfc035407b"></a> `check_output`。分支 `assert_clc and _captured_schedulers；causal or is_local`。断言要求 `sched_mode` 等于 `SchedulingMode.CLC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L71)

<a id="rule-3a78ef8d0ea1c"></a> `check_output`。分支 `assert_clc and _captured_schedulers；causal or is_local；assert_2cta`。断言要求 `use_2cta`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L73)

<a id="rule-3e346b59fa5a1"></a> `check_output`。分支 `assert_clc and _captured_schedulers；非（causal or is_local）`。断言要求 `sched_cls` 对象是 `StaticPersistentTileScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L75)

<a id="rule-917d7ab2f8b97"></a> `check_output`。分支 `assert_clc and _captured_schedulers；非（causal or is_local）`。断言要求 `sched_mode` 等于 `SchedulingMode.STATIC`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L78)

<a id="rule-22f509c105423"></a> `check_results`。断言要求 `cute_error` 不超过 `tol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L396)

<a id="rule-a67015a543aa0"></a> `check_results`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L358)

<a id="rule-af42562cf6ac1"></a> `check_results`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L357)

<a id="rule-d5b655d308b4b"></a> `check_results`。分支 `varlen_q`。断言要求 `seqlens_q` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod_varlen.py#L364)

<a id="rule-2f14d3931f84d"></a> `check_tensor_vs_ref`。断言要求 `diff_max` 不超过 `rtol * diff_pt_max + atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L76)

<a id="rule-6008b13b2d993"></a> `check_varlen_output`。断言要求 `(oi - out_ref_i).abs().max().item()` 不超过 `2 * (out_pt_i - out_ref_i).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L339)

<a id="rule-e2841b22f250a"></a> `check_varlen_output`。分支 `_captured_schedulers`。断言要求 `sched_cls` 对象是 `SingleTileVarlenScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L327)

<a id="rule-96c631b9c601b"></a> `check_varlen_output`。分支 `_captured_schedulers`。断言要求 `sched_mode` 等于 `expected_sched_mode`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L329)

<a id="rule-fbb205d34b0ce"></a> `check_varlen_output_seqused`。断言要求 `(out_masked - out_ref_masked).abs().max().item()` 不超过 `2 * (out_pt_masked - out_ref_masked).abs().max().item() + fwd_atol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L387)

<a id="rule-f6873505b1015"></a> `check_varlen_output_seqused`。分支 `_captured_schedulers`。断言要求 `sched_cls` 对象是 `SingleTileVarlenScheduler`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L374)

<a id="rule-ceead29f183b9"></a> `check_varlen_output_seqused`。分支 `_captured_schedulers`。断言要求 `sched_mode` 等于 `expected_sched_mode`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L376)

<a id="rule-253f2dfcf8827"></a> `check_varlen_results`。断言要求 `max_cute_error` 不超过 `tol`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L238)

<a id="rule-0daf38e37bfaf"></a> `check_varlen_results`。断言要求 `out_cute.shape` 等于 `out_ref_fp32.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L213)

<a id="rule-27f52ad83fb86"></a> `check_varlen_results`。断言要求 `torch.isfinite(out_cute).all()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L212)

<a id="rule-352edd997b381"></a> `check_varlen_results`。断言要求 以下条件不成立（`torch.isnan(out_cute).any()`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L211)

<a id="rule-13b82690cbc9b"></a> `check_varlen_vs_torch_flash`。断言要求 （`q.requires_grad`） 且 （`k.requires_grad`） 且 （`v.requires_grad`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L66)

<a id="rule-1e0e4ad96a753"></a> `check_varlen_vs_torch_flash`。断言要求 （`q.requires_grad`） 且 （`k.requires_grad`） 且 （`v.requires_grad`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L66)

<a id="rule-214f60488666a"></a> `check_varlen_vs_torch_flash`。返回 `False` 的分支条件为 以下条件不成立（`ok_fwd`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn_varlen.py#L119)

<a id="rule-35506d74b8e0c"></a> `check_varlen_vs_torch_flash`。返回 `False` 的分支条件为 以下条件不成立（`ok_fwd`）。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn_varlen.py#L119)

<a id="rule-a55088a90ae41"></a> `colvec_reduce_accumulate`。分支 `const_expr(tDrReduce is not None)；非（const_expr(gemm.arch != 100)）`。断言要求 `cute.size(tDrReduce_mn, mode=[1]) % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L747)

<a id="rule-e97465b9806b7"></a> `compile`。抛出 `AutotuneError` 的分支条件为 （（`spec` 对象不同于 `None`） 且 （（`inspect.isfunction(kernel)`） 或 （`autotune_spec_applies_to_call(kernel, spec)`））） 且 （`best_config` 对象是 `None`）。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/compiler.py#L415)

<a id="rule-d6a4889387146"></a> `compile_blockscaled_gemm_tvm_ffi`。抛出 `RuntimeError` 的分支条件为 `device_capacity[0]` 不属于 `(10, 11)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L621)

<a id="rule-5e8d13d188a27"></a> `compile_blockscaled_gemm_tvm_ffi`。断言要求 以下条件不成立（（`varlen_m`） 且 （`varlen_k`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L622)

<a id="rule-8f48f5f4a6c0b"></a> `complex_storage`。抛出 `TypeError` 的分支条件为 `t.dtype` 不等于 `torch.complex64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/complex.py#L266)

<a id="rule-c824633c7a980"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None`。断言要求 `cu_total_m_blocks` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L389)

<a id="rule-005997dcd679d"></a> `convert_f32_to_bf16_sr`。断言要求 `num_elems % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L180)

<a id="rule-f7af788ace09d"></a> `convert_f32_to_bf16_sr`。断言要求 `num_pairs % 4` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rounding.py#L182)

<a id="rule-2fe74f7cdb922"></a> `convert_layout_acc_frgA`。分支 `非（const_expr(cute.rank(acc_layout.shape[0]) == 3)）`。断言要求 `acc_layout.shape[2] % 2` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L233)

<a id="rule-338c270e94a95"></a> `convert_sf_to_mma_layout`。抛出 `ValueError` 的分支条件为 `actual_elements` 不等于 `expected_elements`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L414)

<a id="rule-7b74392380a72"></a> `copy_partition_D_vec`。断言要求 `cute.rank(sVec)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L334)

<a id="rule-a236adb8306e5"></a> `copy_partition_D_vec`。断言要求 `sVec.stride[0]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L335)

<a id="rule-90cd36a0556ba"></a> `copy_partition_S_vec`。断言要求 `cute.rank(sVec)` 等于 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L317)

<a id="rule-2637c76210fb0"></a> `copy_partition_S_vec`。断言要求 `sVec.stride[0]` 等于 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L318)

<a id="rule-1f4ea1a8f56c2"></a> `cpasync_bulk_get_copy_fn`。分支 `const_expr(reduction_kind is not None)`。断言要求 （`src_is_smem`） 且 （以下条件不成立（`dst_is_smem`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L920)

<a id="rule-7ac939d86f06c"></a> `cpasync_bulk_get_copy_fn.copy_bulk`。断言要求 （`dst_is_smem`） 且 （以下条件不成立（`src_is_smem`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L958)

<a id="rule-73cf26312cddc"></a> `cpasync_bulk_get_copy_fn.copy_bulk_single_stage`。断言要求 （`dst_is_smem`） 且 （以下条件不成立（`src_is_smem`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L971)

<a id="rule-467ebbdf9b8b2"></a> `cpasync_bulk_s2g`。分支 `非（reduction_kind is None）`。断言要求 `dtype` 对象不同于 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L741)

<a id="rule-e05f379f71658"></a> `crd2crd`。分支 `is_tuple(crd)；is_tuple(dst_shape)`。断言要求 `len(crd)` 等于 `len(dst_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L194)

<a id="rule-c71abac4dae7b"></a> `crd2crd`。分支 `is_tuple(crd)；is_tuple(dst_shape)`。断言要求 `len(crd)` 等于 `len(dst_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L189)

<a id="rule-c82691fd15657"></a> `crd2crd`。分支 `is_tuple(crd)；is_tuple(dst_shape)`。断言要求 `len(crd)` 等于 `len(dst_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L189)

<a id="rule-af106fe9f07d9"></a> `crd2crd`。分支 `is_tuple(crd)；非（is_tuple(dst_shape)）`。断言要求 `src_shape` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L198)

<a id="rule-f9c5d8eaf7f12"></a> `crd2crd`。分支 `is_tuple(crd)；非（is_tuple(dst_shape)）`。断言要求 `src_shape` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L193)

<a id="rule-808a0e8530239"></a> `crd2crd`。分支 `is_tuple(crd)；非（is_tuple(dst_shape)）`。断言要求 `src_shape` 对象不同于 `None`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L193)

<a id="rule-cd220d910b7c9"></a> `crd2crd`。分支 `非（is_tuple(crd)）；非（is_tuple(dst_shape)）`。断言要求 `crd` 小于 `dst_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L204)

<a id="rule-1e9ddb2277ba5"></a> `crd2crd`。分支 `非（is_tuple(crd)）；非（is_tuple(dst_shape)）`。断言要求 `crd` 小于 `dst_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L199)

<a id="rule-d09ba58b8b660"></a> `crd2crd`。分支 `非（is_tuple(crd)）；非（is_tuple(dst_shape)）`。断言要求 `crd` 小于 `dst_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L199)

<a id="rule-d571414a3f298"></a> `crd2idx`。分支 `is_tuple(crd)；is_tuple(shape)`。断言要求 （`len(crd)` 等于 `len(shape)`） 且 （`len(crd)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L171)

<a id="rule-1816ed98f3135"></a> `crd2idx`。分支 `is_tuple(crd)；is_tuple(shape)`。断言要求 （`len(crd)` 等于 `len(shape)`） 且 （`len(crd)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L166)

<a id="rule-c7577a1b07f9d"></a> `crd2idx`。分支 `is_tuple(crd)；is_tuple(shape)`。断言要求 （`len(crd)` 等于 `len(shape)`） 且 （`len(crd)` 等于 `len(stride)`）。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L166)

<a id="rule-6190604e05734"></a> `crd2idx`。分支 `is_tuple(crd)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L174)

<a id="rule-8ca6a0a3ca298"></a> `crd2idx`。分支 `is_tuple(crd)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L169)

<a id="rule-27633f729fd46"></a> `crd2idx`。分支 `is_tuple(crd)；非（is_tuple(shape)）`。断言要求 `False`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L169)

<a id="rule-d47cf27900946"></a> `crd2idx`。分支 `非（is_tuple(crd)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/int_tuple.py#L180)

<a id="rule-a3071050c9312"></a> `crd2idx`。分支 `非（is_tuple(crd)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/int_tuple.py#L175)

<a id="rule-44b6db3841f48"></a> `crd2idx`。分支 `非（is_tuple(crd)）；is_tuple(shape)`。断言要求 `len(shape)` 等于 `len(stride)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/int_tuple.py#L175)

<a id="rule-165dd34758b05"></a> `create_blockscaled_operand_quantized`。抛出 `NotImplementedError` 的分支条件为 （`is_mn_major`） 且 （`fmt` 不等于 `'mxfp8'`）。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L338)

<a id="rule-5355b57048f60"></a> `create_blockscaled_operand_quantized`。断言要求 `k % sf_vec_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L342)

<a id="rule-6b4d626446162"></a> `create_blockscaled_operand_tensor`。抛出 `ValueError` 的分支条件为 `(非（init == 'normal'）) and (init != 'empty')`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L180)

<a id="rule-63e4e77c1c8b4"></a> `create_blockscaled_varlen_k_operands`。抛出 `NotImplementedError` 的分支条件为 以下条件不成立（（`ab_dtype` 等于 `cutlass.Float8E4M3FN`） 且 （`sf_dtype` 等于 `cutlass.Float8E8M0FNU`） 且 （`sf_vec_size` 等于 `32`））。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L523)

<a id="rule-57b1427f35604"></a> `create_blockscaled_varlen_k_operands`。断言要求 `k_i % sf_vec_size` 等于 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L533)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
