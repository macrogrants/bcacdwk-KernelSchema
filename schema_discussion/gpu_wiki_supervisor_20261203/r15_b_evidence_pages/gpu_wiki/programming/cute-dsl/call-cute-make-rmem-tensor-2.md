# cute.make_rmem_tensor · 调用时的参数与作用域（2）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a2cc02d39f7b06"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_sKV.shape`，`self.acc_dtype`。 [chunk_delta_h_sm100.py 第 1205 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1205)

<a id="args-64b5d7d232ff2b"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_sWH.shape`，`self.acc_dtype`。 [chunk_delta_h_sm100.py 第 1360 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1360)

<a id="args-900a18b18468d8"></a> `ChunkDeltaRuleMerge.kernel`：`cute.make_layout((M_TILES, 4))`，`cutlass.Int32`。 [merge.py 第 351 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L351)

<a id="args-bf50260f30687d"></a> `ChunkDeltaRuleMerge.kernel`：`cute.make_layout((M_TILES, N_TILES, 4))`，`cutlass.Float32`。 [merge.py 第 334 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L334)

<a id="args-1f5bb4c3ccaf92"></a> `ChunkDeltaRuleMerge.kernel`：`cute.make_layout((N_TILES, 2))`，`cutlass.Int32`。 [merge.py 第 355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L355)

<a id="args-54c8e32de14d9d"></a> `ChunkDeltaRulePreScanFused.kernel`：`r2t_state_shape`，`self.io_dtype`。 [pre_scan.py 第 864 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L864)

<a id="args-491069e7ad3df9"></a> `ChunkDeltaRulePreScanFused.kernel`：`r2t_vnew_shape`，`self.io_dtype`。 [pre_scan.py 第 909 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L909)

<a id="args-9ebfe8c4a30625"></a> `ChunkDeltaRulePreScanFused.kernel`：`tTR_sKV.shape`，`self.acc_dtype`。 [pre_scan.py 第 799 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L799)

<a id="args-cebf55c190549b"></a> `ChunkDeltaRulePreScanFused.kernel`：`tTR_sWH.shape`，`self.acc_dtype`。 [pre_scan.py 第 876 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L876)

<a id="args-93269995d9d2c5"></a> `ChunkGlaFwdO.kernel`：`r2t_am_shape`，`self.io_dtype`。 [fwd_o_sm100.py 第 1195 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1195)

<a id="args-ba217a844643bb"></a> `ChunkGlaFwdO.kernel`：`r2t_qg_shape`，`self.io_dtype`。 [fwd_o_sm100.py 第 1181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1181)

<a id="args-c3841d469cf1d3"></a> `ChunkGlaFwdO.kernel`：`tTR_rQG_fp32.shape`，`self.acc_dtype`。 [fwd_o_sm100.py 第 1184 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1184)

<a id="args-3806f87382cbf2"></a> `ChunkGlaFwdO.kernel`：`tTR_rQG_fp32.shape`，`self.io_dtype`。 [fwd_o_sm100.py 第 1315 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1315)

<a id="args-04bf3b116133f0"></a> `ChunkGlaFwdO.kernel`：`thr_t2r_acc.partition_D(fake_sQG).shape`，`self.acc_dtype`。 [fwd_o_sm100.py 第 1180 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1180)

<a id="args-094910b0f43329"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(8,)`，`Float32`。 [chunk_wy_dqkg_sm100.py 第 1726 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1726)

<a id="args-b7ce72e05ca03b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(8,)`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 2441 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2441)

<a id="args-f101dd9c708e74"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bk_num_cols_per_wg,)`，`BFloat16`。 [chunk_wy_dqkg_sm100.py 第 1866 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1866)

<a id="args-fa247cf733b6f6"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bk_num_cols_per_wg,)`，`Float32`。 [chunk_wy_dqkg_sm100.py 第 1836 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1836)

<a id="args-85714939e27264"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bk_num_cols_per_wg,)`，`self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 2031 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2031)

