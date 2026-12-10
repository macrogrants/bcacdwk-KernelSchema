# cute.local_tile · 调用时的参数与作用域（7）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-81a0eeaa541de0"></a> `RMSNormKernel.kernel`：原 tensor为 `mY`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L303)

<a id="args-fc8d74ee37bd6c"></a> `RMSNormQuantKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L862)

<a id="args-31953561625f85"></a> `RMSNormQuantKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [rmsnorm.py 第 868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L868)

<a id="args-e46742f926b36b"></a> `RMSNormQuantKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [rmsnorm.py 第 861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L861)

<a id="args-8d3b3ac64ce5ef"></a> `RmsFinalReduce.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [rms_final_reduce.py 第 87 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L87)

<a id="args-7cac86ec26d0ff"></a> `RmsFinalReduce.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [rms_final_reduce.py 第 86 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L86)

<a id="args-80fa49d0488388"></a> `RotaryKernel.kernel`：原 tensor为 `cute.domain_offset((offset, None), mCos)`，tile为 `tiler_cossin`，tile 坐标为 `(m_idx, 0)`。 [rotary.py 第 185 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L185)

<a id="args-60c339b63931d8"></a> `RotaryKernel.kernel`：原 tensor为 `cute.domain_offset((offset, None), mSin)`，tile为 `tiler_cossin`，tile 坐标为 `(m_idx, 0)`。 [rotary.py 第 186 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L186)

<a id="args-7f4cf52f87a150"></a> `RotaryKernel.kernel`：原 tensor为 `cute.make_identity_tensor((max_seqlen_or_x, mCos.shape[1]))`，tile为 `tiler_cossin`，tile 坐标为 `(m_idx, 0)`。 [rotary.py 第 188 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L188)

<a id="args-d4bc7764b81f84"></a> `RotaryKernel.kernel`：原 tensor为 `cute.make_identity_tensor(cX_shape)`，tile为 `tiler_mn`，tile 坐标为 `(m_idx, 0)`。 [rotary.py 第 187 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L187)

<a id="args-79540f6c96a1fe"></a> `RotaryKernel.kernel`：原 tensor为 `mO_batch`，tile为 `tiler_mnh`，tile 坐标为 `(m_idx, 0, head_idx)`。 [rotary.py 第 184 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L184)

<a id="args-84db2686d1c0b2"></a> `RotaryKernel.kernel`：原 tensor为 `mX_batch`，tile为 `tiler_mnh`，tile 坐标为 `(m_idx, 0, head_idx)`。 [rotary.py 第 183 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L183)

<a id="args-a35656bfd625a6"></a> `RowVecReduce.end_loop`：原 tensor为 `mRowVec`，tile为 `(tile_N,)`，tile 坐标为 `(tile_coord_mnkl[1],)`。 [epi_ops.py 第 1087 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1087)

<a id="args-cdbc225c36a260"></a> `SSDKernel.epilog_tma_partition_y`：原 tensor为 `tma_tensor_y`，tile为 `cute.slice_(self.tile_shape_mnk_inter2, (None, None, 0))`，tile 坐标为 `(None, None, None, None, None)`。 [ssd_kernel.py 第 4254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4254)

<a id="args-9f4968bd4b4e07"></a> `SSDKernel.tma_partition_for_mma_a_operand`：原 tensor为 `tma_tensor_c`，tile为 `cute.slice_(self.tile_shape_mnk_intra1, (None, 0, None))`，tile 坐标为 `(None, None, None, None, None)`。 [ssd_kernel.py 第 3679 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3679)

<a id="args-b318d3f254c75f"></a> `SSDKernel.tma_partition_for_mma_b_operand`：原 tensor为 `tma_tensor_x`，tile为 `self.tile_shape_mnk_intra2[1:]`，tile 坐标为 `(None, None, None, None, None)`。 [ssd_kernel.py 第 3640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3640)

<a id="args-538c45c7d5d017"></a> `SSDKernel.tma_partition_with_shape`：原 tensor为 `tma_tensor_delta`，tile为 `shape`，tile 坐标为 `(None,) * cute.rank(tma_tensor_delta)`。 [ssd_kernel.py 第 3709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3709)

<a id="args-e31936abc4bd01"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1219)

<a id="args-53b5cc1cf79a3c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1223)

<a id="args-65e2da9b4956e7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：原 tensor为 `mSFA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1228)

