# cute.copy · 调用时的参数与作用域（8）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-779b98bf11b938"></a> `KDAChunkwise.kernel`：`tiled_s2r_q`，`tRS_sQ[None, None, None, q_stage_idx]`，`tRS_rQ`。 [kda_fully_fused_sm100_wip.py 第 2870 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2870)

<a id="args-b882b50957e893"></a> `KDAChunkwise.kernel`：`tiled_s2r_v`，`tRS_rV`，`tRS_sV[None, None, None, v2_handle.index]`。 [kda_fully_fused_sm100_wip.py 第 2629 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2629)

<a id="args-633da006a484ef"></a> `KDAChunkwise.kernel`：`tiled_s2r_v`，`tRS_rV`，`tRS_sV[None, None, None, v_handle.index]`。 [kda_fully_fused_sm100_wip.py 第 3135 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3135)

<a id="args-728638ffdf637a"></a> `KDAChunkwise.kernel`：`tiled_s2r_v`，`tRS_sV[None, None, None, v_handle.index]`，`tRS_rV`。 [kda_fully_fused_sm100_wip.py 第 2589 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2589)

<a id="args-39891cd9c6f3dd"></a> `KDAChunkwise.kernel`：`tiled_store_kk`，`thr_store_kk.retile(tKKrKK)`，`thr_store_kk.partition_D(sKK_inv_curr)`。 [kda_fully_fused_sm100_wip.py 第 3987 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3987)

<a id="args-7a9e2cf4d838a6"></a> `KDAChunkwise.kernel`：`tiled_store_qk`，`thr_store_qk.retile(tQKrQK)`，`thr_store_qk.partition_D(sQK_curr)`。 [kda_fully_fused_sm100_wip.py 第 3986 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3986)

<a id="args-b6a399ea7fc02e"></a> `KDAChunkwise.kernel`：`tiled_store_qk_half`，`tQrK_half_cv_src`，`tQsQKS_h[half_idx][None, None, None, k_scaled2_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2736 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2736)

<a id="args-2f48d29f3125d6"></a> `KDAChunkwise.kernel`：`tiled_store_qk_half`，`tQrK_half_cv_src`，`tQsQKS_h[half_idx][None, None, None, k_scaled_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2565 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2565)

<a id="args-6869047cf28881"></a> `KDAChunkwise.kernel`：`tiled_store_qk_half`，`tQrQ_half_cv_src`，`tQsQKS_h[half_idx][None, None, None, q_scaled_stage_idx]`。 [kda_fully_fused_sm100_wip.py 第 2499 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2499)

<a id="args-16a30c42b09a8b"></a> `KDAChunkwise.kernel`：`tiled_t2r_KK`，`tTR_tKK[None, None, None, mma_kk_handle.index]`，`tTR_rKK`。 [kda_fully_fused_sm100_wip.py 第 3010 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3010)

<a id="args-d2f8539817a042"></a> `KDAChunkwise.kernel`：`tiled_t2r_S`，`tTR_tSi`，`tTR_rS`。 [kda_fully_fused_sm100_wip.py 第 3203 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3203)

<a id="args-9211ef18f1101c"></a> `KDAChunkwise.kernel`：`tma_atom_o`，`bSG_sO[None, smem_o_handle.index]`，`bSG_gO[None, 0, 0, 0, idx]`。 [kda_fully_fused_sm100_wip.py 第 4125 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4125)

<a id="args-949e1e3d9d9bfa"></a> `KDAChunkwise.kernel`：`tma_atom_o`，`bSG_sO[None, smem_o_handle.index]`，`bSG_gO[None, 0, 0, 0, idx]`，`tma_desc_ptr=self._tensormap_mgr.get_tensormap_ptr(ws_desc_ptr, cute.AddressSpace.generic)`。 [kda_fully_fused_sm100_wip.py 第 4118 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4118)

<a id="args-8c4837eaf53ef1"></a> `KDAChunkwise.kernel`：`tmem_store_kv`，`tmem_store_rAccKV`，`init_tmem_store_tAccKVi`。 [kda_fully_fused_sm100_wip.py 第 2407 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2407)

