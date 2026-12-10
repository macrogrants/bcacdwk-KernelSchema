# cute.group_modes · 调用时的参数与作用域（5）

合并指定半开区间内的 mode 并保留嵌套逻辑。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-2252c4b2f34f81"></a> `QKRMSNormKernel.kernel`：`gY_3d`，`0`，`2`。 [rmsnorm.py 第 574 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L574)

<a id="args-bc4ed643cbe7f5"></a> `RMSNormBackward.kernel`：`gX_tma`，`0`，`2`。 [rmsnorm.py 第 855 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L855)

<a id="args-385801d33f8cd7"></a> `RMSNormBackward.kernel`：`gdO_tma`，`0`，`2`。 [rmsnorm.py 第 862 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L862)

<a id="args-56a05a72dbe0a7"></a> `RMSNormBackward.kernel`：`sX`，`0`，`2`。 [rmsnorm.py 第 854 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L854)

<a id="args-af03db9d58d285"></a> `RMSNormBackward.kernel`：`sdO`，`0`，`2`。 [rmsnorm.py 第 861 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L861)

<a id="args-38e635d1b6938c"></a> `SSDKernel.epilog_tma_partition_y`：`gY_epi`，`0`，`2`。 [ssd_kernel.py 第 4268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4268)

<a id="args-277e4d2ef1ffb1"></a> `SSDKernel.epilog_tma_partition_y`：`smem_y`，`0`，`2`。 [ssd_kernel.py 第 4267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4267)

<a id="args-963095c0b51a3f"></a> `SSDKernel.tma_partition_for_mma_a_operand`：`smem_c`，`0`，`3`。 [ssd_kernel.py 第 3699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3699)

<a id="args-7b245693534e8d"></a> `SSDKernel.tma_partition_for_mma_a_operand`：`tCgC`，`0`，`3`。 [ssd_kernel.py 第 3700 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3700)

<a id="args-e875b0c50e3d22"></a> `SSDKernel.tma_partition_for_mma_b_operand`：`smem_x`，`0`，`3`。 [ssd_kernel.py 第 3660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3660)

<a id="args-d1677f9c27114e"></a> `SSDKernel.tma_partition_for_mma_b_operand`：`tCgX`，`0`，`3`。 [ssd_kernel.py 第 3661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3661)

<a id="args-b20b42d6cee6d0"></a> `SSDKernel.tma_partition_with_shape`：`gDelta`，`0`，`cute.rank(shape)`。 [ssd_kernel.py 第 3722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3722)

<a id="args-f149c217603075"></a> `SSDKernel.tma_partition_with_shape`：`smem_delta`，`0`，`cute.rank(shape)`。 [ssd_kernel.py 第 3721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3721)

<a id="args-0c4a24a98c5b27"></a> `SeqlenInfoQK.offset_batch_Q`：`mQ`，`0`，`2`。 [seqlen_info.py 第 184 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L184)

<a id="args-82c23bb15c753a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sA`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1268)

<a id="args-5f6f8c426e3f0a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sB`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1281 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1281)

<a id="args-51f3831a199748"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sSFA`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1294)

<a id="args-ffd7fb34cdea06"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sSFB`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1311)

<a id="args-a84e805185eb92"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCgA`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1269 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1269)

<a id="args-728abbb33ef184"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCgB`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1282)

<a id="args-ccdc288a75f635"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCgSFA`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1295)

<a id="args-5b88d0cd1ee0c1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCgSFB`，`0`，`3`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1312 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1312)

<a id="args-b44ec67d1f1175"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2034 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2034)

<a id="args-ff1c2a897c057e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`gC_epi`，`0`，`2`。 [dense_blockscaled_gemm_sm100.py 第 1707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1707)

<a id="args-582ee4eedc3820"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`sC`，`0`，`2`。 [dense_blockscaled_gemm_sm100.py 第 1706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1706)

<a id="args-d5df65db2fbe08"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`bSG_gC`，`1`，`cute.rank(bSG_gC)`。 [dense_blockscaled_gemm_sm100.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1422)

<a id="args-b1cc51d3708ec0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sA`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 813 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L813)

<a id="args-694b4b7542d366"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sB`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L826)

<a id="args-07fca53a5d7532"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sSFA`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L838)

<a id="args-a5af1d84def653"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sSFB`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L854)

<a id="args-9e0d62ae313786"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCgA`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 814 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L814)

<a id="args-ec785667e020a6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCgB`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L827)

<a id="args-8ffd9dc10f5dab"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCgSFA`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L839)

<a id="args-5ee4696d70920a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCgSFB`，`0`，`3`。 [dense_blockscaled_gemm_sm100.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L855)

