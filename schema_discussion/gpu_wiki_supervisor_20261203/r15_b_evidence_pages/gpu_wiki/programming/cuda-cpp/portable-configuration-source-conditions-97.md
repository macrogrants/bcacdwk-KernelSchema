# PORTABLE · 内核配置如何取值（97）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-e622928b3d9f5"></a> `_quantize_mxfp8`。缩放项 `scaled` 取 `blocks / actual_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/quantize.py#L143)

<a id="rule-f71008864bede"></a> `_quantize_nvfp4_group_inputs`。对齐要求 `alignment` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L50)

<a id="rule-ce4a34071deeb"></a> `_quantize_nvfp4_group_inputs`。缩放项 `a_scale_chunks` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L52)

<a id="rule-12e21eb2698dc"></a> `_quantize_nvfp4_group_inputs`。缩放项 `b_scale_chunks` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_group_gemm_fp4.py#L54)

<a id="rule-ac2c8f510640e"></a> `_quantize_state`。缩放项 `decode_scale` 取 `1.0 / encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2910)

<a id="rule-ced3344ec7e75"></a> `_quantize_state`。缩放项 `encode_scale` 取 `quant_max / amax.clamp(min=1e-30)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2909)

<a id="rule-ad3823ccce768"></a> `_quantize_state`。缩放项 `scaled` 取 `state_fp32 * encode_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L2911)

<a id="rule-efd76b4322daf"></a> `_quantize_state_int8`。缩放项 `decode_scale` 取 `1.0 / encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1178)

<a id="rule-e470a8c3e8973"></a> `_quantize_state_int8`。缩放项 `encode_scale` 取 `QUANT_MAX / amax.clamp(min=1e-30)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1177)

<a id="rule-7bc645900f726"></a> `_quantize_state_int8`。缩放项 `scaled` 取 `state_fp32 * encode_scale.unsqueeze(-1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L1179)

<a id="rule-d6fb6ba9e9e94"></a> `_quantize_to_fp4_reference`。块配置 `BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L82)

<a id="rule-946a7f3b7a562"></a> `_quantize_to_fp4_reference`。块配置 `block_nibbles` 取 `mag_nibbles + signs * 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L106)

<a id="rule-b03188be2e486"></a> `_quantize_to_fp4_reference`。块配置 `num_blocks` 取 `C // BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L86)

<a id="rule-4f749d98b21a5"></a> `_quantize_to_fp4_reference`。缩放项 `scaled` 取 `block_vals / scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_rmsnorm_silu.py#L99)

<a id="rule-87ca05cfc3a33"></a> `_query_kernel_single`。分支 `scope is not None`。流水级数 `stages` 取 `[('exact scope', {'scope': scope})]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_nl.py#L722)

<a id="rule-ef044000ac0b4"></a> `_query_kernel_single`。分支 `非（scope is not None）`。流水级数 `stages` 取 `[('exact scope', {})]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/gpu-wiki/tools/query_nl.py#L744)

<a id="rule-6c4070730d0cc"></a> `_reducescatter`。分支 `mode.name.startswith('FUSED_')；x_out is None`。几何形状 `x_out_shape` 取 `[x_in.shape[0] // handler.para_info.dp_size, *x_in.shape[1:]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1234)

<a id="rule-f519078a3b441"></a> `_reducescatter_allreduce`。分支 `mode.name.startswith('FUSED_')；x_out is None`。几何形状 `x_out_shape` 取 `[x_in.shape[0] // handler.para_info.dp_size, *x_in.shape[1:]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/mixed_comm.py#L1320)

<a id="rule-e32c775fcd7e9"></a> `_ref_fp4_quant_te_with_decode_scale`。缩放项 `scaled_x` 取 `x_blocks.to(torch.float32) * encode_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L221)

<a id="rule-854a70efecdb0"></a> `_ref_nvfp4_4over6_fp16_candidate`。缩放项 `scale_exp_field` 取 `scale_code >> 3 & 15`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L245)

<a id="rule-100196858d998"></a> `_ref_nvfp4_4over6_fp16_candidate`。缩放项 `scale_mantissa` 取 `scale_code & 7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L246)

