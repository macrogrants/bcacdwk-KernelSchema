# cute.make_tensor · 调用时的参数与作用域（11）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-29c49a768c5d19"></a> `SSDKernel.epilog_make_delta`：`smem_cumsum_delta.iterator`，`cute.make_layout((*self.tile_shape_mnk_inter2[:2], self.input_stages), stride=(1, 0, smem_cumsum_delta.layout.shape[0]))`。 [ssd_kernel.py 第 4231 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4231)

<a id="args-af27eb429f3e2d"></a> `SSDKernel.mma_partition_a_tmem`：`cute.recast_ptr(tmem_a_ptr, dtype=tCrA_fake.element_type)`，`tCrA_fake.layout`。 [ssd_kernel.py 第 3768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3768)

<a id="args-209dcc4b58537e"></a> `SSDKernel.mma_partition_c`：`tmem_acc_ptr`，`tCtAcc_fake.layout`。 [ssd_kernel.py 第 3781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3781)

<a id="args-f4d0bb26ac9750"></a> `SSDKernel.pre_inter_make_delta`：`smem_delta.iterator`，`cute.make_layout(shape, stride=(self._make_zero_stride(shape[0]), self._make_contiguous_stride(shape[1]), smem_delta.layout.stride[1]))`。 [ssd_kernel.py 第 4186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4186)

<a id="args-2bdaf9f7867767"></a> `SSDKernel.pre_intra_make_delta`：`smem_iterator`，`cute.append(cute.append(cute.get(delta_linear_smem_layout, mode=[0]), extend_layout), cute.get(delta_linear_smem_layout, mode=[1]))`。 [ssd_kernel.py 第 3908 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3908)

<a id="args-d51c659b480fb9"></a> `SSDKernel.pre_intra_make_delta`：`smem_iterator`，`cute.prepend(delta_linear_smem_layout, extend_layout)`。 [ssd_kernel.py 第 3899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3899)

<a id="args-d417cb789eb511"></a> `SSDKernel.pre_intra_tmem_load_and_partition_q`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.tile_shape_mnk_intra1, (1, 1, None))`。 [ssd_kernel.py 第 3884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3884)

<a id="args-05d41cc818b159"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`sfa.iterator`，`sfa_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L697)

<a id="args-50d69df7b5f8c4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`sfb.iterator`，`sfb_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L701)

<a id="args-4e70de64899f45"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`：`tma_tensor_sfb.iterator`，`tma_tensor_sfb_new_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 803 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L803)

<a id="args-5c8d7d8a51488a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_tmem_ptr`，`tCtAcc_fake.layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1631 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1631)

<a id="args-60cc52c0a29a1b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1645)

<a id="args-d6e916f0ab2195"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1660 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1660)

<a id="args-01fac92236a4d4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`shifted_ptr`，`tCtSFB_layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1740 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1740)

<a id="args-61997b10e12077"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tmem_ptr`，`tCtAcc_fake.layout`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1955)

<a id="args-e58bf9f1825ec3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`a_ptr`，`layout=cute.make_ordered_layout((m, k, 1), order=(1, 0, 2))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2715 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2715)

<a id="args-590bd9f670556b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`a_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, m // 128, 4, scale_k // 4, 1), order=(2, 1, 4, 0, 3, 5))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2721)

<a id="args-ad5286699435e2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`alpha_ptr`，`layout=cute.make_layout((l,))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2736)

<a id="args-4da117dcaac691"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`b_ptr`，`layout=cute.make_ordered_layout((n, k, l), order=(1, 0, 2))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2718 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2718)

<a id="args-d7de03c1950127"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`b_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, n // 128, 4, scale_k // 4, l), order=(2, 1, 4, 0, 3, 5))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2727)

<a id="args-734953b7e50971"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`c_ptr`，`layout=cute.make_ordered_layout((num_tokens, n, 1), order=(1, 0, 2))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2733)

<a id="args-ea0a39127b3eb3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`num_non_exiting_tiles_ptr`，`layout=cute.make_layout((1,))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2747)

<a id="args-f390417a59c4b5"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`permuted_idx_to_expanded_idx_ptr`，`layout=cute.make_layout((m,))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2744)

<a id="args-2f18f0ed76f4cf"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`tile_idx_to_group_idx_ptr`，`layout=cute.make_layout((num_tiles,))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2738)

<a id="args-a06f623b0dced8"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`tile_idx_to_mn_limit_ptr`，`layout=cute.make_layout((num_tiles,))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2741 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2741)

<a id="args-d8e2545e81caec"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`token_final_scales_ptr`，`layout=cute.make_ordered_layout((num_tokens, top_k), order=(1, 0))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2750 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2750)

<a id="args-434b820bb25eef"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`sfa_tensor.iterator`，`sfa_layout`。 [dense_blockscaled_gemm_sm100.py 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L368)

<a id="args-c42df64318da1d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`sfb_tensor.iterator`，`sfb_layout`。 [dense_blockscaled_gemm_sm100.py 第 374 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L374)

<a id="args-293f7a12906e03"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`tma_tensor_sfb.iterator`，`tma_tensor_sfb_new_layout`。 [dense_blockscaled_gemm_sm100.py 第 477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L477)

<a id="args-b33c7a1095009d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr`，`tCtAcc_fake.layout`。 [dense_blockscaled_gemm_sm100.py 第 1091 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1091)

<a id="args-6a9f159733b196"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout`。 [dense_blockscaled_gemm_sm100.py 第 1105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1105)

<a id="args-6c8d354a289e4f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout`。 [dense_blockscaled_gemm_sm100.py 第 1119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1119)

<a id="args-1648f237779f7e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`shifted_ptr`，`tCtSFB_layout`。 [dense_blockscaled_gemm_sm100.py 第 1192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1192)

