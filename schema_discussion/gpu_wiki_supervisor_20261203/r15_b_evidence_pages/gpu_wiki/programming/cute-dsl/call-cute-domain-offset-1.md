# cute.domain_offset · 调用时的参数与作用域（1）

将逻辑访问域平移指定坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e551ffd344ebd3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(blk_coord_k * self.cta_tiler[1], 0)`，`cute.make_identity_tensor((self.cta_tiler[1], self.cta_tiler[2]))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2975 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2975)

<a id="args-356d1df2aa945b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(blk_coord_k * self.tile_shape_K, 0)`，`cute.make_identity_tensor((self.cta_tiler[1], self.cta_tiler[2]))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2918 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2918)

<a id="args-2a2e0c52a61943"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`(blk_coord_k * self.tile_shape_K, 0)`，`cute.make_identity_tensor((self.cta_tiler[1], self.cta_tiler[2]))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2817 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2817)

<a id="args-2d93ca013cbbb2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[0, 2, 3])`，`Q_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1816 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1816)

<a id="args-90ab80b3a2105b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[0, 2, 3])`，`dO_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1818 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1818)

<a id="args-81d18992c6dd79"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[1, 2, 3])`，`K_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1814 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1814)

<a id="args-e71694ea1eee95"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[1, 2, 3])`，`V_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1815 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1815)

<a id="args-6c6343cd2b35c7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[2, 0, 3])`，`QT_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1817 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1817)

<a id="args-2e806e05bfddad"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset, mode=[2, 0, 3])`，`dOT_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1819 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1819)

<a id="args-95724c18f0f820"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset_stats, mode=[0, 3])`，`LSE_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1834 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1834)

<a id="args-e9732eb3ed13e2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cute.select(blk_offset_stats, mode=[0, 3])`，`sum_OdO_in`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1835 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1835)

<a id="args-1c98ec88a447df"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(0, step * self.dov_mma_tiler[1])`，`cdP`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1900 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1900)

<a id="args-10a32a02269116"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(0, step * self.qk_mma_tiler[1])`，`cS`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1897 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1897)

<a id="args-14ae71578ef517"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(mma_block_coord[0] * self.dov_mma_tiler[0], 0)`，`cdP_base`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1889 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1889)

<a id="args-12397f242ac38b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(mma_block_coord[0] * self.qk_mma_tiler[0], 0)`，`cS_base`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1883)

<a id="args-ab90e06ac86900"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`block_offset_dQ`，`mdQ_qdl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1986 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1986)

<a id="args-479b83a685bb2c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset, mode=[0, 2, 3])`，`mQ_qdl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 967 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L967)

<a id="args-83c5a94f7bef84"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset, mode=[0, 2, 3])`，`mdO_qdl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 969 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L969)

<a id="args-54d1c20af5073b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset, mode=[1, 2, 3])`，`mK_kdl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 968 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L968)

<a id="args-7253e3d89b27de"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset, mode=[1, 2, 3])`，`mV_dkl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 972 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L972)

<a id="args-dd23a2020a836a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset, mode=[2, 1, 3])`，`mK_dkl`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 973 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L973)

<a id="args-0a9aca38c6176e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset_stats, mode=[0, 3])`，`mLSE`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 988 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L988)

<a id="args-890ee1bcbef3d3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.select(block_offset_stats, mode=[0, 3])`，`mSum_OdO`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 989 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L989)

<a id="args-151c3706e9fd10"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`(0, step * self.qk_mma_tiler[1])`，`cS`。 [sm100_hd256_2cta_fmha_forward.py 第 1356 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1356)

<a id="args-bb405e3efb540b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`(mma_block_coord[0] * self.qk_mma_tiler[0], 0)`，`cS_base`。 [sm100_hd256_2cta_fmha_forward.py 第 1352 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1352)

<a id="args-4cd5ff7e9b226b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.select(block_offset, mode=[0, 2, 3])`，`mQ_qdl`。 [sm100_hd256_2cta_fmha_forward.py 第 849 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L849)