<a id="args-84b21c446dbea7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `cute.slice_(self.mma_tiler_sfb, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1233)

<a id="args-a9daf99d7de54a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：原 tensor为 `out`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1351)

<a id="args-14d7405f203d95"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 761 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L761)

<a id="args-98720b2a42d99e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 765 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L765)

<a id="args-da396b4c401403"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L779)

<a id="args-88fb583e8d34d6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mSFA_mkl`，tile为 `cute.slice_(self.mma_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L769)

<a id="args-920b904daa6cc0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [grouped_gemm_masked_blackwell.py 第 1335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1335)

<a id="args-d5c2527e7e87c6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `cute.slice_(self.mma_tiler_sfb, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm100.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L773)

<a id="args-01608712609f74"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `idC`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 833 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L833)

<a id="args-3aaa630d4ca0d8"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_((self.mma_tiler[0], self.mma_tiler[1], 384), (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 762 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L762)

<a id="args-304e965ffdf786"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_((self.mma_tiler[0], self.mma_tiler[1], 384), (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L768)

<a id="args-7037a9b7a89ba5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.mma_tiler, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L783)

<a id="args-431af25fe1d987"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mSFA_mkl`，tile为 `cute.slice_(self.mma_sf_tiler, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L773)

<a id="args-f0c5a38f449b25"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `cute.slice_(self.mma_sf_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [dense_blockscaled_gemm_sm103.py 第 778 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L778)

<a id="args-50cae51dbb46f7"></a> `Softmax.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [softmax.py 第 105 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L105)

<a id="args-57923b50a65146"></a> `SoftmaxBackward.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [softmax.py 第 294 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L294)

<a id="args-9c66ef5d184128"></a> `TopK.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [topk.py 第 94 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L94)

<a id="args-4ddff3e66bf117"></a> `TopKBackward.kernel`：原 tensor为 `mT`，tile为 `tiler_mn`，tile 坐标为 `(bidx, 0)`。 [topk.py 第 357 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L357)

<a id="args-ec21bb43e2a949"></a> `VecLoad.begin`：原 tensor为 `mVec`，tile为 `(tile_dim,)`，tile 坐标为 `(coord_idx,)`。 [epi_ops.py 第 354 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L354)

<a id="args-46113f31b3d810"></a> `dKGemmKernel.kernel`：原 tensor为 `gI_ml`，tile为 `(epi_tile_dK[0],)`，tile 坐标为 `(0 if is_leader_cta else 1, None, None)`。 [flash_bwd_mla_dk_sm100.py 第 899 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L899)

<a id="args-904063193ae5dd"></a> `dKGemmKernel.kernel`：原 tensor为 `mI_ml`，tile为 `cute.slice_(self.mma_tiler_dK, (None, 0, 0))`，tile 坐标为 `(None, None)`。 [flash_bwd_mla_dk_sm100.py 第 590 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L590)

<a id="args-84a677ebfc3c4a"></a> `dKGemmKernel.kernel`：原 tensor为 `mQ_nkl`，tile为 `cute.slice_(self.mma_tiler_dK, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [flash_bwd_mla_dk_sm100.py 第 592 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L592)

<a id="args-c336e5ad6931c7"></a> `dKGemmKernel.kernel`：原 tensor为 `mdKaccum_nl`，tile为 `cute.slice_(self.mma_tiler_dK, (0, None, 0))`，tile 坐标为 `(None, None)`。 [flash_bwd_mla_dk_sm100.py 第 599 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L599)

<a id="args-efe064cd334232"></a> `dKGemmKernel.kernel`：原 tensor为 `mdS_mkl`，tile为 `cute.slice_(self.mma_tiler_dK, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [flash_bwd_mla_dk_sm100.py 第 586 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L586)

<a id="args-528e8aacfecf60"></a> `dQdQvGemmKernel.kernel`：原 tensor为 `mdQ`，tile为 `cute.slice_(self.mma_tiler_dQ, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 622 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L622)

<a id="args-b796c874c93a15"></a> `dQdQvGemmKernel.kernel`：原 tensor为 `mdQv`，tile为 `cute.slice_(self.mma_tiler_dQv, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 625 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L625)

<a id="args-ddd444b6857720"></a> `dQdQvGemmKernel.kernel`：原 tensor为 `mdS`，tile为 `cute.slice_(self.mma_tiler_dQv, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [flash_bwd_mla_dq_dqv_sm100.py 第 617 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L617)

<a id="args-abd7e6decbcb31"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec_size)`，tile 坐标为 `(va, lane_in_group)`。 [gdn_decode_bf16_state.py 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L403)

<a id="args-e909b1fcbe3477"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec_size)`，tile 坐标为 `(vb, lane_in_group)`。 [gdn_decode_bf16_state.py 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L404)

<a id="args-41bc0e6fa60cb7"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec_size)`，tile 坐标为 `(vc, lane_in_group)`。 [gdn_decode_bf16_state.py 第 405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L405)

<a id="args-0d3c3d6bbae1ed"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_r`，tile为 `(1, vec_size)`，tile 坐标为 `(vd, lane_in_group)`。 [gdn_decode_bf16_state.py 第 406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L406)

<a id="args-a810c91fc5fca4"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec_size)`，tile 坐标为 `(va, lane_in_group)`。 [gdn_decode_bf16_state.py 第 748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L748)

<a id="args-c5d03157b37493"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec_size)`，tile 坐标为 `(vb, lane_in_group)`。 [gdn_decode_bf16_state.py 第 751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L751)

<a id="args-807b47f921ad11"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec_size)`，tile 坐标为 `(vc, lane_in_group)`。 [gdn_decode_bf16_state.py 第 754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L754)

<a id="args-cea012ea1da0c2"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_t`，tile为 `(1, vec_size)`，tile 坐标为 `(vd, lane_in_group)`。 [gdn_decode_bf16_state.py 第 757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L757)

<a id="args-5b3fe964a8b361"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec_size)`，tile 坐标为 `(va, lane_in_group)`。 [gdn_decode_bf16_state.py 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L415)

<a id="args-22fd06475a98f5"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec_size)`，tile 坐标为 `(vb, lane_in_group)`。 [gdn_decode_bf16_state.py 第 416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L416)

<a id="args-460038e8783644"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec_size)`，tile 坐标为 `(vc, lane_in_group)`。 [gdn_decode_bf16_state.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L417)

<a id="args-d06060c9baf1be"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `h0_slot_w`，tile为 `(1, vec_size)`，tile 坐标为 `(vd, lane_in_group)`。 [gdn_decode_bf16_state.py 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L418)

<a id="args-22f04a5941cbce"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, va, lane_in_group)`。 [gdn_decode_bf16_state.py 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L723)

<a id="args-7007541bc8af81"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, vb, lane_in_group)`。 [gdn_decode_bf16_state.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L728)

<a id="args-0c59eeaa875dd0"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, vc, lane_in_group)`。 [gdn_decode_bf16_state.py 第 733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L733)

<a id="args-51fc4b63d92b42"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(fla_idx, vd, lane_in_group)`。 [gdn_decode_bf16_state.py 第 738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L738)

<a id="args-524a155d9885fa"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, va, lane_in_group)`。 [gdn_decode_bf16_state.py 第 777 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L777)

<a id="args-6ec14e4ca9e876"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：原 tensor为 `intermediate_states`，tile为 `(1, 1, vec_size)`，tile 坐标为 `(flat_idx, vb, lane_in_group)`。 [gdn_decode_bf16_state.py 第 782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L782)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
