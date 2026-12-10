# cute.make_layout · 调用时的参数与作用域（5）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-4f270004bf446c"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_A`：`1`。 [chunk_wy_dqkg_sm100.py 第 2818 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2818)

<a id="args-270fa88078d40c"></a> `ChunkKdaBwdWyDqkgFused._tma_partition_B`：`1`。 [chunk_wy_dqkg_sm100.py 第 2844 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2844)

<a id="args-543d6bd7f6b819"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BK,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 1617 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1617)

<a id="args-24840c3a10228a"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BT, 2)`，`stride=(1, self.BT)`。 [chunk_wy_dqkg_sm100.py 第 1613 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1613)

<a id="args-953ca9e874c622"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`(self.BT,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 1607 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1607)

<a id="args-caf8b6a3aaeba1"></a> `ColVecLoad.begin`：`(ctx.tile_M, ctx.tile_N)`，`stride=self._broadcast_stride()`。 [epi_ops.py 第 448 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L448)

<a id="args-ca2fb0b2fe9f47"></a> `ColVecReduce.end_loop`：`gemm.cta_tile_shape_mnk[:2]`。 [epi_ops.py 第 898 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L898)

<a id="args-d899e627584deb"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`((cute.size(sDinv, mode=[0]), 2), cute.size(sDinv, mode=[1]))`，`stride=((sDinv.layout.stride[0], 0), sDinv.layout.stride[1])`。 [collective_inverse_hmma.py 第 98 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L98)

<a id="args-b3807860c65589"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`((cute.size(sO, mode=[0]), 2), cute.size(sO, mode=[1]))`，`stride=((sO.layout.stride[0], 0), sO.layout.stride[1])`。 [collective_inverse_hmma.py 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L105)

<a id="args-be8ae0e6c2e793"></a> `CollectiveStoreTma.partition_sd`：`1`。 [collective_store_tma.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L95)

<a id="args-68181761729cad"></a> `CorrectionRole.epilog`：`(128, corr_tile_size)`。 [correction.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L196)

<a id="args-daeee83ee0fbb8"></a> `CorrectionRole.rescale`：`(128, corr_tile_size)`。 [correction.py 第 114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L114)

<a id="args-0d61854aa52879"></a> `CorrectionRole.rescale`：`tTMrO.shape[0]`。 [correction.py 第 141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L141)

<a id="args-8148b6e5ea7c6f"></a> `CorrectionRole.run`：`(128, 2)`。 [correction.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L302)

<a id="args-1f513680c7c2fb"></a> `CpasyncGatherKVManager.create`：`(1, async_copy_elems)`。 [topk_gather_kv.py 第 99 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L99)

<a id="args-a656338472d719"></a> `CpasyncGatherKVManager.load_X`：`(head_dim,)`。 [topk_gather_kv.py 第 265 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L265)

<a id="args-4db7cf595c97f0"></a> `DenseGemmKernel._get_layoutSFA_TV`：`(tile_m, tile_k)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L645)

<a id="args-cacd9cef9e9adb"></a> `DenseGemmKernel._get_layoutSFA_TV`：`shape=(cute.size(thr_layout_vmnk[1]), cute.size(thr_layout_vmnk[2]))`，`stride=(1, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L651)

<a id="args-86cd19496e0ed2"></a> `DenseGemmKernel._get_layoutSFB_TV`：`(tile_n, tile_k)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 679 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L679)

<a id="args-1ff1cdea4c1c5c"></a> `DenseGemmKernel._get_layoutSFB_TV`：`shape=(cute.size(thr_layout_vmnk[1]), cute.size(thr_layout_vmnk[2]))`，`stride=(0, 1)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 685 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L685)

<a id="args-47e991f8785dd9"></a> `DenseGemmKernel._make_cpasync_tiled_copy`：`(1, async_copy_elems)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L721)

<a id="args-7bb0c9a6807ecd"></a> `DenseGemmKernel._make_scale_tiled_copy`：`(copy_bits // dtype.width,)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L738)

<a id="args-1f1f31d7ac8bb0"></a> `DenseGemmKernel._make_scale_tiled_copy`：`(self.num_threads_per_warp,)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L737)

<a id="args-66c2c45176f6ee"></a> `DenseGemmKernel._predicate_cpasync_rows`：`(cute.size(tCc, mode=[0, 1]), cute.size(tCc, mode=[1]), cute.size(tCc, mode=[2]))`，`stride=(cute.size(tCc, mode=[2]), 0, 1)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L748)

<a id="args-58c2fd661ed251"></a> `DenseGemmKernel._scale_copy_2d`：`tS.shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L799)

<a id="args-65f0bfa8dd467f"></a> `DenseGemmKernel._setup_attributes`：`(*self.cluster_shape_mn, 1)`。 [dense_gemm.py 第 259 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L259)

<a id="args-4d889796596867"></a> `DenseGemmKernel._setup_attributes`：`atom_shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L293)

<a id="args-6c337f08372b80"></a> `DenseGemmKernel._setup_attributes`：`self.cluster_shape_mnk`。 [dense_blockscaled_gemm_sm120_b12x.py 第 313 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L313)

<a id="args-caaefe6b758ca1"></a> `DenseGemmKernel._thrfrg_SFA`：`atom_shape_mnk[0]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 582 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L582)

<a id="args-dd5783ace97c61"></a> `DenseGemmKernel._thrfrg_SFA`：`atom_shape_mnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L583)

<a id="args-64bf8eeaee5fa9"></a> `DenseGemmKernel._thrfrg_SFA`：`cute.size(thr_layout_vmnk[1])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 594 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L594)

<a id="args-8ba891817cc231"></a> `DenseGemmKernel._thrfrg_SFA`：`cute.size(thr_layout_vmnk[3])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L595)

