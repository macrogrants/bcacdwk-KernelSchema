# cpasync.tma_partition · 调用时的参数与作用域（1）

按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e0115950a2f0e7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：TMA 或 CTA 坐标为 `tma_atom_dK`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sdK_stage, 0, 2)`，`cute.group_modes(gdK_stage, 0, 2)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3092 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3092)

<a id="args-f95bed4d07f15e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：TMA 或 CTA 坐标为 `tma_atom_dV`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sdV_stage, 0, 2)`，`cute.group_modes(gdV_stage, 0, 2)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3049 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3049)

<a id="args-bc4c5598368648"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：TMA 或 CTA 坐标为 `tma_atom_dQ`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sdQ_stage, 0, 2)`，`cute.group_modes(gdQ_stage, 0, 2)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2263 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2263)

<a id="args-141555186b9284"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgCL`。 [mla_decode_fp16.py 第 1729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1729)

<a id="args-b1bbb1453fd61f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgKR`。 [mla_decode_fp16.py 第 1737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1737)

<a id="args-97421f86cf0fdd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ, 0, 3)`，`cute.group_modes(tSgQL, 0, 3)`。 [mla_decode_fp16.py 第 1713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1713)

<a id="args-a54c7a5276f7f6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ_rope, 0, 3)`，`cute.group_modes(tSgQR, 0, 3)`。 [mla_decode_fp16.py 第 1721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1721)

<a id="args-1eb513471919b0"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：TMA 或 CTA 坐标为 `v_params.tma_atom_c_latent_transpose`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`v_params.sVC`，`tOgCLT`。 [mla_decode_fp16.py 第 1765 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1765)

<a id="args-05fd0a8d0a48de"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgCL`。 [mla_decode_fp8.py 第 1885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1885)

<a id="args-d4ea71b5090226"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC_rope`，`tSgKR`。 [mla_decode_fp8.py 第 1893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1893)

<a id="args-26155c8416f0bb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ, 0, 3)`，`cute.group_modes(tSgQL, 0, 3)`。 [mla_decode_fp8.py 第 1870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1870)

<a id="args-70834aeb4fd36e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ_rope, 0, 3)`，`cute.group_modes(tSgQR, 0, 3)`。 [mla_decode_fp8.py 第 1878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1878)

<a id="args-75a82c774e2e78"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v`：TMA 或 CTA 坐标为 `v_params.tma_atom_c_latent_transpose`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`v_params.sVC`，`tOgCLT`。 [mla_decode_fp8.py 第 1978 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1978)

<a id="args-ab7737bb6c0d21"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3061 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3061)

<a id="args-fd0162d87ac95e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1408)

<a id="args-a84f674e4abd7b"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sTensor_stage, 0, 2)`，`cute.group_modes(gTensor, 0, 2)`。 [delta_rule_cp_sm90.py 第 1839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1839)

<a id="args-14f43cbe1081c7"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sTensor_stage, 0, 2)`，`cute.group_modes(gTensor, 0, 2)`。 [delta_rule_cp_sm90.py 第 706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L706)

<a id="args-bccdc6cd7236ab"></a> `CPDeltaRulePrefillSm90.load_t_tma`：TMA 或 CTA 坐标为 `tma_atom_t`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sT_stage, 0, 2)`，`cute.group_modes(gT, 0, 2)`。 [delta_rule_cp_sm90.py 第 2438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2438)

<a id="args-9a6696b4e9b832"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK_DS, 0, 2)`，`cute.group_modes(gK, 0, 2)`。 [delta_rule_cp_sm90.py 第 77 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L77)

<a id="args-6b6eb45372d6e1"></a> `ChunkDeltaRuleFwdH._epilog_partition`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [chunk_delta_h_sm100.py 第 1717 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1717)

<a id="args-434566c885ecea"></a> `ChunkDeltaRulePreScanFused._epilog_partition`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [pre_scan.py 第 176 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L176)

<a id="args-7e86689389050b"></a> `ChunkGlaFwdO._epilog_partition`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [fwd_o_sm100.py 第 1409 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1409)

<a id="args-928993e35f89e5"></a> `ChunkGlaFwdO._epilog_partition_3d`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [fwd_o_sm100.py 第 1387 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1387)

<a id="args-10959602f2d697"></a> `ChunkGlaFwdO._epilog_partition_varlen`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [fwd_o_sm100.py 第 1434 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1434)

<a id="args-fe53cceae7282e"></a> `ChunkGlaFwdO._tma_partition_B`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [fwd_o_sm100.py 第 1352 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1352)

<a id="args-3f8b5474dd694a"></a> `ChunkKdaBwdWyDqkgFused._epilog_partition_varlen`：TMA 或 CTA 坐标为 `atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_g`，`gC_g`。 [chunk_wy_dqkg_sm100.py 第 2864 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2864)

<a id="args-568f9f1b33a69f"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [chunk_wy_dqkg_sm100.py 第 2815 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2815)

<a id="args-aa567e3007d5f1"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [chunk_wy_dqkg_sm100.py 第 2841 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2841)

<a id="args-07fa4aa8b85a59"></a> `CollectiveStoreTma.partition_sd`：TMA 或 CTA 坐标为 `tma_atom_o`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sO_pipe, 0, 2)`，`cute.group_modes(gO, 0, 2)`。 [collective_store_tma.py 第 92 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L92)

