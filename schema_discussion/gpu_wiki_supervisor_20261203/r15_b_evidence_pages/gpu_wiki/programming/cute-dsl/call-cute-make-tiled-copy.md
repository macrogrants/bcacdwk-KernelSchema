# cute.make_tiled_copy · 调用时的参数与作用域

按  操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-eed5f026872918"></a> `AddRMSNormFP4QuantKernel.kernel`：copy atom为 `copy_atom_load_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [add_rmsnorm_fp4quant.py 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L470)

<a id="args-62c3f4c2878f14"></a> `AddRMSNormFP4QuantKernel.kernel`：copy atom为 `copy_atom_store`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [add_rmsnorm_fp4quant.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L473)

<a id="args-16812706a94dac"></a> `DenseGemmKernel.kernel`：copy atom为 `atom_copy_ldmatrix_SF`，目标分片/映射为 `self._get_layoutSFA_TV(tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[0]), cute.size(tiled_mma.permutation_mnk[2]))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1198)

<a id="args-d0fc2f64e6b947"></a> `DenseGemmKernel.kernel`：copy atom为 `atom_copy_ldmatrix_SF`，目标分片/映射为 `self._get_layoutSFB_TV(tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[1]), cute.size(tiled_mma.permutation_mnk[2]))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1206 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1206)

<a id="args-8a8348f89ee40c"></a> `FlashAttentionBackwardPostprocess.kernel`：copy atom为 `smem_copy_atom`，目标分片/映射为 `layout_tv=tiled_tmem_ld.layout_dst_tv_tiled`，值或线程布局为 `tiler_mn=tiled_tmem_ld.tiler_mn`。 [flash_bwd_postprocess.py 第 405 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L405)

<a id="args-586d720dff19f3"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：copy atom为 `atom_universal_copy`，目标分片/映射为 `layout_tv=tiled_tmem_ld_dK.layout_dst_tv_tiled`，值或线程布局为 `tiler_mn=tiled_tmem_ld_dK.tiler_mn`。 [flash_bwd_sm100.py 第 3825 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3825)

<a id="args-6d51c7532114e7"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：copy atom为 `atom_universal_copy`，目标分片/映射为 `layout_tv=tiled_tmem_ld_dV.layout_dst_tv_tiled`，值或线程布局为 `tiler_mn=tiled_tmem_ld_dV.tiler_mn`。 [flash_bwd_sm100.py 第 3772 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3772)

<a id="args-bd58b83644592d"></a> `FusedAddRMSNormKernel.kernel`：copy atom为 `copy_atom_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L319)

<a id="args-085690572c0b4e"></a> `FusedAddRMSNormKernel.kernel`：copy atom为 `copy_atom_store`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L324)

<a id="args-1b6e38537942a4"></a> `FusedAddRMSNormKernel.kernel`：copy atom为 `copy_atom_sync`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 321 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L321)

<a id="args-0c3680cb1eb1ae"></a> `FusedAddRMSNormQuantKernel.kernel`：copy atom为 `copy_atom_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L641)

<a id="args-7fa2fef13e3418"></a> `FusedAddRMSNormQuantKernel.kernel`：copy atom为 `copy_atom_store`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L646)

<a id="args-258a6e6205aafe"></a> `FusedAddRMSNormQuantKernel.kernel`：copy atom为 `copy_atom_sync`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [fused_add_rmsnorm.py 第 643 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L643)

<a id="args-ca096192b19da9"></a> `GroupedQueryAttentionDecode.reduction_cluster`：copy atom为 `dsmem_store_atom_r`，目标分片/映射为 `cute.make_ordered_layout((dsmem_store_threads, dsmem_store_values), order=(1, 0))`，值或线程布局为 `(blk_tile_n,)`。 [gqa_decode.py 第 1714 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1714)

<a id="args-1acbf9ab72030a"></a> `GroupedQueryAttentionDecode.reduction_kernel`：copy atom为 `copy_atom`，目标分片/映射为 `tv_layout`，值或线程布局为 `(d_per_blk,)`。 [gqa_decode.py 第 1918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1918)

