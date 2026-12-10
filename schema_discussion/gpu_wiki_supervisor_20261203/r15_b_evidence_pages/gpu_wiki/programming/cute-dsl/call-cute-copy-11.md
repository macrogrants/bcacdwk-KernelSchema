# cute.copy · 调用时的参数与作用域（11）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-d8bd98557b8f4d"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [dense_gemm_persistent_prefetch.py 第 1211 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1211)

<a id="args-29cee07cfd5056"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [dense_gemm_persistent_prefetch.py 第 1198 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1198)

<a id="args-2a144dd36c92c4"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, subtile_idx]`。 [dense_gemm_persistent_prefetch.py 第 1220 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1220)

<a id="args-f0baf41a9d5b81"></a> `PersistentDenseGemmKernel.kernel`：`simt_atom`，`tTR_rC`，`tTR_gC[None, None, None, subtile_idx]`。 [gemm_allreduce_two_shot.py 第 1322 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1322)

<a id="args-fa764351a99b3e"></a> `PersistentDenseGemmKernel.kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [gemm_allreduce_two_shot.py 第 1279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1279)

<a id="args-9fe9020f455d32"></a> `PersistentDenseGemmKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [gemm_allreduce_two_shot.py 第 1265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1265)

<a id="args-8694bd42bff0cd"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_a`，`tAgA_slice[None, ab_producer_state.count]`，`tAsA[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=a_full_mcast_mask`。 [gemm_allreduce_two_shot.py 第 937 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L937)

<a id="args-2d384647076398"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_a`，`tAgA_slice[None, handle.count]`，`tAsA[None, handle.index]`，`tma_bar_ptr=handle.barrier`，`mcast_mask=a_full_mcast_mask`。 [dense_gemm_persistent.py 第 819 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L819)

<a id="args-de54f6d1e3b0fa"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_b`，`tBgB_slice[None, ab_producer_state.count]`，`tBsB[None, ab_producer_state.index]`，`tma_bar_ptr=ab_pipeline.producer_get_barrier(ab_producer_state)`，`mcast_mask=b_full_mcast_mask`。 [gemm_allreduce_two_shot.py 第 944 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L944)

<a id="args-82c5d7fa0dd8b3"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_b`，`tBgB_slice[None, handle.count]`，`tBsB[None, handle.index]`，`tma_bar_ptr=handle.barrier`，`mcast_mask=b_full_mcast_mask`。 [dense_gemm_persistent.py 第 826 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L826)

<a id="args-f91260d34a2eca"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_c`，`bSG_sC[None, c_buffer]`，`bSG_gC[None, subtile_idx]`。 [gemm_allreduce_two_shot.py 第 1299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1299)

<a id="args-b03997e9060c2f"></a> `QKRMSNormKernel.kernel`：`copy_atom_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [rmsnorm.py 第 632 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L632)

<a id="args-0289c5ec4b2dc2"></a> `QKRMSNormKernel.kernel`：`copy_atom_store`，`tXrO`，`tXgO`，`pred=tXpX`。 [rmsnorm.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L672)

<a id="args-f8d9a760be37f8"></a> `QKRMSNormKernel.kernel`：`copy_atom_sync`，`tWgW`，`tWrW`，`pred=tWpW`。 [rmsnorm.py 第 635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L635)

<a id="args-70424ad20dd5d2"></a> `QKRMSNormKernel.kernel`：`copy_atom_sync`，`tXgX`，`tXrX`，`pred=tXpX`。 [rmsnorm.py 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L643)

<a id="args-c12882909cc75e"></a> `RMSNormBackward.kernel`：`tma_atom_X`，`tXgX_tma[None, ahead_bidx]`，`tXsX_tma[None, producer_state.index]`，`tma_bar_ptr=pipe_bar`。 [rmsnorm.py 第 938 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L938)

<a id="args-d382b91e714768"></a> `RMSNormBackward.kernel`：`tma_atom_X`，`tXgX_tma[None, init_bidx]`，`tXsX_tma[None, producer_state.index]`，`tma_bar_ptr=pipe_bar`。 [rmsnorm.py 第 883 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L883)

<a id="args-1b2f16bd82988f"></a> `RMSNormBackward.kernel`：`tma_atom_dO`，`tXgdO_tma[None, ahead_bidx]`，`tXsdO_tma[None, producer_state.index]`，`tma_bar_ptr=pipe_bar`。 [rmsnorm.py 第 944 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L944)

<a id="args-74357dcabf3f58"></a> `RMSNormBackward.kernel`：`tma_atom_dO`，`tXgdO_tma[None, init_bidx]`，`tXsdO_tma[None, producer_state.index]`，`tma_bar_ptr=pipe_bar`。 [rmsnorm.py 第 889 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L889)

<a id="args-c168657af935d9"></a> `RMSNormFP4QuantKernel.kernel`：`copy_atom_load_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [rmsnorm_fp4quant.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L446)