<a id="rule-9600f1b7354f3"></a> `_ref_nvfp4_4over6_fp16_candidate`。缩放项 `scale_sign` 取 `scale_code >> 7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/test_helpers/utils_fp4.py#L244)

<a id="rule-f9b74a32f8eb1"></a> `_ref_temperature_sample_with_mask`。缩放项 `scaled` 取 `logits.float() / temperature.view(-1, 1).float()`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_sampler.py#L499)

<a id="rule-0853b9d597ef6"></a> `_reference_gqa_decode`。缩放项 `scale` 取 `q.shape[-1] ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L928)

<a id="rule-b69ba0cd60de5"></a> `_rope_quantize_fp8_reference`。分支 `k_nope is None`。几何形状 `shape` 取 `(nnz, 0) if k_rope.dim() == 2 else (nnz, k_rope.shape[1], 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/rope.py#L721)

<a id="rule-a8d8c756a7489"></a> `_run_blockscaled`。数据类型 `out_dtype_t` 取 `_torch_dtype(args.d_dtype) if args.d_dtype != 'Float32' else torch.bfloat16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/benchmarks/benchmark_gemm.py#L419)

<a id="rule-38b6a808fd98e"></a> `_run_bwd_pre`。块配置 `full_block_headdim` 取 `max(64, triton.next_power_of_2(D)) if not d_chunk else block_headdim`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/tests/test_ffpa_bwd.py#L378)

<a id="rule-8e0b904783695"></a> `_run_case`。缩放项 `scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L639)

<a id="rule-d8ecdbe4b0f62"></a> `_run_correctness_worker`。尺寸 `tensor_size` 取 `batch_size * hidden_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_nvshmem_allreduce.py#L48)

<a id="rule-4d419d74c23b6"></a> `_run_correctness_worker`。数据类型 `dtypes` 取 `[torch.float32, torch.float16, torch.bfloat16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_vllm_custom_allreduce.py#L63)

<a id="rule-fed48ba189fb0"></a> `_run_correctness_worker`。缩放项 `scale_factor` 取 `torch.rand(1, dtype=torch.float32, device=device) * (SCALE_FACTOR_RANGE[1] - SCALE_FACTOR_RANGE[0]) + SCALE_FACTOR_RANGE[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L173)

<a id="rule-3d6ba71730025"></a> `_run_correctness_worker`。缩放项 `scale_factor` 取 `torch.rand(1, dtype=torch.float32, device=device) * (SCALE_FACTOR_RANGE[1] - SCALE_FACTOR_RANGE[0]) + SCALE_FACTOR_RANGE[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L118)

<a id="rule-47d108e59276e"></a> `_run_correctness_worker`。缩放项 `scale_out` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L146)

<a id="rule-5e01203aff0b8"></a> `_run_correctness_worker`。缩放项 `scale_out` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L92)

<a id="rule-da067abbdeb18"></a> `_run_correctness_worker`。缩放项 `scaled_expert_out` 取 `moe_expert_out * moe_scales.to(torch.float32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L168)

<a id="rule-1239191195ad1"></a> `_run_correctness_worker`。访存 swizzle `swizzled_layout_codes` 取 `[comm.QuantizationSFLayout.LINEAR, comm.QuantizationSFLayout.SWIZZLED_128x4, comm.QuantizationSFLayout.SWIZZLED_8x4]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_allreduce_fusion.py#L58)

<a id="rule-2c10ea0050557"></a> `_run_correctness_worker`。访存 swizzle `swizzled_layout_codes` 取 `[comm.QuantizationSFLayout.LINEAR, comm.QuantizationSFLayout.SWIZZLED_128x4, comm.QuantizationSFLayout.SWIZZLED_8x4]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/comm/test_trtllm_moe_allreduce_fusion.py#L48)

<a id="rule-a608568481155"></a> `_run_cudnn_moe_block_scale_grouped_gemm_fp4`。数据类型 `alpha_cudnn_dtype` 取 `_to_cudnn_dtype(alpha.dtype) if alpha is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L538)

<a id="rule-8d80f1a6d98f3"></a> `_run_cudnn_moe_block_scale_grouped_gemm_fp4`。缩放项 `a_descale_cudnn_type` 取 `cudnn.data_type.FP8_E8M0 if a_descale.dtype == torch.uint8 else _to_cudnn_dtype(a_descale.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L528)

