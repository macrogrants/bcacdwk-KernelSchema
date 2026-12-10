# cute.make_layout · 调用时的参数与作用域（9）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e96d3c2acfbeb7"></a> `GroupedQueryAttentionDecode.decode`：`(blk_tile_n, warpgroup_warps)`。 [gqa_decode.py 第 817 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L817)

<a id="args-a2ccd5a8b68ab6"></a> `GroupedQueryAttentionDecode.decode`：`blk_tile_n`。 [gqa_decode.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L809)

<a id="args-45490258d301f5"></a> `GroupedQueryAttentionDecode.gemm_view_bsh`：`mT_shape`，`stride=mT_stride`。 [gqa_decode.py 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L185)

<a id="args-8c4d94c5227270"></a> `GroupedQueryAttentionDecode.gqa_pack`：`gqa_shape`，`stride=gqa_stride`。 [gqa_decode.py 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L161)

<a id="args-e566ee62c5dc9b"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`(1, splits)`。 [gqa_decode.py 第 1903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1903)

<a id="args-a729c43bace3b0"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`1`。 [gqa_decode.py 第 1909 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1909)

<a id="args-1672ea26135e3d"></a> `GroupedQueryAttentionDecodePaged.__call__`：`(mma_tile_m, mma_tile_k, kv_stages)`。 [gqa_decode_paged.py 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L334)

<a id="args-fde730fb794af3"></a> `GroupedQueryAttentionDecodePaged.decode`：`(1, 1, 1, 1)`。 [gqa_decode_paged.py 第 546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L546)

<a id="args-00686a1b3f8988"></a> `GroupedQueryAttentionDecodePaged.decode`：`(blk_tile_n, max_reduction_iters, 2)`。 [gqa_decode_paged.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L897)

<a id="args-cec7c4f54a7f68"></a> `GroupedQueryAttentionDecodePaged.decode`：`(blk_tile_n, warpgroup_warps)`。 [gqa_decode_paged.py 第 882 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L882)

<a id="args-1118d1e85dacdb"></a> `GroupedQueryAttentionDecodePaged.decode`：`(pages_s, pt_stages)`。 [gqa_decode_paged.py 第 869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L869)

<a id="args-13e61bf8a07d4c"></a> `GroupedQueryAttentionDecodePaged.decode`：`(warpgroup_warps, sp_stages)`。 [gqa_decode_paged.py 第 806 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L806)

<a id="args-143bc61d5b0506"></a> `GroupedQueryAttentionDecodePaged.decode`：`1`。 [gqa_decode_paged.py 第 644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L644)

<a id="args-690625dc4f120e"></a> `GroupedQueryAttentionDecodePaged.decode`：`blk_tile_n`。 [gqa_decode_paged.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L873)

<a id="args-4c9d52119c9e02"></a> `GroupedQueryAttentionDecodePaged.decode`：`sp_stages`。 [gqa_decode_paged.py 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L803)

<a id="args-8ca52d16502d80"></a> `HadamardTransform.__call__`：`1`。 [hadamard.py 第 662 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L662)

<a id="args-80e9987e775fa5"></a> `HadamardTransform.__call__`：`tail.gmem_shape`，`stride=tail.gmem_stride`。 [hadamard.py 第 650 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L650)

<a id="args-62f6b7b61d2749"></a> `HadamardTransform.__call__`：`tail.thr_shape`，`stride=tail.thr_stride`。 [hadamard.py 第 651 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L651)

<a id="args-748a6de964c424"></a> `HadamardTransform.__call__`：`tail.val_shape`，`stride=tail.val_stride`。 [hadamard.py 第 652 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L652)

<a id="args-ead8315def7f9f"></a> `HadamardTransform.kernel`：`(cute.size(tXrO), 1)`。 [hadamard.py 第 797 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L797)

<a id="args-efef0405c9c49e"></a> `HadamardTransform.kernel`：`(cute.size(tXrX), 1)`。 [hadamard.py 第 754 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L754)

<a id="args-f469929698eb38"></a> `HadamardTransform.kernel`：`(radix, plan.ept // radix)`。 [hadamard.py 第 764 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L764)

<a id="args-0c89c77288af36"></a> `HadamardTransform.kernel`：`(tail_size, plan.copy_vecsize, rest_size)`。 [hadamard.py 第 778 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L778)

<a id="args-476baa71233b2f"></a> `KDAChunkwise.__call__`：`(2,)`。 [kda_fully_fused_sm100_wip.py 第 469 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L469)

<a id="args-fe0bd4c3e503f0"></a> `KDAChunkwise.__call__`：`(B + 1,)`。 [kda_fully_fused_sm100_wip.py 第 467 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L467)