<a id="args-a337a9ef9186ee"></a> `RMSNormKernel.kernel`：`copy_atom_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [rmsnorm.py 第 367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L367)

<a id="args-7848c8a2ef12a6"></a> `RMSNormKernel.kernel`：`copy_atom_store`，`tXrO`，`tXgO`，`pred=tXpX`。 [rmsnorm.py 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L411)

<a id="args-4a5f0556544f33"></a> `RMSNormKernel.kernel`：`copy_atom_sync`，`tWgW`，`tWrW`，`pred=tWpW`。 [rmsnorm.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L370)

<a id="args-1bfb2242de8b1d"></a> `RMSNormKernel.kernel`：`copy_atom_sync`，`tXgX`，`tXrX`，`pred=tXpX`。 [rmsnorm.py 第 378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L378)

<a id="args-ee66bd77a5b0df"></a> `RMSNormQuantKernel.kernel`：`copy_atom_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [rmsnorm.py 第 914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L914)

<a id="args-5e9356e2cde626"></a> `RMSNormQuantKernel.kernel`：`copy_atom_sync`，`tWgW`，`tWrW`，`pred=tWpW`。 [rmsnorm.py 第 917 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L917)

<a id="args-66dda6401c7b5c"></a> `RMSNormQuantKernel.kernel`：`copy_atom_sync`，`tXgX`，`tXrX`，`pred=tXpX`。 [rmsnorm.py 第 925 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L925)

<a id="args-f6206caf705448"></a> `SSDKernel._warp_epilog`：`s2r_atom_d`，`tRS_sD[d_coord]`，`tRS_rD`。 [ssd_kernel.py 第 1985 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1985)

<a id="args-abec6b58a7b312"></a> `SSDKernel._warp_epilog`：`s2r_atom_delta`，`tTR_sDeltaA[delta_coord]`，`tTR_rDeltaA`。 [ssd_kernel.py 第 1975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1975)

<a id="args-76e396195b036c"></a> `SSDKernel._warp_epilog`：`tiled_r2s_y`，`tRS_rY`，`tRS_sY[None, None, None, epi_buffer_idx]`。 [ssd_kernel.py 第 2081 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2081)

<a id="args-02aa9f921b8a6c"></a> `SSDKernel._warp_epilog`：`tiled_s2r_x`，`tSR_sX[x_coord]`，`tSR_rX`。 [ssd_kernel.py 第 1980 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1980)

<a id="args-9a481bcc656cde"></a> `SSDKernel._warp_epilog`：`tiled_t2r_inter2`，`tTR_tInter2[inter2_coord]`，`tTR_rInter`。 [ssd_kernel.py 第 1966 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1966)

<a id="args-dbf8c47662d7c5"></a> `SSDKernel._warp_epilog`：`tiled_t2r_intra2`，`tTR_tIntra[intra2_coord]`，`tTR_rIntra`。 [ssd_kernel.py 第 1958 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1958)

<a id="args-ef854cb1f4bf0e"></a> `SSDKernel._warp_epilog`：`tma_atom_y`，`bSG_sY[None, epi_buffer_idx]`，`bSG_gY[None, epi_m, epi_n, chunk]`。 [ssd_kernel.py 第 2141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2141)

