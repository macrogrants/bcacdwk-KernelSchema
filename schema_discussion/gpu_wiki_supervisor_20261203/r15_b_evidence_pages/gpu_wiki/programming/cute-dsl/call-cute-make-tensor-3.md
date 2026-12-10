# cute.make_tensor · 调用时的参数与作用域（3）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7fbecf02aeb719"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`lse_scale_ptr`，`cute.make_layout(MAX_SPLITS)`。 [mla_decode.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L641)

<a id="args-8de2397ba66ce9"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`sVC_ptr`，`vc_smem_layout_for_tma.outer`。 [mla_decode.py 第 412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L412)

<a id="args-6f77c936115f4f"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`sVC_ptr`，`vc_smem_layout_staged.outer`。 [mla_decode.py 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L411)

<a id="args-18a6bfaf9adca1"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`c_latent.iterator`，`c_latent_transpose_layout`。 [mla_decode_fp8.py 第 173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L173)

<a id="args-0e3b0cfa9e9e3f"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`lse.iterator`，`cute.make_layout((lse.shape[2], lse.shape[1], lse.shape[0]), stride=(lse.stride[2], lse.stride[1], lse.stride[0]))`。 [mla_decode_fp8.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L154)

<a id="args-2dd1053c9cfeb2"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`page_table.iterator`，`cute.make_layout((page_table.shape[1], page_table.shape[0]), stride=(page_table.stride[1], page_table.stride[0]))`。 [mla_decode_fp8.py 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L146)

<a id="args-4e51a0160628f1"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`params_in.iterator`，`cute.make_layout(self.fusion.params_shape, stride=self.fusion.params_strides)`。 [mla_decode_fp8.py 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L180)

<a id="args-2f1c0b972cd372"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__._reinterpret_3d_kv`：`t.iterator`，`cute.make_layout((t.shape[1], t.shape[2], t.shape[0]), stride=(t.stride[1], t.stride[2], t.stride[0]))`。 [mla_decode_fp8.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L135)

<a id="args-6b1dbca63a4dfb"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__._reinterpret_4d`：`t.iterator`，`cute.make_layout((t.shape[2], t.shape[3], t.shape[1], t.shape[0]), stride=(t.stride[2], t.stride[3], t.stride[1], t.stride[0]))`。 [mla_decode_fp8.py 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L122)

<a id="args-8670a18b535909"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`acc_lse_iter`，`acc_lse_layout`。 [mla_decode_fp8.py 第 792 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L792)

<a id="args-e4324948c3e777"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`acc_o_iter`，`acc_o_layout`。 [mla_decode_fp8.py 第 778 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L778)

<a id="args-1fad9293d01524"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`lse_scale_ptr`，`cute.make_layout(MAX_SPLITS)`。 [mla_decode_fp8.py 第 660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L660)

<a id="args-678708d6492b57"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`sfb.iterator`，`sfb_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L825)

<a id="args-86bbd73b332b3f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`sfc_tensor.iterator`，`sfc_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L833)

<a id="args-0811f1c290dbf0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`：`tma_tensor_sfb.iterator`，`tma_tensor_sfb_new_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 907 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L907)

<a id="args-b1dd84d5d6f102"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_tmem_ptr`，`tCtAcc_fake.layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2089 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2089)

<a id="args-529d42cbe198c7"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2103)

<a id="args-c2b55bba2930d0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2117 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2117)

<a id="args-2fc48a8167fa52"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`shifted_ptr`，`tCtSFB_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2235)

<a id="args-27f1c4a61aa385"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tAgA_slice_ptr`，`layout=cute.make_layout((32,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1792 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1792)

<a id="args-11040c6c3c9dfd"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tAgSFA_slice_ptr`，`layout=cute.make_layout((4,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1817 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1817)

<a id="args-3787fc449615e8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tAsA_ktile[None, i, None].iterator`，`layout=cute.make_layout((32,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1796)

<a id="args-6d95295400f789"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tAsSFA_slice_ptr`，`cute.make_layout((4,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1824)

<a id="args-2ef27fbd418b17"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tmem_ptr`，`tCtAcc_fake.layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2415)

<a id="args-35b001be9346e5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`a_ptr`，`layout=cute.make_ordered_layout((orig_m, k, 1), order=(1, 0, 2))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3571 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3571)

