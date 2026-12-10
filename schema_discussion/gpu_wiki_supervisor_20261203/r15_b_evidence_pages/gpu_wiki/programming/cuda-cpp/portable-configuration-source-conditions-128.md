# PORTABLE · 内核配置如何取值（128）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b018af3c9bebf"></a> `test_moe_alltoall_single_gpu`。数据类型 `dtypes` 取 `[torch.bfloat16, torch.float16, torch.int32, torch.uint8, torch.int32]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L209)

<a id="rule-a168ca06c04af"></a> `test_moe_bf16_mxfp4`。缩放项 `quant_scales` 取 `[w1_scale_il.view(torch.int32), w2_scale_il.view(torch.int32)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1754)

<a id="rule-0dfeb729b6616"></a> `test_moe_combine_multi_rank_single_gpu`。缩放项 `output_scalar_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L762)

<a id="rule-8e7cc61d1b6fc"></a> `test_moe_combine_multi_rank_single_gpu`。分支 `quant_mode != CombineQuantMode.NONE`。缩放项 `output_scalar_scale` 取 `2.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L764)

<a id="rule-4dc5fcb701833"></a> `test_moe_combine_multi_rank_single_gpu`。分支 `quant_mode != CombineQuantMode.NONE；非（quant_mode == CombineQuantMode.MXFP8）`。数据类型 `sf_dtype` 取 `torch.uint8 if quant_mode == CombineQuantMode.MXFP4 else torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L788)

<a id="rule-2dfb9d81bdcbb"></a> `test_moe_combine_multi_rank_single_gpu`。分支 `非（quant_mode != CombineQuantMode.NONE）`。数据类型 `output_dtype` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L798)

<a id="rule-2bb4b5b635668"></a> `test_moe_combine_multi_rank_single_gpu`。分支 `非（quant_mode != CombineQuantMode.NONE）`。缩放项 `output_scales_list` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_alltoall.py#L799)

<a id="rule-d9b0a1486c686"></a> `test_moe_fp8`。几何形状 `input_shape` 取 `(batch_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L563)

<a id="rule-64a6a48141fab"></a> `test_moe_fp8`。几何形状 `w2_shape` 取 `(num_experts, hidden_size, intermediate_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L565)

<a id="rule-183042dc3a2e2"></a> `test_moe_fp8`。几何形状 `w31_shape` 取 `(num_experts, 2 * intermediate_size, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L564)

<a id="rule-b7b389e1d3623"></a> `test_moe_fp8`。缩放项 `quant_scales` 取 `[torch.squeeze(w1_scales * hidden_states_scale).float(), torch.tensor(1.0).cuda(), torch.squeeze(1.0 * w2_scales).float(), hidden_states_scale]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L606)

<a id="rule-8180db4fda3ad"></a> `test_moe_mxfp8_mxfp4`。缩放项 `quant_scales` 取 `[mxfp4_w1_scale.view(torch.int32), fake_input_scale, mxfp4_w2_scale.view(torch.int32), fake_input_scale]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1473)

<a id="rule-503fb604bcc9c"></a> `test_moe_mxfp8_mxfp4_ndim_padding_safety`。缩放项 `quant_scales` 取 `[mxfp4_w1_scale.view(torch.int32), fake_input_scale, mxfp4_w2_scale.view(torch.int32), fake_input_scale]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2525)

<a id="rule-07b6302e81286"></a> `test_moe_mxfp8_mxfp8`。缩放项 `quant_scales` 取 `[mxfp8_w1_scale_i32, fake_input_scale, mxfp8_w2_scale_i32, fake_input_scale]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1602)

<a id="rule-5c43e485146f4"></a> `test_moe_nvfp4`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L666)

<a id="rule-0a7f34d9edc4e"></a> `test_moe_nvfp4`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L736)

<a id="rule-5b1159ec27b80"></a> `test_moe_nvfp4_ndim_padding_safety`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2354)

<a id="rule-eab6c913ef343"></a> `test_moe_nvfp4_ndim_padding_safety`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2397)

<a id="rule-b1b9cc49e320f"></a> `test_moe_nvfp4_unaligned_hidden_size`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2178)

<a id="rule-948b7f6dea0a3"></a> `test_moe_nvfp4_unaligned_hidden_size`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2224)

<a id="rule-fe94afdce2ce3"></a> `test_moe_nvfp4_unswizzled_input_sf`。块配置 `quant_blocksize` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2012)

<a id="rule-89716695fa7f0"></a> `test_moe_nvfp4_unswizzled_input_sf`。缩放项 `quant_scales` 取 `[a1_gs, w1_blockscale.view(torch.int32), 1.0 / (a1_gs * w1_gs), a2_gs, w2_blockscale.view(torch.int32), 1.0 / (a2_gs * w2_gs)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2056)

