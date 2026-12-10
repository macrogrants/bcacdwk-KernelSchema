# cute.copy · 调用时的参数与作用域（13）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a2670c774e2e24"></a> `dKGemmKernel.kernel`：`tma_atom_Q`，`tBgQ_slice[None, n_tile, 0]`，`tBsQ[None, n_tile]`，`tma_bar_ptr=Q_load_barrier`，`mcast_mask=b_full_mcast_mask`。 [flash_bwd_mla_dk_sm100.py 第 730 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L730)

<a id="args-72a742c3ba2ace"></a> `dKGemmKernel.kernel`：`tma_atom_dS`，`tAgdS_slice[None, m_tile, 0]`，`tAsdS[None, dS_handle.index]`，`tma_bar_ptr=dS_handle.barrier`，`mcast_mask=a_full_mcast_mask`。 [flash_bwd_mla_dk_sm100.py 第 715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L715)

<a id="args-605268e5ae1aee"></a> `dQdQvGemmKernel.kernel`：`tiled_copy_dQ_r2s`，`tRS_rdQ`，`tRS_sdQ[None, None, None, epi_buffer_k]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1138)

<a id="args-8342fda7d3f358"></a> `dQdQvGemmKernel.kernel`：`tiled_copy_dQ_t2r`，`tTR_dQtAcc_mn`，`tTR_dQrAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1124 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1124)

<a id="args-47005d9ef0dc21"></a> `dQdQvGemmKernel.kernel`：`tiled_copy_dQv_r2s`，`tRS_rdQv`，`tRS_sdQv[None, None, None, epi_buffer]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1104 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1104)

<a id="args-b3b198c55fbceb"></a> `dQdQvGemmKernel.kernel`：`tiled_copy_dQv_t2r`，`tTR_dQvtAcc_mn`，`tTR_dQvrAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1095 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1095)

<a id="args-8620b08359eba4"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dQ`，`bSG_sdQ[None, epi_buffer_k]`，`bSG_gdQ[None, subtile_idx]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1150 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1150)

<a id="args-7028d85eefeaf5"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dQv`，`bSG_sdQv[None, epi_buffer]`，`bSG_gdQv[None, subtile_idx]`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1111)

<a id="args-8b1f44f3dff0f1"></a> `dQdQvGemmKernel.kernel`：`tma_atom_dS`，`tdSgdS_slice[None, k_tile]`，`tdSsdS[None, index_dS]`，`tma_bar_ptr=pipeline_dS.producer_get_barrier(producer_state_dS)`，`mcast_mask=dS_full_mcast_mask`。 [flash_bwd_mla_dq_dqv_sm100.py 第 716 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L716)

<a id="args-2bbcd7002fab6f"></a> `gather_k_get_copy_fn.copy_fn`：`thr_copy_A`，`tAmA[None, m, k_idx[k]]`，`tAsA[(None, m, k), dst_idx]`，`pred=None if const_expr(tApA_k_pred is None) else tApA_k_pred[None, k]`。 [copy_utils.py 第 1375 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1375)

<a id="args-3f6f7cf9488ccf"></a> `gather_m_get_copy_fn.copy_fn`：`thr_copy_A`，`mA_row[None, ki]`，`tAsA[(None, m), dst_idx]`，`pred=tApA_k`。 [copy_utils.py 第 1270 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1270)

<a id="args-5abc142f1c824b"></a> `gdn_decode_kernel_big_batch_nontranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [gdn_decode_nontranspose.py 第 359 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L359)

<a id="args-507a8b0ffc73b2"></a> `gdn_decode_kernel_big_batch_pretranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [gdn_decode_pretranspose.py 第 501 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L501)

<a id="args-dc8737e89f65e7"></a> `gdn_decode_kernel_small_batch_nontranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [gdn_decode_nontranspose.py 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L129)

<a id="args-13e09c9fff52e7"></a> `gdn_decode_kernel_small_batch_pretranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [gdn_decode_pretranspose.py 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L189)

<a id="args-32619251bd6ef4"></a> `gemm`：`smem_thr_copy_A`，`tCsA[None, None, 0]`，`tCrA_copy_view[None, None, 0]`。 [ampere_helpers.py 第 68 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L68)

<a id="args-431bbc39cbfd82"></a> `gemm`：`smem_thr_copy_A`，`tCsA[None, None, k + 1]`，`tCrA_copy_view[None, None, k + 1]`。 [ampere_helpers.py 第 74 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L74)

<a id="args-c50990b8d2cdda"></a> `gemm`：`smem_thr_copy_B`，`tCsB[None, None, 0]`，`tCrB_copy_view[None, None, 0]`。 [ampere_helpers.py 第 70 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L70)

<a id="args-36db6a621f8b57"></a> `gemm`：`smem_thr_copy_B`，`tCsB[None, None, k + 1]`，`tCrB_copy_view[None, None, k + 1]`。 [ampere_helpers.py 第 78 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L78)

<a id="args-a8bfd3618a42a4"></a> `gemm_rs`：`smem_thr_copy_B`，`tCsB[None, None, 0]`，`tCrB_copy_view[None, None, 0]`。 [ampere_helpers.py 第 97 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L97)

<a id="args-6fd636e963a386"></a> `gemm_rs`：`smem_thr_copy_B`，`tCsB[None, None, k + 1]`，`tCrB_copy_view[None, None, k + 1]`。 [ampere_helpers.py 第 100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L100)

<a id="args-7ce37cc3f00e86"></a> `kernel`：`atom`，`src[None, blk]`，`s[None, ps.index]`，`mbar_ptr=pipe.producer_get_barrier(ps)`。 [racecheck_repro_1d_bulk.py 第 46 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_bulk.py#L46)

<a id="args-a63835a26de593"></a> `kernel`：`simt_atom`，`tCrC`，`tDgC[None, None, None, i]`。 [dense_gemm_4.py 第 401 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L401)

<a id="args-79cee013b3e1d7"></a> `kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [dense_gemm_5.py 第 481 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L481)