<a id="args-c96ff0422f9bc6"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bt_num_cols_per_wg,)`，`BFloat16`。 [chunk_wy_dqkg_sm100.py 第 2093 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2093)

<a id="args-23a160333709cc"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bt_num_cols_per_wg,)`，`Float32`。 [chunk_wy_dqkg_sm100.py 第 2163 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2163)

<a id="args-d0081eca412c77"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bv_num_cols_per_wg,)`，`Float32`。 [chunk_wy_dqkg_sm100.py 第 1766 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1766)

<a id="args-8eda63bbc23795"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(bv_num_cols_per_wg,)`，`self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1748 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1748)

<a id="args-6f8d1ad1732ac0"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BK // 4,)`，`BFloat16`。 [chunk_wy_dqkg_sm100.py 第 1908 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1908)

<a id="args-1c771d993c3822"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BK // 4,)`，`Float32`。 [chunk_wy_dqkg_sm100.py 第 1901 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1901)

<a id="args-5653c8315b0f07"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BK // 4,)`，`self.g_dtype`。 [chunk_wy_dqkg_sm100.py 第 1809 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1809)

<a id="args-63204d7beb8b3b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BK // 4,)`，`self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1886 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1886)

<a id="args-9056e896b758b1"></a> `ColVecLoad.begin`：`1`，`Boolean`。 [epi_ops.py 第 442 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L442)

<a id="args-adfcd46ce2ff9b"></a> `ColVecLoad.begin`：`tDsV_sub.layout`，`gemm.acc_dtype`。 [epi_ops.py 第 455 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L455)

<a id="args-6539dfbf2fd764"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`thr_mma.partition_shape_C((16, 16))`，`cutlass.Float32`。 [collective_inverse_hmma.py 第 197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L197)

<a id="args-8ea01fda6aa584"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`thr_mma1.partition_shape_C((16, 16))`，`cutlass.Float32`。 [collective_inverse_hmma.py 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L292)

<a id="args-af7285360b66b4"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`thr_mma2.partition_shape_C((16, 32))`，`cutlass.Float32`。 [collective_inverse_hmma.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L295)

<a id="args-ad8247973d90f5"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`thr_mma.partition_shape_C((16, 8))`，`cutlass.Float32`。 [collective_inverse_hmma.py 第 115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L115)

<a id="args-2624298e6d1e3d"></a> `CollectiveInverse.compute_diagonal_inverse_NxN`：`N`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 38 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L38)

<a id="args-58047965901148"></a> `CollectiveInverse.compute_diagonal_inverse_NxN`：`N`，`cutlass.Float32`。 [collective_inverse_hmma.py 第 42 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L42)

<a id="args-411858be20514d"></a> `CorrectionRole.epilog`：`tTMEM_LOADoO[None, 0, 0, i].shape`，`self.pv_acc_dtype`。 [correction.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L237)

<a id="args-e9c64a7525b455"></a> `CorrectionRole.epilog`：`tTMrO.shape`，`self.o_dtype`。 [correction.py 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L260)

<a id="args-93b9e8cfd49bc5"></a> `CorrectionRole.rescale`：`(tTMEM_LOADcO.shape, 128 // corr_tile_size)`，`self.pv_acc_dtype`。 [correction.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L135)

<a id="args-fc85a8234c3fc7"></a> `CorrectionRole.run`：`tTMEM_LOAD_VECcS.shape`，`self.qk_acc_dtype`。 [correction.py 第 375 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L375)

<a id="args-1e6945f059e54b"></a> `CpasyncGatherKVManager.compute_X_ptr`：`(entries_per_thread,)`，`cutlass.Int32`。 [topk_gather_kv.py 第 203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L203)

<a id="args-883b94bce0872a"></a> `CpasyncGatherKVManager.compute_X_ptr`：`(entries_per_thread,)`，`cutlass.Int64`。 [topk_gather_kv.py 第 202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L202)

<a id="args-711b6fa478d126"></a> `CpasyncGatherKVManager.create`：`(topk_indices_per_thread,)`，`Int32`。 [topk_gather_kv.py 第 104 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L104)

