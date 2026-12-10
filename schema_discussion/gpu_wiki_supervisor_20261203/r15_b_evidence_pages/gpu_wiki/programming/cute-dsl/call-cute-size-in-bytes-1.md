# cute.size_in_bytes · 调用时的参数与作用域（1）

按元素类型和布局计算该缓冲需要的字节。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b53980ccc1d7a6"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cutlass.Int32`，`b_packed_smem_layout`。 [dense_gemm_bf16_fp4_blackwell.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L516)

<a id="args-527f043f5b6836"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cutlass.Uint8`，`b_sf_smem_layout`。 [dense_gemm_bf16_fp4_blackwell.py 第 517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L517)

<a id="args-43f7b3f8dd46d6"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`self.a_dtype`，`a_smem_layout`。 [dense_gemm_bf16_fp4_blackwell.py 第 515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L515)

<a id="args-ba2232543df37c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`K.element_type`，`K_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 583 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L583)

<a id="args-56379a8cc7f613"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`Q.element_type`，`Q_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 582 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L582)

<a id="args-2e8e64df812d1a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`V.element_type`，`V_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 584 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L584)

<a id="args-0f336b13f36934"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`dO.element_type`，`dO_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 585 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L585)

<a id="args-8345a7999a3e8b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.do_dtype`，`do_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 469 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L469)

<a id="args-a4e36e6e90cc8f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.k_dtype`，`k_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 468 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L468)

<a id="args-9868b050ba2516"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.k_dtype`，`kt_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 471 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L471)

<a id="args-c2feea0eea2dca"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.q_dtype`，`q_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 467 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L467)

<a id="args-dc9c6c8ea87862"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`self.v_dtype`，`v_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 470 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L470)

<a id="args-88978482013542"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`self.k_dtype`，`k_smem_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 488 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L488)

<a id="args-aa49f87dd4bfa0"></a> `BlackwellFusedMultiHeadAttentionForward.__call__`：`self.q_dtype`，`q_smem_layout`。 [sm100_hd256_2cta_fmha_forward.py 第 487 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L487)

<a id="args-07a710b2467c07"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`self.k_dtype`，`cute.select(kc_smem_layout_staged, mode=[0, 1, 2])`。 [mla_decode_fp16.py 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L643)

<a id="args-175cc19c894b16"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`self.q_dtype`，`q_latent_smem_layout`。 [mla_decode_fp16.py 第 633 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L633)

<a id="args-256346ff9e492c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`self.q_dtype`，`q_rope_smem_layout`。 [mla_decode_fp16.py 第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L638)

<a id="args-35e2d826517f67"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__`：`self.v_dtype`，`cute.select(vc_smem_layout_staged, mode=[0, 1, 2])`。 [mla_decode_fp16.py 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L646)

<a id="args-8da506d51f616c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.k_dtype`，`cute.select(kc_latent_smem_layout_staged, mode=[0, 1, 2])`。 [mla_decode_fp8.py 第 726 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L726)

<a id="args-89a69638b22be0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.k_dtype`，`cute.select(kc_rope_smem_layout_staged, mode=[0, 1, 2])`。 [mla_decode_fp8.py 第 734 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L734)

<a id="args-29444c46e3865e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.q_dtype`，`q_rope_smem_layout`。 [mla_decode_fp8.py 第 721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L721)

<a id="args-855413fe992e98"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.q_dtype`，`q_smem_layout`。 [mla_decode_fp8.py 第 716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L716)

<a id="args-11ea47223901d1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`self.v_dtype`，`cute.select(vc_smem_layout_staged, mode=[0, 1, 2])`。 [mla_decode_fp8.py 第 742 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L742)

<a id="args-a676fb37b28003"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`self.b_dtype`，`b_smem_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 911 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L911)

<a id="args-bb2e9755e4cc6d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`self.sf_dtype`，`sfb_smem_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 912 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L912)

<a id="args-9a102dd69a5acf"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3158)

<a id="args-ee5f4d3ca99066"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3159)

<a id="args-cfc8da4b10b6e5"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3165)

<a id="args-d86090e6f005ed"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`：`sf_dtype`，`sfa_smem_layout_staged_one`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3160)

<a id="args-fd3651436d27d1"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`：`sf_dtype`，`sfb_smem_layout_staged_one`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3161)

<a id="args-851ae6fb7b0d11"></a> `ChunkDeltaRuleFwdH.__call__`：`self.io_dtype`，`kt_smem`。 [chunk_delta_h_sm100.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L514)

<a id="args-5500db10b94fb9"></a> `ChunkDeltaRuleFwdH.__call__`：`self.io_dtype`，`u_smem`。 [chunk_delta_h_sm100.py 第 515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L515)

<a id="args-09d5f3f3ba3d24"></a> `ChunkDeltaRuleFwdH.__call__`：`self.io_dtype`，`w_smem`。 [chunk_delta_h_sm100.py 第 513 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L513)