<a id="args-2e45c6f5512183"></a> `kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, epi_state.index]`。 [dense_gemm_7min.py 第 507 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L507)

<a id="args-0d9c238b276df2"></a> `kernel`：`tma_atom`，`tma_g[None, blk]`，`tma_s[None, ps.index]`，`tma_bar_ptr=pipe.producer_get_barrier(ps)`。 [racecheck_repro_1d_tensor.py 第 51 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/AI/racecheck_repro_1d_tensor.py#L51)

<a id="args-74efd81a19ae80"></a> `kernel`：`tma_atom_a`，`tAgA[None, ab_empty.count]`，`tAsA[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm_3.py 第 301 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L301)

<a id="args-a3abb763e93c3f"></a> `kernel`：`tma_atom_a`，`tAgA[None, ab_producer_handle.count]`，`tAsA[None, ab_producer_handle.index]`，`tma_bar_ptr=ab_producer_handle.barrier`。 [dense_gemm_2.py 第 252 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L252)

<a id="args-f31fff72171862"></a> `kernel`：`tma_atom_a`，`tAgA[None, mma_coord_mnk[0], k_tile_idx]`，`tAsA[None, 0]`，`tma_bar_ptr=ab_mbar_full`。 [dense_gemm_1.py 第 335 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L335)

<a id="args-eeba694aba684a"></a> `kernel`：`tma_atom_a`，`tAgA_slice[None, ab_empty.count]`，`tAsA[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm_7.py 第 475 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L475)

<a id="args-72eece6acc158f"></a> `kernel`：`tma_atom_a`，`tAgA_slice[None, ab_producer_state.count]`，`tAsA[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm_7min.py 第 409 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L409)

<a id="args-fcd3e8f16a628b"></a> `kernel`：`tma_atom_b`，`tBgB[None, ab_empty.count]`，`tBsB[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm_3.py 第 308 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L308)

<a id="args-a63fa0b63729d7"></a> `kernel`：`tma_atom_b`，`tBgB[None, ab_producer_handle.count]`，`tBsB[None, ab_producer_handle.index]`，`tma_bar_ptr=ab_producer_handle.barrier`。 [dense_gemm_2.py 第 258 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L258)

<a id="args-9de3d67c5c4316"></a> `kernel`：`tma_atom_b`，`tBgB[None, mma_coord_mnk[1], k_tile_idx]`，`tBsB[None, 0]`，`tma_bar_ptr=ab_mbar_full`。 [dense_gemm_1.py 第 341 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L341)

<a id="args-4c9fc8052f1402"></a> `kernel`：`tma_atom_b`，`tBgB_slice[None, ab_empty.count]`，`tBsB[None, ab_empty.index]`，`tma_bar_ptr=ab_empty.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm_7.py 第 482 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L482)

<a id="args-cbcfc6b72e52e5"></a> `kernel`：`tma_atom_b`，`tBgB_slice[None, ab_producer_state.count]`，`tBsB[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm_7min.py 第 416 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L416)

<a id="args-6a0e08bdc8c9c5"></a> `kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, subtile_idx]`。 [dense_gemm_5.py 第 488 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L488)

<a id="args-1cbf7974e023b7"></a> `kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC_tile[None, subtile_idx]`。 [dense_gemm_7.py 第 607 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L607)

<a id="args-dfdf00c4a30202"></a> `kernel`：`tma_atom_c`，`bSG_sC[None, epi_state.index]`，`bSG_gC_tile[None, subtile_idx]`。 [dense_gemm_7min.py 第 516 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L516)

<a id="args-cce55296e38dd5"></a> `kernel`：`tmem_tiled_copy`，`tDtC[None, None, None, i]`，`tCrAcc`。 [dense_gemm_4.py 第 399 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L399)

<a id="args-cf231c61568749"></a> `kernel`：`tmem_tiled_copy`，`tDtC[None, None, i]`，`tCrAcc`。 [dense_gemm_2.py 第 298 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L298)

<a id="args-84bd11a658b2d9"></a> `kernel`：`tmem_tiled_copy`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_gemm_5.py 第 473 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L473)