<a id="args-f7b35f06225ecf"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.select(block_offset, mode=[1, 2, 3])`，`mK_kdl`。 [sm100_hd256_2cta_fmha_forward.py 第 869 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L869)

<a id="args-7512b9f56b5ed3"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.select(block_offset, mode=[2, 1, 3])`，`mV_dkl`。 [sm100_hd256_2cta_fmha_forward.py 第 872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L872)

<a id="args-dc1ae33226317f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.select(block_offset_o, mode=[0, 2, 3])`，`mO_qdl`。 [sm100_hd256_2cta_fmha_forward.py 第 1445 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1445)

<a id="args-f1d0bd93974772"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`(row_offset, 0)`，`tma_tensor[None, None, head_idx, chunk_idx]`。 [delta_rule_cp_sm90.py 第 1827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1827)

<a id="args-67e917baaecdeb"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`(0, tok_offset + block_tok)`，`tma_tensor[None, None, head_idx]`。 [delta_rule_cp_sm90.py 第 698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L698)

<a id="args-a766d7646f3f35"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`(0, tok_offset)`，`tma_tensor_k[None, None, head_idx]`。 [delta_rule_cp_sm90.py 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L72)

<a id="args-4730bd17a21dd2"></a> `ChunkDeltaRuleFwdH.kernel`：`(0, 0, (chunk_off, 0, 0))`，`tma_tensor_h_out`。 [chunk_delta_h_sm100.py 第 1527 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1527)

<a id="args-5117b6da5fe85e"></a> `ChunkDeltaRuleFwdH.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_gk`。 [chunk_delta_h_sm100.py 第 940 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L940)

<a id="args-2318952c0c08de"></a> `ChunkDeltaRuleFwdH.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_kt`。 [chunk_delta_h_sm100.py 第 938 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L938)

<a id="args-1b022fa1c16c00"></a> `ChunkDeltaRuleFwdH.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_u`。 [chunk_delta_h_sm100.py 第 939 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L939)

<a id="args-b2015326b6b09e"></a> `ChunkDeltaRuleFwdH.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_vnew_st`。 [chunk_delta_h_sm100.py 第 1541 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1541)

<a id="args-859d67fb3c7d38"></a> `ChunkDeltaRuleFwdH.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_w`。 [chunk_delta_h_sm100.py 第 937 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L937)

<a id="args-0ac449a0fc375f"></a> `ChunkDeltaRulePreScanFused.kernel`：`(0, bos, (0, 0))`，`tma_tensor_gk`。 [pre_scan.py 第 655 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L655)

<a id="args-d8a49e6dfcb960"></a> `ChunkDeltaRulePreScanFused.kernel`：`(0, bos, (0, 0))`，`tma_tensor_kt`。 [pre_scan.py 第 653 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L653)

<a id="args-7a608056d0555c"></a> `ChunkDeltaRulePreScanFused.kernel`：`(0, bos, (0, 0))`，`tma_tensor_u`。 [pre_scan.py 第 654 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L654)

<a id="args-7968125a404544"></a> `ChunkDeltaRulePreScanFused.kernel`：`(bos, 0, (0, 0))`，`tma_tensor_w`。 [pre_scan.py 第 652 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L652)

<a id="args-8195767cd0e7f0"></a> `ChunkGlaFwdO.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_v`。 [fwd_o_sm100.py 第 897 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L897)

<a id="args-969e0ca093a390"></a> `ChunkGlaFwdO.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_a`。 [fwd_o_sm100.py 第 896 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L896)

<a id="args-22d08b7c2e88c5"></a> `ChunkGlaFwdO.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_g`。 [fwd_o_sm100.py 第 895 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L895)

<a id="args-100d74521fa553"></a> `ChunkGlaFwdO.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_q`。 [fwd_o_sm100.py 第 894 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L894)

