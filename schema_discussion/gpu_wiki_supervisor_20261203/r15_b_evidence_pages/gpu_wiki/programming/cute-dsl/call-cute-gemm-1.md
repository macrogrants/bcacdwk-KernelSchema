# cute.gemm · 调用时的参数与作用域（1）

按所选 MMA atom 对分片的 A/B/C 执行乘加。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e46eff33e6ae10"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tiled_mma`，`accumulators`，`tCrA[None, None, k_block_idx]`，`tCrB[None, None, k_block_idx]`，`accumulators`。 [dense_gemm_bf16_fp4_blackwell.py 第 760 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L760)

<a id="args-cf302b743b5494"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`KQ_tiled_mma`，`tSTtST`，`tSTrK[None, None, k_block, 0]`，`tSTrQ[None, None, k_block, q_handle.index]`，`tSTtST`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2141 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2141)

<a id="args-2ee8a0041fb725"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`PdO_tiled_mma`，`tdVtdV`，`tdVrP[None, None, k_block, 0]`，`tdVrdOT[None, None, k_block, dot_handle.index]`，`tdVtdV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2180 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2180)

<a id="args-b3c71c3e0e8cbf"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`VdO_tiled_mma`，`tdPTtdPT`，`tdPTrV[None, None, k_block, 0]`，`tdPTrdO[None, None, k_block, do_handle.index]`，`tdPTtdPT`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2161)

<a id="args-2e51c93a6c80a3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`dSQ_tiled_mma`，`tdKtdK`，`tdKrdST[None, None, k_block, ds_handle.index]`，`tdKrQT[None, None, k_block, qt_handle.index]`，`tdKtdK`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2219 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2219)

<a id="args-d9553fbcb20d35"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`dov_tiled_mma`，`tdPtdP_slice`，`tdPrdO_slice[kphase_coord]`，`tdPrV_trans_slice[kphase_coord]`，`tdPtdP_slice`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1315 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1315)

<a id="args-a23bbe45fcdad1"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`dsk_tiled_mma`，`tdQtdQ_slice`，`tdQrdS_slice[kphase_coord]`，`tdQrKT_slice[kphase_coord]`，`tdQtdQ_slice`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1414 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1414)

<a id="args-0545012ceac64f"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`qk_tiled_mma`，`tStS_slice`，`tSrQ_slice[kphase_coord]`，`tSrK_trans_slice[kphase_coord]`，`tStS_slice`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1271 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1271)

<a id="args-0601895f3f690f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`pv_tiled_mma`，`tOtO_slice`，`tOrP_slice[kphase_coord]`，`tOrV_slice[kphase_coord]`，`tOtO_slice`。 [sm100_hd256_2cta_fmha_forward.py 第 1154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1154)

<a id="args-0c4400d676c7c4"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`qk_tiled_mma`，`tStS_slice`，`tSrQ_slice[kphase_coord]`，`tSrK_trans_slice[kphase_coord]`，`tStS_slice`。 [sm100_hd256_2cta_fmha_forward.py 第 1099 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1099)

<a id="args-35630128245729"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_pv`：`tiled_mma_pv`，`tOtO`，`pv_params.tOrP[None, None, k_block, (p_stage, p_mma_consumer_state.index)]`，`pv_params.tOrVC[None, None, k_block, vc_stage]`，`tOtO`。 [mla_decode_fp16.py 第 2305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2305)

<a id="args-2b0420496d41b9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk`：`tiled_mma_qk`，`tStS`，`qk_params.tSrQ[None, None, k_block, q_stage]`，`qk_params.tSrKC[None, None, k_block, kc_stage]`，`tStS`。 [mla_decode_fp16.py 第 2226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2226)

<a id="args-f31cd4c9dd81d4"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma_qk`：`tiled_mma_qk`，`tStS`，`qk_params.tSrQ_rope[None, None, k_block, q_stage]`，`qk_params.tSrKC[None, None, k_block, kc_stage]`，`tStS`。 [mla_decode_fp16.py 第 2240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2240)

<a id="args-be66ec2bdc8e76"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv`：`tiled_mma_pv`，`tOtO`，`pv_params.tOrP[None, None, k_block, (p_stage, p_mma_consumer_state.index)]`，`pv_params.tOrVC[None, None, k_block, ((acc_stage, p_stage), vc_stage)]`，`tOtO`。 [mla_decode_fp8.py 第 2439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2439)

