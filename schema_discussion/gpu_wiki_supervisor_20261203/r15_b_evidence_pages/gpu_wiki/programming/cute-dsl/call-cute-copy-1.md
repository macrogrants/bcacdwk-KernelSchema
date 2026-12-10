# cute.copy · 调用时的参数与作用域（1）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f75f9a04c6ce14"></a> `AddRMSNormFP4QuantKernel.kernel`：`copy_atom_load_async`，`tRgR`，`tRsR`，`pred=tXpX`。 [add_rmsnorm_fp4quant.py 第 506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L506)

<a id="args-5430665e17e79c"></a> `AddRMSNormFP4QuantKernel.kernel`：`copy_atom_load_async`，`tWgW`，`tWsW`，`pred=tXpX`。 [add_rmsnorm_fp4quant.py 第 509 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L509)

<a id="args-41d42e83083e80"></a> `AddRMSNormFP4QuantKernel.kernel`：`copy_atom_load_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [add_rmsnorm_fp4quant.py 第 505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L505)

<a id="args-226d5712e3d38d"></a> `AddRMSNormFP4QuantKernel.kernel`：`copy_atom_store`，`tRrO`，`tRgO`，`pred=tXpX`。 [add_rmsnorm_fp4quant.py 第 556 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L556)

<a id="args-ab036016e21dcf"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`smem_tiled_copy_A`，`tCsA_p[None, None, 0]`，`tCrA_copy_view[None, None, 0]`。 [dense_gemm_bf16_fp4_blackwell.py 第 714 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L714)

<a id="args-c8f8cd88aed341"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`smem_tiled_copy_A`，`tCsA_p[None, None, k_block_idx]`，`tCrA_copy_view[None, None, k_block_idx]`。 [dense_gemm_bf16_fp4_blackwell.py 第 742 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L742)

<a id="args-ca6128ddfc77fc"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`smem_tiled_copy_A`，`tCsA_p[None, None, k_block_next]`，`tCrA_copy_view[None, None, k_block_next]`。 [dense_gemm_bf16_fp4_blackwell.py 第 806 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L806)

<a id="args-54d2643e8f9d77"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tiled_copy_r2s`，`tRS_rD_out`，`tRS_sD[None, None, None, epi_buffer]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1011 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1011)

<a id="args-bfa298801ae1bd"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_a`，`tAgA_k`，`tAsA_pipe`，`tma_bar_ptr=barrier_ptr`，`mcast_mask=a_mcast_mask`。 [dense_gemm_bf16_fp4_blackwell.py 第 1053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1053)

<a id="args-591ee02fa41504"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_b_packed`，`tBpacked_g_k`，`tBpacked_s_pipe`，`tma_bar_ptr=barrier_ptr`，`mcast_mask=b_mcast_mask`。 [dense_gemm_bf16_fp4_blackwell.py 第 1063 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1063)

<a id="args-335a5a8d27dd16"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_b_sf`，`tBsf_g_k`，`tBsf_s_pipe`，`tma_bar_ptr=barrier_ptr`，`mcast_mask=b_mcast_mask`。 [dense_gemm_bf16_fp4_blackwell.py 第 1073 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1073)

<a id="args-7cc2379555c921"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_c`，`bSG_sD[None, epi_buffer]`，`bSG_gD[None, (epi_m, epi_n)]`。 [dense_gemm_bf16_fp4_blackwell.py 第 1020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1020)

<a id="args-839286be2091ce"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tiled_t2r`，`tTR_tST`，`tTR_rST`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2589 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2589)

<a id="args-2e468b2322bf18"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tiled_t2r`，`tTR_tdPT`，`tTR_rdPT`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2668 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2668)

<a id="args-c7dcc28d58910c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tiled_t2r_dK`，`tTR_tdK`，`tTR_rdK`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3068 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3068)

<a id="args-474bb45f23634c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tiled_t2r_dV`，`tTR_tdV`，`tTR_rdV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3022 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3022)

<a id="args-9db5dbe902c5f5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tma_atom_dK`，`td_sdK`，`td_gdK`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3099 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3099)

<a id="args-05b51b94e42ec2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tma_atom_dV`，`td_sdV`，`td_gdV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3056 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3056)

<a id="args-6f720e21ae05ff"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tiled_copy_r2g`，`zero_frg`，`tRG_gdK[None, n, None]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2857 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2857)

<a id="args-34385069d5162b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tiled_copy_r2g`，`zero_frg`，`tRG_gdV[None, n, None]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2861 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2861)

<a id="args-7d62a95337bc50"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`atom_async_copy`，`LSE_for_copy[None, LSE_idx, (blk_coord_h, blk_coord_b)]`，`sLSE_for_copy[None, sLSE_idx, lse_handle.index]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1937 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1937)

<a id="args-b0a323ae80d9c2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`atom_async_copy`，`sum_OdO_for_copy[None, sum_OdO_idx, (blk_coord_h, blk_coord_b)]`，`sSum_OdO_for_copy[None, sSum_OdO_idx, sum_odo_handle.index]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1969 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1969)

