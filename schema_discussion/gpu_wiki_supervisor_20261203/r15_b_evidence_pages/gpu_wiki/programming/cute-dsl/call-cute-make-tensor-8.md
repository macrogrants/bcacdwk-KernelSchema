# cute.make_tensor · 调用时的参数与作用域（8）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1e1575105e1667"></a> `GroupedQueryAttentionDecode.decode`：`sO_iterator`，`smem_layout_o.outer`。 [gqa_decode.py 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L803)

<a id="args-fdc93964ab0cda"></a> `GroupedQueryAttentionDecode.decode`：`tAsK.iterator`，`smem_layout_v.outer`。 [gqa_decode.py 第 763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L763)

<a id="args-c01434bdc6e4d9"></a> `GroupedQueryAttentionDecode.gemm_view`：`t_bshd.iterator`，`mT_layout`。 [gqa_decode.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L172)

<a id="args-7c532b2f045801"></a> `GroupedQueryAttentionDecode.gemm_view_bsh`：`t_bsh.iterator`，`mT_layout`。 [gqa_decode.py 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L186)

<a id="args-468f6932c80db5"></a> `GroupedQueryAttentionDecode.gqa_pack`：`t_bshd.iterator`，`gqa_layout`。 [gqa_decode.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L162)

<a id="args-314dcdda3c4c91"></a> `GroupedQueryAttentionDecode.launch_reduction.reverse`：`t.iterator`，`layout`。 [gqa_decode.py 第 1837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1837)

<a id="args-9b555a8ef70e2b"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`cute.arch.map_dsmem_ptr(tRsR_local.iterator, peer_idx)`，`tRsR_local.layout`。 [gqa_decode.py 第 1745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1745)

<a id="args-9f1d1227d56146"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`smem_ptr`，`partial_layout`。 [gqa_decode.py 第 1904 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1904)

<a id="args-22f5711842a207"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`smem_ptr + splits`，`partial_layout`。 [gqa_decode.py 第 1905 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1905)

<a id="args-55a32455e814e5"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`smem_ptr + splits * 2`，`sM_layout`。 [gqa_decode.py 第 1910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1910)

<a id="args-73ea777e735dd8"></a> `GroupedQueryAttentionDecodePaged.decode`：`cute.recast_ptr(sSP_i32.iterator, dtype=Int8)`，`cute.make_layout((warpgroup_warps, sp_stages))`。 [gqa_decode_paged.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L804)

<a id="args-91b855893e6e21"></a> `GroupedQueryAttentionDecodePaged.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtL.layout`。 [gqa_decode_paged.py 第 939 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L939)

<a id="args-0e7f59f33821aa"></a> `GroupedQueryAttentionDecodePaged.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtO.layout`。 [gqa_decode_paged.py 第 944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L944)

<a id="args-1c0b7e3d630843"></a> `GroupedQueryAttentionDecodePaged.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtS.layout`。 [gqa_decode_paged.py 第 934 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L934)

<a id="args-4f7119a988283f"></a> `GroupedQueryAttentionDecodePaged.decode`：`page_table_iter + table_offset`，`(page_count,)`。 [gqa_decode_paged.py 第 1009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1009)

<a id="args-5f506c1059e71a"></a> `GroupedQueryAttentionDecodePaged.decode`：`sO_iterator`，`smem_layout_o.outer`。 [gqa_decode_paged.py 第 860 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L860)

<a id="args-cb9a21035e28e9"></a> `GroupedQueryAttentionDecodePaged.decode`：`seqlens_iter + coord_b`，`scalar_layout`。 [gqa_decode_paged.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L648)

<a id="args-933754cf7e1eb2"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsK.iterator`，`smem_layout_k_tma.outer`。 [gqa_decode_paged.py 第 994 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L994)

<a id="args-baeddf8bbfd5c7"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsK.iterator`，`smem_layout_v_mma.outer`。 [gqa_decode_paged.py 第 820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L820)