<a id="args-cc644228786ef3"></a> `kernel`：`tmem_tiled_copy`，`tTRtC[None, None, None, i]`，`tCrAcc`。 [dense_gemm_1.py 第 411 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L411)

<a id="args-0dd2b50035adcd"></a> `la_decode_kernel_big_batch_pretranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [la_decode.py 第 316 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L316)

<a id="args-fe510c761d1d50"></a> `la_decode_kernel_small_batch_pretranspose`：`tiled_copy_load`，`thr_gSrc`，`thr_sData`。 [la_decode.py 第 154 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L154)

<a id="args-3d62f181603a34"></a> `load_h_chunk_async`：`atom_async_copy`，`tS`，`tD`。 [recurrent_kda.py 第 168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L168)

<a id="args-556aae8fcfc8d6"></a> `load_qkvg_async`：`atom_async`，`thr_copy.partition_S(g_head)`，`thr_copy.partition_D(g_raw_sh)`。 [recurrent_kda.py 第 264 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L264)

<a id="args-fa5df6caaa8ef6"></a> `load_qkvg_async`：`atom_async`，`thr_copy.partition_S(k_head)`，`thr_copy.partition_D(k_raw_sh)`。 [recurrent_kda.py 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L252)

<a id="args-ee30987ecc6f30"></a> `load_qkvg_async`：`atom_async`，`thr_copy.partition_S(q_head)`，`thr_copy.partition_D(q_raw_sh)`。 [recurrent_kda.py 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L246)

<a id="args-f63c0fb517021e"></a> `load_qkvg_async`：`atom_async`，`thr_copy.partition_S(v_head)`，`thr_copy.partition_D(v_raw_sh)`。 [recurrent_kda.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L258)

<a id="args-13aac49f1e413a"></a> `load_s2r_retile`：`tiled_copy`，`src`，`tiled_copy.retile(dst)`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 190 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L190)

<a id="args-b02f81aae07638"></a> `load_t2r`：`tiled_copy`，`src`，`dst`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 208 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L208)

<a id="args-16ea0bb5212d2e"></a> `load_tensor_as_a`：`tiled_copy`，`tAsA`，`tArSrc_cv`。 [helpers.py 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L203)

<a id="args-a303e1fdafdce2"></a> `load_tensor_as_c`：`tiled_copy`，`tCsC`，`tCrSrc_cv`。 [helpers.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L169)

<a id="args-034584ada83a2e"></a> `s2t_get_copy_fn.copy_s2t`：`tiled_copy`，`src_partition[stage_coord]`，`dst_partition`，`loc=loc`，`ip=ip`，`None=new_kwargs`。 [copy_utils.py 第 1057 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1057)

<a id="args-0d50f891b36307"></a> `sgemm_kernel`：`c_copy_atom`，`tCrC`，`tCgC`。 [mma_atom.py 第 108 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L108)

<a id="args-5743b4264be278"></a> `sgemm_kernel`：`tiled_copy_a`，`tAgA[None, None, None, gmem_pipe_read]`，`tAsA[None, None, None, pipe]`。 [pipelining.py 第 71 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L71)

<a id="args-e558cf5d98d92d"></a> `sgemm_kernel`：`tiled_copy_a`，`tAgA[None, None, None, gmem_pipe_read]`，`tAsA[None, None, None, smem_pipe_write]`。 [pipelining.py 第 138 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L138)

<a id="args-fa630bbc8d5ddc"></a> `sgemm_kernel`：`tiled_copy_a`，`tAgA[None, None, None, tile_k_idx]`，`tAsA`。 [mma_atom.py 第 81 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L81)

<a id="args-84c656d5387691"></a> `sgemm_kernel`：`tiled_copy_b`，`tBgB[None, None, None, gmem_pipe_read]`，`tBsB[None, None, None, pipe]`。 [pipelining.py 第 76 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L76)

<a id="args-ed9596a75fd077"></a> `sgemm_kernel`：`tiled_copy_b`，`tBgB[None, None, None, gmem_pipe_read]`，`tBsB[None, None, None, smem_pipe_write]`。 [pipelining.py 第 155 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L155)

<a id="args-c6b017e41ffefa"></a> `sgemm_kernel`：`tiled_copy_b`，`tBgB[None, None, None, tile_k_idx]`，`tBsB`。 [mma_atom.py 第 86 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L86)

<a id="args-9d452fc40413b5"></a> `sr_cvt_copy`：`tiled_copy`，`src`，`dst`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 159 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L159)

<a id="args-a46b2d941751eb"></a> `store_h_smem_to_gmem`：`atom_store`，`tS`，`tD`。 [recurrent_kda.py 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L108)

<a id="args-776caccb0ef15c"></a> `tma_get_copy_fn.copy_tma`：`atom`，`src[None, src_idx]`，`dst[None, dst_idx]`，`None=new_kwargs`，`None=kwargs`。 [copy_utils.py 第 355 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L355)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
