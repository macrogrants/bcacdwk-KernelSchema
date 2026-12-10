# cute.make_layout · 调用时的参数与作用域（12）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9a734f0b54bb32"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`：`(cta_tile[0], cta_tile[1])`，`stride=(cta_tile[1] + swizzled_pad, 1)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2323)

<a id="args-c4a1bed934cd20"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 516 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L516)

<a id="args-f90f574bf2e019"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`：`(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1], self.num_c_stage)`，`stride=(self.cta_tile_shape_mnk[1] + swizzled_pad, 1, self.cta_tile_shape_mnk[0] * (self.cta_tile_shape_mnk[1] + 8))`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 589 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L589)

<a id="args-a668e259450ff9"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`(5, self.num_tile_stage)`，`stride=(1, 5)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1183)

<a id="args-1686a8cb1d3502"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`(self.cta_tile_shape_mnk[0], self.num_meta_stage)`，`stride=(1, self.cta_tile_shape_mnk[0])`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1187)

<a id="args-a6c7ca81c35b3b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cute.slice_(cluster_layout_sfb_vmnk, (0, None, 0, 0)).shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1302)

<a id="args-ca1885f987090d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1259)

<a id="args-93904fa4f3dd63"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1272)

<a id="args-089417c4453b1b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tCtAcc_fake.shape`，`stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1])`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1335)

<a id="args-ab8ff38f87ccd1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(1,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2748)

<a id="args-b01fd9ab92709d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(l,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2736)

<a id="args-89ef4d9cf3b6d7"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(m,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2745)

<a id="args-80377dc93bfa1f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`：`(num_tiles,)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2739)

<a id="args-64c254fe01cec6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__call__`：`new_shape`，`stride=new_stride`。 [dense_blockscaled_gemm_sm100.py 第 476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L476)

<a id="args-9312dc756384f4"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [dense_blockscaled_gemm_sm100.py 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L216)

<a id="args-c92afad25e43e6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_gmem_copy_and_partition`：`1`。 [dense_blockscaled_gemm_sm100.py 第 1713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1713)

<a id="args-7b4ddf699c73fa"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`(epi_tile[0].shape, epi_tile[1].shape)`，`stride=topk_stride`。 [grouped_gemm_masked_blackwell.py 第 1953 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1953)

<a id="args-ee8146f92ebba9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_sfb_vmnk, (0, None, 0, 0)).shape`。 [dense_blockscaled_gemm_sm100.py 第 845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L845)

<a id="args-8064e9723c2df1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [dense_blockscaled_gemm_sm100.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L804)

<a id="args-da0f01e8fd224d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [dense_blockscaled_gemm_sm100.py 第 817 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L817)

<a id="args-321ff692107cb6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`self.mma_inst_shape_mnk[1]`。 [grouped_gemm_masked_blackwell.py 第 1280 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1280)

<a id="args-026935a3d1d7f9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tCtAcc_fake.shape`，`stride=(tCtAcc_fake.stride[0], tCtAcc_fake.stride[1], tCtAcc_fake.stride[2], (256 - self.num_sf_tmem_cols) * tCtAcc_fake.stride[0][1])`。 [dense_blockscaled_gemm_sm100.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L878)

<a id="args-b994da03dd326b"></a> `Sm100FmhaClcDynamicTileSchedulerParams.__init__`：`cute.ceil_div(self.problem_shape_ntile_mnl, cluster_shape_mnk[:2])`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1436 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1436)

<a id="args-45322e326c5d02"></a> `Sm100FmhaStaticTileScheduler.__init__`：`params.problem_shape_mbh`，`loc=loc`，`ip=ip`。 [tile_scheduler.py 第 1230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1230)

<a id="args-aaed77b121bfbc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.Sm103BlockScaledBasicChunk.__post_init__`：`shape=atom_shape`，`stride=atom_stride`。 [dense_blockscaled_gemm_sm103.py 第 1847 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1847)

