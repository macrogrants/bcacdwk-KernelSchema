# cpasync.make_tiled_tma_atom · 调用时的参数与作用域（1）

按 global、shared、tile 和多播条件构造描述符与 TMA atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b604c6facc325a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`tma_store_op`，`dK`，`cute.select(sdK_epi_layout, mode=[0, 1])`，`epi_tile_dKV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 619 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L619)

<a id="args-0c21d9702d873e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`tma_store_op`，`dV`，`cute.select(sdV_epi_layout, mode=[0, 1])`，`epi_tile_dKV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 625 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L625)

<a id="args-ebf8c50e43c152"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.__call__`：`tma_store_op`，`dq`，`cute.select(sdQ_epi_layout, mode=[0, 1])`，`epi_tile_dQ`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 489 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L489)

<a id="args-e34476d5ef596e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`c`，`epi_smem_layout`，`self.epi_tile`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L919)

<a id="args-d0ae115245ef5c"></a> `CPDeltaRuleFixupSm90.__call__`：`tma_load_op`，`g_local_state_t`，`state_tma_layout`，`(self.rows_per_cta, self.D)`。 [delta_rule_cp_sm90.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2039)

<a id="args-087194bfae481b"></a> `CPDeltaRuleFixupSm90.__call__`：`tma_load_op`，`g_transfer_t`，`transfer_tma_layout`，`(self.D, self.D)`。 [delta_rule_cp_sm90.py 第 2033 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2033)

<a id="args-5dee0ea26e2933"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`tma_load_op`，`g_k`，`k_tma_layout_ds`，`(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 1221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1221)

<a id="args-e9feb5689b79e4"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`tma_load_op`，`g_t`，`t_tma_layout`，`(self.BLK, self.BLK)`。 [delta_rule_cp_sm90.py 第 1227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1227)

<a id="args-4c0c04a7d43233"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`tma_load_op`，`g_v`，`v_tma_layout_ds`，`(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 1224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1224)

<a id="args-d1bc003fa94a13"></a> `CPDeltaRulePrefillSm90.__call__`：`tma_load_op`，`g_k`，`k_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_cp_sm90.py 第 3097 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3097)

<a id="args-3695dae7e852fd"></a> `CPDeltaRulePrefillSm90.__call__`：`tma_load_op`，`g_q`，`q_smem_layout`，`(self.BLK_Q, self.D)`。 [delta_rule_cp_sm90.py 第 3094 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3094)

<a id="args-2a3103ee971d16"></a> `CPDeltaRulePrefillSm90.__call__`：`tma_load_op`，`g_t`，`t_smem_layout`，`(self.BLK_KV, self.BLK_KV)`。 [delta_rule_cp_sm90.py 第 3103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3103)

<a id="args-4b8586a2c2caac"></a> `CPDeltaRulePrefillSm90.__call__`：`tma_load_op`，`g_v`，`v_smem_layout`，`(self.D, self.BLK_KV)`。 [delta_rule_cp_sm90.py 第 3100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3100)

<a id="args-a98fd678308cd6"></a> `CPDeltaRulePrefillSm90.__call__`：`tma_store_op`，`g_o`，`o_smem_layout`，`(self.D, self.BLK_Q)`。 [delta_rule_cp_sm90.py 第 3108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3108)