<a id="args-ab89ee2afecb4f"></a> `DenseGemmKernel.epilog_tmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.acc_dtype`。 [dense_gemm.py 第 899 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L899)

<a id="args-d5bb53bf2d729a"></a> `DenseGemmKernel.epilogue`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.c_dtype`。 [dense_gemm.py 第 1091 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1091)

<a id="args-2d10f2a904b823"></a> `DenseGemmKernel.epilogue_tma_store`：`tTR_rAcc.shape`，`self.c_dtype`。 [dense_gemm.py 第 980 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L980)

<a id="args-bb0e7d7e25482a"></a> `DenseGemmKernel.kernel`：`acc_shape`，`self.acc_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1126)

<a id="args-3bedd8a99d68ad"></a> `DenseGemmKernel.kernel`：`tRS_rD_layout.shape`，`self.acc_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1593 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1593)

<a id="args-3aac785ad621ed"></a> `DenseGemmKernel.kernel`：`tRS_rD_layout.shape`，`self.c_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1774 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1774)

<a id="args-f4a1df01f1b14a"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`acc_shape_S`，`Float32`。 [_dkdv_generic_sm80.py 第 428 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L428)

<a id="args-bf4ff32d3c6ab3"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`acc_shape_dK`，`Float32`。 [_dkdv_generic_sm80.py 第 621 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L621)

<a id="args-fdf0ea90f3389e"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg1_one_m_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dkdv_d512_sm90.py 第 1169 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1169)

<a id="args-ae0e201409073f"></a> `FFPAAttnBwdDKDVSm90SplitD._mma_wg2_one_m_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dkdv_d512_sm90.py 第 1460 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1460)

<a id="args-2bce6dd489e7bb"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg1_one_m_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dkdv_d384_sm90.py 第 1591 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1591)

<a id="args-0a8b4e6d63b5b9"></a> `FFPAAttnBwdDKDVSm90SplitDD384._mma_wg2_one_m_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dkdv_d384_sm90.py 第 1964 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1964)

<a id="args-310f267dca3298"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`acc_shape_S`，`Float32`。 [_dq_generic_sm80.py 第 374 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L374)

<a id="args-53b925662fced2"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`acc_shape_dQ`，`Float32`。 [_dq_generic_sm80.py 第 550 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L550)

<a id="args-81e181afacfa46"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg1_one_n_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dq_d512_sm90.py 第 1205 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1205)

<a id="args-75a4d6136904c6"></a> `FFPAAttnBwdDQSm90SplitD._mma_wg2_one_n_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dq_d512_sm90.py 第 1569 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1569)

<a id="args-c36a6cbc9c9535"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg1`：`tiled_mma_dQ.partition_shape_C(shape_mnk_dQ_half[:2])`，`Float32`。 [_dq_d512_sm90.py 第 1045 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1045)

<a id="args-156f11d0a7c4cb"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`tiled_mma_dQ.partition_shape_C(shape_mnk_dQ_half[:2])`，`Float32`。 [_dq_d512_sm90.py 第 1372 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1372)

<a id="args-fa34c606a8f07f"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg1_one_n_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dq_d384_sm90.py 第 1391 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1391)

<a id="args-9c1d229f9710d7"></a> `FFPAAttnBwdDQSm90SplitDD384._mma_wg2_one_n_block`：`tiled_mma_SdP.partition_shape_C(shape_mnk_SdP[:2])`，`Float32`。 [_dq_d384_sm90.py 第 1786 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1786)

<a id="args-aba1dd903f9461"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg1`：`tiled_mma_dQ.partition_shape_C(shape_mnk_dQ_half[:2])`，`Float32`。 [_dq_d384_sm90.py 第 1225 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1225)

<a id="args-c04ffc53e814d5"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`tiled_mma_dQ.partition_shape_C(shape_mnk_dQ_half[:2])`，`Float32`。 [_dq_d384_sm90.py 第 1584 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1584)

<a id="args-da5ac08d3eac5a"></a> `FFPAAttnBwdPreprocess.kernel`：`cute.size(tOrO, mode=[1])`，`Float32`。 [_bwd_preprocess.py 第 318 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L318)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