<a id="args-89c0533cf65da3"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk`：`tiled_mma_qk`，`tStS`，`qk_params.tSrQ[None, None, k_block, (q_stage, 0)]`，`qk_params.tSrKC[None, None, k_block, (q_stage, kc_stage)]`，`tStS`。 [mla_decode_fp8.py 第 2356 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2356)

<a id="args-168a4ffbc15194"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_qk`：`tiled_mma_qk`，`tStS`，`qk_params.tSrQ_rope[None, None, k_block, q_stage]`，`qk_params.tSrKC_rope[None, None, k_block, kc_stage]`，`tStS`。 [mla_decode_fp8.py 第 2370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2370)

<a id="args-9849a9530b273f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kblock_coord]`，`tCrB[kblock_coord]`，`tCtAcc`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2321)

<a id="args-ab73631716f67f"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tiled_mma`，`tSMrState`，`tSMrS_h`，`tSMrM_h`，`tSMrState`。 [delta_rule_cp_sm90.py 第 1981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1981)

<a id="args-a52a893a5614b7"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tiled_mma`，`tSMrState`，`tSMrS_h`，`tSMrM_l`，`tSMrState`。 [delta_rule_cp_sm90.py 第 1986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1986)

<a id="args-fbec7ffc52413a"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tiled_mma`，`tSMrState`，`tSMrS_l`，`tSMrM_h`，`tSMrState`。 [delta_rule_cp_sm90.py 第 1993 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1993)

<a id="args-093d50a6b0f9d9"></a> `ChunkDeltaRuleFwdH.kernel`：`kv_tiled_mma`，`tCtAccKV[None, None, None, 0]`，`tCrVnew[None, None, kp, vnew_h.index]`，`tCrKt[None, None, kp, kt_h.index]`，`tCtAccKV[None, None, None, 0]`。 [chunk_delta_h_sm100.py 第 1143 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1143)

<a id="args-b50ccb9030c402"></a> `ChunkDeltaRuleFwdH.kernel`：`wh_tiled_mma`，`tCtAccWH[None, None, None, wh_h.index]`，`tCrState[None, None, kp, state_h.index]`，`tCrW[None, None, kp, w_h.index]`，`tCtAccWH[None, None, None, wh_h.index]`。 [chunk_delta_h_sm100.py 第 1124 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1124)

<a id="args-a95828bf60cec3"></a> `ChunkDeltaRulePreScanFused.kernel`：`kv_tiled_mma`，`tCtAccKV[None, None, None, 0]`，`tCrVnew[None, None, kp, vnew_h.index]`，`tCrKt[None, None, kp, kt_h.index]`，`tCtAccKV[None, None, None, 0]`。 [pre_scan.py 第 766 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L766)

<a id="args-e1fb742bf6b639"></a> `ChunkDeltaRulePreScanFused.kernel`：`wh_tiled_mma`，`tCtAccWH[None, None, None, wh_h.index]`，`tCrState[None, None, kp, state_h.index]`，`tCrW[None, None, kp, w_h.index]`，`tCtAccWH[None, None, None, wh_h.index]`。 [pre_scan.py 第 749 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L749)

<a id="args-e0c47b5b2061f5"></a> `ChunkGlaFwdO.kernel`：`av_tiled_mma`，`tCtAcc_av[None, None, None, 0]`，`tCrAM_tmem[None, None, kp, 0]`，`tCrV_B[None, None, kp, v_h.index]`，`tCtAcc_av[None, None, None, 0]`。 [fwd_o_sm100.py 第 1122 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1122)

<a id="args-f70f6a6f7e6dfc"></a> `ChunkGlaFwdO.kernel`：`qh_tiled_mma`，`tCtAcc_qh[None, None, None, 0]`，`tCrQG_tmem[None, None, kp, 0]`，`tCrH_B[None, None, kp, h_h.index]`，`tCtAcc_qh[None, None, None, 0]`。 [fwd_o_sm100.py 第 1099 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1099)

<a id="args-38fca8053917d8"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`tiled_mma`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [collective_inverse_hmma.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L238)

<a id="args-c77c5396d95a27"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [collective_inverse_hmma.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L247)

<a id="args-2e1b63727adf0d"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tiled_mma1`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [collective_inverse_hmma.py 第 338 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L338)

<a id="args-8eafa85bdd9f79"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`tiled_mma2`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [collective_inverse_hmma.py 第 347 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L347)

<a id="args-c028ceaf180ebe"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`tiled_mma`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [collective_inverse_hmma.py 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L158)

<a id="args-907c9707939e72"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [collective_inverse_hmma.py 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L167)