<a id="args-5fb730ec097248"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：`tma_load_op`，`g_k_tma`，`k_storage_layout_ds`，`(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L231)

<a id="args-7875db58bc2856"></a> `ChunkGlaFwdO.__call__`：`tma_load_op`，`A`，`a_epi_smem`，`(self.BT, self.BT)`。 [fwd_o_sm100.py 第 474 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L474)

<a id="args-c7d5b4e467e035"></a> `ChunkGlaFwdO.__call__`：`tma_load_op`，`g`，`g_epi_smem`，`(self.BT, self.BK)`。 [fwd_o_sm100.py 第 467 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L467)

<a id="args-50e2444a17c7b7"></a> `ChunkGlaFwdO.__call__`：`tma_load_op`，`q`，`q_epi_smem`，`(self.BT, self.BK)`。 [fwd_o_sm100.py 第 460 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L460)

<a id="args-f365bb6446f62e"></a> `ChunkGlaFwdO.__call__`：`tma_store_op`，`o`，`o_epi_smem`，`(self.BT, self.BV)`。 [fwd_o_sm100.py 第 505 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L505)

<a id="args-9381c45dd4b45c"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`tma_load_op`，`g`，`g_epi_smem_no_stage`，`(self.BT, self.BK)`。 [chunk_wy_dqkg_sm100.py 第 882 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L882)

<a id="args-7f06a0aa20cdd1"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`tma_load_op`，`k`，`k_epi_smem_no_stage`，`(self.BT, self.BK)`。 [chunk_wy_dqkg_sm100.py 第 890 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L890)

<a id="args-0e052122c50247"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`tma_load_op`，`q`，`q_epi_smem_no_stage`，`(self.BT, self.BK)`。 [chunk_wy_dqkg_sm100.py 第 898 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L898)

<a id="args-e3413ec7cbe999"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`tma_store_op`，`dg`，`dg_epi_smem_no_stage`，`(self.BT, self.BK)`。 [chunk_wy_dqkg_sm100.py 第 906 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L906)

<a id="args-61d8a7a31f515b"></a> `DenseGemmKernel.__call__`：`cpasync.CopyBulkTensorTileS2GOp()`，`c`，`epi_smem_layout`，`self.epi_tile`。 [dense_gemm.py 第 422 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L422)

<a id="args-b0ab004cfd8668"></a> `DenseGemmKernel._make_tma_atoms_and_tensors`：`op`，`tensor`，`smem_layout`，`smem_tile`，`num_multicast=mcast_dim`，`internal_type=internal_type`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2350)

<a id="args-8bda14f8673cbf"></a> `DenseGemmKernel._make_tma_store_atoms_and_tensors`：`cpasync.CopyBulkTensorTileS2GOp()`，`tensor_c`，`epi_smem_layout`，`epi_tile`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2328 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2328)

<a id="args-de0fbcdd518d73"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sK_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 380 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L380)

<a id="args-5012f4f8bfd5cb"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 366 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L366)

<a id="args-7d7c63d3567100"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sK_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 387 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L387)

<a id="args-f7025bd506e13d"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 373 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L373)

<a id="args-5b977a0f2bd6fb"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_s2g`，`mdK_tma`，`sB_epi_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 405 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L405)

<a id="args-e8794620e37a1c"></a> `FFPAAttnBwdDKDVSm90SplitD.__call__`：`gmem_tiled_copy_s2g`，`mdV_tma`，`sB_epi_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d512_sm90.py 第 411 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L411)

<a id="args-dde98f48cd3368"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sK_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 512 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L512)

<a id="args-748492275f6aeb"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sK_tail_layout_sel`，`(self.tile_n, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 518 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L518)

<a id="args-e42a5c8a26383b"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 484 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L484)

<a id="args-db16d419307d49"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_tail_layout_sel`，`(self.tile_m, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 490 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L490)

<a id="args-cd9e141384148e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sK_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 525 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L525)

<a id="args-b5bd438275c421"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sK_tail_layout_sel`，`(self.tile_n, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 531 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L531)

<a id="args-3fe8b25242891b"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 499 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L499)

<a id="args-610862f423cf8a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_tail_layout_sel`，`(self.tile_m, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 505 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L505)

<a id="args-80d0f348dcf0e9"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_s2g`，`mdK_tma`，`sB_epi_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 549 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L549)

<a id="args-050567379504a7"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_s2g`，`mdK_tma`，`self.sB_epi_tail_layout`，`(self.tile_n, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 555 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L555)

<a id="args-feb06b0b4b3da5"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_s2g`，`mdV_tma`，`sB_epi_sel`，`(self.tile_n, self.d_chunk)`。 [_dkdv_d384_sm90.py 第 561 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L561)

<a id="args-ecab226f122a8f"></a> `FFPAAttnBwdDKDVSm90SplitDD384.__call__`：`gmem_tiled_copy_s2g`，`mdV_tma`，`self.sB_epi_tail_layout`，`(self.tile_n, self.d_chunk_tail)`。 [_dkdv_d384_sm90.py 第 567 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L567)

<a id="args-58b83b4367b2e4"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sB_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dq_d512_sm90.py 第 393 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L393)

<a id="args-f71f9a63028cca"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sKt_half_layout_sel`，`(self.tile_n, self.dQ_n_half)`。 [_dq_d512_sm90.py 第 409 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L409)