<a id="args-2e22c50014b301"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`a_sf_ptr`，`layout=cute.make_ordered_layout((orig_m, scale_k, 1), order=(1, 0, 2))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3577)

<a id="args-9f826744ff3f3f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`alpha_ptr`，`layout=cute.make_layout((l,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3597)

<a id="args-166d3ef102ac95"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`b_ptr`，`layout=cute.make_ordered_layout((n, k, l), order=(1, 0, 2))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3574 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3574)

<a id="args-332a41a8792192"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`b_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, n // 128, 4, scale_k // 4, l), order=(2, 1, 4, 0, 3, 5))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3581 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3581)

<a id="args-9b72be5abcc80a"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`c_ptr`，`layout=cute.make_ordered_layout((m, interm_size, 1), order=(1, 0, 2))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3587 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3587)

<a id="args-f8b927d86c6541"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`c_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, m // 128, 4, interm_size // (scaling_vector_size * 4), l), order=(2, 1, 4, 0, 3, 5))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3590)

<a id="args-7c92bfd3d1b296"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`global_sf_ptr`，`layout=cute.make_layout((1,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3611)

<a id="args-c44b7f3602dd6b"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`num_non_exiting_tiles_ptr`，`layout=cute.make_layout((1,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3608 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3608)

<a id="args-1064b37b140c60"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`tile_idx_to_group_idx_ptr`，`layout=cute.make_layout((num_tiles,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3599 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3599)

<a id="args-5eb7111b5e9476"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`tile_idx_to_mn_limit_ptr`，`layout=cute.make_layout((num_tiles,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3602)

<a id="args-61485a60fe6b3f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`：`token_id_mapping_ptr`，`layout=cute.make_layout((m,))`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3605)

<a id="args-a75db1f4df0a0c"></a> `BoundMMASm100.acc`：`tmem_ptr`，`self.acc_layout(stages=stages)`。 [tensor_spec.py 第 605 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L605)

<a id="args-926697a9163d69"></a> `CPDeltaRuleFixupSm90.kernel`：`g_fixed_state_t.iterator.align(128)`，`out_layout`。 [delta_rule_cp_sm90.py 第 2130 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2130)

<a id="args-52ac9ae2928f77"></a> `CPDeltaRuleFixupSm90.kernel`：`g_initial_state_t.iterator`，`fixed_state_layout`。 [delta_rule_cp_sm90.py 第 2136 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2136)

<a id="args-e35c1677e6bea0"></a> `CPDeltaRuleFixupSm90.store_fixed_state`：`tSMgFixedState_stage.iterator.align(8)`，`tSMgFixedState_stage.layout`。 [delta_rule_cp_sm90.py 第 1866 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1866)

<a id="args-111ec4421bb7a8"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`g_state_t.iterator`，`out_layout`。 [delta_rule_cp_sm90.py 第 1156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1156)

<a id="args-57200eac8f1e16"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`g_transfer_t.iterator`，`out_layout`。 [delta_rule_cp_sm90.py 第 1155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1155)

<a id="args-3d6547608711b7"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：`tCsC.iterator.align(16)`，`tCsC.layout`。 [delta_rule_cp_sm90.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L654)

<a id="args-66935158c8f244"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`g_fixed_state.iterator`，`fixed_state_layout`。 [delta_rule_cp_sm90.py 第 2878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2878)

<a id="args-b0fbb03f68a09c"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`g_initial_state.iterator`，`state_layout`。 [delta_rule_cp_sm90.py 第 2873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2873)

<a id="args-ce3b8da3c552f0"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`g_state.iterator`，`state_layout`。 [delta_rule_cp_sm90.py 第 2870 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2870)

<a id="args-59b4f437d4f02e"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`g_t.iterator`，`cute.make_ordered_layout((self.BLK, self.BLK, num_sab_heads, total_t_blocks), order=(0, 1, 2, 3))`。 [delta_rule_cp_sm90.py 第 301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L301)

<a id="args-965ca4243bbf1d"></a> `ChunkDeltaRuleFwdH.__call__`：`chunk_offsets_ptr`，`cute.make_layout((B + 1,))`。 [chunk_delta_h_sm100.py 第 453 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L453)

<a id="args-96303bcaa3e240"></a> `ChunkDeltaRuleFwdH.__call__`：`cu_seqlens_ptr`，`cute.make_layout((B + 1,))`。 [chunk_delta_h_sm100.py 第 452 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L452)

<a id="args-2cfff63670458f"></a> `ChunkDeltaRuleFwdH.__call__`：`gk_ptr`，`gk_K_layout`。 [chunk_delta_h_sm100.py 第 297 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L297)

<a id="args-6ee50f4e96c517"></a> `ChunkDeltaRuleFwdH.__call__`：`h0_ptr`，`h0_layout`。 [chunk_delta_h_sm100.py 第 290 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L290)

<a id="args-fd6f684a11c669"></a> `ChunkDeltaRuleFwdH.__call__`：`h_out_ptr`，`h_out_T_layout`。 [chunk_delta_h_sm100.py 第 286 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L286)

<a id="args-2daf402b65a9ba"></a> `ChunkDeltaRuleFwdH.__call__`：`ht_ptr`，`ht_T_layout`。 [chunk_delta_h_sm100.py 第 293 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L293)

<a id="args-45b0c31d4bbc11"></a> `ChunkDeltaRuleFwdH.__call__`：`k_ptr`，`kt_layout`。 [chunk_delta_h_sm100.py 第 271 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L271)

<a id="args-ff15995ac7dd46"></a> `ChunkDeltaRuleFwdH.__call__`：`u_ptr`，`u_T_layout`。 [chunk_delta_h_sm100.py 第 301 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L301)

<a id="args-b34bfc39e9dfc6"></a> `ChunkDeltaRuleFwdH.__call__`：`u_ptr`，`u_layout`。 [chunk_delta_h_sm100.py 第 277 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L277)

<a id="args-d52d3dd3d00e15"></a> `ChunkDeltaRuleFwdH.__call__`：`v_new_ptr`，`u_layout`。 [chunk_delta_h_sm100.py 第 279 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L279)

<a id="args-7f3d8519971009"></a> `ChunkDeltaRuleFwdH.__call__`：`v_new_ptr`，`v_new_T_layout`。 [chunk_delta_h_sm100.py 第 449 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L449)

<a id="args-55bea839405c38"></a> `ChunkDeltaRuleFwdH.__call__`：`w_ptr`，`w_layout`。 [chunk_delta_h_sm100.py 第 274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L274)

<a id="args-30fbf49dd06d85"></a> `ChunkDeltaRuleFwdH.kernel`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [chunk_delta_h_sm100.py 第 1196 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1196)

<a id="args-8457c9e913f4e7"></a> `ChunkDeltaRuleFwdH.kernel`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.wh_mma_tiler, (1, 1, None))`。 [chunk_delta_h_sm100.py 第 1214 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1214)

<a id="args-a0c5934098824e"></a> `ChunkDeltaRuleFwdH.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_state_off, dtype=tCrState_fake.element_type)`，`tCrState_fake.layout`。 [chunk_delta_h_sm100.py 第 811 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L811)

<a id="args-4940a4586289fe"></a> `ChunkDeltaRuleFwdH.kernel`：`cute.recast_ptr(tmem_ptr + self.tmem_vnew_off, dtype=tCrVnew_fake.element_type)`，`tCrVnew_fake.layout`。 [chunk_delta_h_sm100.py 第 823 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L823)

<a id="args-2ca8b83023389b"></a> `ChunkDeltaRuleFwdH.kernel`：`tmem_ptr + self.tmem_kv_off`，`tCtAccKV_fake.layout`。 [chunk_delta_h_sm100.py 第 830 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L830)

<a id="args-6aed26cbe6ea47"></a> `ChunkDeltaRuleFwdH.kernel`：`tmem_ptr + self.tmem_wh_off`，`tCtAccWH_fake.layout`。 [chunk_delta_h_sm100.py 第 818 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L818)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
