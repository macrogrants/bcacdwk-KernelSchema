# cute.copy · 调用时的参数与作用域（7）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8b9d867d2c6fbd"></a> `GroupedQueryAttentionDecode.decode.colsum_load`：`tmem_load_atom_o`，`tOtL_s`，`tOrL_s`。 [gqa_decode.py 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1403)

<a id="args-7c8f099e4cd414"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`dsmem_store_atom_r`，`tRrL_local`，`tRsR_peer`，`mbar_ptr=peer_mbar`。 [gqa_decode.py 第 1787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1787)

<a id="args-0d8eb36dfcf41d"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`dsmem_store_atom_r`，`tRrM_final`，`tRsR_peer`，`mbar_ptr=peer_mbar`。 [gqa_decode.py 第 1751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1751)

<a id="args-097be44b6f35d2"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cpasync_atom`，`gL_partial_0`，`sL_partial_0`。 [gqa_decode.py 第 1934 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1934)

<a id="args-47f0f053ed2f52"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cpasync_atom`，`gL_partial_n`，`sL_partial_n`。 [gqa_decode.py 第 1940 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1940)

<a id="args-fe087a6f3183b6"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cpasync_atom`，`gM`，`sM`。 [gqa_decode.py 第 1931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1931)

<a id="args-41503b85174a0f"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cpasync_atom`，`gM_partial_0`，`sM_partial_0`。 [gqa_decode.py 第 1935 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1935)

<a id="args-5e2d0ac18c53a2"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`cpasync_atom`，`gM_partial_n`，`sM_partial_n`。 [gqa_decode.py 第 1944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1944)

<a id="args-d4216a3766c578"></a> `GroupedQueryAttentionDecodePaged.decode`：`cpasync_atom`，`seqlen_gmem`，`seqlen_smem`。 [gqa_decode_paged.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L654)

<a id="args-f0cab4711e141f"></a> `GroupedQueryAttentionDecodePaged.decode`：`cpasync_atom`，`tPTgPT[None, kv_split_idx]`，`tPTsPT[None, 0, 0]`。 [gqa_decode_paged.py 第 1031 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1031)

<a id="args-918404a9cb18f8"></a> `GroupedQueryAttentionDecodePaged.decode`：`cpasync_atom`，`table_offset_gmem`，`table_offset_smem`。 [gqa_decode_paged.py 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L655)

<a id="args-64d8e4a1b6199b"></a> `GroupedQueryAttentionDecodePaged.decode`：`cpasync_atom`，`virt_page_idx_gmem`，`virt_page_idx_smem`。 [gqa_decode_paged.py 第 1053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1053)

<a id="args-dfe11e7f95c9f7"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_k`，`gK_tma[None, dk, virtual_page_idx]`，`sK_tma[None, pm, kv_handle.index]`，`tma_bar_ptr=kv_handle.barrier`。 [gqa_decode_paged.py 第 1078 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1078)

<a id="args-442376ebb7353c"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_o`，`sO_tma`，`gO_tma`。 [gqa_decode_paged.py 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1206)

<a id="args-1187106a46d45a"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_q`，`tBgQ_tma`，`tBsQ_tma`，`tma_bar_ptr=q_load_mbar`。 [gqa_decode_paged.py 第 1040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1040)

<a id="args-fae94ebd17674c"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_v`，`gV_tma[None, dm, virtual_page_idx]`，`sV_tma[None, pk, kv_handle.index]`，`tma_bar_ptr=kv_handle.barrier`。 [gqa_decode_paged.py 第 1175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1175)

<a id="args-04cbd78ebf9ae7"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_o`，`tOtO_dm`，`tOrO_dm`。 [gqa_decode_paged.py 第 1713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1713)

<a id="args-c5b891cb602a02"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_o`，`tOtO_s`，`tOrO_s`。 [gqa_decode_paged.py 第 1773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1773)

<a id="args-a96da5308315b6"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_load_atom_s`，`tStS_s`，`tSrS_s`。 [gqa_decode_paged.py 第 1471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1471)

<a id="args-8a4bbaa67489d8"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_atom_l`，`tSrL`，`tStL[None, softmax_phase]`。 [gqa_decode_paged.py 第 1582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1582)

<a id="args-649bca46164031"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_atom_o`，`tOrO`，`tOtO[None, None, phase]`。 [gqa_decode_paged.py 第 1644 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1644)

<a id="args-72a63eddf53d6d"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_atom_o`，`tOrO[None, 0]`，`tOtL[None, 1]`。 [gqa_decode_paged.py 第 1645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1645)