<a id="args-1ec03a9fb52c08"></a> `KDAChunkwise.kernel`：`tmem_store_kv`，`tmem_store_rAccKV`，`tmem_store_tAccKVi`。 [kda_fully_fused_sm100_wip.py 第 2814 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2814)

<a id="args-263d4f7fb4329a"></a> `KDAChunkwise.kernel`：`tmem_store_kv_f32`，`tmem_store_rKV`，`init_tmem_store_tKVi`。 [kda_fully_fused_sm100_wip.py 第 2400 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2400)

<a id="args-ae6c361365331f"></a> `KDAChunkwise.kernel`：`tmem_store_kv_f32`，`tmem_store_rKV`，`tmem_store_tKVi`。 [kda_fully_fused_sm100_wip.py 第 2694 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2694)

<a id="args-d04d8c36841e0c"></a> `KDAChunkwise.load_row_mat8x8`：`copy_atom_s2r_x`，`mat[idx, None]`，`row_tensor[None]`。 [kda_fully_fused_sm100_wip.py 第 4957 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4957)

<a id="args-1ebf6a38a72b68"></a> `KDAChunkwise.r2s_subchunk_acc`：`tiled_copy`，`tRsrc_cvt`，`tSdst_r_c`。 [kda_fully_fused_sm100_wip.py 第 5717 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5717)

<a id="args-b3234e11babb3e"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`g_tiled_copy`，`tQKsG`，`tQKrG_cv`。 [kda_fully_fused_sm100_wip.py 第 5618 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5618)

<a id="args-41be3572e2a563"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`g_tiled_copy`，`tQKsGfirst`，`tQKrGfirst_cv`。 [kda_fully_fused_sm100_wip.py 第 5625 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5625)

<a id="args-f212fba6be3f0d"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`q_k_tiled_copy`，`tQKsK`，`tQKrK_cv`。 [kda_fully_fused_sm100_wip.py 第 5643 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5643)

<a id="args-1327b9f54da3f0"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`q_k_tiled_copy`，`tQKsQ`，`tQKrQ_cv`。 [kda_fully_fused_sm100_wip.py 第 5642 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5642)

<a id="args-e2956c1a0929ca"></a> `KDAChunkwise.s2r_compute_subchunk_operand_B`：`g_tiled_copy`，`tQKsG`，`tQKrG_cv`。 [kda_fully_fused_sm100_wip.py 第 5676 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5676)

<a id="args-c5b421e22c2736"></a> `KDAChunkwise.s2r_compute_subchunk_operand_B`：`kt_tiled_copy`，`tQKsKt`，`tQKrKt_cv`。 [kda_fully_fused_sm100_wip.py 第 5689 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5689)

<a id="args-0743263375440e"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`tiled_r2s_x`，`tXrX_bf16`，`tXsX_r2s`。 [kda_fully_fused_sm100_wip.py 第 4894 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4894)

<a id="args-2c65e043efa75e"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`tiled_s2r_x`，`tXsX_s2r`，`tXrX_s2r`。 [kda_fully_fused_sm100_wip.py 第 4865 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4865)

<a id="args-f47a3335a5a4d8"></a> `KDAChunkwise.store_row_mat8x8`：`copy_atom`，`row_bf16[None]`，`mat[idx, None]`。 [kda_fully_fused_sm100_wip.py 第 4978 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4978)

<a id="args-19c4feecaed1de"></a> `LayerNormKernel.kernel`：`copy_atom_load`，`tXgX`，`tXrX`，`pred=tXpX`。 [layernorm.py 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L190)

<a id="args-238dcf69640bad"></a> `LayerNormKernel.kernel`：`copy_atom_load`，`tXrY`，`tXgY`，`pred=tXpX`。 [layernorm.py 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L252)

<a id="args-a98ab2f32b334b"></a> `LinearAttentionChunkwise.kernel`：`atom=tma_atom_k`，`src=tKgK[None, idx, 0]`，`dst=tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`。 [linear_attn_sm100.py 第 1019 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1019)

<a id="args-65e711a5095766"></a> `LinearAttentionChunkwise.kernel`：`atom=tma_atom_q`，`src=tQgQ[None, idx, 0]`，`dst=tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [linear_attn_sm100.py 第 1008 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1008)

<a id="args-2c2019148fdf20"></a> `LinearAttentionChunkwise.kernel`：`atom=tma_atom_v`，`src=tVgV[None, 0, idx]`，`dst=tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [linear_attn_sm100.py 第 1030 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1030)