<a id="args-026ec8a5d37cff"></a> `SSDKernel._warp_pre_inter`：`s2r_atom_cumsum`，`tBsDeltaA_s2r[delta_coord]`，`tBrDeltaA_s2r`。 [ssd_kernel.py 第 1463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1463)

<a id="args-6aa5b8fbf8ac04"></a> `SSDKernel._warp_pre_inter`：`s2r_atom_delta`，`tBsDelta_s2r[delta_coord]`，`tBrDelta_s2r`。 [ssd_kernel.py 第 1462 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1462)

<a id="args-6ae1d375b08a7c"></a> `SSDKernel._warp_pre_inter`：`tiled_r2s_b`，`tBrB_r2s`，`tBsB_r2s[inter1_b_coord]`。 [ssd_kernel.py 第 1520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1520)

<a id="args-569c5c0495e3a6"></a> `SSDKernel._warp_pre_inter`：`tiled_r2s_p_io`，`tRS_rP_io`，`tRS_sP_io[inter2_p_coord]`。 [ssd_kernel.py 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1427)

<a id="args-5253016d5545de"></a> `SSDKernel._warp_pre_inter`：`tiled_r2s_p_state`，`tRS_rP_state`，`tRS_sP_state[inter2_p_coord]`。 [ssd_kernel.py 第 1601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1601)

<a id="args-10befe177608c8"></a> `SSDKernel._warp_pre_inter`：`tiled_s2r_b`，`tBsB_s2r[b_coord]`，`tBrB_s2r`。 [ssd_kernel.py 第 1461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1461)

<a id="args-8bcd9151cddeea"></a> `SSDKernel._warp_pre_inter`：`tiled_s2r_p_state`，`tS2R_sP_state[istate_coord]`，`tRS_rP_state`。 [ssd_kernel.py 第 1398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1398)

<a id="args-507ba23b23f4ed"></a> `SSDKernel._warp_pre_inter`：`tiled_t2r_inter1`，`tTR_tP[inter1_acc_coord]`，`tTR_rP`。 [ssd_kernel.py 第 1546 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1546)

<a id="args-d5a32470e013f3"></a> `SSDKernel._warp_pre_inter`：`tma_atom_p`，`bSG_sP[None, inter2_p_producer_state.index]`，`bSG_gP_final`。 [ssd_kernel.py 第 1699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1699)

<a id="args-5354c4ef732db0"></a> `SSDKernel._warp_pre_inter`：`tma_atom_p`，`bSG_sP[None, inter2_p_producer_state.index]`，`bSG_gP_seq`。 [ssd_kernel.py 第 1612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1612)

<a id="args-ae3134372ab8f5"></a> `SSDKernel._warp_pre_intra`：`s2r_atom_cumsum`，`tQsDeltaA_Col[delta_coord]`，`tQrDeltaA_Col`。 [ssd_kernel.py 第 2367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2367)

<a id="args-cdf443da1bd0ef"></a> `SSDKernel._warp_pre_intra`：`s2r_atom_cumsum`，`tQsDeltaA_Row[delta_coord]`，`tQrDeltaA_Row`。 [ssd_kernel.py 第 2366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2366)

<a id="args-0a8013e9c08001"></a> `SSDKernel._warp_pre_intra`：`s2r_atom_delta`，`tQsDelta[delta_coord]`，`tQrDelta`。 [ssd_kernel.py 第 2368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2368)

<a id="args-4b316fa19f4652"></a> `SSDKernel._warp_pre_intra`：`tiled_r2t_q`，`tRT_rQ`，`tRT_tQ[q_coord]`。 [ssd_kernel.py 第 2381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2381)

<a id="args-563c06b8d4d4e5"></a> `SSDKernel._warp_pre_intra`：`tiled_t2r_intra1`，`tTR_tQ[intra1_coord]`，`tTR_rQ`。 [ssd_kernel.py 第 2342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2342)

