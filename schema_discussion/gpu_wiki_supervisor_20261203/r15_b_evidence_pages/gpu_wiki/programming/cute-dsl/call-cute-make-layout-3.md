# cute.make_layout · 调用时的参数与作用域（3）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4f512f5a3d2076"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`MAX_SPLITS`。 [mla_decode.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L641)

<a id="args-553476825c70c6"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`elements_per_thread`。 [mla_decode.py 第 690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L690)

<a id="args-5e6149b2bbd40e"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`lse_per_thread`。 [mla_decode.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L651)

<a id="args-20a5260bad28fe"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`(self.config.mma_qk_tiler[1] // 2, self.config.load_pt_stage)`。 [mla_decode.py 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L418)

<a id="args-7efdbe2082cb74"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`self.config.num_compute_warps * self.schedule.threads_per_warp`。 [mla_decode.py 第 423 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L423)

<a id="args-2d70b04901c131"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`(lse.shape[2], lse.shape[1], lse.shape[0])`，`stride=(lse.stride[2], lse.stride[1], lse.stride[0])`。 [mla_decode_fp8.py 第 156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L156)

<a id="args-394b02ef72aefd"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`(page_table.shape[1], page_table.shape[0])`，`stride=(page_table.stride[1], page_table.stride[0])`。 [mla_decode_fp8.py 第 148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L148)

<a id="args-0a935c111b9cc2"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`self.fusion.params_shape`，`stride=self.fusion.params_strides`。 [mla_decode_fp8.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L182)

<a id="args-a926909ec98bbb"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__._reinterpret_3d_kv`：`(t.shape[1], t.shape[2], t.shape[0])`，`stride=(t.stride[1], t.stride[2], t.stride[0])`。 [mla_decode_fp8.py 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L137)

<a id="args-1376d9d83d8b3e"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__._reinterpret_4d`：`(t.shape[2], t.shape[3], t.shape[1], t.shape[0])`，`stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0])`。 [mla_decode_fp8.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L124)

<a id="args-267d3fea4d95c2"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`(workspace_H, split_kv, D, S, B)`，`stride=(cute.assume(split_kv * D, align), cute.assume(D, align), 1, cute.assume(split_kv * workspace_H * D, align), cute.assume(workspace_H * split_kv * S * D, align))`。 [mla_decode_fp8.py 第 767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L767)

<a id="args-82bd4d9ddc5ee7"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`(workspace_H, split_kv, S, B)`，`stride=(split_kv, 1, workspace_H * split_kv, workspace_H * split_kv * S)`。 [mla_decode_fp8.py 第 779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L779)

<a id="args-03f62cf3475a1d"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`MAX_SPLITS`。 [mla_decode_fp8.py 第 660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L660)

<a id="args-14dd2007b05ad4"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`elements_per_thread`。 [mla_decode_fp8.py 第 708 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L708)

<a id="args-739ab07c87fd20"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`lse_per_thread`。 [mla_decode_fp8.py 第 669 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L669)

<a id="args-e13a5afaf19ca3"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`self.config.num_compute_warps * self.schedule.threads_per_warp`。 [mla_decode_fp8.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L435)

<a id="args-9ae99cdb3d6240"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`new_shape`，`stride=new_stride`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L906)

<a id="args-06cb3dea96b98a"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L629)

<a id="args-4eb623f9b40612"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_gmem_copy_and_partition`：`1`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3064)

<a id="args-710b842b0e62a7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(1, 32)`，`stride=(32, 1)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1605)

<a id="args-1e9d3c492a6386"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(1,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1646)

<a id="args-d3934c1bfcd953"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(16, 8)`，`stride=(8, 1)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1604 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1604)

<a id="args-bf09ff581de2c8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(32,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1793)

<a id="args-6e33434ed2942e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(4,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1818)

<a id="args-db2a40cc963d08"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(5, self.num_tile_stage)`，`stride=(1, 5)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1331)

<a id="args-39d5a86966dc19"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(8,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1638)

<a id="args-5b3fc8323c2b6d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[2], self.num_ab_stage)`，`stride=(self.cta_tile_shape_mnk[2], 1, self.cta_tile_shape_mnk[0] * self.cta_tile_shape_mnk[2])`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1621)

<a id="args-e3534efc53b881"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.slice_(cluster_layout_sfb_vmnk, (0, None, 0, 0)).shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1417)

<a id="args-3921dfc12be1ba"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1403)

<a id="args-a765f085c2e29b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`self.sf_vec_size`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2739)

<a id="args-8259aae4bcf022"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCtAcc_fake.shape`，`stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1])`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1450)

<a id="args-6995a44b7274d0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(1,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3609)

<a id="args-06ca2d355ddc5a"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(l,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3597)

<a id="args-b36056bf21f8f3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(m,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3606 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3606)

<a id="args-a69e7546488422"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`(num_tiles,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3600)

<a id="args-993d50d27891ce"></a> `BlockSparsityKernel.kernel`：`(self.num_warps, 2)`。 [compute_block_sparsity.py 第 151 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L151)