<a id="args-082380d05ffc04"></a> `DenseGemmKernel.kernel`：`mma_atom`，`accumulators[None, _mt, _nt]`，`tCrA[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`accumulators[None, _mt, _nt]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1411)

<a id="args-4774c0cd15340c"></a> `DenseGemmKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kblk_crd]`，`tCrB[kblk_crd]`，`tCtAcc`。 [dense_gemm.py 第 782 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L782)

<a id="args-444b6d0dc6e5c5"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`tiled_mma`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [gated_delta_net_chunked.py 第 2823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2823)

<a id="args-de197e112980a4"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [gated_delta_net_chunked.py 第 2832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2832)

<a id="args-83b006bcfb165e"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`tiled_mma`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [gated_delta_net_chunked.py 第 2920 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2920)

<a id="args-f48d91e5be9bb7"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [gated_delta_net_chunked.py 第 2929 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2929)

<a id="args-dbd4f0a482c489"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`tiled_mma`，`tDCrDC`，`tOrDinv`，`tOrC`，`tDCrDC`。 [gated_delta_net_chunked.py 第 2730 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2730)

<a id="args-d2442aab20f3bc"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAinv`，`tOrO`。 [gated_delta_net_chunked.py 第 2739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2739)

<a id="args-65f29faae155d1"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`cur_tiled_mma_qkv`，`tCtShared[None, None, None, nv_handle.index]`，`tCrV_A[None, None, kphase_idx, vks_handle.index]`，`tCrAinv_B[None, None, kphase_idx, ainv_handle.index]`，`tCtShared[None, None, None, nv_handle.index]`。 [gated_delta_net_chunked.py 第 2173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2173)

<a id="args-490757e173323d"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_kv`，`tCtState[None, None, None, kv_acc_handle.index]`，`tCrDecayV_A[None, None, kphase_idx, dv_handle.index]`，`tCrKt_B[None, None, kphase_idx, k_handle.index]`，`tCtState[None, None, None, kv_acc_handle.index]`。 [gated_delta_net_chunked.py 第 2219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2219)

<a id="args-da3bc8efdd49a8"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_qk`，`tCtShared[None, None, None, kk_handle.index]`，`tCrK_A[None, None, kphase_idx, k_handle.index]`，`tCrK_B[None, None, kphase_idx, k_handle.index]`，`tCtShared[None, None, None, kk_handle.index]`。 [gated_delta_net_chunked.py 第 2097 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2097)

<a id="args-5cd94bbb204805"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_qk`，`tCtShared[None, None, None, qk_handle.index]`，`tCrQ_A[None, None, kphase_idx, q_handle.index]`，`tCrK_B[None, None, kphase_idx, k_handle.index]`，`tCtShared[None, None, None, qk_handle.index]`。 [gated_delta_net_chunked.py 第 2115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2115)

<a id="args-0f5b2096948228"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_qkv`，`tCtQState[None, None, None, q_state_acc_handle.index]`，`tCrQkv_A[None, None, kphase_idx, qkv_nv_handle.index]`，`tCrNv_B[None, None, kphase_idx, qkv_qk_handle.index]`，`tCtQState[None, None, None, q_state_acc_handle.index]`。 [gated_delta_net_chunked.py 第 2196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2196)

<a id="args-52a35dc2f62ea6"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_qs`，`tCtQState[None, None, None, q_state_acc_handle.index]`，`tCrS_A[None, None, kphase_idx, s_handle.index]`，`tCrQ_B_qs[None, None, kphase_idx, q_handle.index]`，`tCtQState[None, None, None, q_state_acc_handle.index]`。 [gated_delta_net_chunked.py 第 2150 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2150)

