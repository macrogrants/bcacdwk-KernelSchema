# cute.cosize · 调用时的参数与作用域（4）

按布局映射求所需存储跨度，分配时要计入 stride 的空位。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dde37a0ac21249"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`k_smem_layout_staged`。 [lightning_attn_sm100.py 第 697 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L697)

<a id="args-807bc30864dc67"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`kv_k_smem_layout_single`。 [lightning_attn_sm100.py 第 717 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L717)

<a id="args-3955673a8e01a9"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`o_smem_layout_staged`。 [lightning_attn_sm100.py 第 689 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L689)

<a id="args-c725416e6b6e13"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`p_smem_layout_staged`。 [lightning_attn_sm100.py 第 706 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L706)

<a id="args-2ae90e4e72de9c"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`q_smem_layout_staged`。 [lightning_attn_sm100.py 第 693 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L693)

<a id="args-6285e5171727b8"></a> `LinearAttentionChunkwiseDecay.__call__.SharedStorage`：`v_smem_layout_staged`。 [lightning_attn_sm100.py 第 701 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L701)

<a id="args-ab4add3e875e2a"></a> `MatrixInverse64x64._jit_call.SharedStorage`：`smat_layout`。 [inv.py 第 677 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L677)

<a id="args-c4c3a39ec78d9c"></a> `MoEDynamicKernel.kernel.StorageGated`：`a_smem_staged`。 [moe_dynamic_kernel.py 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L794)

<a id="args-9ada9a9112eb14"></a> `MoEDynamicKernel.kernel.StorageGated`：`b_smem_staged`。 [moe_dynamic_kernel.py 第 798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L798)

<a id="args-1ce1de762c72c3"></a> `MoEDynamicKernel.kernel.StorageGated`：`epi_smem_staged`。 [moe_dynamic_kernel.py 第 818 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L818)

<a id="args-961da5da3c7bb0"></a> `MoEDynamicKernel.kernel.StorageGated`：`sfa_smem_staged`。 [moe_dynamic_kernel.py 第 806 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L806)

<a id="args-12d34bb91bbf1e"></a> `MoEDynamicKernel.kernel.StorageGated`：`sfb_smem_staged`。 [moe_dynamic_kernel.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L810)

<a id="args-179dc848d716fc"></a> `MoEDynamicKernel.kernel.StorageRelu2`：`a_smem_staged`。 [moe_dynamic_kernel.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L846)

<a id="args-041acc87696fb0"></a> `MoEDynamicKernel.kernel.StorageRelu2`：`b_smem_staged`。 [moe_dynamic_kernel.py 第 850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L850)

<a id="args-c895010280811e"></a> `MoEDynamicKernel.kernel.StorageRelu2`：`epi_smem_staged`。 [moe_dynamic_kernel.py 第 862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L862)

<a id="args-68817abaf65389"></a> `MoEDynamicKernel.kernel.StorageRelu2`：`sfa_smem_staged`。 [moe_dynamic_kernel.py 第 854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L854)

<a id="args-25985a62391024"></a> `MoEDynamicKernel.kernel.StorageRelu2`：`sfb_smem_staged`。 [moe_dynamic_kernel.py 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L858)

<a id="args-16cb0034ec4bc1"></a> `MoEMicroKernel.kernel.StorageGated`：`a_smem_staged`。 [moe_micro_kernel.py 第 864 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L864)

<a id="args-0b2bd550fde6b7"></a> `MoEMicroKernel.kernel.StorageGated`：`b_smem_staged`。 [moe_micro_kernel.py 第 868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L868)

<a id="args-02239eb11350a7"></a> `MoEMicroKernel.kernel.StorageGated`：`epi_smem_staged`。 [moe_micro_kernel.py 第 888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L888)

<a id="args-05c78e0528a46a"></a> `MoEMicroKernel.kernel.StorageGated`：`sfa_smem_staged`。 [moe_micro_kernel.py 第 876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L876)