<a id="rule-291365697dd2a"></a> `_run_cudnn_moe_block_scale_grouped_gemm_fp4`。缩放项 `b_descale_cudnn_type` 取 `cudnn.data_type.FP8_E8M0 if b_descale.dtype == torch.uint8 else _to_cudnn_dtype(b_descale.dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L533)

<a id="rule-70781d01456a2"></a> `_run_cudnn_moe_block_scale_grouped_gemm_mxfp8`。数据类型 `alpha_cudnn_dtype` 取 `_to_cudnn_dtype(alpha.dtype) if alpha is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L440)

<a id="rule-9774c0e346293"></a> `_run_cudnn_moe_grouped_gemm`。数据类型 `alpha_cudnn_dtype` 取 `_to_cudnn_dtype(alpha.dtype) if alpha is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/cudnn/core.py#L240)

<a id="rule-94ae1c9df5172"></a> `_run_nvfp4_or_mxfp8_test`。分支 `use_nvfp4`。缩放项 `global_scale_factor` 取 `448.0 * 6.0 / norm_ref.abs().max().item()`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_fused_dit_layernorm.py#L516)

<a id="rule-8c1051079854a"></a> `_run_varlen_and_compare`。缩放项 `state_scale_ref` 取 `s['state0_scale'].clone() if s['is_quantized'] else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3930)

<a id="rule-fc449b09e06be"></a> `_run_varlen_and_compare`。缩放项 `state_scale_varlen` 取 `s['state0_scale'].clone() if s['is_quantized'] else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3878)

<a id="rule-37a74228d4b7e"></a> `_run_varlen_cuda_vs_triton`。缩放项 `state_scale_cuda` 取 `s['state0_scale'].clone() if s['is_quantized'] else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4142)

<a id="rule-4fb1863f875ce"></a> `_run_varlen_cuda_vs_triton`。缩放项 `state_scale_tri` 取 `s['state0_scale'].clone() if s['is_quantized'] else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L4172)

<a id="rule-54198e306de74"></a> `_run_w4a8_moe_hopper`。缩放项 `input_scale` 取 `torch.rand(e, 1, dtype=torch.float32, device=device) * 0.2 + 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2903)

<a id="rule-a0b5828cfc196"></a> `_run_w4a8_moe_hopper`。缩放项 `quant_scales` 取 `(w3_w1_scales_out, w2_scales_out, fc31_act_scale, fc2_act_scale, zero_1, zero_2, fc31_alpha, fc2_alpha)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2941)

<a id="rule-59492f9e3a8c9"></a> `_run_w4a8_moe_hopper`。缩放项 `w1_pre_quant_scale` 取 `torch.rand(e, k, dtype=dtype, device=device) * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2900)

<a id="rule-296147fa961f8"></a> `_run_w4a8_moe_hopper`。缩放项 `w1_scale` 取 `torch.randn(e, n, k // group_size, dtype=dtype, device=device) * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2891)

<a id="rule-ae78ca165d4dc"></a> `_run_w4a8_moe_hopper`。缩放项 `w2_pre_quant_scale` 取 `torch.rand(e, n, dtype=dtype, device=device) * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2901)

<a id="rule-36256d323e566"></a> `_run_w4a8_moe_hopper`。缩放项 `w2_scale` 取 `torch.randn(e, k, n // group_size, dtype=dtype, device=device) * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2894)

<a id="rule-d7277e5fc02e3"></a> `_run_w4a8_moe_hopper`。缩放项 `w3_pre_quant_scale` 取 `torch.rand(e, k, dtype=dtype, device=device) * 0.1 + 0.95`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2902)

<a id="rule-164789b2cd593"></a> `_run_w4a8_moe_hopper`。缩放项 `w3_scale` 取 `torch.randn(e, n, k // group_size, dtype=dtype, device=device) * affine_coeff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2897)

<a id="rule-4ac7413466947"></a> `_sample_ring_varlen_tensors`。几何形状 `shape` 取 `(num_heads, total_seq_len, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L106)

<a id="rule-a5e34339edd24"></a> `_sample_tensors`。几何形状 `shape` 取 `(num_heads, seq_len, head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_parallel_attention.py#L83)

<a id="rule-a1b068ff92876"></a> `_select_small_blocks_per_state`。tile 配置 `num_v_tiles_small` 取 `V // TILE_V_SMALL`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L120)

<a id="rule-8413f235b7ca0"></a> `_select_tile_v_for_mtp`。tile 配置 `num_v_tiles` 取 `V // tv`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2854)