<a id="args-646a1f660b3477"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`smem_out_ptrs_ptr`，`(8,)`。 [grouped_gemm_masked_blackwell.py 第 2003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2003)

<a id="args-836a1507ceab1c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`subtile_topk_ptr`，`cute.make_layout((epi_tile[0].shape, epi_tile[1].shape), stride=topk_stride)`。 [grouped_gemm_masked_blackwell.py 第 1951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1951)

<a id="args-c1991c003220b6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`a_ptr`，`layout=cute.make_ordered_layout((m, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm100.py 第 2167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2167)

<a id="args-66d93311a988b6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`a_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_m, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm100.py 第 2188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2188)

<a id="args-c85e1add66f5d6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`b_ptr`，`layout=cute.make_ordered_layout((n, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm100.py 第 2171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2171)

<a id="args-54ff0610fcaa24"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`b_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_n, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm100.py 第 2195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2195)

<a id="args-e971786a90b097"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(0, 1, 2))`。 [dense_blockscaled_gemm_sm100.py 第 2177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2177)

<a id="args-c2e8241de51d78"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm100.py 第 2182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2182)

<a id="args-99edd4e3522563"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`sfa_tensor.iterator`，`sfa_layout`。 [dense_blockscaled_gemm_sm103.py 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L368)

<a id="args-53d1fd9e7a09b2"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`sfb_tensor.iterator`，`sfb_layout`。 [dense_blockscaled_gemm_sm103.py 第 371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L371)

<a id="args-bc9ff751fbe12d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr`，`tCtAcc_fake.layout`。 [dense_blockscaled_gemm_sm103.py 第 1108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1108)

<a id="args-add1b9a5860bdf"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cta_tCgA.iterator`，`cute.tiled_divide(cta_tCgA.layout, (cute.size(tiled_mma.tv_layout_A[1][0]), 128))`。 [dense_blockscaled_gemm_sm103.py 第 798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L798)

<a id="args-e1b555c91728a3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cta_tCgB.iterator`，`cute.tiled_divide(cta_tCgB.layout, (cute.size(tiled_mma.tv_layout_B[1][0]), 128))`。 [dense_blockscaled_gemm_sm103.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L809)

<a id="args-b9096ed487d161"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`gSFA_mkl.iterator`，`cute.tiled_divide(gSFA_mkl.layout, (self.mma_sf_tiler[0], self.mma_sf_tiler[2]))`。 [dense_blockscaled_gemm_sm103.py 第 816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L816)

<a id="args-1da4bdafced251"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`gSFB_nkl.iterator`，`cute.tiled_divide(gSFB_nkl.layout, (self.mma_sf_tiler[1], self.mma_sf_tiler[2]))`。 [dense_blockscaled_gemm_sm103.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L823)

<a id="args-d0f92785f1a5b9"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout`。 [dense_blockscaled_gemm_sm103.py 第 1143 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1143)

<a id="args-6f972354d310aa"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout_mma`。 [dense_blockscaled_gemm_sm103.py 第 1144 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1144)

<a id="args-9047d3266ac02f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout`。 [dense_blockscaled_gemm_sm103.py 第 1162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1162)

<a id="args-c4682194b63041"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout_mma`。 [dense_blockscaled_gemm_sm103.py 第 1163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1163)

<a id="args-d0ef5d2b10d16e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgA_mkl_tmp.iterator`，`tCgA_layout`。 [dense_blockscaled_gemm_sm103.py 第 796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L796)

<a id="args-8f4942064369fa"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tCgB_nkl_tmp.iterator`，`tCgB_layout`。 [dense_blockscaled_gemm_sm103.py 第 807 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L807)

<a id="args-073e9beadcccce"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tCtSF_compact.iterator`，`cute.append(cute.append(tCtSF_compact[None, 0, 0].layout, cute.make_layout(1)), cute.make_layout(1))`。 [dense_blockscaled_gemm_sm103.py 第 1987 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1987)

<a id="args-b14ab3f8bb5fd5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.make_desc_and_call_mma`：`a_desc`，`view_layout`。 [dense_blockscaled_gemm_sm103.py 第 1694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1694)

<a id="args-386813182c57e3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.make_desc_and_call_mma`：`b_desc`，`view_layout`。 [dense_blockscaled_gemm_sm103.py 第 1695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1695)

<a id="args-d0ef11c9afe09c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`a_fp4_ptr`，`layout=cute.make_ordered_layout((m, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm103.py 第 2519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2519)

<a id="args-a2e4c12f106eeb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`a_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_m, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm103.py 第 2543 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2543)

<a id="args-0556300094a0bd"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`b_fp4_ptr`，`layout=cute.make_ordered_layout((n, k, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm103.py 第 2524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2524)

<a id="args-6287742ed66dba"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`b_sf_ptr`，`layout=cute.make_ordered_layout((32, 4, sf_n, 4, sf_k, l), order=(2, 1, 4, 0, 3, 5))`。 [dense_blockscaled_gemm_sm103.py 第 2550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2550)

<a id="args-5b87fec5653848"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(0, 1, 2))`。 [dense_blockscaled_gemm_sm103.py 第 2533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2533)

<a id="args-0cd5e371176aca"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mC.iterator`，`layout=cute.make_ordered_layout((m, n, l), order=(1, 0, 2))`。 [dense_blockscaled_gemm_sm103.py 第 2538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2538)

<a id="args-22ab7d142e14c1"></a> `SoftmaxRole.run`：`tScS.iterator`，`tScS_vec_layout`。 [softmax.py 第 500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L500)

<a id="args-0a12571796c345"></a> `SoftmaxRole.run`：`tStS.iterator + tmem_p_offset`，`tStS_P_layout`。 [softmax.py 第 505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L505)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