<a id="args-bf661da0a5f27d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tTR_tAcc`，`3`，`cute.rank(tTR_tAcc)`。 [dense_blockscaled_gemm_sm100.py 第 1421 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1421)

<a id="args-7d36b3b0fbea87"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`：`part1`，`0`，`cute.rank(part1)`。 [dense_blockscaled_gemm_sm103.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2471)

<a id="args-7dc69ae841c789"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sA`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 851 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L851)

<a id="args-20d23dcf0f1fbb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sB`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L862)

<a id="args-02f298c23c58fb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sSFA`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L872)

<a id="args-c132873760d22d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sSFB`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L885)

<a id="args-f9916002f0c60a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tAgA_slice[None, None, buffer, k_tile]`，`0`，`2`。 [dense_blockscaled_gemm_sm103.py 第 975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L975)

<a id="args-e9fd51672c7121"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tBgB_slice[None, None, buffer, k_tile]`，`0`，`2`。 [dense_blockscaled_gemm_sm103.py 第 984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L984)

<a id="args-5dce8ea8b8ffab"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgA`，`0`，`1`。 [dense_blockscaled_gemm_sm103.py 第 852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L852)

<a id="args-810b2ab1c2df97"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgB`，`0`，`1`。 [dense_blockscaled_gemm_sm103.py 第 863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L863)

<a id="args-2471633916d7bb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgSFA`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L873)

<a id="args-7927a639866ff3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgSFB`，`0`，`3`。 [dense_blockscaled_gemm_sm103.py 第 886 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L886)

<a id="args-ca0519dfcfc26b"></a> `VecLoad.begin`：`tDsV`，`3`，`cute.rank(tDsV)`。 [epi_ops.py 第 373 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L373)

<a id="args-f8582ef2fa25d7"></a> `VecLoad.begin_loop`：`tDsV`，`3`，`cute.rank(tDsV)`。 [epi_ops.py 第 388 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L388)

<a id="args-9d5c204250d815"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`gK`，`0`，`2`。 [delta_rule_sm120.py 第 503 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L503)

<a id="args-21adf100e664e0"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`gQ`，`0`，`2`。 [delta_rule_sm120.py 第 528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L528)

<a id="args-b2f3d0160b7bd3"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`gV`，`0`，`2`。 [delta_rule_sm120.py 第 553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L553)

<a id="args-ecf89f31f052b3"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`sK`，`0`，`2`。 [delta_rule_sm120.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L502)

<a id="args-1e6e7130e3a86b"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`sQ`，`0`，`2`。 [delta_rule_sm120.py 第 527 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L527)

<a id="args-5718b3a3bb80fa"></a> `_FullyFusedDeltaRuleSm120.load_qkv_tma`：`sV`，`0`，`2`。 [delta_rule_sm120.py 第 552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L552)

<a id="args-ca17d0c3bff22a"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`gK`，`0`，`2`。 [delta_rule_sm90.py 第 492 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L492)

<a id="args-37b1b6f9f5aad3"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`gQ`，`0`，`2`。 [delta_rule_sm90.py 第 517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L517)

<a id="args-91f3344b62a4e8"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`gV`，`0`，`2`。 [delta_rule_sm90.py 第 542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L542)

<a id="args-197e7a27f56918"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`sK`，`0`，`2`。 [delta_rule_sm90.py 第 491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L491)

<a id="args-6a1b14a2d474b0"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`sQ`，`0`，`2`。 [delta_rule_sm90.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L516)

<a id="args-3946b910910f09"></a> `_FullyFusedDeltaRuleSm90.load_qkv_tma`：`sV`，`0`，`2`。 [delta_rule_sm90.py 第 541 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L541)

<a id="args-1a9d06e5712deb"></a> `cpasync_bulk_get_copy_fn`：`dst_tensor`，`0`，`group_rank_dst`。 [copy_utils.py 第 925 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L925)

<a id="args-da4cd51f1c6180"></a> `cpasync_bulk_get_copy_fn`：`src_tensor`，`0`，`group_rank_src`。 [copy_utils.py 第 924 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L924)

<a id="args-7813ce49c74fe9"></a> `cvt_sf_M32x4xrm_K4xrk_L_to_MKL`：`sf_swizzled_tensor`，`0`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3655)

<a id="args-47f834410c7a8c"></a> `cvt_sf_M32x4xrm_K4xrk_L_to_MKL`：`sf_swizzled_tensor`，`1`，`3`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3656)

<a id="args-7e5b03f64d102f"></a> `cvt_sf_MKL_to_M32x4xrm_K4xrk_L`：`sf_mma_tensor`，`0`，`3`。 [grouped_gemm_masked_blackwell.py 第 2812 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2812)

[返回cute.group_modes 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
