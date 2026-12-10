# cute.size · 调用时的参数与作用域（11）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3269e3f73d22d9"></a> `SSDKernel._compute_grid`：`y`，`mode=[4]`。 [ssd_kernel.py 第 3252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3252)

<a id="args-70ddaa6fcbb2c9"></a> `SSDKernel._warp_epilog`：`tRS_rCompute`。 [ssd_kernel.py 第 1998 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1998)

<a id="args-1d619120ebc8a6"></a> `SSDKernel._warp_epilog`：`tRS_rY`。 [ssd_kernel.py 第 2123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2123)

<a id="args-2ff2714184f7a6"></a> `SSDKernel._warp_epilog`：`tRS_rZ`。 [ssd_kernel.py 第 2054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2054)

<a id="args-18ecc534cf629d"></a> `SSDKernel._warp_epilog`：`tTR_rDeltaA`。 [ssd_kernel.py 第 1992 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1992)

<a id="args-b111f9db5a0e1b"></a> `SSDKernel._warp_epilog`：`tTR_tIntra`，`mode=[3]`。 [ssd_kernel.py 第 1949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1949)

<a id="args-c66bff2036da06"></a> `SSDKernel._warp_epilog`：`tTR_tIntra`，`mode=[4]`。 [ssd_kernel.py 第 1948 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1948)

<a id="args-713840509d05d2"></a> `SSDKernel._warp_pre_inter`：`tBrB_r2s`。 [ssd_kernel.py 第 1515 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1515)

<a id="args-6e882d1855dd85"></a> `SSDKernel._warp_pre_inter`：`tRS_rP_state`。 [ssd_kernel.py 第 1400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1400)

<a id="args-3e1762b5995e25"></a> `SSDKernel._warp_pre_inter`：`tScaledB`。 [ssd_kernel.py 第 1507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1507)

<a id="args-a8af5cdf6c09b1"></a> `SSDKernel._warp_pre_inter`：`tState`。 [ssd_kernel.py 第 1425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1425)

<a id="args-42e9d4e2a7340e"></a> `SSDKernel._warp_pre_inter`：`tTR_rP`。 [ssd_kernel.py 第 1553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1553)

<a id="args-3c27610899e938"></a> `SSDKernel._warp_pre_intra`：`tTR_rQ`。 [ssd_kernel.py 第 2353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2353)

<a id="args-71831f7653e775"></a> `SSDKernel.exec_mma`：`tCrB`，`mode=[2]`。 [ssd_kernel.py 第 3795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3795)

<a id="args-9249101e2a8749"></a> `SSDKernel.kernel`：`tiled_mma_intra1.thr_id.shape`。 [ssd_kernel.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L823)

<a id="args-81f1122316c7c5"></a> `SSDKernel.kernel`：`tma_tensor_b`，`mode=[1]`。 [ssd_kernel.py 第 792 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L792)

<a id="args-fed70b71f735c3"></a> `SSDKernel.kernel`：`tma_tensor_b`，`mode=[3]`。 [ssd_kernel.py 第 801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L801)

<a id="args-e61dc346e55959"></a> `SSDKernel.kernel`：`tma_tensor_x`，`mode=[0]`。 [ssd_kernel.py 第 790 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L790)

<a id="args-572b3cb54f4740"></a> `SSDKernel.kernel`：`tma_tensor_x`，`mode=[1]`。 [ssd_kernel.py 第 791 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L791)

<a id="args-3bbcbee307d9c9"></a> `SSDKernel.kernel`：`tma_tensor_x`，`mode=[3]`。 [ssd_kernel.py 第 799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L799)

<a id="args-60b074f368da16"></a> `SSDKernel.kernel`：`tma_tensor_x`，`mode=[4]`。 [ssd_kernel.py 第 800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L800)

<a id="args-71517553e581d0"></a> `SSDKernel.pre_inter_scale_bt_with_delta`：`tBrB_Compute`。 [ssd_kernel.py 第 4211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4211)

<a id="args-62f4bc59e2cc24"></a> `SSDKernel.pre_intra_segsum`：`tTR_rQ`。 [ssd_kernel.py 第 3958 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3958)

<a id="args-eb870b4633322c"></a> `SigmoidAttention.transform_logits_vec`：`scores`。 [variant.py 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L561)

<a id="args-5142ec0edfb7c7"></a> `SigmoidTanhAttention.transform_logits_vec`：`scores`。 [variant.py 第 603 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L603)

<a id="args-3590dd6e67a5d0"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.epi_tile[0]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L826)

<a id="args-824a861a87fba4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`self.epi_tile[1]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L827)

<a id="args-8296b502438211"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L722)