<a id="args-0544a1f1c2f474"></a> `LinearAttentionChunkwise.kernel`：`tiled_copy_r2s_o`，`tRS_rO`，`tRS_sO[None, None, None, smem_o_handle.index]`。 [linear_attn_sm100.py 第 1383 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1383)

<a id="args-d02c35b73ff37c"></a> `LinearAttentionChunkwise.kernel`：`tiled_copy_t2r_kv`，`tTR_tKVi`，`tTR_rKV`。 [linear_attn_sm100.py 第 1305 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1305)

<a id="args-685289ae86d6d2"></a> `LinearAttentionChunkwise.kernel`：`tiled_copy_t2r_pv`，`tTR_tAcc_pv_i`，`tTR_rAcc_pv`。 [linear_attn_sm100.py 第 1361 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1361)

<a id="args-cbd22e46abfeca"></a> `LinearAttentionChunkwise.kernel`：`tiled_copy_t2r_sq`，`tTR_tAcc_sq_i`，`tTR_rAcc_sq`。 [linear_attn_sm100.py 第 1370 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1370)

<a id="args-e137576f33a47a"></a> `LinearAttentionChunkwise.kernel`：`tiled_r2s_P`，`tRS_rP`，`tRS_sPi`。 [linear_attn_sm100.py 第 1347 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1347)

<a id="args-27c47346e9400f"></a> `LinearAttentionChunkwise.kernel`：`tiled_t2r_S`，`tTR_tSi`，`tTR_rS`。 [linear_attn_sm100.py 第 1335 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1335)

<a id="args-1617d77c83e4b9"></a> `LinearAttentionChunkwise.kernel`：`tma_atom_o`，`bSG_sO[None, smem_o_handle.index]`，`bSG_gO[None, 0, 0, 0, idx]`。 [linear_attn_sm100.py 第 1423 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1423)

<a id="args-c0f349019e7033"></a> `LinearAttentionChunkwise.kernel`：`tmem_store_kv`，`tmem_store_rAccKV`，`tmem_store_tAccKVi`。 [linear_attn_sm100.py 第 1319 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1319)

<a id="args-4c2703d9f84b79"></a> `LinearAttentionChunkwiseDecay.kernel`：`atom=tma_atom_k`，`src=tKgK[None, idx, 0]`，`dst=tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`。 [lightning_attn_sm100.py 第 1330 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1330)

<a id="args-e3d1eb45c9106b"></a> `LinearAttentionChunkwiseDecay.kernel`：`atom=tma_atom_q`，`src=tQgQ[None, idx, 0]`，`dst=tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [lightning_attn_sm100.py 第 1321 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1321)

<a id="args-12d31a5ade7656"></a> `LinearAttentionChunkwiseDecay.kernel`：`atom=tma_atom_v`，`src=tVgV[None, 0, idx]`，`dst=tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [lightning_attn_sm100.py 第 1339 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1339)

<a id="args-7f0efe4df7693e"></a> `LinearAttentionChunkwiseDecay.kernel`：`gmem_tiled_copy_o`，`tOrO[None, None, rest_c]`，`tOgO[None, None, rest_c]`。 [lightning_attn_sm100.py 第 2105 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2105)

<a id="args-0cef78fb100881"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_copy_r2s_o`，`tRS_rO`，`tRS_sO[None, None, None, smem_o_handle.index]`。 [lightning_attn_sm100.py 第 1910 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1910)

<a id="args-7c02a19f6b9f0b"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_copy_t2r_kv`，`tTR_tKVi`，`tTR_rKV`。 [lightning_attn_sm100.py 第 1801 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1801)

<a id="args-614be7a10ce442"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_copy_t2r_pv`，`tTR_tAcc_pv_i`，`tTR_rAcc_pv`。 [lightning_attn_sm100.py 第 1880 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1880)

<a id="args-61733b286b2cc1"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_copy_t2r_sq`，`tTR_tAcc_sq_i`，`tTR_rAcc_sq`。 [lightning_attn_sm100.py 第 1888 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1888)