<a id="rule-9fd648020ee8b"></a> `test_moe_w4a8`。缩放项 `input_scale` 取 `torch.rand(e, 1, dtype=torch.float32, device='cuda') * 0.2 + 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1861)

<a id="rule-8dc96d996cddd"></a> `test_moe_w4a8`。缩放项 `quant_scales` 取 `(w3_w1_scales_out, w2_scales_out, fc31_act_out, fc2_act_out, zero_1, zero_2, fc31_alpha, fc2_alpha)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1920)

<a id="rule-6f2cb1fd30c94"></a> `test_moe_w4a8`。缩放项 `w1_pre_quant_scale` 取 `torch.rand(e, k, dtype=dtype, device='cuda') * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1857)

<a id="rule-cec4179a387df"></a> `test_moe_w4a8`。缩放项 `w1_scale` 取 `torch.randn(e, n, k // group_size, dtype=dtype, device='cuda') * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1846)

<a id="rule-89c5de107bf60"></a> `test_moe_w4a8`。缩放项 `w2_pre_quant_scale` 取 `torch.rand(e, n, dtype=dtype, device='cuda') * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1858)

<a id="rule-a049b70e59663"></a> `test_moe_w4a8`。缩放项 `w2_scale` 取 `torch.randn(e, k, n // group_size, dtype=dtype, device='cuda') * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1849)

<a id="rule-b7f32db5a8849"></a> `test_moe_w4a8`。缩放项 `w3_pre_quant_scale` 取 `torch.rand(e, k, dtype=dtype, device='cuda') * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1859)

<a id="rule-aedb588131a1f"></a> `test_moe_w4a8`。缩放项 `w3_scale` 取 `torch.randn(e, n, k // group_size, dtype=dtype, device='cuda') * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L1852)

<a id="rule-484953ad88821"></a> `test_monkey_patched_sdpa_large_d_ffpa_paths_match_native`。缩放项 `scale` 取 `1.0 / math.sqrt(q.size(-1))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_monkey_patch.py#L106)

<a id="rule-5a27b7c44c2d8"></a> `test_mtp_fp32_state_with_cache_and_state_update`。缩放项 `scale_val` 取 `1.0 / math.sqrt(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1288)

<a id="rule-6f8fbecaa61fe"></a> `test_mtp_packed_qkv`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L4115)

<a id="rule-bd93aad5c59da"></a> `test_mxfp4_quantize_backend_parity`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L490)

<a id="rule-82fcecb42e223"></a> `test_mxfp4_quantize_layout_backend_parity`。缩放项 `scale_match_pct` 取 `(scale_cuda.flatten()[:n_compare] == scale_cute.flatten()[:n_compare]).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L589)

<a id="rule-feda4a2bb8647"></a> `test_mxfp8_block_scale_moe_swiglu_oa_activation_params`。数量 `expert_logits[torch.arange(num_tokens, device='cuda'), selected_experts]` 取 `80.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_fused_moe.py#L1774)

<a id="rule-695cd804b71eb"></a> `test_mxfp8_grouped_quantize_concurrent_streams`。几何形状 `(shape_a, mask_vals_a)` 取 `((3, 256, 256), [256, 128, 200])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L321)

<a id="rule-e3dbd4e2eff3e"></a> `test_mxfp8_grouped_quantize_concurrent_streams`。几何形状 `(shape_b, mask_vals_b)` 取 `((5, 128, 512), [128, 64, 96, 32, 100])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp8_quantize.py#L322)

<a id="rule-461dd5f9ed66e"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。对齐要求 `alignment_k` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L265)

<a id="rule-33c90de2c9e9b"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。对齐要求 `alignment_m_sf` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L297)

<a id="rule-609f77d6c10be"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。对齐要求 `alignment_n` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L264)

<a id="rule-df0d9c78a8f1d"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。尺寸 `tile_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L263)

<a id="rule-0a848af173c94"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `compute_capability[0] == 12`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L332)

<a id="rule-631788d61fe9d"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `compute_capability[0] == 12`。tile 配置 `tile_k_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L335)

<a id="rule-6494b12e745e1"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `compute_capability[0] == 12`。tile 配置 `tile_m_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L333)

<a id="rule-bcc400027477f"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `compute_capability[0] == 12`。tile 配置 `tile_n_list` 取 `[32, 64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L334)