<a id="args-3b047487ba7d65"></a> `MoEMicroKernel.kernel.StorageGated`：`sfb_smem_staged`。 [moe_micro_kernel.py 第 880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L880)

<a id="args-fe929d0a604569"></a> `MoEMicroKernel.kernel.StorageRelu2`：`a_smem_staged`。 [moe_micro_kernel.py 第 906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L906)

<a id="args-42e1c1cba5adea"></a> `MoEMicroKernel.kernel.StorageRelu2`：`b_smem_staged`。 [moe_micro_kernel.py 第 910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L910)

<a id="args-043800fd016d70"></a> `MoEMicroKernel.kernel.StorageRelu2`：`epi_smem_staged`。 [moe_micro_kernel.py 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L922)

<a id="args-170629a452ea87"></a> `MoEMicroKernel.kernel.StorageRelu2`：`sfa_smem_staged`。 [moe_micro_kernel.py 第 914 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L914)

<a id="args-7215df88f8199a"></a> `MoEMicroKernel.kernel.StorageRelu2`：`sfb_smem_staged`。 [moe_micro_kernel.py 第 918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L918)

<a id="args-46ee039f92edb1"></a> `MoEStaticKernel.kernel.StorageGated`：`a_smem_staged`。 [moe_static_kernel.py 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L834)

<a id="args-6db47cc76b1e6e"></a> `MoEStaticKernel.kernel.StorageGated`：`b_smem_staged`。 [moe_static_kernel.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L838)

<a id="args-a4915ff8e600e7"></a> `MoEStaticKernel.kernel.StorageGated`：`epi_smem_staged`。 [moe_static_kernel.py 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L858)

<a id="args-9879a0e38dae12"></a> `MoEStaticKernel.kernel.StorageGated`：`sfa_smem_staged`。 [moe_static_kernel.py 第 846 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L846)

<a id="args-d5ac6d6750dfdb"></a> `MoEStaticKernel.kernel.StorageGated`：`sfb_smem_staged`。 [moe_static_kernel.py 第 850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L850)

<a id="args-b4668bfe0a81ee"></a> `MoEStaticKernel.kernel.StorageRelu2`：`a_smem_staged`。 [moe_static_kernel.py 第 876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L876)

<a id="args-3e45ecbf9643a9"></a> `MoEStaticKernel.kernel.StorageRelu2`：`b_smem_staged`。 [moe_static_kernel.py 第 880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L880)

<a id="args-8a6ecfc4a5d3e7"></a> `MoEStaticKernel.kernel.StorageRelu2`：`epi_smem_staged`。 [moe_static_kernel.py 第 892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L892)

<a id="args-778cfbf12e7d60"></a> `MoEStaticKernel.kernel.StorageRelu2`：`sfa_smem_staged`。 [moe_static_kernel.py 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L884)

<a id="args-83a15e8650f750"></a> `MoEStaticKernel.kernel.StorageRelu2`：`sfb_smem_staged`。 [moe_static_kernel.py 第 888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L888)

<a id="args-8daa7b2f309c34"></a> `PersistentDenseGemmKernel.__call__`：`self.c_smem_layout_staged.outer`。 [gemm_allreduce_two_shot.py 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L594)

<a id="args-85b141b250fe94"></a> `PersistentDenseGemmKernel.__call__.SharedStorage`：`self.a_smem_layout_staged.outer`。 [gemm_allreduce_two_shot.py 第 617 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L617)

<a id="args-87865890805731"></a> `PersistentDenseGemmKernel.__call__.SharedStorage`：`self.b_smem_layout_staged.outer`。 [gemm_allreduce_two_shot.py 第 624 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L624)

<a id="args-281a9abd2cdbbe"></a> `SSDKernel.__call__.SharedStorage`：`self.b_smem_layout`。 [ssd_kernel.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L618)