<a id="args-9a99ad90f63267"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_load_k_half`，`tKsK_s2r_h[half_idx][None, None, None, k_stage_idx]`，`tKrK_half_cv`。 [lightning_attn_sm100.py 第 1827 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1827)

<a id="args-f223aa7208b83c"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_r2s_P`，`tRS_rP`，`tRS_sPi`。 [lightning_attn_sm100.py 第 1869 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1869)

<a id="args-caeb8b8e463c0e"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_store_k_half`，`tKrK_half_cv_dst`，`tKsK_r2s_h_weighted[half_idx][None, None, None, 0]`。 [lightning_attn_sm100.py 第 1839 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1839)

<a id="args-020c2e7416703e"></a> `LinearAttentionChunkwiseDecay.kernel`：`tiled_t2r_S`，`tTR_tSi`，`tTR_rS`。 [lightning_attn_sm100.py 第 1852 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1852)

<a id="args-62f9883cba2c76"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_atom_o`，`bSG_sO[None, smem_o_handle.index]`，`bSG_gO[None, 0, 0, 0, idx]`。 [lightning_attn_sm100.py 第 2069 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2069)

<a id="args-eb42c81889213e"></a> `LinearAttentionChunkwiseDecay.kernel`：`tmem_store_kv`，`tmem_store_rAccKV`，`init_tmem_store_tAccKVi`。 [lightning_attn_sm100.py 第 1762 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1762)

<a id="args-d650e0e1b4d218"></a> `LinearAttentionChunkwiseDecay.kernel`：`tmem_store_kv`，`tmem_store_rAccKV`，`tmem_store_tAccKVi`。 [lightning_attn_sm100.py 第 1808 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1808)

<a id="args-852a0f39ed753e"></a> `LinearAttentionChunkwiseDecay.kernel`：`tmem_store_kv_f32`，`tmem_store_rKV`，`init_tmem_store_tKVi`。 [lightning_attn_sm100.py 第 1770 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1770)

<a id="args-d2a77d1bb61fe6"></a> `LinearAttentionChunkwiseDecay.kernel`：`tmem_store_kv_f32`，`tmem_store_rKV`，`tmem_store_tKVi_f32`。 [lightning_attn_sm100.py 第 1814 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1814)

<a id="args-8cb2fccbe62304"></a> `LoaderRole.load_tile`：`tma_atom`，`src_global`，`dst_smem[None, handle.index]`，`tma_bar_ptr=handle.barrier`。 [loader_tma.py 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L133)

<a id="args-36dc25b598b6c6"></a> `LoaderRole.run`：`tma_atom_k`，`tKgK[None, kv_coord]`，`tKsK[None, k_handle_producer.index]`，`tma_bar_ptr=k_handle_producer.barrier`。 [loader_tma.py 第 278 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L278)

<a id="args-1ec220ba109feb"></a> `LoaderRole.run`：`tma_atom_q`，`tQgQ[None, q0_coord]`，`tQsQ[None, q0_handle_producer.index]`，`tma_bar_ptr=q0_handle_producer.barrier`。 [loader_tma.py 第 262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L262)

<a id="args-a94ce149685e07"></a> `LoaderRole.run`：`tma_atom_q`，`tQgQ[None, q1_coord]`，`tQsQ[None, q1_handle_producer.index]`，`tma_bar_ptr=q1_handle_producer.barrier`。 [loader_tma.py 第 287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L287)

<a id="args-3088758470b016"></a> `LoaderRole.run`：`tma_atom_v`，`tVgV[None, kv_coord]`，`tVsV[None, v_handle_producer.index]`，`tma_bar_ptr=v_handle_producer.barrier`。 [loader_tma.py 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L295)

<a id="args-a67954ad78d10a"></a> `MLAComputeRole.exchange_p_cor_metadata`：`corr_tmem_store_tiled_copy`，`rCor`，`tCor_for_copy[None, None, None, p_cor_handle.index]`。 [mla_compute.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L165)

<a id="args-b0283aaee2e343"></a> `MLAComputeRole.softmax`：`smem_tiled_copy`，`rP_copy_view`，`sP_copy_view`。 [mla_compute.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L417)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