<a id="args-1db037df6ecf24"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_store_atom_o`，`tOrO_dm`，`tOtO_dm`。 [gqa_decode_paged.py 第 1715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1715)

<a id="args-58459b713dd878"></a> `GroupedQueryAttentionDecodePaged.decode.colsum_load`：`tmem_load_atom_o`，`tOtL_s`，`tOrL_s`。 [gqa_decode_paged.py 第 1635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1635)

<a id="args-0ce2732b32a696"></a> `HadamardTransform.kernel`：`tail_store_copy`，`tOrO`，`tOgO`。 [hadamard.py 第 790 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L790)

<a id="args-c31a9195f63c49"></a> `HadamardTransform.kernel`：`tail_store_copy`，`tOrO`，`tOgO`，`pred=tOpO`。 [hadamard.py 第 795 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L795)

<a id="args-6be8bda7b767da"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [kda_fully_fused_sm100_wip.py 第 5214 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5214)

<a id="args-081e3b163cb2a8"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [kda_fully_fused_sm100_wip.py 第 5203 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5203)

<a id="args-e2cab7861c407f"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`D_tiled_copy`，`tOsDInv`，`tOrDInv_cv`。 [kda_fully_fused_sm100_wip.py 第 5202 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5202)

<a id="args-d942f8ff51e5d7"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`O_tiled_copy`，`tOrO_f16`，`tOsO`。 [kda_fully_fused_sm100_wip.py 第 5220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5220)

<a id="args-4ad315fc182482"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [kda_fully_fused_sm100_wip.py 第 5352 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5352)

<a id="args-a4d95b2f7f3e7e"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [kda_fully_fused_sm100_wip.py 第 5340 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5340)

<a id="args-a88f49d4671b3c"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`D_tiled_copy`，`tOsDInv`，`tOrDInv_cv`。 [kda_fully_fused_sm100_wip.py 第 5339 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5339)

<a id="args-77a028de45ead0"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`O_tiled_r2s`，`tOrO_cvt_cv`，`tOsO`。 [kda_fully_fused_sm100_wip.py 第 5367 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5367)

<a id="args-fd3da41e6f4001"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`O_tiled_s2r`，`tOsO_s`，`tOrO_red_cv`。 [kda_fully_fused_sm100_wip.py 第 5377 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5377)

<a id="args-2b777afced0bce"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`A_tiled_copy`，`tOsAInv`，`tOrAInv_cv`。 [kda_fully_fused_sm100_wip.py 第 5092 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5092)

<a id="args-5b82610a01fdfb"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`C_tiled_copy`，`tOsC`，`tOrC_cv`。 [kda_fully_fused_sm100_wip.py 第 5075 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5075)

<a id="args-ab42c4554e0c19"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`D_tiled_copy`，`tDInv_src`，`tDInv_dst`。 [kda_fully_fused_sm100_wip.py 第 5081 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5081)

<a id="args-d5ed26e00aa7af"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`O_tiled_copy`，`tOrO_src`，`tOsO_dst`。 [kda_fully_fused_sm100_wip.py 第 5124 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5124)

<a id="args-a0c368e8eb39f9"></a> `KDAChunkwise.kernel`：`G_Kt_tiled_copy`，`tGsGfirst_0_j_kt`，`tGrGfirst_0_j_kt_cv`。 [kda_fully_fused_sm100_wip.py 第 3518 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3518)

<a id="args-fbb76126c8ff53"></a> `KDAChunkwise.kernel`：`G_Kt_tiled_copy`，`tGsGfirst_1_j_kt`，`tGrGfirst_1_j_kt_cv`。 [kda_fully_fused_sm100_wip.py 第 3769 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3769)

<a id="args-40681406ccf3ac"></a> `KDAChunkwise.kernel`：`G_Kt_tiled_copy`，`tGsGfirst_2_j_kt`，`tGrGfirst_2_j_kt_cv`。 [kda_fully_fused_sm100_wip.py 第 3880 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3880)

<a id="args-6adc533817c6b6"></a> `KDAChunkwise.kernel`：`G_Kt_tiled_copy`，`tGsGfirst_3_j_kt`，`tGrGfirst_3_j_kt_cv`。 [kda_fully_fused_sm100_wip.py 第 3610 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3610)

<a id="args-ecc42baf825738"></a> `KDAChunkwise.kernel`：`atom=tma_atom_g`，`src=tGgG[None, idx, 0]`，`dst=tGsG[None, g_handle.index]`，`tma_bar_ptr=g_handle.barrier`。 [kda_fully_fused_sm100_wip.py 第 1593 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1593)

<a id="args-360370652ab517"></a> `KDAChunkwise.kernel`：`atom=tma_atom_k`，`src=tKgK[None, idx, 0]`，`dst=tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`。 [kda_fully_fused_sm100_wip.py 第 1615 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1615)

<a id="args-9d92400ef83b17"></a> `KDAChunkwise.kernel`：`atom=tma_atom_q`，`src=tQgQ[None, idx, 0]`，`dst=tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [kda_fully_fused_sm100_wip.py 第 1604 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1604)