<a id="rule-b40a05a60b7f4"></a> `_setup_paged_fp8_data`。块配置 `num_blocks_per_req` 取 `(seq_len + kv_block_size - 1) // kv_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L62)

<a id="rule-5cd4a9dc9fe90"></a> `_setup_paged_fp8_data`。块配置 `num_blocks_per_req` 取 `(seq_len + kv_block_size - 1) // kv_block_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L52)

<a id="rule-b2a4dcb07345c"></a> `_setup_paged_fp8_data`。块配置 `total_blocks` 取 `num_batch * num_blocks_per_req`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L63)

<a id="rule-16badf1763a18"></a> `_setup_paged_fp8_data`。块配置 `total_blocks` 取 `num_batch * num_blocks_per_req`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qpertoken_perhead_kvpertensor.py#L53)

<a id="rule-bcf0ca71654c0"></a> `_setup_paged_fp8_data`。缩放项 `kscale_fp32` 取 `torch.abs(torch.randn(total_blocks, scale_block_size, num_head_kv, num_dim_scale, dtype=torch.float32, device=device)) / 10`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L100)

<a id="rule-5a14fab10568f"></a> `_setup_paged_fp8_data`。缩放项 `num_dim_scale` 取 `dim_v // 4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L95)

<a id="rule-bc1fe7322c88b"></a> `_setup_paged_fp8_data`。缩放项 `scale_block_size` 取 `kv_block_size // num_dim_scale`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/tests/test_stem_qkpertoken_perhead_vperhead.py#L99)

<a id="rule-c865ed6ed9b3a"></a> `_setup_varlen_inputs`。分支 `非（is_quantized）`。缩放项 `state0_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/mamba/test_checkpointing_ssu.py#L3735)

<a id="rule-97a3e04776ecc"></a> `_silu_and_mul_scaled_nvfp4_experts_quantize_reference`。几何形状 `sf_shape[-1]` 取 `scaled.shape[-1] // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/activation.py#L196)

<a id="rule-ef9075654106c"></a> `_single_decode_reference`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L1367)

<a id="rule-e1c12ca75303c"></a> `_single_prefill_reference`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L1389)

<a id="rule-6097972731d0a"></a> `_sparse_mla_decode_workspace`。tile 配置 `split_tile` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L326)

<a id="rule-4bbc7789992b9"></a> `_summarize`。几何形状 `correctness_shapes` 取 `correctness_shapes if isinstance(correctness_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/diagnostic_clocks.py#L224)

<a id="rule-48940f17531ff"></a> `_summarize`。几何形状 `latency_by_shape[shape_id]` 取 `statistics.median(values) * 1000.0`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/diagnostic_clocks.py#L255)

<a id="rule-ad823a3d2b3a1"></a> `_summarize`。几何形状 `performance_shapes` 取 `performance_shapes if isinstance(performance_shapes, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/diagnostic_clocks.py#L228)

<a id="rule-8f7a75a41b692"></a> `_te_ref_scale_bytes_for_layout`。分支 `sf_layout == SfLayout.layout_8x4`。tile 配置 `k_tile` 取 `col // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L718)

<a id="rule-34c9e937b8a35"></a> `_te_ref_scale_bytes_for_layout`。分支 `sf_layout == SfLayout.layout_8x4`。tile 配置 `m_tile` 取 `row // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/utils/test_fp4_quantize.py#L719)

<a id="rule-02e4ac24a01be"></a> `_testGdnDecodeLike`。坐标布局 `state_layout` 取 `args.state_layout if seq_len == 1 else 'pretranspose'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L473)

<a id="rule-02c99c8b8efdc"></a> `_testGdnDecodeLike`。缩放项 `scale` 取 `head_size ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/gdn.py#L512)

<a id="rule-ab0cc30e96e10"></a> `_test_mm_fp4`。坐标布局 `a_sf_layout` 取 `SfLayout.layout_128x4 if use_128x4_sf_layout else SfLayout.layout_8x4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L58)

<a id="rule-42a16149b6f6f"></a> `_test_mm_fp4`。块配置 `block_size` 取 `16 if use_nvfp4 else 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_mm_fp4.py#L66)

<a id="rule-efd5fccb854fe"></a> `_test_mtp_fp32_state_pool`。缩放项 `scale_val` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1344)

