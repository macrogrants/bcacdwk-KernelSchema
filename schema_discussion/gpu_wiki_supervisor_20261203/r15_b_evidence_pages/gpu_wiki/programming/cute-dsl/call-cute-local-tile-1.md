# cute.local_tile · 调用时的参数与作用域（1）

由 tile 形状和坐标选取整体 tensor 的子区域；逻辑边界仍应显式谓词化。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c99225090c9f50"></a> `AddRMSNormFP4QuantKernel.kernel`：原 tensor为 `idX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [add_rmsnorm_fp4quant.py 第 447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L447)

<a id="args-ad260f7f1a3515"></a> `AddRMSNormFP4QuantKernel.kernel`：原 tensor为 `mR`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [add_rmsnorm_fp4quant.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L446)

<a id="args-eaeb3e5a907171"></a> `AddRMSNormFP4QuantKernel.kernel`：原 tensor为 `mW_2d`，tile为 `tiler_mn`，tile 坐标为 `(0, cluster_y)`。 [add_rmsnorm_fp4quant.py 第 454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L454)

<a id="args-a3ae3fd0c5cf76"></a> `AddRMSNormFP4QuantKernel.kernel`：原 tensor为 `mX`，tile为 `tiler_mn`，tile 坐标为 `(bidx, cluster_y)`。 [add_rmsnorm_fp4quant.py 第 445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L445)

<a id="args-928c7a073c3f31"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L557)

<a id="args-e013b94db80e90"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：原 tensor为 `mB_packed_kn`，tile为 `b_packed_tile_shape`，tile 坐标为 `(None, None, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L567)

<a id="args-b61b8a7c824e37"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：原 tensor为 `mB_sf_kn`，tile为 `(self.tile_shape_mnk[2] // self.GROUP_SIZE, self.tile_shape_mnk[1])`，tile 坐标为 `(None, None, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L575)

<a id="args-6d118236ada645"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.tile_shape_mnk, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [dense_gemm_bf16_fp4_blackwell.py 第 580 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L580)

<a id="args-cb64ad05b06bec"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `gdK_tma`，tile为 `epi_tile_dKV`，tile 坐标为 `(0, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3015 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3015)

<a id="args-de07c0b91f059c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `gdV_tma`，tile为 `epi_tile_dKV`，tile 坐标为 `(0, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3005 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3005)

<a id="args-e016874c39d7c3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `mdK`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2916 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2916)

<a id="args-1df71b577a135f"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `mdK_tma_cur`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(blk_coord_k, 0)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3012 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3012)

<a id="args-51cfb474132ab9"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `mdV`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2972 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2972)

<a id="args-4022462649bdd3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：原 tensor为 `mdV_tma_cur`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(blk_coord_k, 0)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3002)

<a id="args-b6b6fb7529a258"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：原 tensor为 `mdK`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2815 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2815)

<a id="args-d4efc2c095dba5"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：原 tensor为 `mdV`，tile为 `(self.cta_tiler[1], self.cta_tiler[2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2827 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2827)

<a id="args-e929811caad17d"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `K`，tile为 `cute.select(self.KQ_mma_tiler, mode=[0, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1837 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1837)

<a id="args-52939c6f5f0c97"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `Q`，tile为 `cute.select(self.KQ_mma_tiler, mode=[1, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1838 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1838)

<a id="args-19bdd27657937c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `QT`，tile为 `cute.select(self.dSQ_mma_tiler, mode=[1, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1839 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1839)

<a id="args-b1f74c401b8b97"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `V`，tile为 `cute.select(self.VdO_mma_tiler, mode=[0, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1840 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1840)

<a id="args-1fa8e23d81d9ca"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `dO`，tile为 `cute.select(self.VdO_mma_tiler, mode=[1, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1841 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1841)

<a id="args-151e8ff6dbca73"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：原 tensor为 `dOT`，tile为 `cute.select(self.PdO_mma_tiler, mode=[1, 2])`，tile 坐标为 `(None, None, None)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1842 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1842)

<a id="args-98dfbdd24a5e3d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：原 tensor为 `gdQ_tma`，tile为 `epi_tile_dQ`，tile 坐标为 `(0, None)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2239 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2239)

<a id="args-0b990239058bdf"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：原 tensor为 `common_params.mAccO[None, common_params.blk_coord[3], None, None, None]`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp16.py 第 2955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2955)

<a id="args-7411146818040e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：原 tensor为 `common_params.mO`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp16.py 第 2980 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2980)

<a id="args-83c379e2d6c2e1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp16.py 第 2965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2965)

<a id="args-2286c61340e296"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mO.shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp16.py 第 2990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2990)