<a id="args-e889a57fc59619"></a> `SSDKernel.__call__.SharedStorage`：`self.bt_internal_smem_layout`。 [ssd_kernel.py 第 623 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L623)

<a id="args-19a2d8bac6e4e7"></a> `SSDKernel.__call__.SharedStorage`：`self.c_smem_layout`。 [ssd_kernel.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L628)

<a id="args-ea1db10590c6d3"></a> `SSDKernel.__call__.SharedStorage`：`self.cumsum_delta_linear_smem_layout`。 [ssd_kernel.py 第 642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L642)

<a id="args-af49ca29bc96a3"></a> `SSDKernel.__call__.SharedStorage`：`self.d_linear_smem_layout`。 [ssd_kernel.py 第 655 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L655)

<a id="args-b55394346df2d6"></a> `SSDKernel.__call__.SharedStorage`：`self.delta_linear_smem_layout`。 [ssd_kernel.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L648)

<a id="args-5eb2e5f4bc080d"></a> `SSDKernel.__call__.SharedStorage`：`self.p_smem_layout`。 [ssd_kernel.py 第 632 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L632)

<a id="args-434c356253cabe"></a> `SSDKernel.__call__.SharedStorage`：`self.x_smem_layout`。 [ssd_kernel.py 第 614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L614)

<a id="args-dcadcb148894db"></a> `SSDKernel.__call__.SharedStorage`：`self.y_smem_layout`。 [ssd_kernel.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L636)

<a id="args-d87fb01b6493b1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__.SharedStorage`：`self.a_smem_layout_staged.outer`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 874 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L874)

<a id="args-782a1f19105a13"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__.SharedStorage`：`self.b_smem_layout_staged.outer`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 881 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L881)

<a id="args-fa87d94a7a7391"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__.SharedStorage`：`self.c_smem_layout_staged`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L903)

<a id="args-76cb2702b6d3da"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__.SharedStorage`：`self.sfa_smem_layout_staged`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L888)

<a id="args-c74a9fba601e61"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__.SharedStorage`：`self.sfb_smem_layout_staged`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L895)

<a id="args-c19e8454b6ec05"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.a_smem_layout_staged.outer`。 [dense_blockscaled_gemm_sm100.py 第 528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L528)

<a id="args-16bc657ed8740b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.b_smem_layout_staged.outer`。 [dense_blockscaled_gemm_sm100.py 第 535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L535)

<a id="args-a1e5c2be450a1d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.c_smem_layout_staged.outer`。 [dense_blockscaled_gemm_sm100.py 第 521 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L521)

<a id="args-bc9560953dfc05"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.sfa_smem_layout_staged`。 [dense_blockscaled_gemm_sm100.py 第 542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L542)

<a id="args-2013355c8ad6ef"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.sfb_smem_layout_staged`。 [dense_blockscaled_gemm_sm100.py 第 549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L549)

<a id="args-b8153a8b38acca"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.a_smem_layout_staged.outer`。 [dense_blockscaled_gemm_sm103.py 第 514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L514)

<a id="args-1ba78742ffef55"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.b_smem_layout_staged.outer`。 [dense_blockscaled_gemm_sm103.py 第 521 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L521)

<a id="args-b21ce2717f3329"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.sfa_smem_layout_staged`。 [dense_blockscaled_gemm_sm103.py 第 528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L528)

<a id="args-7466eb6472103e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__.SharedStorage`：`self.sfb_smem_layout_staged`。 [dense_blockscaled_gemm_sm103.py 第 535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L535)

<a id="args-22f07fe1ec3f1d"></a> `TensorSpec.smem_struct`：`self.smem_layout()`。 [tensor_spec.py 第 350 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L350)

<a id="args-08f68992f97d4a"></a> `TileLoad.smem_struct_field`：`smem_layout`。 [epi_ops.py 第 633 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L633)

[返回cute.cosize 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