<a id="rule-91a792fd1f0d8"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `非（compute_capability[0] == 12）`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1, 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L338)

<a id="rule-d998321764705"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `非（compute_capability[0] == 12）`。tile 配置 `tile_k_list` 取 `[128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L341)

<a id="rule-1cb62176df421"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `非（compute_capability[0] == 12）`。tile 配置 `tile_m_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L339)

<a id="rule-2e962e2514446"></a> `test_mxfp8_mxfp4_groupwise_group_gemm`。分支 `非（compute_capability[0] == 12）`。tile 配置 `tile_n_list` 取 `[64, 128, 192, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L340)

<a id="rule-f5acb95fd2f2d"></a> `test_non_compact_state_stride`。步幅 `compact_stride` 取 `HV * D * D`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L689)

<a id="rule-718c91f742712"></a> `test_non_compact_state_stride`。步幅 `padded_stride` 取 `compact_stride + PADDING`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L690)

<a id="rule-4e27c0f942be7"></a> `test_non_compact_state_stride`。缩放项 `scale` 取 `1.0 / D ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L708)

<a id="rule-419584b73fec5"></a> `test_non_contiguous_gate_stride`。步幅 `batch_stride_cu` 取 `B * total_proj_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L847)

<a id="rule-2930366fa7948"></a> `test_non_contiguous_gate_stride`。步幅 `batch_stride` 取 `1 * total_proj_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L782)

<a id="rule-f41d9565a9d98"></a> `test_non_contiguous_gate_stride`。缩放项 `scale` 取 `1.0 / D ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/kda/test_recurrent_kda.py#L807)

<a id="rule-09b5538b618e9"></a> `test_non_identity_offsets`。缩放项 `decay_scales` 取 `0.3 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L122)

<a id="rule-0970d6d245868"></a> `test_non_identity_offsets`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L121)

<a id="rule-a6510479fe59e"></a> `test_nvfp4_batched_quantize`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1335)

<a id="rule-3de2fe865f0ed"></a> `test_nvfp4_kv_dequant`。缩放项 `global_scale_val` 取 `0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L97)

<a id="rule-17b54ccf784a2"></a> `test_nvfp4_kv_quant`。缩放项 `global_scale_val` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L123)

<a id="rule-c74302ccc1112"></a> `test_nvfp4_kv_roundtrip`。缩放项 `global_scale_val` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_kv_quantization.py#L151)

<a id="rule-78cd95b122ddf"></a> `test_nvfp4_quantize_backend_parity`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1038)

<a id="rule-3dc412c8af56a"></a> `test_nvfp4_quantize_backend_parity`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1064)

<a id="rule-595549d989b1e"></a> `test_nvfp4_quantize_fp8_backend_parity`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1218)

<a id="rule-ee63d907d3041"></a> `test_nvfp4_quantize_fp8_backend_parity`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1240)

<a id="rule-adae1cc1bfd73"></a> `test_nvfp4_quantize_fp8_input_cute_dsl`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1148)

<a id="rule-6b80331227f79"></a> `test_nvfp4_quantize_te_reference`。缩放项 `expected_per_token_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L846)

<a id="rule-8b6eabaa82925"></a> `test_nvfp4_quantize_tma_backend_parity`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1286)

<a id="rule-e5ee8de5f9d4f"></a> `test_nvfp4_quantize_tma_backend_parity`。缩放项 `scale_match_pct` 取 `(scale_cuda == scale_cute).float().mean().item() * 100`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1308)

<a id="rule-c82d3e3cae3e8"></a> `test_output_vs_torch_ref`。缩放项 `decay_scales` 取 `8 / H * (1 - layer_idx / num_layers) * torch.arange(H, device='cuda', dtype=torch.float32)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L123)

<a id="rule-d23d58a7f32b3"></a> `test_output_vs_torch_ref`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L121)

<a id="rule-e4f95fa8ebe04"></a> `test_pod_with_paged_kv_cache`。分支 `kv_layout_d == 'HND'`。几何形状 `kv_shape` 取 `[total_num_pages, 2, num_kv_heads, page_size_d, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L135)

<a id="rule-3aa0d83a700f4"></a> `test_pod_with_paged_kv_cache`。分支 `非（kv_layout_d == 'HND'）`。几何形状 `kv_shape` 取 `[total_num_pages, 2, page_size_d, num_kv_heads, head_dim]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_pod_kernels.py#L137)

<a id="rule-bfaf709923ee7"></a> `test_prefill_decode_e2e`。缩放项 `decay_scales` 取 `0.5 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L240)