<a id="args-a1a13d4ab90c00"></a> `KDAChunkwise.__call__`：`(Constant.C, self.beta_stage)`，`stride=(1, Constant.C)`。 [kda_fully_fused_sm100_wip.py 第 741 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L741)

<a id="args-ba1ab1707075f7"></a> `KDAChunkwise.__call__`：`(Constant.D, self.g_stage)`，`stride=(1, Constant.D)`。 [kda_fully_fused_sm100_wip.py 第 742 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L742)

<a id="args-d7e98ec667ec02"></a> `KDAChunkwise.__call__`：`(D, D, (H, B))`，`stride=(1, D, (D * D, D * D * H))`。 [kda_fully_fused_sm100_wip.py 第 458 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L458)

<a id="args-43418929d6221c"></a> `KDAChunkwise.__call__`：`(D, S, (H, data_B))`，`stride=(1, D * H, (D, D * H * S))`。 [kda_fully_fused_sm100_wip.py 第 424 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L424)

<a id="args-daf18b928bfb61"></a> `KDAChunkwise.__call__`：`(S, (H, data_B))`，`stride=(H, (1, H * S))`。 [kda_fully_fused_sm100_wip.py 第 444 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L444)

<a id="args-32259340ad4134"></a> `KDAChunkwise.__call__`：`(S, D, (H, data_B))`，`stride=(D * H, 1, (D, D * H * S))`。 [kda_fully_fused_sm100_wip.py 第 413 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L413)

<a id="args-27a631f4a49bf3"></a> `KDAChunkwise.__call__`：`self.cluster_shape_mnk`。 [kda_fully_fused_sm100_wip.py 第 585 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L585)

<a id="args-906426b8d68710"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`((dst_shape[0], 1), dst_shape[1], dst_shape[2])`，`stride=((dst_stride[0], 0), dst_stride[1], dst_stride[2])`。 [kda_fully_fused_sm100_wip.py 第 5115 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5115)

<a id="args-07fad073477f66"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`((src_shape[0], 1), src_shape[1], src_shape[2])`，`stride=((src_stride[0], 0), src_stride[1], src_stride[2])`。 [kda_fully_fused_sm100_wip.py 第 5109 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5109)

<a id="args-1d1b5456ea1323"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`(2, 1)`，`stride=(0, 0)`。 [kda_fully_fused_sm100_wip.py 第 5052 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5052)

<a id="args-70ef5b0e407523"></a> `KDAChunkwise.convert_layout_c_to_a`：`(cute.flatten((divided.shape[0], divided.shape[2][0])), divided.shape[1], divided.shape[2][1])`。 [kda_fully_fused_sm100_wip.py 第 5238 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5238)

<a id="args-1ef65ca416c082"></a> `KDAChunkwise.epilog_gmem_copy_and_partition`：`1`。 [kda_fully_fused_sm100_wip.py 第 4303 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4303)

<a id="args-849b20aeb9cbf5"></a> `KDAChunkwise.kernel`：`(64, (64, 2), self.k_stage)`，`stride=(64, (1, 4096), 8192)`。 [kda_fully_fused_sm100_wip.py 第 1316 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1316)

<a id="args-1343f3b431ae8a"></a> `KDAChunkwise.kernel`：`(64, 64, self.k_stage)`，`stride=(64, 1, 4096)`。 [kda_fully_fused_sm100_wip.py 第 1264 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1264)

<a id="args-46d3d715f4ce70"></a> `KDAChunkwise.kernel`：`(64, 64, self.q_stage)`，`stride=(64, 1, 4096)`。 [kda_fully_fused_sm100_wip.py 第 1293 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1293)

<a id="args-92035d01d5f257"></a> `KDAChunkwise.kernel`：`(C, 1)`，`stride=(H, 0)`。 [kda_fully_fused_sm100_wip.py 第 4152 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4152)

<a id="args-22e3e7bf3fe49d"></a> `KDAChunkwise.kernel`：`(D, new_S, (H, Int32(1)))`，`stride=(Int32(1), D * H, (D, D * H * S))`。 [kda_fully_fused_sm100_wip.py 第 4092 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4092)

<a id="args-cf23ad6a7498db"></a> `KDAChunkwise.kernel`：`Constant.D`。 [kda_fully_fused_sm100_wip.py 第 2394 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2394)

<a id="args-66532fcdbc59ff"></a> `KDAChunkwise.kernel`：`g_sml_half.outer.shape`，`stride=(*g_sml_half.outer.stride[:-1], g_sml_half.outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 2326 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2326)

<a id="args-773125816f0cc6"></a> `KDAChunkwise.kernel`：`k_smem_layout_bf16_outer.shape`，`stride=(*k_smem_layout_bf16_outer.stride[:-1], k_smem_layout_bf16_outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 1369 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1369)

