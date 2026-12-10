# cute.filter_zeros · 调用时的参数与作用域（2）

去除零 stride 维所造成的重复覆盖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-42b16f79f9587c"></a> `MoEStaticKernel.kernel`：`tAsSFA`。 [moe_static_kernel.py 第 1148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1148)

<a id="args-2d62e454804723"></a> `MoEStaticKernel.kernel`：`tBgSFB_down`。 [moe_static_kernel.py 第 1209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1209)

<a id="args-3dab47ce7bf6e5"></a> `MoEStaticKernel.kernel`：`tBgSFB_w13`。 [moe_static_kernel.py 第 1182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1182)

<a id="args-9ca22fc0b85698"></a> `MoEStaticKernel.kernel`：`tBsB_w13_up`。 [moe_static_kernel.py 第 1180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1180)

<a id="args-31d3e55226fd08"></a> `MoEStaticKernel.kernel`：`tBsSFB_down`。 [moe_static_kernel.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1208)

<a id="args-2d3f00912ddc20"></a> `MoEStaticKernel.kernel`：`tBsSFB_w13`。 [moe_static_kernel.py 第 1181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1181)

<a id="args-53d385985f0db2"></a> `MoEStaticKernel.kernel`：`tBsSFB_w13_up`。 [moe_static_kernel.py 第 1183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1183)

<a id="args-4b64ea48972b3e"></a> `RmsFinalReduce.kernel`：`tXrX`。 [rms_final_reduce.py 第 94 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L94)

<a id="args-a526764a06bc2e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tAgSFA`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1299)

<a id="args-b54140be406eae"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tAsSFA`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1298)

<a id="args-2985348fb8265e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tBgSFB`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1315)

<a id="args-12afb1de810194"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tBsSFB`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1314)

<a id="args-fcdd693b16cd34"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.mainloop_s2t_copy_and_partition`：`sSF`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L986)

<a id="args-fd088bd94e2a63"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.mainloop_s2t_copy_and_partition`：`tSF`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 988 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L988)

<a id="args-c0a462c914f2c6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tAgSFA`。 [dense_blockscaled_gemm_sm100.py 第 842 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L842)

<a id="args-8f9019f2c47c56"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tAsSFA`。 [dense_blockscaled_gemm_sm100.py 第 841 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L841)

<a id="args-9428bf9b1383ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tBgSFB`。 [dense_blockscaled_gemm_sm100.py 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L858)

<a id="args-e1ec250bc6bd2a"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tBsSFB`。 [dense_blockscaled_gemm_sm100.py 第 857 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L857)

<a id="args-1e59ec8dba8e46"></a> `Sm100BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`sSF`。 [dense_blockscaled_gemm_sm100.py 第 1559 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1559)

<a id="args-53b1a9e899323c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tSF`。 [dense_blockscaled_gemm_sm100.py 第 1561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1561)

<a id="args-526725ff7b2d96"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tAgSFA_slice[None, k_tile * self.sf_buffers_per_tile_k + sf_stage]`。 [dense_blockscaled_gemm_sm103.py 第 1050 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1050)

<a id="args-6ce29f7e8e526a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tAsSFA`。 [dense_blockscaled_gemm_sm103.py 第 875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L875)

<a id="args-26d0e5b647974f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tBgSFB_slice[None, k_tile * self.sf_buffers_per_tile_k + sf_stage]`。 [dense_blockscaled_gemm_sm103.py 第 1055 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1055)

<a id="args-b6ea64218bfb38"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tBsSFB`。 [dense_blockscaled_gemm_sm103.py 第 888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L888)

<a id="args-911f35a75c5d87"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`sSF`。 [dense_blockscaled_gemm_sm103.py 第 1984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1984)

<a id="args-60aa905cba5bf7"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tSF`。 [dense_blockscaled_gemm_sm103.py 第 1986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1986)

<a id="args-5237c931a7a450"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`sfa_smem_atom_layout`。 [dense_blockscaled_gemm_sm103.py 第 1896 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1896)

<a id="args-38705b64b2e21f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`sfb_smem_atom_layout`。 [dense_blockscaled_gemm_sm103.py 第 1959 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1959)

<a id="args-883195f6991171"></a> `VecLoad.begin_loop`：`tDsV_cur`。 [epi_ops.py 第 390 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L390)

<a id="args-7e067fbb5fa97a"></a> `VecReduce.begin_loop`：`result`。 [epi_ops.py 第 866 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L866)

<a id="args-74f64a11b3c5dd"></a> `s2t_get_copy_fn`：`dst_tensor`。 [copy_utils.py 第 1043 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1043)

<a id="args-ac0b4bcd8306af"></a> `s2t_get_copy_fn`：`src_tensor`。 [copy_utils.py 第 1041 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1041)

<a id="args-029daf68ae96d2"></a> `sm120_make_smem_layout_sfa`：`smem_layout`。 [utils.py 第 566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L566)

<a id="args-520c2df2fb6f2d"></a> `sm120_make_smem_layout_sfb`：`smem_layout`。 [utils.py 第 652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L652)

<a id="args-9ae205f6d29d0e"></a> `tma_get_copy_fn`：`g`。 [copy_utils.py 第 1012 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1012)

<a id="args-aa6540fca92f0a"></a> `tma_get_copy_fn`：`s`。 [copy_utils.py 第 1011 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1011)

[返回cute.filter_zeros 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