<a id="args-1605332f810161"></a> `SSDKernel._warp_tma_b_c`：`tma_atom_b`，`tBgB[None, chunk]`，`tBsB[None, b_producer_state.index]`，`tma_bar_ptr=b_pipeline.producer_get_barrier(b_producer_state)`。 [ssd_kernel.py 第 3033 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3033)

<a id="args-6ad24015ebc0e6"></a> `SSDKernel._warp_tma_b_c`：`tma_atom_c`，`tCgC[None, chunk]`，`tCsC[None, c_producer_state.index]`，`tma_bar_ptr=c_pipeline.producer_get_barrier(c_producer_state)`。 [ssd_kernel.py 第 3044 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3044)

<a id="args-d263a9f03ce676"></a> `SSDKernel._warp_tma_x_deltas`：`tma_atom_cumsum_delta`，`tDeltagCumsumDelta[None, chunk]`，`tDeltasCumsumDelta[None, deltas_producer_state.index]`，`tma_bar_ptr=deltas_pipeline.producer_get_barrier(deltas_producer_state)`。 [ssd_kernel.py 第 2910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2910)

<a id="args-3ddf996ef4f628"></a> `SSDKernel._warp_tma_x_deltas`：`tma_atom_d`，`tDgD`，`tDsD[None, d_producer_state.index]`，`tma_bar_ptr=d_pipeline.producer_get_barrier(d_producer_state)`。 [ssd_kernel.py 第 2847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2847)

<a id="args-ca4a11c9961118"></a> `SSDKernel._warp_tma_x_deltas`：`tma_atom_delta`，`tDeltagDelta[None, chunk]`，`tDeltasDelta[None, deltas_producer_state.index]`，`tma_bar_ptr=deltas_pipeline.producer_get_barrier(deltas_producer_state)`。 [ssd_kernel.py 第 2902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2902)

<a id="args-86a555f33ad287"></a> `SSDKernel._warp_tma_x_deltas`：`tma_atom_initial_states`，`tIstategIstate`，`tIstatesIstate[None, istate_producer_state.index]`，`tma_bar_ptr=init_states_pipeline.producer_get_barrier(istate_producer_state)`。 [ssd_kernel.py 第 2831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2831)

<a id="args-11a170c0d36206"></a> `SSDKernel._warp_tma_x_deltas`：`tma_atom_x`，`tXgX[None, chunk]`，`tXsX[None, x_producer_state.index]`，`tma_bar_ptr=x_pipeline.producer_get_barrier(x_producer_state)`。 [ssd_kernel.py 第 2889 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2889)

<a id="args-ee4460afab5a7d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, real_subtile_idx, None]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2069 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2069)

<a id="args-5dedb0c527cf18"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_copy_s2t_sfa`，`tCsSFA_compact_s2t_staged`，`tCtSFA_compact_s2t`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1782)

<a id="args-1e0a4d36afd334"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_copy_s2t_sfb`，`tCsSFB_compact_s2t_staged`，`tCtSFB_compact_s2t`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1787)

<a id="args-a7438819f4f063"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_copy_t2r`，`tTR_tAcc_mn`，`tTR_rAcc`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2051 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2051)

<a id="args-ec0749e6ce9313"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_a`，`tAgA_k`，`tAsA_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=a_full_mcast_mask`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1559)

<a id="args-7d4335ea21842d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_b`，`tBgB_k`，`tBsB_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=b_full_mcast_mask`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1566)

<a id="args-eed557b6cbaf1a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_sfa`，`tAgSFA_k`，`tAsSFA_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=sfa_full_mcast_mask`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1574 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1574)

<a id="args-afa8e66208383d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_sfb`，`tBgSFB_k`，`tBsSFB_pipe`，`tma_bar_ptr=tma_bar`，`mcast_mask=sfb_full_mcast_mask`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1581 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1581)

<a id="args-7c15eca75ec312"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_copy_r2s`，`tRS_rC`，`tRS_sC[None, None, None, c_buffer]`。 [dense_blockscaled_gemm_sm100.py 第 1468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1468)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