<a id="args-b63e672d5ad814"></a> `DenseGemmKernel.epilogue_tma_store`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sC, 0, 2)`，`cute.group_modes(tCgC_epi, 0, 2)`。 [dense_gemm.py 第 991 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L991)

<a id="args-8098a182889c96"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 2)`，`cute.group_modes(gA_mkl, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 999 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L999)

<a id="args-03d56887802048"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [dense_gemm.py 第 656 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L656)

<a id="args-452f63f058c8cc"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 2)`，`cute.group_modes(gB_nkl, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1011 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1011)

<a id="args-c08b087f96a482"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [dense_gemm.py 第 669 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L669)

<a id="args-96f0df5f3294b0"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sepi_for_tma_partition`，`tcgc_for_tma_partition`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1600)

<a id="args-a13bd24057c231"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfa`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sSFA, 0, 2)`，`cute.group_modes(gSFA_mkl, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1021 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1021)

<a id="args-67ee58c4d354b1"></a> `DenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfb`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sSFB, 0, 2)`，`cute.group_modes(gSFB_nkl, 0, 2)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1033 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1033)

<a id="args-995642e390331a"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：TMA 或 CTA 坐标为 `tma_atom_dKV`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sdKV, 0, 2)`，`cute.group_modes(gdKV_epi, 0, 2)`。 [flash_bwd_sm100.py 第 3930 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3930)

<a id="args-bc5e510917c069"></a> `FlashAttentionForwardSm100.load`：TMA 或 CTA 坐标为 `tma_atom_K`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK, 0, 3)`。 [flash_fwd_sm100.py 第 1426 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1426)

<a id="args-f090598ff85ad6"></a> `FlashAttentionForwardSm100.load`：TMA 或 CTA 坐标为 `tma_atom_V`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tOgV, 0, 3)`。 [flash_fwd_sm100.py 第 1433 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1433)

<a id="args-8240a3b153f969"></a> `FlashAttentionForwardSm100Simple.load`：TMA 或 CTA 坐标为 `tma_atom_K`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK, 0, 3)`。 [flash_fwd_sm100_trace.py 第 1102 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1102)

<a id="args-bcfb87acda1900"></a> `FlashAttentionForwardSm100Simple.load`：TMA 或 CTA 坐标为 `tma_atom_V`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tOgV, 0, 3)`。 [flash_fwd_sm100_trace.py 第 1109 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1109)

<a id="args-61cedf067ce7de"></a> `FlashAttentionMLAForwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_K`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sK, 0, 3)`，`gmem_tensor=cute.group_modes(tSgK, 0, 3)`。 [flash_fwd_mla_sm100.py 第 2010 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2010)

<a id="args-73a78f6b00d581"></a> `FlashAttentionMLAForwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_Q`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sQ, 0, 3)`，`gmem_tensor=cute.group_modes(tSgQ, 0, 3)`。 [flash_fwd_mla_sm100.py 第 1918 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1918)

<a id="args-8698d523a84346"></a> `FlashAttentionMLAForwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_Qv`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sQv, 0, 3)`，`gmem_tensor=cute.group_modes(tSgQv, 0, 3)`。 [flash_fwd_mla_sm100.py 第 1932 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1932)

<a id="args-2ab1ac58bdd937"></a> `FlashAttentionMLAForwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_V`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sV, 0, 3)`，`gmem_tensor=cute.group_modes(tSgV, 0, 3)`。 [flash_fwd_mla_sm100.py 第 2020 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2020)