<a id="args-5c4fb89595c7ae"></a> `KDAChunkwise.kernel`：`atom=tma_atom_v`，`src=tVgV[None, 0, idx]`，`dst=tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [kda_fully_fused_sm100_wip.py 第 1628 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1628)

<a id="args-94134b3af0a771"></a> `KDAChunkwise.kernel`：`tiled_copy_r2s_o`，`tRS_rO`，`tRS_sO[None, None, None, smem_o_handle.index]`。 [kda_fully_fused_sm100_wip.py 第 2778 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2778)

<a id="args-da9f6fa8de57fd"></a> `KDAChunkwise.kernel`：`tiled_copy_t2r_kv`，`tTR_tKVi`，`tTR_rKV`。 [kda_fully_fused_sm100_wip.py 第 2684 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2684)

<a id="args-ad32735f5c5a79"></a> `KDAChunkwise.kernel`：`tiled_copy_t2r_pv`，`tTR_tAcc_pv_i`，`tTR_rAcc_pv`。 [kda_fully_fused_sm100_wip.py 第 2650 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2650)

<a id="args-59ae6a663378c7"></a> `KDAChunkwise.kernel`：`tiled_copy_t2r_sq`，`tTR_tAcc_ks_i`，`tTR_rAcc_pv`。 [kda_fully_fused_sm100_wip.py 第 2606 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2606)

<a id="args-551f01a1b2f479"></a> `KDAChunkwise.kernel`：`tiled_copy_t2r_sq`，`tTR_tAcc_sq_i`，`tTR_rAcc_sq`。 [kda_fully_fused_sm100_wip.py 第 2762 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2762)

<a id="args-ed11c159cc8ba4"></a> `KDAChunkwise.kernel`：`tiled_load_g_half`，`tQsG_h[half_idx][None, None, None, g_stage_idx]`，`tQrG_half_cv`。 [kda_fully_fused_sm100_wip.py 第 2459 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2459)

<a id="args-5acfc8adc4744f"></a> `KDAChunkwise.kernel`：`tiled_load_kk`，`thr_load_kk.partition_S(sKK_inv_curr)`，`tKKrKK`。 [kda_fully_fused_sm100_wip.py 第 3978 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3978)

<a id="args-b235c4562ea92f"></a> `KDAChunkwise.kernel`：`tiled_load_qk`，`thr_load_qk.partition_S(sQK_curr)`，`tQKrQK`。 [kda_fully_fused_sm100_wip.py 第 3977 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3977)

<a id="args-c133ed5efdf1a2"></a> `KDAChunkwise.kernel`：`tiled_load_qk_half`，`tQsK_h[half_idx][None, None, None, k_stage_idx]`，`tQrK_half_cv`。 [kda_fully_fused_sm100_wip.py 第 2548 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2548)

<a id="args-8c7ce242ec801c"></a> `KDAChunkwise.kernel`：`tiled_load_qk_half`，`tQsQ_h[half_idx][None, None, None, q_stage_idx]`，`tQrQ_half_cv`。 [kda_fully_fused_sm100_wip.py 第 2482 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2482)

<a id="args-c69ca3f9bb54c9"></a> `KDAChunkwise.kernel`：`tiled_r2s_KK`，`tRS_rKK`，`tRS_sKKi`。 [kda_fully_fused_sm100_wip.py 第 3027 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3027)

<a id="args-52791ba767dc68"></a> `KDAChunkwise.kernel`：`tiled_r2s_P`，`tRS_rP`，`tRS_sPi`。 [kda_fully_fused_sm100_wip.py 第 3217 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3217)

<a id="args-fba84b8cb2a6a4"></a> `KDAChunkwise.kernel`：`tiled_r2s_pseudo_v`，`tRS_rPseudoV`，`tRS_sPseudoV[None, None, None, pseudo_v_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2662 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2662)

<a id="args-294fef90e2a124"></a> `KDAChunkwise.kernel`：`tiled_s2r_g`，`tRS_sG[None, None, None, g_stage_idx]`，`tRS_rG`。 [kda_fully_fused_sm100_wip.py 第 2858 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2858)

<a id="args-e4bf51f0d6748b"></a> `KDAChunkwise.kernel`：`tiled_s2r_g_bf16`，`tRS_rG_bf16`，`tRS_sG_bf16[None, None, None, kt2_handle.index]`。 [kda_fully_fused_sm100_wip.py 第 2960 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2960)

<a id="args-b0ba265372e707"></a> `KDAChunkwise.kernel`：`tiled_s2r_k`，`tRS_rK`，`tRS_sK[None, None, None, k_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2949 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2949)

<a id="args-cce775bf17375b"></a> `KDAChunkwise.kernel`：`tiled_s2r_k`，`tRS_sK[None, None, None, k_stage_idx]`，`tRS_rK`。 [kda_fully_fused_sm100_wip.py 第 2882 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2882)

<a id="args-7d78b0c09fd88c"></a> `KDAChunkwise.kernel`：`tiled_s2r_q`，`tRS_rQ`，`tRS_sQ[None, None, None, q_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2969 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2969)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