<a id="args-e2154b37c42b16"></a> `GroupedQueryAttentionDecodePaged.decode`：copy atom为 `cpasync_atom`，目标分片/映射为 `cute.make_ordered_layout((pages_s, 1), order=(1, 0))`，值或线程布局为 `(pages_s,)`。 [gqa_decode_paged.py 第 1013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1013)

<a id="args-f9cf2508f42ef9"></a> `LayerNormKernel.kernel`：copy atom为 `copy_atom_load`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [layernorm.py 第 174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L174)

<a id="args-aae72a4e959e85"></a> `MoEDynamicKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFA_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[0]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_dynamic_kernel.py 第 1698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1698)

<a id="args-9d2eb3a0144765"></a> `MoEDynamicKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFB_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[1]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_dynamic_kernel.py 第 1706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1706)

<a id="args-57121d78edb4c0"></a> `MoEMicroKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFA_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[0]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_micro_kernel.py 第 1350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1350)

<a id="args-be94dbbf8ac6f0"></a> `MoEMicroKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFB_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[1]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_micro_kernel.py 第 1358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1358)

<a id="args-063c516e0d238b"></a> `MoEStaticKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFA_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[0]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_static_kernel.py 第 1299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1299)

<a id="args-355229abe1846d"></a> `MoEStaticKernel.kernel`：copy atom为 `atom_ld_SF`，目标分片/映射为 `self._dense_cls._get_layoutSFB_TV(self, tiled_mma)`，值或线程布局为 `(cute.size(tiled_mma.permutation_mnk[1]), cute.size(tiled_mma.permutation_mnk[2]))`。 [moe_static_kernel.py 第 1307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1307)

<a id="args-15802e802f0892"></a> `QKRMSNormKernel.kernel`：copy atom为 `copy_atom_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_1d`。 [rmsnorm.py 第 596 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L596)

<a id="args-ed21fbb33a3bc5"></a> `QKRMSNormKernel.kernel`：copy atom为 `copy_atom_store`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_1d`。 [rmsnorm.py 第 601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L601)

<a id="args-5281bc5b58d23a"></a> `QKRMSNormKernel.kernel`：copy atom为 `copy_atom_sync`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_1d`。 [rmsnorm.py 第 598 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L598)

<a id="args-74e75a06b94d9e"></a> `RMSNormFP4QuantKernel.kernel`：copy atom为 `copy_atom_load_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm_fp4quant.py 第 421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L421)

<a id="args-3c87952589d7dd"></a> `RMSNormKernel.kernel`：copy atom为 `copy_atom_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm.py 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L330)

<a id="args-3f9f3d5ec03389"></a> `RMSNormKernel.kernel`：copy atom为 `copy_atom_store`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm.py 第 335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L335)

<a id="args-a29277543b4234"></a> `RMSNormKernel.kernel`：copy atom为 `copy_atom_sync`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm.py 第 332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L332)

<a id="args-862c2f73a7d4fb"></a> `RMSNormQuantKernel.kernel`：copy atom为 `copy_atom_async`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm.py 第 883 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L883)

<a id="args-a52df3a132f06b"></a> `RMSNormQuantKernel.kernel`：copy atom为 `copy_atom_sync`，目标分片/映射为 `tv_layout`，值或线程布局为 `tiler_mn`。 [rmsnorm.py 第 885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L885)

<a id="args-d1338c9d51a6ff"></a> `make_cotiled_copy`：copy atom为 `atom`，目标分片/映射为 `layout_tv`，值或线程布局为 `tiler`，`loc=loc`，`ip=ip`。 [utils.py 第 927 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L927)

<a id="args-d20ceab1691a54"></a> `make_tmem_copy`：copy atom为 `tmem_copy_atom`，目标分片/映射为 `layout_tv`，值或线程布局为 `tiler_mn`。 [copy_utils.py 第 62 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L62)

[返回cute.make_tiled_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