<a id="args-ada87cec3be796"></a> `ChunkDeltaRulePreScanFused.__call__`：`self.io_dtype`，`kt_smem`。 [pre_scan.py 第 380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L380)

<a id="args-11add53354476e"></a> `ChunkDeltaRulePreScanFused.__call__`：`self.io_dtype`，`u_smem`。 [pre_scan.py 第 381 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L381)

<a id="args-e117d01a49f9d5"></a> `ChunkDeltaRulePreScanFused.__call__`：`self.io_dtype`，`w_smem`。 [pre_scan.py 第 379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L379)

<a id="args-15b7a62d2c7f4b"></a> `ChunkGlaFwdO.__call__`：`self.g_dtype`，`g_epi_smem`。 [fwd_o_sm100.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L514)

<a id="args-985b47d6e5b17c"></a> `ChunkGlaFwdO.__call__`：`self.io_dtype`，`a_epi_smem`。 [fwd_o_sm100.py 第 517 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L517)

<a id="args-b8007a5a8c7de3"></a> `ChunkGlaFwdO.__call__`：`self.io_dtype`，`h_smem_1`。 [fwd_o_sm100.py 第 515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L515)

<a id="args-e321d020254fc8"></a> `ChunkGlaFwdO.__call__`：`self.io_dtype`，`q_epi_smem`。 [fwd_o_sm100.py 第 513 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L513)

<a id="args-2e2b3596ebdba4"></a> `ChunkGlaFwdO.__call__`：`self.io_dtype`，`v_smem_1`。 [fwd_o_sm100.py 第 516 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L516)

<a id="args-db6a7814b327df"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.g_dtype`，`g_epi_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 920 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L920)

<a id="args-13f9be2bdf5f9b"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`A_mn_opA_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 914 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L914)

<a id="args-3f20609afb0c8e"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`k_epi_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 922 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L922)

<a id="args-ae3bb40a634913"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`q_epi_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 923 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L923)

<a id="args-9e4d4d3d0e4531"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`v_opB_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 921 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L921)

<a id="args-5a6d7c67782c25"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`vloop_opA_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 915 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L915)

<a id="args-acf0270128c89c"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`self.io_dtype`，`vloop_opB_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 916 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L916)

<a id="args-73faba5244b87b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`A_mn_opA_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 1400 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1400)

<a id="args-04863a1bb61820"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`v_opB_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 1395 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1395)

<a id="args-9c41464862bf70"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`vloop_opA_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 1391 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1391)

<a id="args-d71c0107c64cb7"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.io_dtype`，`vloop_opB_smem_no_stage`。 [chunk_wy_dqkg_sm100.py 第 1398 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1398)

<a id="args-5fbb74e415b657"></a> `DenseGemmKernel.__call__`：`self.a_dtype`，`a_smem_layout`。 [dense_gemm.py 第 413 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L413)

<a id="args-a0bccd5c67e1a4"></a> `DenseGemmKernel.__call__`：`self.b_dtype`，`b_smem_layout`。 [dense_gemm.py 第 414 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L414)

<a id="args-a99f221ca3bc40"></a> `DenseGemmKernel._compute_stages`：`a_dtype`，`a_smem_layout_stage_one`。 [dense_gemm.py 第 1189 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1189)

<a id="args-115a1a651244f5"></a> `DenseGemmKernel._compute_stages`：`b_dtype`，`b_smem_layout_staged_one`。 [dense_gemm.py 第 1191 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1191)

<a id="args-ba97c561b95097"></a> `DenseGemmKernel._compute_stages`：`c_dtype`，`c_smem_layout_staged_one`。 [dense_gemm.py 第 1194 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1194)

<a id="args-f046d4aaa407f7"></a> `DenseGemmKernel.kernel`：`self.a_dtype`，`a_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 879 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L879)

<a id="args-82196196f86ca4"></a> `DenseGemmKernel.kernel`：`self.b_dtype`，`b_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L875)

<a id="args-608b29d1ec5cb8"></a> `DenseGemmKernel.kernel`：`self.sf_dtype`，`sfa_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L884)

<a id="args-6e5e83ad75b1c3"></a> `DenseGemmKernel.kernel`：`self.sf_dtype`，`sfb_smem_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L877)

<a id="args-0afffc1c264e15"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1])`。 [_dkdv_d512_sm90.py 第 354 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L354)

<a id="args-ffd8bc577082dd"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mK.element_type`，`sK_tail_layout_sel`。 [_dkdv_d384_sm90.py 第 466 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L466)

<a id="args-7b7e068bd767da"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mQ.element_type`，`sA_tail_layout_sel`。 [_dkdv_d384_sm90.py 第 463 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L463)

<a id="args-2a82593ecbb4b0"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`mX.element_type`，`cute.select(layout, mode=[0, 1])`。 [_dkdv_d384_sm90.py 第 457 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L457)

[返回cute.size_in_bytes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