<a id="args-6647cfff383516"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 527 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L527)

<a id="args-77d03146f88b41"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L526)

<a id="args-9f9b0878229b96"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`self.epi_tile[1]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 539 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L539)

<a id="args-9841f263e826c7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`tiled_mma.shape_mnk`，`mode=[2]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 488 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L488)

<a id="args-0b7dacc0cab856"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 503 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L503)

<a id="args-e8651a4fc7b535"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`gA_mkl`，`mode=[3]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1239)

<a id="args-190dfa2a0ef28e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCrA`，`mode=[2]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1794)

<a id="args-f65848a1a579b3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tTR_tAcc.shape`，`mode=[3]`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2039)

<a id="args-c072fd66353cf4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_mma.thr_id.shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1057 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1057)

<a id="args-9c4068d86ed18b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm100.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L397)

<a id="args-ba2fb5f5b81ad6"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_sfb_vmnk.shape[1]`。 [dense_blockscaled_gemm_sm100.py 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L227)

<a id="args-572c40c55addd4"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [dense_blockscaled_gemm_sm100.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L226)

<a id="args-a9a915c3e28608"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [dense_blockscaled_gemm_sm100.py 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L225)

<a id="args-ae01ea4c2da24b"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.epi_tile[1]`。 [dense_blockscaled_gemm_sm100.py 第 240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L240)

<a id="args-84c4c7c3018076"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm100.py 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L204)

<a id="args-dbc432e0061b78"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`gA_mkl`，`mode=[3]`。 [dense_blockscaled_gemm_sm100.py 第 782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L782)

<a id="args-1f30b6a239b3bf"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCrA`，`mode=[2]`。 [dense_blockscaled_gemm_sm100.py 第 1242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1242)

<a id="args-299611e3edb82a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_blockscaled_gemm_sm100.py 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1427)

<a id="args-7060ed1dd02acf"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm100.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L641)

<a id="args-bc7f2775cd776d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mA`，`mode=[0]`。 [dense_blockscaled_gemm_sm100.py 第 2144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2144)

<a id="args-4648590b2b47e4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mA`，`mode=[1]`。 [dense_blockscaled_gemm_sm100.py 第 2145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2145)

<a id="args-e121b86472d12b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mB`，`mode=[0]`。 [dense_blockscaled_gemm_sm100.py 第 2146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2146)

<a id="args-7852e64d3de4f6"></a> `Sm100FmhaStaticTileScheduler.__init__`：`grid_shape`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1233)

<a id="args-8fe3689bac44e3"></a> `Sm100FmhaStaticTileScheduler.__init__`：`self._problem_shape_mbh`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1231 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1231)

<a id="args-0890df120dd226"></a> `Sm100FmhaStaticTileScheduler.get_grid_shape`：`params.problem_shape_mbh`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1262 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1262)

<a id="args-4dcccb26025cbf"></a> `Sm100FusedMask.apply_mask`：`acc_qk`。 [mask.py 第 1630 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1630)

<a id="args-d85d1346c1e5f5"></a> `Sm100FusedMask.apply_mask_via_causal_local`：`acc_qk`。 [mask.py 第 1683 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1683)

<a id="args-d222cf1d6fe378"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`dummy_tiled_mma_sfb.thr_id`。 [dense_blockscaled_gemm_sm103.py 第 455 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L455)

<a id="args-52b574e0948432"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`tiled_mma.thr_id.shape`。 [dense_blockscaled_gemm_sm103.py 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L386)

<a id="args-cc734b784453af"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`tiled_mma.tv_layout_A[1][0]`。 [dense_blockscaled_gemm_sm103.py 第 402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L402)

<a id="args-7b744aa827040f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`tiled_mma.tv_layout_B[1][0]`。 [dense_blockscaled_gemm_sm103.py 第 420 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L420)

<a id="args-3c6fcdd2edd59b"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_sfb_vmnk.shape[1]`。 [dense_blockscaled_gemm_sm103.py 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L238)

<a id="args-a3fc16164e0575"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [dense_blockscaled_gemm_sm103.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L237)

<a id="args-ddd9a01fbe8a07"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [dense_blockscaled_gemm_sm103.py 第 236 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L236)

<a id="args-1fbec9921c1122"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`self.cta_tile_shape_mnk[1]`。 [dense_blockscaled_gemm_sm103.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L214)

<a id="args-6e541fa90d75a0"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`tiled_mma.thr_layout_vmnk.shape[0]`。 [dense_blockscaled_gemm_sm103.py 第 209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L209)

<a id="args-908787ca0855e5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`gA_mkl`，`mode=[3]`。 [dense_blockscaled_gemm_sm103.py 第 786 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L786)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