<a id="args-d52b17c17a5e98"></a> `Sm103BlockScaledPersistentDenseGemmKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [dense_blockscaled_gemm_sm103.py 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L227)

<a id="args-8dd0b1ceff369f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_sfb_vmnk, (0, None, 0, 0)).shape`。 [dense_blockscaled_gemm_sm103.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L878)

<a id="args-ae6e270c910bef"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [dense_blockscaled_gemm_sm103.py 第 843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L843)

<a id="args-be3eeb9ac91191"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [dense_blockscaled_gemm_sm103.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L855)

<a id="args-4e400716ead209"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sSFA_iter_shape`。 [dense_blockscaled_gemm_sm103.py 第 1132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1132)

<a id="args-4318aa34f8bb60"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`sSFB_iter_shape`。 [dense_blockscaled_gemm_sm103.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1138)

<a id="args-278ad2fc5ff75f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`1`。 [dense_blockscaled_gemm_sm103.py 第 1990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1990)

<a id="args-55dcc6171d2670"></a> `Sm103BlockScaledPersistentDenseGemmKernel.make_desc_and_call_mma`：`1`，`stride=0`。 [dense_blockscaled_gemm_sm103.py 第 1693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1693)

<a id="args-549e09cf79bae4"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`cute.shape_div(mma_sfa_tiler, cute.product_each(sf_atom.shape))`。 [dense_blockscaled_gemm_sm103.py 第 1888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1888)

<a id="args-e7a10e28ba6284"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`shape=cute.append(sfa_smem_atom_layout.shape, num_stages)`，`stride=cute.append(sfa_smem_atom_layout.stride, cute.size(cute.filter_zeros(sfa_smem_atom_layout)))`。 [dense_blockscaled_gemm_sm103.py 第 1892 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1892)

<a id="args-26dbc934da60c5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`cute.shape_div(mma_sfb_tiler, cute.product_each(sf_atom.shape))`。 [dense_blockscaled_gemm_sm103.py 第 1931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1931)

<a id="args-3707e198707c3a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`cute.shape_div(mma_sfb_tiler, cute.product_each(sf_k_major_atom256.shape))`。 [dense_blockscaled_gemm_sm103.py 第 1948 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1948)

<a id="args-49d159f4c1ad11"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`shape=((32, 4, 2), (sf_vec_size, 4))`，`stride=((16, 4, mma_sfb_tiler[1] // sf_vec_size // 4 * 512), (0, 1))`。 [dense_blockscaled_gemm_sm103.py 第 1936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1936)

<a id="args-9899f65969494c"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`shape=cute.append(sfb_smem_atom_layout.shape, num_stages)`，`stride=cute.append(sfb_smem_atom_layout.stride, cute.size(cute.filter_zeros(sfb_smem_atom_layout)))`。 [dense_blockscaled_gemm_sm103.py 第 1955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1955)

<a id="args-f4ad5f3fd183c8"></a> `SoftmaxRole.run`：`(128, 2)`。 [softmax.py 第 496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L496)

<a id="args-8aec6aeec1f2d5"></a> `SoftmaxRole.run`：`(128, tilePlikeFP32)`。 [softmax.py 第 502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L502)

<a id="args-9290699c85b9a2"></a> `SoftmaxRole.softmax_epilog`：`(128, corr_tile_size)`。 [softmax.py 第 395 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L395)

<a id="args-81adc6796141d6"></a> `SoftmaxRole.step`：`(128, 2)`。 [softmax.py 第 182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L182)

<a id="args-0590da12296231"></a> `SoftmaxRole.step`：`(128, tilePlikeFP32)`。 [softmax.py 第 186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L186)

<a id="args-2f838b38a6e3f0"></a> `SoftmaxRole.step`：`frg_tile`。 [softmax.py 第 209 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L209)

<a id="args-6386cc4f35fe02"></a> `SoftmaxRole.step`：`frg_tile_r`。 [softmax.py 第 326 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L326)

<a id="args-74068c76ac6e22"></a> `SoftmaxSm100.apply_exp2_convert`：`frg_tile`。 [softmax.py 第 361 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L361)

<a id="args-fb837a65522829"></a> `SoftmaxSm100.scale_apply_exp2_convert`：`frg_tile`。 [softmax.py 第 420 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L420)

<a id="args-b002808707aa04"></a> `TensorSpec.smem_layout`：`(self.shape[0], self.stage)`。 [tensor_spec.py 第 294 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L294)

<a id="args-e9c4044b924cb1"></a> `TensorSpec.tma_load_fn`：`1`。 [tensor_spec.py 第 373 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L373)

<a id="args-3d3912a2c50d7c"></a> `TensorSpec.tma_store_fn`：`1`。 [tensor_spec.py 第 382 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L382)

<a id="args-9f24cf3f49dea3"></a> `VecLoad.begin`：`(ctx.tile_M, ctx.tile_N)`，`stride=self._broadcast_stride()`。 [epi_ops.py 第 367 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L367)

<a id="args-be94bb6fab9572"></a> `VecLoad.get_smem_tensor`：`self._tile_size(gemm.cta_tile_shape_mnk)`。 [epi_ops.py 第 330 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L330)

<a id="args-ee76fcea40d487"></a> `VecReduce.begin`：`(ctx.tile_M, ctx.tile_N)`，`stride=self._broadcast_stride()`。 [epi_ops.py 第 854 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L854)

<a id="args-1ff93b60be503a"></a> `VecReduce.get_smem_tensor`：`(self._tile_size(gemm.cta_tile_shape_mnk), smem_warps)`。 [epi_ops.py 第 849 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L849)

<a id="args-7465ce0085d40d"></a> `_DynamicMoELaunch.__call__`：`(max_phys_tiles,)`，`stride=(1,)`。 [moe_dispatch.py 第 1450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1450)

<a id="args-9b7cc68c23b50f"></a> `_DynamicMoELaunch.__call__`：`(max_tasks,)`，`stride=(1,)`。 [moe_dispatch.py 第 1431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1431)

<a id="args-635090d1a515e0"></a> `_DynamicMoELaunch.__call__`：`(num_tokens * self._num_topk,)`，`stride=(1,)`。 [moe_dispatch.py 第 1398 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1398)

<a id="args-f2328b17092689"></a> `_DynamicMoELaunch.__call__`：`(num_tokens, self._k)`，`stride=(self._k, 1)`。 [moe_dispatch.py 第 1394 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1394)

<a id="args-20212131fe3b94"></a> `_DynamicMoELaunch.__call__`：`(rows_padded * self._cols_pad_k,)`，`stride=(1,)`。 [moe_dispatch.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1422)

<a id="args-148f58fa9e0a17"></a> `_DynamicMoELaunch.__call__`：`(rows_padded * self._packed_storage_cols,)`，`stride=(1,)`。 [moe_dispatch.py 第 1416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1416)

<a id="args-87d4a1e85050c1"></a> `_DynamicMoELaunch.__call__`：`(rows_padded, self._k, 1)`，`stride=(self._k, 1, rows_padded * self._k)`。 [moe_dispatch.py 第 1410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1410)

<a id="args-4f29ffae1c5d0a"></a> `_DynamicMoELaunch.__call__`：`(rows_padded,)`，`stride=(1,)`。 [moe_dispatch.py 第 1425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1425)

<a id="args-93fba4494759c3"></a> `_FullyFusedDeltaRuleSm120.__call__`：`(8, 8)`，`stride=(8, 1)`。 [delta_rule_sm120.py 第 1542 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1542)

<a id="args-e8df74d8b05291"></a> `_FullyFusedDeltaRuleSm120.__call__`：`(self.BLK_KV, self.alpha_beta_stage)`。 [delta_rule_sm120.py 第 1552 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1552)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