<a id="args-3cbb3d507dd2e0"></a> `FlashAttentionMLAForwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_Vt`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sVt, 0, 3)`，`gmem_tensor=cute.group_modes(tOgVt, 0, 3)`。 [flash_fwd_mla_sm100.py 第 2027 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2027)

<a id="args-187362fdde13d5"></a> `FlashAttentionSparseMLABackwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_P`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sP, 0, 2)`，`gmem_tensor=cute.group_modes(gP, 0, 2)`。 [flash_bwd_mla_sm100.py 第 1402 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1402)

<a id="args-e506f9ac410598"></a> `FlashAttentionSparseMLABackwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_Qvt`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sQvt, 0, 3)`，`gmem_tensor=cute.group_modes(tdVgQvt, 0, 3)`。 [flash_bwd_mla_sm100.py 第 1423 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1423)

<a id="args-c7081ba8088b6f"></a> `FlashAttentionSparseMLABackwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_dO`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sdO, 0, 3)`，`gmem_tensor=cute.group_modes(tdPgdO, 0, 3)`。 [flash_bwd_mla_sm100.py 第 1409 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1409)

<a id="args-ee280f8a10b229"></a> `FlashAttentionSparseMLABackwardSm100.load`：TMA 或 CTA 坐标为 `atom=tma_atom_dOt`，CTA 布局或分片为 `cta_coord=0`，其余操作数为 `cta_layout=cute.make_layout(1)`，`smem_tensor=cute.group_modes(sdOt, 0, 3)`，`gmem_tensor=cute.group_modes(tdVgdOt, 0, 3)`。 [flash_bwd_mla_sm100.py 第 1416 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1416)

<a id="args-55c6c04068b6b2"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：TMA 或 CTA 坐标为 `tma_o.atom`，CTA 布局或分片为 `0`，其余操作数为 `cta_layout`，`cute.group_modes(sO, 0, 2)`，`cute.group_modes(gO, 0, 2)`。 [gated_delta_net_chunked.py 第 3622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3622)

<a id="args-438a23b077dc3e"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：TMA 或 CTA 坐标为 `tma_k.atom`，CTA 布局或分片为 `0`，其余操作数为 `cta_layout`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tCgK, 0, 3)`。 [gated_delta_net_chunked.py 第 1718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1718)

<a id="args-7f06738e24d851"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：TMA 或 CTA 坐标为 `tma_q.atom`，CTA 布局或分片为 `0`，其余操作数为 `cta_layout`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tCgQ, 0, 3)`。 [gated_delta_net_chunked.py 第 1749 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1749)

<a id="args-23a7c2a031a65b"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：TMA 或 CTA 坐标为 `tma_v.atom`，CTA 布局或分片为 `0`，其余操作数为 `cta_layout`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tCgV, 0, 3)`。 [gated_delta_net_chunked.py 第 1778 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1778)

<a id="args-184c336c21bf23"></a> `KDAChunkwise.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [kda_fully_fused_sm100_wip.py 第 4300 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4300)

<a id="args-6bea16dcb0b555"></a> `LinearAttentionChunkwise.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [linear_attn_sm100.py 第 1537 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1537)

<a id="args-607f3874df03ec"></a> `LinearAttentionChunkwiseDecay.epilog_gmem_copy_and_partition`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sC_for_tma_partition`，`gC_for_tma_partition`。 [lightning_attn_sm100.py 第 2244 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2244)

<a id="args-aaa2de66ff2a61"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgCL`。 [mla_loader_fp8.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L135)

<a id="args-7f779b4eea19c0"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC_rope`，`tSgKR`。 [mla_loader_fp8.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L142)

<a id="args-c6603858dd28a6"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ, 0, 3)`，`cute.group_modes(tSgQL, 0, 3)`。 [mla_loader_fp8.py 第 121 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L121)

<a id="args-6b587e3af9b178"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_q_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(qk_params.sQ_rope, 0, 3)`，`cute.group_modes(tSgQR, 0, 3)`。 [mla_loader_fp8.py 第 128 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L128)

<a id="args-42c2b5ff5755ba"></a> `MLAFP8LoaderVRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `v_params.tma_atom_c_latent_transpose`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`v_params.sVC`，`tOgCLT`。 [mla_loader_fp8.py 第 363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L363)

<a id="args-d3dc899cc4cb9d"></a> `MLALoaderRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_latent`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgCL`。 [mla_loader.py 第 300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L300)

<a id="args-4de70ad114c9b8"></a> `MLALoaderRole._setup_tma_partitions`：TMA 或 CTA 坐标为 `qk_params.tma_atom_c_rope`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`qk_params.sKC`，`tSgKR`。 [mla_loader.py 第 308 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L308)

[返回cpasync.tma_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