<a id="args-572797753c4bfc"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_A`。 [chunk_wy_dqkg_sm100.py 第 2210 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2210)

<a id="args-482b656b9f8231"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(0, v_iter * self.BV, (0, 0))`，`tma_tensor_dh`。 [chunk_wy_dqkg_sm100.py 第 2251 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2251)

<a id="args-152357aa1f2ea8"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(0, v_iter * self.BV, (0, 0))`，`tma_tensor_h`。 [chunk_wy_dqkg_sm100.py 第 2231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2231)

<a id="args-25c5ac20fc8f6c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_dg`。 [chunk_wy_dqkg_sm100.py 第 2745 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2745)

<a id="args-2d2af4006e07fb"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_g`。 [chunk_wy_dqkg_sm100.py 第 2353 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2353)

<a id="args-6afc7c0d415fb7"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_k`。 [chunk_wy_dqkg_sm100.py 第 2370 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2370)

<a id="args-56312b13b8190d"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_q`。 [chunk_wy_dqkg_sm100.py 第 2386 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2386)

<a id="args-30bb7ea2457499"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, v_iter * self.BV, (0, 0))`，`tma_tensor_do`。 [chunk_wy_dqkg_sm100.py 第 2271 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2271)

<a id="args-f4ec0a3d471c49"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, v_iter * self.BV, (0, 0))`，`tma_tensor_dv`。 [chunk_wy_dqkg_sm100.py 第 2290 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2290)

<a id="args-1cafb259967829"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, v_iter * self.BV, (0, 0))`，`tma_tensor_v`。 [chunk_wy_dqkg_sm100.py 第 2309 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2309)

<a id="args-55cb1d156d3d8c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(tok_offset, v_iter * self.BV, (0, 0))`，`tma_tensor_vnew`。 [chunk_wy_dqkg_sm100.py 第 2330 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2330)

<a id="args-6b0b1f54b6b229"></a> `ColVecLoad._get_gmem_vec`：`(ctx.varlen_manager.params.cu_seqlens_m[ctx.batch_idx],)`，`param`。 [epi_ops.py 第 416 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L416)

<a id="args-16053f7ca791ca"></a> `ColVecReduce.end_loop`：`(varlen_manager.params.cu_seqlens_m[batch_idx],)`，`param[None, tile_coord_mnkl[1]]`。 [epi_ops.py 第 968 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L968)

<a id="args-8ee55e245c6b82"></a> `CollectiveStoreTma.partition_sd`：`(cutlass.Int32(0), work_desc.tok_offset + blk * cutlass.Int32(self.BLK_Q))`，`tma_tensor_o[None, None, o_head_idx]`。 [collective_store_tma.py 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L81)

<a id="args-1b2fc89b04f278"></a> `EpilogueRole.run`：`logical_offset_mO`，`mO_qdl_`。 [epilogue.py 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L133)

<a id="args-aa20d637661cbc"></a> `FFPAAttnFwdSm80SplitD.kernel`：`(seqlen.offset_k, 0)`，`mK[None, None, num_head_kv]`。 [_fwd_generic_sm80.py 第 464 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L464)

<a id="args-b58eb9f17392ef"></a> `FFPAAttnFwdSm80SplitD.kernel`：`(seqlen.offset_k, 0)`，`mV[None, None, num_head_kv]`。 [_fwd_generic_sm80.py 第 466 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L466)

<a id="args-5d5d2ad436f65a"></a> `FFPAAttnFwdSm80SplitD.kernel`：`(seqlen.offset_q, 0)`，`mO[None, None, head_idx]`。 [_fwd_generic_sm80.py 第 458 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L458)

<a id="args-08d75c31479c9f"></a> `FFPAAttnFwdSm80SplitD.kernel`：`(seqlen.offset_q, 0)`，`mQ[None, None, head_idx]`。 [_fwd_generic_sm80.py 第 456 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L456)

[返回cute.domain_offset 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