<a id="args-087a8c22a1d49e"></a> `DenseGemmKernel._thrfrg_SFA`：`shape=((2, 2, 8), 64)`，`stride=((8, 0, 1), 16)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 570 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L570)

<a id="args-ad07e6b3d637c9"></a> `DenseGemmKernel._thrfrg_SFB`：`atom_shape_mnk[1]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 615 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L615)

<a id="args-c3428b98d91e97"></a> `DenseGemmKernel._thrfrg_SFB`：`atom_shape_mnk[2]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 616 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L616)

<a id="args-694190c4ed538d"></a> `DenseGemmKernel._thrfrg_SFB`：`cute.size(thr_layout_vmnk[2])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 627 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L627)

<a id="args-e041aaa646840e"></a> `DenseGemmKernel._thrfrg_SFB`：`cute.size(thr_layout_vmnk[3])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L628)

<a id="args-771c3c77c1d92d"></a> `DenseGemmKernel._thrfrg_SFB`：`shape=((4, 8), 64)`，`stride=((0, 1), 8)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 605 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L605)

<a id="args-7b03faeb3117f9"></a> `DenseGemmKernel.epilogue_tma_store`：`1`。 [dense_gemm.py 第 994 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L994)

<a id="args-12205479c0ae94"></a> `DenseGemmKernel.kernel`：`(1, *cta_layout_mnk.shape)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L901)

<a id="args-bddcb326c5941a"></a> `DenseGemmKernel.kernel`：`1`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1603 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1603)

<a id="args-2c8b792902c306"></a> `DenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, 0, None, 0)).shape`。 [dense_gemm.py 第 651 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L651)

<a id="args-6b5fd637ea369d"></a> `DenseGemmKernel.kernel`：`cute.slice_(cluster_layout_vmnk, (0, None, 0, 0)).shape`。 [dense_gemm.py 第 664 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L664)

<a id="args-b173309c7c6c04"></a> `DenseGemmKernel.kernel`：`cute.slice_(cta_layout_mnk, (0, None, 0)).shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 996 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L996)

<a id="args-0eaaf3f7a6b732"></a> `DenseGemmKernel.kernel`：`cute.slice_(cta_layout_mnk, (None, 0, 0)).shape`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1008)

<a id="args-5ad98a27aa7242"></a> `DenseGemmKernel.kernel`：`rD_shape[:3]`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1592)

<a id="args-9df9f927becf0c"></a> `EpilogueRole.partition_output`：`1`。 [epilogue.py 第 62 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L62)

<a id="args-b5830c27f8a0d3"></a> `EpilogueRole.run`：`1`。 [epilogue.py 第 149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L149)

<a id="args-7599294db1b235"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：`(1, async_copy_elems)`。 [_dkdv_generic_sm80.py 第 203 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L203)

<a id="args-1879de91cc7ee3"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：`1`。 [_dkdv_d512_sm90.py 第 1676 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1676)

<a id="args-ac06be5050748f"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：`1`。 [_dkdv_d512_sm90.py 第 1604 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1604)

<a id="args-ecb7739f240a2f"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`(self.tile_m, self.A_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [_dkdv_d512_sm90.py 第 609 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L609)

<a id="args-09ea7d3e3ea16e"></a> `FFPAAttnBwdDKDVSm90SplitD.load`：`1`。 [_dkdv_d512_sm90.py 第 790 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L790)

<a id="args-8fcdac76c1a83a"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`：`sA_tail_base_layout.outer.shape`，`stride=(sA_tail_base_layout.outer.stride[0], sA_tail_base_layout.outer.stride[1], (0, self.tile_m * self.d_chunk))`。 [_dkdv_d384_sm90.py 第 175 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L175)

<a id="args-230a2635787abf"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`：`sK_persist_tail_base_layout.outer.shape`，`stride=(sK_persist_tail_base_layout.outer.stride[0], sK_persist_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk))`。 [_dkdv_d384_sm90.py 第 203 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L203)

<a id="args-8293496038847e"></a> `FFPAAttnBwdDKDVSm90SplitDD384._setup_attributes`：`sV_persist_tail_base_layout.outer.shape`，`stride=(sV_persist_tail_base_layout.outer.stride[0], sV_persist_tail_base_layout.outer.stride[1], (0, self.tile_n * self.d_chunk))`。 [_dkdv_d384_sm90.py 第 231 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L231)

<a id="args-5334e40db6186d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：`1`。 [_dkdv_d384_sm90.py 第 2201 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2201)

<a id="args-a3dbd725c5f9b7"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：`1`。 [_dkdv_d384_sm90.py 第 2325 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2325)

<a id="args-6121f30b67b91d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：`1`。 [_dkdv_d384_sm90.py 第 2138 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2138)

<a id="args-69fa454a69430a"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：`1`。 [_dkdv_d384_sm90.py 第 2263 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2263)

<a id="args-85015dde28eab3"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`(self.tile_m, self.A_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [_dkdv_d384_sm90.py 第 814 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L814)

<a id="args-e1d3e9e8b82454"></a> `FFPAAttnBwdDKDVSm90SplitDD384.load`：`1`。 [_dkdv_d384_sm90.py 第 1032 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1032)

<a id="args-09b8371dca9839"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：`(1, async_copy_elems)`。 [_dq_generic_sm80.py 第 184 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L184)

<a id="args-154cfcf9194283"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：`1`。 [_dq_d512_sm90.py 第 1802 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1802)

<a id="args-f23bb5b7c52272"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`(self.tile_m, self.A_stage)`，`stride=(1, cute.round_up(self.tile_m, 64))`。 [_dq_d512_sm90.py 第 617 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L617)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