<a id="rule-0e4b7997eb6f4"></a> `_test_mtp_fp32_state_pool_non_contiguous`。步幅 `non_selected_mask[::stride_multiplier]` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1593)

<a id="rule-a686c910b9f7f"></a> `_test_mtp_fp32_state_pool_non_contiguous`。缩放项 `scale_val` 取 `1.0 / math.sqrt(K)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1521)

<a id="rule-52228503c8e3f"></a> `_test_trtllm_batch_decode`。缩放项 `bmm1_scale` 取 `q_scale * k_scale * sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L835)

<a id="rule-643fc71ce8c2b"></a> `_test_trtllm_batch_decode`。缩放项 `bmm2_scale` 取 `v_scale / o_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L836)

<a id="rule-5f1b81ddcefe7"></a> `_test_trtllm_batch_decode`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_decode.py#L853)

<a id="rule-ddfd46120ed1b"></a> `_test_trtllm_batch_prefill`。缩放项 `bmm1_scale` 取 `q_scale * k_scale * sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L209)

<a id="rule-1943293e10b19"></a> `_test_trtllm_batch_prefill`。缩放项 `bmm2_scale` 取 `v_scale / o_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L210)

<a id="rule-aa7b1ea2eecd2"></a> `_test_trtllm_batch_prefill`。缩放项 `skip_softmax_threshold_scale_factor` 取 `1e-30 if skips_softmax else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_attention_prefill.py#L227)

<a id="rule-5f66637f0606c"></a> `_test_verify_kernel_mtp`。数据类型 `dtype_map` 取 `{'float16': torch.float16, 'bfloat16': torch.bfloat16}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1059)

<a id="rule-0168cb3a0a0c5"></a> `_test_verify_kernel_mtp`。缩放项 `scale_val` 取 `1.0 / math.sqrt(K) if scale == 'auto' else scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gdn/test_decode_delta_rule.py#L1112)

<a id="rule-e6fdb188d44b1"></a> `_to_float8`。缩放项 `scale` 取 `finfo.max / amax * 0.1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L34)

<a id="rule-5da9e5acc861d"></a> `_to_int8_blocked`。块配置 `num_blocks` 取 `tokens // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L53)

<a id="rule-8a0f05470335b"></a> `_to_int8_blocked`。缩放项 `scale` 取 `127.0 / amax`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_ragged_dit.py#L61)

<a id="rule-ea4c2a918cade"></a> `_trtllm_batch_decode_mla_reference`。缩放项 `bmm1_scale` 取 `float(bmm1_scale) if not isinstance(bmm1_scale, torch.Tensor) else bmm1_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L1929)

<a id="rule-b12995fbe97c9"></a> `_trtllm_batch_decode_sparse_mla_sm120`。几何形状 `expected_out_shape` 取 `(batch_size, q_len_per_request, num_heads, 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L398)

<a id="rule-67b7c40006a13"></a> `_trtllm_batch_decode_sparse_mla_sm120`。几何形状 `flat_lse_shape` 取 `(query_flat.shape[0], num_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L407)

<a id="rule-78a52eee385d8"></a> `_trtllm_batch_decode_sparse_mla_sm120`。几何形状 `nested_lse_shape` 取 `(batch_size, q_len_per_request, num_heads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L408)

<a id="rule-5334e8bb1647e"></a> `_trtllm_batch_decode_sparse_mla_v32_sm120`。几何形状 `expected_block_tables_shape` 取 `(batch_size, q_len_per_request, sparse_mla_top_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L586)

<a id="rule-31e5ae62a8fab"></a> `_trtllm_fp4_block_scale_moe_default_routing_reference`。缩放项 `scale` 取 `1.0 if routed_scaling_factor is None else float(routed_scaling_factor)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1209)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