<a id="args-f01063f6510064"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp16.py 第 3247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3247)

<a id="args-009acc66476432"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mLSE.shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp16.py 第 3223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3223)

<a id="args-adadf528357bd1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：原 tensor为 `epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None]`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp16.py 第 3235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3235)

<a id="args-36a98680a5d808"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：原 tensor为 `epilogue_params.mLSE`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp16.py 第 3213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3213)

<a id="args-c7251efc6e5e28"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：原 tensor为 `common_params.mAccO[None, common_params.blk_coord[3], None, None, None]`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp8.py 第 3381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3381)

<a id="args-65af84d0b3cf09"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：原 tensor为 `common_params.mO`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp8.py 第 3406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3406)

<a id="args-07e81a1f8070f5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp8.py 第 3391 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3391)

<a id="args-74f072c31c0438"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：原 tensor为 `cute.make_identity_tensor(common_params.mO.shape)`，tile为 `cta_pv_tiler_mn`，tile 坐标为 `(common_params.blk_coord[0], iter_n, common_params.blk_coord[1], common_params.blk_coord[2])`。 [mla_decode_fp8.py 第 3416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3416)

<a id="args-561d64bd3eb46d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp8.py 第 3673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3673)

<a id="args-956e7af69efca6"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：原 tensor为 `cute.make_identity_tensor(epilogue_params.mLSE.shape)`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp8.py 第 3649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3649)

<a id="args-c669633543db78"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：原 tensor为 `epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None]`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp8.py 第 3661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3661)

<a id="args-28eeb4d1aafa53"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：原 tensor为 `epilogue_params.mLSE`，tile为 `(cta_pv_tiler[0], 1, 1)`，tile 坐标为 `(common_params.blk_coord[0], common_params.blk_coord[1], common_params.blk_coord[2])`，模式投影为 `(1, 1, 1)`。 [mla_decode_fp8.py 第 3639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3639)

<a id="args-f6776ba7d2afd1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mA_mkl`，tile为 `cute.slice_(self.cta_tile_shape_mnk, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1351 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1351)

<a id="args-4e9a088556d083"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mB_nkl`，tile为 `cute.slice_(self.mma_tiler, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1357)

<a id="args-375c3ea0d578d9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mC_mnl`，tile为 `cute.slice_(self.mma_tiler_c, (None, None, 0))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1382 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1382)

<a id="args-ffaec6b967f002"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mSFA_mkl`，tile为 `cute.slice_(self.cta_tile_shape_mnk_sfa, (None, 0, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1362)

<a id="args-2cd2c46191b709"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mSFB_nkl`，tile为 `cute.slice_(self.mma_tiler_sfb, (0, None, None))`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1369)

<a id="args-11011ada848a56"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `mSFC_mnl`，tile为 `epi_tile`，tile 坐标为 `(None, None, None)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2451 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2451)

<a id="args-79d49a1307ebd5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：原 tensor为 `token_id_mapping_tensor`，tile为 `cute.slice_(self.cta_tile_shape_mnk, (None, 0, 0))`，tile 坐标为 `(None,)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1375 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1375)

<a id="args-114cc134e605b2"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：原 tensor为 `gFixedState[None, None, head_idx, None]`，tile为 `(16, self.D, total_cp_chunks)`，tile 坐标为 `(global_row_base // 16, 0, 0)`。 [delta_rule_cp_sm90.py 第 1919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1919)

<a id="args-797acbaac78247"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：原 tensor为 `gInitialState[None, None, head_idx, seq_idx]`，tile为 `(16, self.D)`，tile 坐标为 `(global_row_base // 16, 0)`。 [delta_rule_cp_sm90.py 第 1925 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1925)