<a id="args-c38394a1b0f28e"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dq_d512_sm90.py 第 379 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L379)

<a id="args-36ac164df23fd6"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sB_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dq_d512_sm90.py 第 400 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L400)

<a id="args-8906df81b330e1"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dq_d512_sm90.py 第 386 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L386)

<a id="args-e9334aa7ebddb0"></a> `FFPAAttnBwdDQSm90SplitD.__call__`：`gmem_tiled_copy_s2g`，`mdQ_tma`，`sEpi_half_layout_sel`，`(self.tile_m, self.dQ_n_half)`。 [_dq_d512_sm90.py 第 423 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L423)

<a id="args-063599405d479d"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sB_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dq_d384_sm90.py 第 457 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L457)

<a id="args-ab7b7468c5e1db"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sB_tail_layout_sel`，`(self.tile_n, self.d_chunk_tail)`。 [_dq_d384_sm90.py 第 463 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L463)

<a id="args-d981f15c967897"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mK`，`sKt_half_layout_sel`，`(self.tile_n, self.dQ_n_half)`。 [_dq_d384_sm90.py 第 484 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L484)

<a id="args-b73c3a6ca60dcd"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dq_d384_sm90.py 第 431 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L431)

<a id="args-807b86e2b022cf"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mQ`，`sA_tail_layout_sel`，`(self.tile_m, self.d_chunk_tail)`。 [_dq_d384_sm90.py 第 437 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L437)

<a id="args-30bce8ace1869d"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sB_layout_sel`，`(self.tile_n, self.d_chunk)`。 [_dq_d384_sm90.py 第 470 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L470)

<a id="args-c9d757476e47a6"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mV`，`sB_tail_layout_sel`，`(self.tile_n, self.d_chunk_tail)`。 [_dq_d384_sm90.py 第 476 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L476)

<a id="args-f9c2c1295946e6"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_layout_sel`，`(self.tile_m, self.d_chunk)`。 [_dq_d384_sm90.py 第 444 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L444)

<a id="args-9634448f313337"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_g2s`，`mdO`，`sA_tail_layout_sel`，`(self.tile_m, self.d_chunk_tail)`。 [_dq_d384_sm90.py 第 450 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L450)

<a id="args-c6a7bdda78c232"></a> `FFPAAttnBwdDQSm90SplitDD384.__call__`：`gmem_tiled_copy_s2g`，`mdQ_tma`，`sEpi_half_layout_sel`，`(self.tile_m, self.dQ_n_half)`。 [_dq_d384_sm90.py 第 498 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L498)

<a id="args-43a289a5658507"></a> `FFPAAttnFwdSm90SplitD.__call__`：`gmem_tiled_copy_KV`，`mK`，`cute.select(self.sK_layout, mode=[0, 1])`，`(self.tile_n, qk_box_d)`，`1`。 [_fwd_d512_sm90.py 第 456 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L456)

<a id="args-af7a6e32061af0"></a> `FFPAAttnFwdSm90SplitD.__call__`：`gmem_tiled_copy_KV`，`mV`，`cute.select(self.sV_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdimv)`，`1`。 [_fwd_d512_sm90.py 第 464 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L464)

<a id="args-b45155c78a8d3a"></a> `FlashAttentionBackwardSm100.__call__`：`tma_copy_op_dKV`，`mdK`，`cute.select(self.sdK_layout, mode=[0, 1])`，`self.sdK_epi_tile`，`1`。 [flash_bwd_sm100.py 第 564 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L564)

<a id="args-9e07fd48f67009"></a> `FlashAttentionBackwardSm100.__call__`：`tma_copy_op_dKV`，`mdV`，`cute.select(self.sdV_layout, mode=[0, 1])`，`self.sdV_epi_tile`，`1`。 [flash_bwd_sm100.py 第 571 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L571)

<a id="args-94759ff1341c1f"></a> `FlashAttentionBackwardSm90.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`mK`，`cute.select(self.sK_layout, mode=[0, 1])`，`(self.tile_n, self.tile_hdim)`。 [flash_bwd_sm90.py 第 468 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L468)

[返回cpasync.make_tiled_tma_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