<a id="args-a149db99570567"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_K`，`tKgK_mkl[None, mma_tile_coord_m, 0, (blk_coord_h, blk_coord_b)]`，`tKsK[None, 0]`，`tma_bar_ptr=k_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1906 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1906)

<a id="args-e18659d92f6010"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_Q`，`tQgQ_mkl[None, iter_index, 0, (blk_coord_h, blk_coord_b)]`，`tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1914 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1914)

<a id="args-7e0794813f15be"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_QT`，`tQTgQT_mkl[None, 0, iter_index, (blk_coord_h, blk_coord_b)]`，`tQTsQT[None, qt_handle.index]`，`tma_bar_ptr=qt_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1987 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1987)

<a id="args-1824f8c247b0f1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_V`，`tVgV_mkl[None, mma_tile_coord_m, 0, (blk_coord_h, blk_coord_b)]`，`tVsV[None, 0]`，`tma_bar_ptr=v_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1947 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1947)

<a id="args-f9c7204b10bf88"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_dO`，`tdOgdO_mkl[None, iter_index, 0, (blk_coord_h, blk_coord_b)]`，`tdOsdO[None, do_handle.index]`，`tma_bar_ptr=do_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1955 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1955)

<a id="args-b627cf0f5103ac"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`tma_atom_dOT`，`tdOTgdOT_mkl[None, 0, iter_index, (blk_coord_h, blk_coord_b)]`，`tdOTsdOT[None, dot_handle.index]`，`tma_bar_ptr=dot_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1979 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1979)

<a id="args-bd96f88d2bd831"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tmem_tiled_load`，`tTMEM_LOADtS`，`tTMEM_LOADrS`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2091 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2091)

<a id="args-1df84b29b63c7b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tmem_tiled_load`，`tTMEM_LOADtdP`，`tTMEM_LOADrdP`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2136)

<a id="args-e64c462c8b6566"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tmem_tiled_store`，`tTMEM_STORErdS_`，`tTMEM_STOREtdS`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2190 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2190)

<a id="args-65f862f89f5a60"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tiled_tmem_load`，`tTMEM_LOADtdQ_i`，`tTMrdQ`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2247 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2247)

<a id="args-51471156667c70"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tma_atom_dQ`，`td_sdQ`，`td_gdQ`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2270 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2270)

<a id="args-cdf256a7d6f055"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_write_zero`：`tiled_copy_r2g`，`tdQrdQ`，`tdQgdQ[None, m, None]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2317 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2317)

<a id="args-dc8ac34a7cfe52"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`atom_async_copy`，`LSE_for_copy[None, LSE_idx + i, curr_block_coord[2]]`，`sLSE_for_copy[None, thread_idx * async_copy_num_elts + i, lse_handle.index]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1089 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1089)

<a id="args-d76a0dcce83bad"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`atom_async_copy`，`sum_OdO_for_copy[None, sum_OdO_idx + i, curr_block_coord[2]]`，`sSum_OdO_for_copy[None, thread_idx * async_copy_num_elts + i, sum_odo_handle.index]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1115 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1115)

<a id="args-0e87dfbfdb8d93"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_do`，`tdOgdO[None, iter]`，`tdOsdO[None, do_handle.index]`，`tma_bar_ptr=do_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1144 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1144)

<a id="args-a01425af313a63"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_k`，`tKgK[None, kv_coord, iter]`，`tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1156 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1156)

<a id="args-19c6bf3c7872b3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_kt`，`tKTgKT[None, iter, kv_coord]`，`tKTsKT[None, kt_handle.index]`，`tma_bar_ptr=kt_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1174)

<a id="args-b464e16aeaf4fb"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_q`，`tQgQ[None, iter]`，`tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1135)

<a id="args-1ee66407727ca3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_v`，`tVgV[None, kv_coord, iter]`，`tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1165 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1165)

<a id="args-7cf16cecbb65fb"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tiled_tmem_load`，`tTMEM_LOADtO_i`，`tTMrO`。 [sm100_hd256_2cta_fmha_forward.py 第 1836 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1836)

<a id="args-2635341514ad9d"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tiled_tmem_load_stats`，`tTMEM_LOADtStats`，`tTMEM_LOADrStats`。 [sm100_hd256_2cta_fmha_forward.py 第 1728 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1728)

<a id="args-ebc6083e2dfdf0"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_store_atom`，`tTMrO[None, (i - 1) % 2]`，`tTMEM_STOREtO_prev_i`。 [sm100_hd256_2cta_fmha_forward.py 第 1773 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1773)

<a id="args-4b11d7fdd0a9fe"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_store_atom`，`tTMrO[None, (iter_num - 1) % 2]`，`tTMEM_STOREtO[None, iter_num - 1, 0]`。 [sm100_hd256_2cta_fmha_forward.py 第 1785 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1785)

<a id="args-e6109f5cfc5ea3"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_tiled_load`，`tTMEM_LOADtO_0`，`tTMrO[None, 0]`。 [sm100_hd256_2cta_fmha_forward.py 第 1762 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1762)