<a id="args-3838c638d32c1b"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：原 tensor为 `sN`，tile为 `(16, self.D, self.n_stage)`，tile 坐标为 `(warp_idx, 0, 0)`。 [delta_rule_cp_sm90.py 第 1918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1918)

<a id="args-b2471ccda252df"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：原 tensor为 `tma_tensor`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, batch_idx))`。 [chunk_delta_h_sm100.py 第 1699 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1699)

<a id="args-09c962ea3b8b00"></a> `ChunkDeltaRuleMerge.kernel`：原 tensor为 `g_full`，tile为 `tiler=(self.K, self.BV)`，tile 坐标为 `coord=(0, i_v)`。 [merge.py 第 258 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L258)

<a id="args-db2a0b77cbe5c2"></a> `ChunkDeltaRuleMerge.kernel`：原 tensor为 `g_hm`，tile为 `tiler=(self.K, self.BV)`，tile 坐标为 `coord=(0, base_tile + j)`。 [merge.py 第 302 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L302)

<a id="args-fa4cc0dc6e00c3"></a> `ChunkDeltaRuleMerge.kernel`：原 tensor为 `g_hm`，tile为 `tiler=(self.K, self.BV)`，tile 坐标为 `coord=(0, i_v)`。 [merge.py 第 290 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L290)

<a id="args-08d90d3da5116e"></a> `ChunkDeltaRuleMerge.kernel`：原 tensor为 `g_out`，tile为 `tiler=(self.K, self.BV)`，tile 坐标为 `coord=(0, i_v)`。 [merge.py 第 417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L417)

<a id="args-c25e473448858e"></a> `ChunkDeltaRuleMerge.kernel`：原 tensor为 `sM`，tile为 `tiler=(self.K, self.BV)`，tile 坐标为 `coord=(0, j)`。 [merge.py 第 307 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L307)

<a id="args-539cf40f1178d5"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：原 tensor为 `tma_tensor`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, batch_idx))`。 [pre_scan.py 第 158 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L158)

<a id="args-6d4dcf5b5cb752"></a> `ChunkGlaFwdO._epilog_partition_3d`：原 tensor为 `tma_tensor_3d`，tile为 `epi_tile`，tile 坐标为 `(None, None, (head_idx, batch_idx))`。 [fwd_o_sm100.py 第 1379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1379)

<a id="args-a489e9bb938046"></a> `ChunkGlaFwdO._epilog_partition_varlen`：原 tensor为 `gC_2d`，tile为 `epi_tile`，tile 坐标为 `(None, None)`。 [fwd_o_sm100.py 第 1431 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1431)

<a id="args-c9a4fff4025b88"></a> `ChunkGlaFwdO._tma_partition_B`：原 tensor为 `tma_tensor`，tile为 `tiler`，tile 坐标为 `(None, None, (batch_idx, head_idx))`。 [fwd_o_sm100.py 第 1345 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1345)

<a id="args-69915c050b23ac"></a> `ChunkKdaBwdWyDqkgFused._epilog_partition_varlen`：原 tensor为 `gC_2d`，tile为 `epi_tile`，tile 坐标为 `(None, None)`。 [chunk_wy_dqkg_sm100.py 第 2861 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2861)

<a id="args-776bf9d287ec70"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：原 tensor为 `tma_tensor`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, batch_idx))`。 [chunk_wy_dqkg_sm100.py 第 2812 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2812)

<a id="args-aeb931ff3d4b38"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：原 tensor为 `tma_tensor`，tile为 `cute.slice_(tile_shape, coord)`，tile 坐标为 `(None, None, (hidx, batch_idx))`。 [chunk_wy_dqkg_sm100.py 第 2838 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2838)

<a id="args-31262f669bcac8"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `dw_bf16_rmem`，tile为 `(8,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 1877 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1877)

<a id="args-5672fa278ffa3b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `rDA`，tile为 `(8,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 2109 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2109)

<a id="args-78a58a4264d43d"></a> `ChunkKdaBwdWyDqkgFused.kernel`：原 tensor为 `rDA2`，tile为 `(8,)`，tile 坐标为 `(i,)`。 [chunk_wy_dqkg_sm100.py 第 2137 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2137)

[返回cute.local_tile 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