<a id="args-4b52f4a26e4420"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsV.iterator`，`smem_layout_v_tma.outer`。 [gqa_decode_paged.py 第 1116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1116)

<a id="args-8570faa4f4a282"></a> `GroupedQueryAttentionDecodePaged.decode`：`table_offsets_iter + coord_b`，`scalar_layout`。 [gqa_decode_paged.py 第 649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L649)

<a id="args-33310ffab9ea25"></a> `KDAChunkwise.__call__`：`beta_iter`，`beta_layout`。 [kda_fully_fused_sm100_wip.py 第 448 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L448)

<a id="args-0db975d37d941d"></a> `KDAChunkwise.__call__`：`cu_seqlens_iter`，`cute.make_layout((2,))`。 [kda_fully_fused_sm100_wip.py 第 469 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L469)

<a id="args-ee3c3602a9c2be"></a> `KDAChunkwise.__call__`：`cu_seqlens_iter`，`cute.make_layout((B + 1,))`。 [kda_fully_fused_sm100_wip.py 第 467 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L467)

<a id="args-2c55f548a6f535"></a> `KDAChunkwise.__call__`：`final_state_iter`，`fstate_layout`。 [kda_fully_fused_sm100_wip.py 第 463 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L463)

<a id="args-bb1f13202e3b2b"></a> `KDAChunkwise.__call__`：`g_iter`，`g_layout`。 [kda_fully_fused_sm100_wip.py 第 441 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L441)

<a id="args-16a971d4f49ffc"></a> `KDAChunkwise.__call__`：`initial_state_iter`，`fstate_layout`。 [kda_fully_fused_sm100_wip.py 第 462 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L462)

<a id="args-ef739683844c01"></a> `KDAChunkwise.__call__`：`k_iter`，`k_layout`。 [kda_fully_fused_sm100_wip.py 第 423 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L423)

<a id="args-e41e9b8b5ab9e5"></a> `KDAChunkwise.__call__`：`k_iter`，`kt_layout`。 [kda_fully_fused_sm100_wip.py 第 428 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L428)

<a id="args-11f1ee2d0d7f4f"></a> `KDAChunkwise.__call__`：`o_iter`，`o_layout`。 [kda_fully_fused_sm100_wip.py 第 454 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L454)

<a id="args-bc530a23e5a1ff"></a> `KDAChunkwise.__call__`：`q_iter`，`q_layout`。 [kda_fully_fused_sm100_wip.py 第 417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L417)

<a id="args-2c2305ee9f1890"></a> `KDAChunkwise.__call__`：`v_iter`，`v_layout`。 [kda_fully_fused_sm100_wip.py 第 434 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L434)

<a id="args-83923bb50eab9a"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5182 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5182)

<a id="args-dde5a7ef46dbad"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5181)

<a id="args-53772ff9e2b354"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5323 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5323)

<a id="args-63f2ae54900a41"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5322 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5322)

<a id="args-0efcb54e06bb8d"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5048 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5048)

<a id="args-a01b8543b421fa"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [kda_fully_fused_sm100_wip.py 第 5047 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5047)

<a id="args-e9326d112afeb6"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sDInv.iterator`，`cute.blocked_product(sDInv.layout, cute.make_layout((2, 1), stride=(0, 0)))`。 [kda_fully_fused_sm100_wip.py 第 5051 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5051)

<a id="args-5c1f27b1b2894c"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sO.iterator`，`cute.blocked_product(sO.layout, cute.make_layout((2, 1), stride=(0, 0)))`。 [kda_fully_fused_sm100_wip.py 第 5054 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5054)

<a id="args-a80e7aae256caa"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`tOrO_f16.iterator`，`layout=cute.make_layout(((src_shape[0], 1), src_shape[1], src_shape[2]), stride=((src_stride[0], 0), src_stride[1], src_stride[2]))`。 [kda_fully_fused_sm100_wip.py 第 5107 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5107)

<a id="args-2ceb0838da2270"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`tOsO.iterator`，`layout=cute.make_layout(((dst_shape[0], 1), dst_shape[1], dst_shape[2]), stride=((dst_stride[0], 0), dst_stride[1], dst_stride[2]))`。 [kda_fully_fused_sm100_wip.py 第 5113 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5113)

<a id="args-48abc43a0c2436"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`cute.make_ptr(self.acc_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(mma_tiler, (1, 1, None))`。 [kda_fully_fused_sm100_wip.py 第 4629 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4629)

<a id="args-bbf22b7d12ce9f"></a> `KDAChunkwise.kernel`：`beta_chunk.iterator + s_idx * H`，`layout=beta_chunk_layout`。 [kda_fully_fused_sm100_wip.py 第 4153 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4153)

<a id="args-5447e6d7e8af8f"></a> `KDAChunkwise.kernel`：`cute.recast_ptr(sG_flat_s2r_f32_fake.iterator, swizzle_=k_smem_layout_coalesce.inner, dtype=self.io_dtype)`，`layout=k_smem_layout_bf16_fixed`。 [kda_fully_fused_sm100_wip.py 第 1373 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1373)

<a id="args-6121927beb2471"></a> `KDAChunkwise.kernel`：`cute.recast_ptr(sK_neg_g_f32.iterator, swizzle_=k_smem_layout_staged.inner, dtype=self.io_dtype)`，`layout=sK_neg_g_layout`。 [kda_fully_fused_sm100_wip.py 第 1224 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1224)

<a id="args-1f9c5bae9e79d5"></a> `KDAChunkwise.kernel`：`cute.recast_ptr(sK_neg_g_f32.iterator, swizzle_=kv_k_smem_layout_staged.inner, dtype=self.io_dtype)`，`layout=sK_neg_g_b_layout`。 [kda_fully_fused_sm100_wip.py 第 1235 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1235)

<a id="args-8bbde899d8eab8"></a> `KDAChunkwise.kernel`：`cute.recast_ptr(sM.iterator, swizzle_=m_smem_layout_staged.inner, dtype=cutlass.Float16)`，`layout=sM.layout`。 [kda_fully_fused_sm100_wip.py 第 1270 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1270)

<a id="args-c60af9cf9274d9"></a> `KDAChunkwise.kernel`：`cute.recast_ptr(sM_flat.iterator, swizzle_=m_smem_layout_staged.inner, dtype=cutlass.Float16)`，`layout=sM_flat.layout`。 [kda_fully_fused_sm100_wip.py 第 1273 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1273)

<a id="args-c27cb350cbbbd2"></a> `KDAChunkwise.kernel`：`o_gmem.iterator`，`cute.make_layout((D, new_S, (H, Int32(1))), stride=(Int32(1), D * H, (D, D * H * S)))`。 [kda_fully_fused_sm100_wip.py 第 4090 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4090)

<a id="args-ff6757c05bd802"></a> `KDAChunkwise.kernel`：`sG_flat.iterator`，`layout=g_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2329 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2329)