<a id="args-56fdfc55504650"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_tiled_load`，`tTMEM_LOADtO_i`，`tTMrO[None, i % 2]`。 [sm100_hd256_2cta_fmha_forward.py 第 1766 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1766)

<a id="args-8911ba0f98eaa9"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_k`，`tKgK[None, kv_coord, iter] if cutlass.const_expr(mPageTable is None) else tKgK[None, 0, iter, k_page_idx]`，`tKsK[None, k_handle.index]`，`tma_bar_ptr=k_handle.barrier`。 [sm100_hd256_2cta_fmha_forward.py 第 964 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L964)

<a id="args-f2e2a1bd7ccb19"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_q`，`tQgQ[None, iter]`，`tQsQ[None, q_handle.index]`，`tma_bar_ptr=q_handle.barrier`。 [sm100_hd256_2cta_fmha_forward.py 第 948 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L948)

<a id="args-f0c02e29dbb089"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_v`，`tVgV[None, iter, kv_coord - 1] if cutlass.const_expr(mPageTable is None) else tVgV[None, iter, 0, v_page_idx_prev]`，`tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [sm100_hd256_2cta_fmha_forward.py 第 1000 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1000)

<a id="args-f71493fbb017c2"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_v`，`tVgV[None, iter, seqlen_kv_loop_end - 1] if cutlass.const_expr(mPageTable is None) else tVgV[None, iter, 0, v_page_idx_prev]`，`tVsV[None, v_handle.index]`，`tma_bar_ptr=v_handle.barrier`。 [sm100_hd256_2cta_fmha_forward.py 第 1019 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1019)

<a id="args-b431a85681bb78"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tiled_tmem_store_stats`，`tTMEM_STORErStats`，`tTMEM_STOREtStats`。 [sm100_hd256_2cta_fmha_forward.py 第 1597 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1597)

<a id="args-917201aa0d2ce6"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tmem_tiled_load`，`tTMEM_LOADtS`，`tTMEM_LOADrS`。 [sm100_hd256_2cta_fmha_forward.py 第 1555 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1555)

<a id="args-6255871328685b"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tmem_tiled_store`，`tTMEM_STORErP_`，`tTMEM_STOREtP`。 [sm100_hd256_2cta_fmha_forward.py 第 1661 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1661)

<a id="args-92d4ab9b1058f7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp16.py 第 3174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3174)

<a id="args-28547e87df15d5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`corr_tmem_store_tiled_copy`，`rCor`，`tCor_for_copy[None, None, None, p_cor_producer_state.index]`。 [mla_decode_fp16.py 第 2584 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2584)

<a id="args-404d88c08bf254"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`corr_tmem_load_tiled_copy`，`tCor_for_copy[None, None, None, p_cor_consumer_state.index]`，`rCor`。 [mla_decode_fp16.py 第 3054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3054)

<a id="args-2f7464bfb1797d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`：`atom_async_copy`，`mPT_for_copy[None, k_index * page_per_tile + idx]`，`sPT_for_copy[None, idx, load_pt_producer_state.index]`。 [mla_decode_fp16.py 第 1608 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1608)

<a id="args-3f6d843cc1e7ef"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`qk_params.tma_atom_c_latent`，`qk_params.tCLgCL[None, i, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, load_kv_producer_state.index]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp16.py 第 1921 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1921)

<a id="args-9cb705379352a8"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`qk_params.tma_atom_c_rope`，`qk_params.tKRgKR[None, i, k_idx[k]]`，`qk_params.tKCsKC[None, k, 0, load_kv_producer_state.index]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp16.py 第 1935 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1935)

<a id="args-d4c9352c31cee9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`qk_params.tma_atom_q_latent`，`qk_params.tQLgQL[None, 0, i]`，`qk_params.tQsQ[None, (i, 0)]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp16.py 第 1898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1898)

<a id="args-cd0376e32eb1b3"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`qk_params.tma_atom_q_rope`，`qk_params.tQRgQR[None, 0, i]`，`qk_params.tQsQ_rope[None, i]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp16.py 第 1906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1906)

<a id="args-a5921afc3eadbc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_tile`：`v_params.tma_atom_c_latent_transpose`，`v_params.tCLTgCLT[None, j, i % ceil_div(self.iterations_pv_k, page_per_tile), k_idx_i]`，`v_params.tVCsVC[None, 0, k, load_kv_producer_state.index]`，`tma_bar_ptr=tma_bar_ptr`。 [mla_decode_fp16.py 第 1998 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1998)

<a id="args-90a762198abd39"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`tmem_load_tiled_copy`，`tTR_tAcc`，`tTR_rAcc`。 [mla_decode_fp16.py 第 3108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3108)

<a id="args-7a681b0013ead2"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`tmem_store_tiled_copy`，`tTR_rAcc`，`tTR_tAcc`。 [mla_decode_fp16.py 第 3116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3116)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