<a id="rule-e99d88c663290"></a> `test_prefill_decode_e2e`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode.py#L239)

<a id="rule-5983a405efc0e"></a> `test_prefill_kernel_basic`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L210)

<a id="rule-c6a31794f4a80"></a> `test_prefill_kernel_nonfull`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L267)

<a id="rule-adf3dddf027c8"></a> `test_prefill_kernel_state_dtype`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_prefill_delta_rule.py#L1051)

<a id="rule-2a2824e486ce6"></a> `test_pretranspose_api_uses_gdn_decode_bf16_state`。缩放项 `scale` 取 `1.0 / math.sqrt(head_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1865)

<a id="rule-ac7d858116c69"></a> `test_reference_vs_triton`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_fwd_o.py#L302)

<a id="rule-4c8938251d4b0"></a> `test_reversed_offsets`。缩放项 `decay_scales` 取 `0.3 * torch.arange(H, device='cuda', dtype=torch.float32) / H`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L158)

<a id="rule-2c7e768906490"></a> `test_reversed_offsets`。缩放项 `scale` 取 `D ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_la_decode_pool.py#L157)

<a id="rule-7f72e5dcc4658"></a> `test_rms_final_reduce`。缩放项 `scale` 取 `1.0 / total_cols`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_linear.py#L770)

<a id="rule-2a1ca0b9f1a85"></a> `test_rmsnorm_quant_contiguous_overflow`。缩放项 `quant_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L553)

<a id="rule-106f7604d063e"></a> `test_rmsnorm_quant_int64_stride`。缩放项 `quant_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_norm.py#L413)

<a id="rule-d3017bd45519f"></a> `test_rope_norm_store_kv_fp8`。缩放项 `q_scale_val` 取 `2.0`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_rope.py#L301)

<a id="rule-32ac435c9e44e"></a> `test_rope_only_fp8`。缩放项 `output_scale` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_qk_rmsnorm_rope.py#L772)

<a id="rule-4b93a7a9132af"></a> `test_rope_quantize_fp8_append_paged_kv_cache_decode`。分支 `非（attention_type == 'mla'）`。缩放项 `quant_scale_kv` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1346)

<a id="rule-898f2d5975e70"></a> `test_rope_quantize_fp8_append_paged_kv_cache_padding`。分支 `非（attention_type == 'mla'）；kv_layout == 'NHD'`。几何形状 `cache_shape` 取 `(max_pages, page_size, num_kv_heads, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1475)

<a id="rule-96e4cb85e56cf"></a> `test_rope_quantize_fp8_append_paged_kv_cache_padding`。分支 `非（attention_type == 'mla'）；非（kv_layout == 'NHD'）`。几何形状 `cache_shape` 取 `(max_pages, num_kv_heads, page_size, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_rope.py#L1477)

<a id="rule-768bd9280ada8"></a> `test_rotary_emb_compile`。数据类型 `dtype` 取 `torch.bfloat16 if torch.cuda.get_device_capability()[0] >= 8 else torch.float16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L223)

<a id="rule-aa83ed2149963"></a> `test_rotary_emb_dim_multiple_of_8_validation`。数据类型 `dtype` 取 `torch.bfloat16 if torch.cuda.get_device_capability()[0] >= 8 else torch.float16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_rotary.py#L366)

<a id="rule-d2594dac4429b"></a> `test_routed_fused_moe`。tile 配置 `epilogue_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L224)

<a id="rule-c5c34347c569e"></a> `test_routed_fused_moe`。缩放项 `w13_scale_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L226)

<a id="rule-cbb913ed9fd6b"></a> `test_routed_fused_moe`。缩放项 `w2_scale_shuffled` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_gen_per_token_moe.py#L228)

<a id="rule-2b0f089d8d29e"></a> `test_run_ninja_uses_max_jobs`。MMA 组织 `commands` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_jit_cpp_ext.py#L95)

<a id="rule-120718b961ceb"></a> `test_scale_swizzling`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L204)

<a id="rule-3250951b6d749"></a> `test_scaled_fp4_grouped_quantize`。缩放项 `global_scale` 取 `FLOAT8_E4M3_MAX * FLOAT4_E2M1_MAX / tensor_amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L1378)

<a id="rule-bafdd4ed1769a"></a> `test_search_cache_hit_and_miss`。几何形状 `shapes` 取 `(torch.Size([8, 16]),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/autotuner/test_autotuner_core.py#L228)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