<a id="args-9fa4923a299835"></a> `KDAChunkwise.kernel`：`sG_flat.iterator + HALF_SMEM_ELEMS`，`layout=g_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2330 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2330)

<a id="args-5841b2796e04a0"></a> `KDAChunkwise.kernel`：`sGqkq_0_j.iterator`，`layout=layout_g_first`。 [kda_fully_fused_sm100_wip.py 第 3514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3514)

<a id="args-79d8f217c22848"></a> `KDAChunkwise.kernel`：`sGqkq_1_j.iterator`，`layout=layout_g_first`。 [kda_fully_fused_sm100_wip.py 第 3765 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3765)

<a id="args-1ff8eff7362b26"></a> `KDAChunkwise.kernel`：`sGqkq_2_j.iterator`，`layout=layout_g_first`。 [kda_fully_fused_sm100_wip.py 第 3876 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3876)

<a id="args-cbd23019d62930"></a> `KDAChunkwise.kernel`：`sGqkq_3_j.iterator`，`layout=layout_g_first`。 [kda_fully_fused_sm100_wip.py 第 3606 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3606)

<a id="args-9e98b22dc7334c"></a> `KDAChunkwise.kernel`：`sK_flat_s2r.iterator`，`layout=k_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2315 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2315)

<a id="args-a41f2416e6f793"></a> `KDAChunkwise.kernel`：`sK_flat_s2r.iterator + HALF_SMEM_ELEMS`，`layout=k_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2316 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2316)

<a id="args-0bf7916ec48a8a"></a> `KDAChunkwise.kernel`：`sQ_K_scaled_flat.iterator`，`layout=qks_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2343 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2343)

<a id="args-1be8d9f22fca88"></a> `KDAChunkwise.kernel`：`sQ_K_scaled_flat.iterator + HALF_SMEM_ELEMS`，`layout=qks_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2344 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2344)

<a id="args-1fded0219a6daa"></a> `KDAChunkwise.kernel`：`sQ_flat.iterator`，`layout=q_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2301 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2301)

<a id="args-e364dd2623a966"></a> `KDAChunkwise.kernel`：`sQ_flat.iterator + HALF_SMEM_ELEMS`，`layout=q_half_outer`。 [kda_fully_fused_sm100_wip.py 第 2302 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2302)

<a id="args-3ae0be482e7337"></a> `KDAChunkwise.kernel`：`tTR_rAcc_pv.iterator`，`layout=tRS_rV.layout`。 [kda_fully_fused_sm100_wip.py 第 2597 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2597)

<a id="args-7fbd4703839ff6"></a> `KDAChunkwise.kernel`：`tTR_rKV.iterator`，`layout=cute.make_layout(Constant.D)`。 [kda_fully_fused_sm100_wip.py 第 2394 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2394)

<a id="args-91f331daae2a5d"></a> `KDAChunkwise.kernel`：`tTR_rKV.iterator`，`layout=tmem_store_rAccKV_f32.layout`。 [kda_fully_fused_sm100_wip.py 第 2139 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2139)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