<a id="args-8f6f6814bd9c74"></a> `KDAChunkwise.kernel`：`k_sml_half.outer.shape`，`stride=(*k_sml_half.outer.stride[:-1], k_sml_half.outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 2312 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2312)

<a id="args-a7022d1b987bd5"></a> `KDAChunkwise.kernel`：`q_sml_half.outer.shape`，`stride=(*q_sml_half.outer.stride[:-1], q_sml_half.outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 2298 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2298)

<a id="args-3ff5cc6b2c0d8f"></a> `KDAChunkwise.kernel`：`qks_sml_half.outer.shape`，`stride=(*qks_sml_half.outer.stride[:-1], qks_sml_half.outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 2340 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2340)

<a id="args-68e7164b219971"></a> `KDAChunkwise.kernel`：`sGqkq_0_0.shape`，`stride=(0, sGqkq_0_0.stride[1])`。 [kda_fully_fused_sm100_wip.py 第 3471 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3471)

<a id="args-322c8d2311a8f4"></a> `KDAChunkwise.kernel`：`sK_g_outer.shape`，`stride=(*sK_g_outer.stride[:-1], sK_g_outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 1220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1220)

<a id="args-72f6ebfc986449"></a> `KDAChunkwise.kernel`：`sK_neg_g_b_outer.shape`，`stride=(*sK_neg_g_b_outer.stride[:-1], sK_neg_g_b_outer.stride[-1] * 2)`。 [kda_fully_fused_sm100_wip.py 第 1231 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1231)

<a id="args-b5183fa9ee31f4"></a> `KDAChunkwise.load_row_mat8x8`：`8`。 [kda_fully_fused_sm100_wip.py 第 4956 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4956)

<a id="args-95978b7e1a6c9a"></a> `KDAChunkwise.make_s2r_partitions_prologue`：`(1, num_elements_per_thread)`。 [kda_fully_fused_sm100_wip.py 第 5822 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5822)

<a id="args-0008d7ca22b8d6"></a> `KDAChunkwise.make_s2r_partitions_prologue`：`(num_threads_per_col, num_threads_per_row)`，`stride=(num_threads_per_row, 1)`。 [kda_fully_fused_sm100_wip.py 第 5818 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5818)

<a id="args-52182c7ebb08c6"></a> `KDAChunkwise.make_s2r_partitions_v`：`(1, num_elements_per_thread)`。 [kda_fully_fused_sm100_wip.py 第 5777 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5777)

<a id="args-f83881895ad73e"></a> `KDAChunkwise.make_s2r_partitions_v`：`(num_threads_per_col, num_threads_per_row)`，`stride=(num_threads_per_row, 1)`。 [kda_fully_fused_sm100_wip.py 第 5773 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5773)

<a id="args-7e43f42829a42f"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`(1, num_elements_per_thread)`。 [kda_fully_fused_sm100_wip.py 第 4840 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4840)

<a id="args-cda0e900eeae85"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`(num_threads_per_col, num_threads_per_row)`，`stride=(num_threads_per_row, 1)`。 [kda_fully_fused_sm100_wip.py 第 4836 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4836)

<a id="args-4181fd071c8a63"></a> `KDAChunkwise.tma_partition_for_mma_operand`：`1`。 [kda_fully_fused_sm100_wip.py 第 5580 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5580)

<a id="args-af10d2408012df"></a> `LayerNormKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [layernorm.py 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L98)

<a id="args-656dc234e6989e"></a> `LayerNormKernel.kernel`：`(num_warps,)`。 [layernorm.py 第 151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L151)

<a id="args-c17ec06617e99b"></a> `LinearAttentionChunkwise.__call__`：`(D, S, (H, B))`，`stride=(1, D * H, (D, D * H * S))`。 [linear_attn_sm100.py 第 321 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L321)

<a id="args-38fde0fc785e02"></a> `LinearAttentionChunkwise.__call__`：`(S, D, (H, B))`，`stride=(D * H, 1, (D, D * H * S))`。 [linear_attn_sm100.py 第 310 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L310)

<a id="args-51fc94016bebfb"></a> `LinearAttentionChunkwise.__call__`：`self.cluster_shape_mnk`。 [linear_attn_sm100.py 第 425 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L425)

<a id="args-3ff7d1f963ada2"></a> `LinearAttentionChunkwise.epilog_gmem_copy_and_partition`：`1`。 [linear_attn_sm100.py 第 1540 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1540)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