<a id="args-04a1edc4da75da"></a> `CPDeltaRuleFixupSm90.kernel`：`(1, 1, 1, 1)`。 [delta_rule_cp_sm90.py 第 2157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2157)

<a id="args-780d688afae85b"></a> `CPDeltaRuleFixupSm90.kernel`：`(self.D, self.D, num_heads, num_seqs)`，`stride=(self.D, 1, self.D * self.D, self.D * self.D * num_heads)`。 [delta_rule_cp_sm90.py 第 2131 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2131)

<a id="args-a8e8d561ac0f7e"></a> `CPDeltaRuleFixupSm90.kernel`：`(self.D, self.D, num_heads, total_cp_chunks)`，`stride=(self.D, 1, self.D * self.D, self.D * self.D * num_heads)`。 [delta_rule_cp_sm90.py 第 2120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2120)

<a id="args-4182665303184b"></a> `CPDeltaRuleFixupSm90.load_fixup_tma`：`1`。 [delta_rule_cp_sm90.py 第 1842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1842)

<a id="args-1857ce5a9e1295"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 1207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1207)

<a id="args-3dd522033cc7ce"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`(2, 1, 1)`。 [delta_rule_cp_sm90.py 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L794)

<a id="args-eaed588f605403"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`(1, 1, 1, 1)`。 [delta_rule_cp_sm90.py 第 1410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1410)

<a id="args-fa9fa1e24ad5f2"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 1361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1361)

<a id="args-7ff28d15e3cab5"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`(self.BLK, AlphaProcessor.NUM_CHANNELS, self.alpha_stage)`。 [delta_rule_cp_sm90.py 第 1374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1374)

<a id="args-c59ca741c49191"></a> `CPDeltaRuleMNPrecomputeSm90.load_tensor_block_tma`：`1`。 [delta_rule_cp_sm90.py 第 709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L709)

<a id="args-3a2c090156f572"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`(2, 1, 1)`。 [delta_rule_cp_sm90.py 第 1070 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1070)

<a id="args-14532420bf0988"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`(self.D, self.D, num_heads, num_chunks)`，`stride=(self.D, 1, self.D * self.D, self.D * self.D * num_heads)`。 [delta_rule_cp_sm90.py 第 1151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1151)

<a id="args-998c4e0efdb11e"></a> `CPDeltaRulePrefillSm90.__call__`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 3087 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3087)

<a id="args-0fc6e2989e7774"></a> `CPDeltaRulePrefillSm90.__call__`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_cp_sm90.py 第 3124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3124)

<a id="args-bbb32281bd6380"></a> `CPDeltaRulePrefillSm90.kernel`：`(1, 1, 1, 1)`。 [delta_rule_cp_sm90.py 第 3402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3402)

<a id="args-be8fe905c34f6e"></a> `CPDeltaRulePrefillSm90.kernel`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 3342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3342)

<a id="args-27b3f0d42595fa"></a> `CPDeltaRulePrefillSm90.kernel`：`(self.BLK_Q, AlphaProcessor.NUM_CHANNELS, self.alpha_beta_stage)`。 [delta_rule_cp_sm90.py 第 3367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3367)

<a id="args-665ae2ed74d97d"></a> `CPDeltaRulePrefillSm90.load_t_tma`：`1`。 [delta_rule_cp_sm90.py 第 2441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2441)

<a id="args-f1939ceed7aa9b"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`(1, 1, 1)`。 [delta_rule_cp_sm90.py 第 2670 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2670)

<a id="args-66a3f53408da9b"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`(2, 1, 1)`。 [delta_rule_cp_sm90.py 第 2858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2858)

<a id="args-7075525f2dfa08"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L224)

<a id="args-f0b5c54f672aa4"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：`self.BLK`。 [delta_rule_cp_sm90.py 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L228)

<a id="args-6c1eb703050b40"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`(1, 1, 1)`。 [delta_rule_cp_sm90.py 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L408)

<a id="args-cfa17fa561faa9"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`(1, 1, 1, 1)`。 [delta_rule_cp_sm90.py 第 345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L345)

<a id="args-21065afd9ddf9f"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_cp_sm90.py 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L318)

<a id="args-52905fba02ad02"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`self.BLK`。 [delta_rule_cp_sm90.py 第 322 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L322)

<a id="args-5b5486703dbc19"></a> `CPDeltaRuleTPrecomputeSm90.load_k_tile_tma`：`1`。 [delta_rule_cp_sm90.py 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L80)

<a id="args-772f0078793cd4"></a> `ChunkDeltaRuleFwdH.__call__`：`(B + 1,)`。 [chunk_delta_h_sm100.py 第 452 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L452)

<a id="args-489c0a98df12f9"></a> `ChunkDeltaRuleFwdH.__call__`：`(K, T, (H, data_B))`，`stride=(1, H * K, (K, T * H * K))`。 [chunk_delta_h_sm100.py 第 270 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L270)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
