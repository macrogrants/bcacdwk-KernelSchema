# cute.make_ordered_layout · 调用时的参数与作用域（1）

按显式 mode 顺序推导紧凑 stride。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a7d7ca9d2b6af9"></a> `AddRMSNormFP4QuantKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [add_rmsnorm_fp4quant.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L397)

<a id="args-d220b1201bc555"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_smem_layouts`：`(tile_shape_mnk[2] // _PACK_TILE_K, 2 * tile_shape_mnk[1], ab_stage)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1168)

<a id="args-b498afe5d5bc73"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_smem_layouts`：`(tile_shape_mnk[2] // group_size, tile_shape_mnk[1], ab_stage)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1180)

<a id="args-35f2eb0e2bbb24"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`(k_sf_groups, n, l)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1449)

<a id="args-12973bd1e7a617"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`(k_tiles, n_packed, l)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1445)

<a id="args-410304b519b4f1"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`(m, k, l)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1441)

<a id="args-6514239c06b0c1"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`：`(m, n, l)`，`order=(1, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 1453 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1453)

<a id="args-524f51adc56f27"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x128_2cta`：`tiler_mn`，`(0, 1)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2385 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2385)

<a id="args-176519216f0b97"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma128x64_2cta`：`tiler_mn`，`(1, 0) if smem_RowMajor else (0, 1)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2431 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2431)

<a id="args-6c2f5f494dc912"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.reg_to_smem_mma64x64`：`tiler_mn`，`(0, 1)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2335 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2335)

<a id="args-9110dd0e609515"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(32, 4, m // 128, 4, interm_size // (scaling_vector_size * 4), l)`，`order=(2, 1, 4, 0, 3, 5)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3592)

<a id="args-d3ae203fc4d331"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(32, 4, n // 128, 4, scale_k // 4, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3583)

<a id="args-3eca7fb0a236da"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(m, interm_size, 1)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3588 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3588)

<a id="args-c03973d0af2e81"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(n, k, l)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3575)

<a id="args-520d40782ca28d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(orig_m, k, 1)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3572)

<a id="args-6562ffc7ef09f2"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(orig_m, scale_k, 1)`，`order=(1, 0, 2)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3579 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3579)

<a id="args-8da97b213d7718"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`(self.D, self.D, num_sab_heads, num_chunks)`，`order=(0, 1, 2, 3)`。 [delta_rule_cp_sm90.py 第 2875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2875)

<a id="args-73e8f62af983d5"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`(self.D, self.D, num_sab_heads, num_seqs)`，`order=(0, 1, 2, 3)`。 [delta_rule_cp_sm90.py 第 2866 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2866)

<a id="args-90668fbf956ee9"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`(self.BLK, self.BLK, num_sab_heads, total_t_blocks)`，`order=(0, 1, 2, 3)`。 [delta_rule_cp_sm90.py 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L303)

<a id="args-c6ef53c2fb0eba"></a> `ChunkDeltaRuleFwdH.__call__`：`(vnew_thr_dim0, vnew_thr_dim1)`，`order=(0, 1)`。 [chunk_delta_h_sm100.py 第 479 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L479)

<a id="args-652635f6d259b4"></a> `ChunkGlaFwdO.__call__`：`(o_thr_dim0, o_thr_dim1)`，`order=(1, 0)`。 [fwd_o_sm100.py 第 596 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L596)

<a id="args-078752556d48a5"></a> `CpasyncGatherKVManager.create`：`(num_threads // gmem_threads_per_row, gmem_threads_per_row)`，`order=(1, 0)`。 [topk_gather_kv.py 第 95 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L95)

<a id="args-62d0daf581f07e"></a> `CpasyncGatherKVManager.load_X`：`(cta_tile_n, head_dim)`，`order=order`。 [topk_gather_kv.py 第 234 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L234)

<a id="args-4985f16e6f6c2d"></a> `CrossEntropy.kernel`：`tiler_mn`，`order=(1, 0)`。 [cross_entropy.py 第 140 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L140)

<a id="args-25e0e6a4d6f9bb"></a> `CrossEntropyBackward.kernel`：`tiler_mn`，`order=(1, 0)`。 [cross_entropy.py 第 483 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L483)

<a id="args-74224215a6efaf"></a> `DenseGemmKernel._make_cpasync_tiled_copy`：`(self.num_threads_per_warp // t_shape_dim_1, t_shape_dim_1)`，`order=(1, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 717 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L717)

<a id="args-6871a481ffecc2"></a> `DenseGemmKernel.wrapper`：`(32, 4, sf_m, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2474)

<a id="args-9a1e5ac4c654b4"></a> `DenseGemmKernel.wrapper`：`(32, 4, sf_n, 4, sf_k, l)`，`order=(2, 1, 4, 0, 3, 5)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2481 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2481)

<a id="args-0c0331de921ca6"></a> `DenseGemmKernel.wrapper`：`(m, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2460 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2460)

<a id="args-3bce0c0d775dc3"></a> `DenseGemmKernel.wrapper`：`(m, n, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2470)

<a id="args-181aabd346a905"></a> `DenseGemmKernel.wrapper`：`(n, k, l)`，`order=(1, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2464)

<a id="args-d666e51c95066c"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：`(self.num_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [_dkdv_generic_sm80.py 第 196 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L196)

<a id="args-db0c4183494b41"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：`(self.num_threads // tVdO_shape_dim_1, tVdO_shape_dim_1)`，`order=(1, 0)`。 [_dkdv_generic_sm80.py 第 200 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L200)

<a id="args-7d4970166c52ac"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：`(self.num_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [_dq_generic_sm80.py 第 177 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L177)

<a id="args-04136b7e9da147"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：`(self.num_threads // tVdO_shape_dim_1, tVdO_shape_dim_1)`，`order=(1, 0)`。 [_dq_generic_sm80.py 第 181 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L181)

<a id="args-cf5112f3625c9c"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：`(self.num_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [_fwd_generic_sm80.py 第 244 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L244)

<a id="args-3e1a73e6e1ebd5"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：`(self.num_threads // tV_shape_dim_1, tV_shape_dim_1)`，`order=(1, 0)`。 [_fwd_generic_sm80.py 第 249 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L249)

<a id="args-33f2d2d8c4b7f8"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：`(self.num_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [_fwd_generic_sm80.py 第 1134 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1134)

<a id="args-a345c0febf9373"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：`(self.num_threads // tV_shape_dim_1, tV_shape_dim_1)`，`order=(1, 0)`。 [_fwd_generic_sm80.py 第 1139 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1139)

<a id="args-159545ce8a517c"></a> `FlashAttentionBackwardSm100.__call__`：`(1, 128 // self.dk_dtype.width)`，`order=(1, 0)`。 [flash_bwd_sm100.py 第 586 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L586)

<a id="args-31ac35f8baf66a"></a> `FlashAttentionBackwardSm100.__call__`：`(128, 1)`，`order=(1, 0)`。 [flash_bwd_sm100.py 第 585 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L585)

<a id="args-812941d2d293b2"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(self.num_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [flash_bwd.py 第 250 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L250)

<a id="args-d58eb257dbfe81"></a> `FlashAttentionBackwardSm80._setup_attributes`：`(self.num_threads // tVdO_shape_dim_1, tVdO_shape_dim_1)`，`order=(1, 0)`。 [flash_bwd.py 第 259 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L259)

<a id="args-13b7b88efe72a3"></a> `FlashAttentionForwardBase._setup_attributes`：`(self.num_Q_load_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd.py 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L268)

<a id="args-1a603785eec955"></a> `FlashAttentionForwardBase._setup_attributes`：`(self.num_epilogue_threads // tV_shape_dim_1, tV_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd.py 第 285 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L285)

<a id="args-b759d89a6ba674"></a> `FlashAttentionForwardBase._setup_attributes`：`(self.num_producer_threads // tQK_shape_dim_1, tQK_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L272)

<a id="args-96e8d90e000b4f"></a> `FlashAttentionForwardBase._setup_attributes`：`(self.num_producer_threads // tV_shape_dim_1, tV_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd.py 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L279)

<a id="args-30f3a37bb9bd57"></a> `FlashAttentionForwardCombine._setup_attributes`：`(8, m_block_smem)`，`order=(1, 0)`。 [flash_fwd_combine.py 第 179 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L179)

<a id="args-d94c6d0b520141"></a> `FlashAttentionForwardCombine._setup_attributes`：`(self.num_threads // gmem_threads_per_row, gmem_threads_per_row)`，`order=(1, 0)`。 [flash_fwd_combine.py 第 102 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L102)

<a id="args-418491e01dbd75"></a> `FlashAttentionForwardCombine._setup_attributes`：`(self.num_threads // gmem_threads_per_row_lse, gmem_threads_per_row_lse)`，`order=(1, 0)`。 [flash_fwd_combine.py 第 143 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L143)

<a id="args-8084f469ef8f52"></a> `FlashAttentionForwardCombine._setup_attributes`：`(self.smem_threads_per_col_lse, self.num_threads // self.smem_threads_per_col_lse)`，`order=(0, 1)`。 [flash_fwd_combine.py 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L160)

<a id="args-73142fd37adef8"></a> `FlashAttentionForwardCombine._setup_attributes`：`(self.tile_m, self.k_block_size, self.stages)`，`order=(1, 0, 2)`。 [flash_fwd_combine.py 第 186 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L186)

<a id="args-19f242ee078a77"></a> `FlashAttentionForwardSm100.__call__`：`(self.num_epilogue_threads // tO_shape_dim_1, tO_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd_sm100.py 第 666 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L666)

<a id="args-4e1291c56e8d05"></a> `FlashAttentionForwardSm100Simple.__call__`：`(self.num_epilogue_threads // tO_shape_dim_1, tO_shape_dim_1)`，`order=(1, 0)`。 [flash_fwd_sm100_trace.py 第 460 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L460)

<a id="args-760adb08de431f"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`(cta_tile_n, head_dim)`，`order=order`。 [flash_fwd_mla_sm100.py 第 1775 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1775)

<a id="args-c1f90c7a6e1578"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`self.tile_P + (self.num_stages_P,)`，`order=(0, 1, 2)`。 [flash_fwd_mla_sm100.py 第 2549 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2549)

<a id="args-f819a9f9057036"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`self.tile_Pt + (self.num_stages_P,)`，`order=(1, 0, 2)`。 [flash_bwd_mla_sm100.py 第 1798 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1798)

<a id="args-ab55dc56e3f654"></a> `FusedAddRMSNormKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [fused_add_rmsnorm.py 第 256 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L256)

<a id="args-7decfe02c5a83c"></a> `FusedAddRMSNormQuantKernel.kernel`：`tiler_mn`，`order=(1, 0)`。 [fused_add_rmsnorm.py 第 578 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L578)

<a id="args-8e52844908e282"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`，`order=(1, 0)`。 [gated_delta_net_chunked.py 第 3088 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3088)

<a id="args-48f7be46abb2f1"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`，`order=(1, 0)`。 [gated_delta_net_chunked.py 第 3362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3362)

<a id="args-122f05f4381754"></a> `GemmBase.epilogue`：`epi_tile_shape`，`order=(0, 1) if const_expr(self.epi_m_major) else (1, 0)`。 [gemm_base.py 第 114 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L114)

<a id="args-ea84b5fcc4ff04"></a> `GemmSm120._setup_tiled_mma`：`(self.mma_inst_mnk[1], atom_n, 2)`，`order=(0, 2, 1)`。 [gemm_sm120.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L137)

<a id="args-bdbcc2e45148fa"></a> `GemmSm90._setup_tiled_mma`：`(8, self.cta_tile_shape_mnk[1] // atom_n // 8, atom_n)`，`order=(0, 2, 1)`。 [gemm_sm90.py 第 281 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L281)

<a id="args-67816852275130"></a> `GemmSymmetricMixin.epilogue`：`epi_tile_shape`，`order=(0, 1) if const_expr(self.epi_m_major) else (1, 0)`。 [gemm_symmetric.py 第 94 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L94)

[返回cute.make_ordered_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