<a id="args-2f487b0fae07d5"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tiled_mma_qs`，`tCtShared[None, None, None, ks_handle.index]`，`tCrS_A[None, None, kphase_idx, s_handle.index]`，`tCrK_B_qs[None, None, kphase_idx, k_handle.index]`，`tCtShared[None, None, None, ks_handle.index]`。 [gated_delta_net_chunked.py 第 2136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2136)

<a id="args-6567e8a711300e"></a> `GemmSm100.mma`：`tiled_mma`，`acc`，`tCrA[k_blk_coord]`，`tCrB[k_blk_coord]`，`acc`。 [gemm_sm100.py 第 1931 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1931)

<a id="args-9280a5c532106d"></a> `GemmSm120.mma`：`tiled_mma`，`acc`，`tCrA[None, None, k]`，`tCrB[None, None, k]`，`acc`。 [gemm_sm120.py 第 623 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L623)

<a id="args-4fcae8ab813685"></a> `GroupedQueryAttentionDecode.decode`：`tiled_mma_kq`，`tCtS[mma_dice + (sm, s_handle.index)]`，`tAsK_desc[None, None, mma_k, k_handle.index]`，`tBsQ_desc[None, None, mma_k, dk]`，`tCtS[mma_dice + (sm, s_handle.index)]`。 [gqa_decode.py 第 1077 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1077)

<a id="args-1d747ca764f3f5"></a> `GroupedQueryAttentionDecode.decode`：`tiled_mma_vp`，`tCtO[mma_dice + (dm, o_handle.index)]`，`tAsV_desc[None, None, mma_k, v_handle.index]`，`tBsP_desc[None, None, mma_k, sk, p_handle.index]`，`tCtO[mma_dice + (dm, o_handle.index)]`。 [gqa_decode.py 第 1141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1141)

<a id="args-b36def7361a79f"></a> `GroupedQueryAttentionDecodePaged.decode`：`tiled_mma_kq`，`tCtS[mma_dice + (sm, s_handle.index)]`，`tAsK_desc[None, None, mma_k, k_handle.index]`，`tBsQ_desc[None, None, mma_k, dk]`，`tCtS[mma_dice + (sm, s_handle.index)]`。 [gqa_decode_paged.py 第 1243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1243)

<a id="args-74fc8d3c80d62d"></a> `GroupedQueryAttentionDecodePaged.decode`：`tiled_mma_vp`，`tCtO[mma_dice + (dm, o_handle.index)]`，`tAsV_desc[None, None, mma_k, v_handle.index]`，`tBsP_desc[None, None, mma_k, sk, p_handle.index]`，`tCtO[mma_dice + (dm, o_handle.index)]`。 [gqa_decode_paged.py 第 1334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1334)

<a id="args-c02c8cc36a0c16"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`tiled_mma`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [kda_fully_fused_sm100_wip.py 第 5206 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5206)

<a id="args-a0fc4d62a7fdd4"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAInv`，`tOrO`。 [kda_fully_fused_sm100_wip.py 第 5216 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5216)

<a id="args-78bd95fae052d1"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`tiled_mma1`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [kda_fully_fused_sm100_wip.py 第 5343 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5343)

<a id="args-ba42f1487557b2"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`tiled_mma2`，`tOrO`，`tOrDC`，`tOrAInv`，`tOrO`。 [kda_fully_fused_sm100_wip.py 第 5354 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5354)

<a id="args-3958e3be6e4257"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`tiled_mma`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [kda_fully_fused_sm100_wip.py 第 5084 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5084)

<a id="args-13cf31d86f5794"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`tiled_mma`，`tOrO_cv`，`tOrDC`，`tOrAInv`，`tOrO_cv`。 [kda_fully_fused_sm100_wip.py 第 5094 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5094)

<a id="args-098e11db359592"></a> `KDAChunkwise.exec_mma`：`tiled_mma`，`tCtAcc[None, None, None, acc_stage_idx]`，`tCrA[None, None, kphase_idx, a_stage_idx]`，`tCrB[None, None, kphase_idx, b_stage_idx]`，`tCtAcc[None, None, None, acc_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 5489 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5489)

<a id="args-63d6a87c278b0e"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_0_0`，`tQKrK_0_j`，`tQKrKt_0_j`，`tKKrKK_0_0`。 [kda_fully_fused_sm100_wip.py 第 3535 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3535)

<a id="args-369d484de7400f"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_1_0`，`tQKrK_1_j`，`tQKrKt_0_j`，`tKKrKK_1_0`。 [kda_fully_fused_sm100_wip.py 第 3786 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3786)

<a id="args-2562ed25bd65b9"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_1_1`，`tQKrK_1_j`，`tQKrKt_1_j`，`tKKrKK_1_1`。 [kda_fully_fused_sm100_wip.py 第 3803 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3803)

<a id="args-b786e4e6a6348b"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_2_0`，`tQKrK_2_j`，`tQKrKt_0_j`，`tKKrKK_2_0`。 [kda_fully_fused_sm100_wip.py 第 3897 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3897)

<a id="args-e3711db10aafd8"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_2_1`，`tQKrK_2_j`，`tQKrKt_1_j`，`tKKrKK_2_1`。 [kda_fully_fused_sm100_wip.py 第 3914 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3914)

[返回cute.gemm 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
