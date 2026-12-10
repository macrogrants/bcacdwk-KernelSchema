# cute.append · 调用时的参数与作用域（2）

在嵌套 layout/shape 的指定层级增加 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c2ee8496f8ea5b"></a> `LinearAttentionChunkwise._plan_tmem_offsets`：`acc_shape_kv`，`1`。 [linear_attn_sm100.py 第 201 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L201)

<a id="args-8f3d8447729365"></a> `LinearAttentionChunkwise._plan_tmem_offsets`：`acc_shape_pv`，`acc_stages`。 [linear_attn_sm100.py 第 194 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L194)

<a id="args-4d650125a916c8"></a> `LinearAttentionChunkwise._plan_tmem_offsets`：`acc_shape_qk`，`1`。 [linear_attn_sm100.py 第 186 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L186)

<a id="args-0ea52d889ea952"></a> `LinearAttentionChunkwise._plan_tmem_offsets`：`acc_shape_qk`，`acc_stages`。 [linear_attn_sm100.py 第 185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L185)

<a id="args-e022946a68301e"></a> `LinearAttentionChunkwise._plan_tmem_offsets`：`acc_shape_sq`，`1`。 [linear_attn_sm100.py 第 211 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L211)

<a id="args-54426abbc50050"></a> `LinearAttentionChunkwise.mma_partition_c`：`acc_shape`，`acc_stages`。 [linear_attn_sm100.py 第 1929 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1929)

<a id="args-7748d2c05b25e2"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`：`acc_shape_kv`，`kv_stages`。 [lightning_attn_sm100.py 第 244 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L244)

<a id="args-2633fc5469795f"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`：`acc_shape_pv`，`acc_stages`。 [lightning_attn_sm100.py 第 237 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L237)

<a id="args-1d83919573a6e4"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`：`acc_shape_qk`，`1`。 [lightning_attn_sm100.py 第 229 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L229)

<a id="args-cf64bb6c781bc1"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`：`acc_shape_qk`，`acc_stages`。 [lightning_attn_sm100.py 第 228 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L228)

<a id="args-f950e248640880"></a> `LinearAttentionChunkwiseDecay._plan_tmem_offsets`：`acc_shape_sq`，`1`。 [lightning_attn_sm100.py 第 254 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L254)

<a id="args-4265d54b6c765b"></a> `LinearAttentionChunkwiseDecay.mma_partition_c`：`acc_shape`，`acc_stages`。 [lightning_attn_sm100.py 第 2682 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2682)

<a id="args-38129debcf332e"></a> `MLAComputeRole.softmax`：`tStS_shape`，`self.mma_s_stage`。 [mla_compute.py 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L217)

<a id="args-bda8a1cadd8b03"></a> `MLACorrectionRole._tmem_load_partition`：`tOtO.layout`，`cute.make_layout(common_params.L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_correction.py 第 135 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L135)

<a id="args-a73b0e47c529bf"></a> `MLAMmaFP8Role.run`：`tOtO.layout`，`cute.make_layout(L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_mma_fp8.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L275)

<a id="args-27e3eed664132a"></a> `MLAMmaFP8Role.run`：`tStS_shape`，`self.mma_s_stage`。 [mla_mma_fp8.py 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L268)

<a id="args-acd7587d0a0123"></a> `MLAMmaRole.run`：`tOtO.layout`，`cute.make_layout(L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_mma.py 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L299)

<a id="args-a0983a55bd37e8"></a> `MLAMmaRole.run`：`tStS_shape`，`self.mma_s_stage`。 [mla_mma.py 第 292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L292)

<a id="args-c5a16fb2bf91e7"></a> `MatmulSpec.acc_layout_sm100`：`shape`，`stages`。 [tensor_spec.py 第 1064 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1064)

<a id="args-b1759ff0e58dbc"></a> `MoEMicroKernel._make_a_smem_layout`：`self.sa_tile_shape_mk`，`ab_stage`。 [moe_micro_kernel.py 第 447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L447)

<a id="args-b811214d146e52"></a> `MoEStaticKernel._make_a_smem_layout`：`self.sa_tile_shape_mk`，`ab_stage`。 [moe_static_kernel.py 第 417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L417)

<a id="args-980f1a91431852"></a> `PersistentDenseGemmKernel._compute_num_tmem_alloc_cols`：`acc_shape`，`num_acc_stage`。 [dense_gemm_persistent.py 第 1108 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L1108)

<a id="args-a3d5ec2892d438"></a> `PersistentDenseGemmKernel.kernel`：`acc_shape`，`self.num_acc_stage`。 [dense_gemm_persistent.py 第 759 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L759)

<a id="args-5237fede63065c"></a> `SSDKernel._plan_tmem_offsets`：`acc_shape_inter1`，`acc_stages`。 [ssd_kernel.py 第 3318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3318)

<a id="args-8693c21e5b9aaf"></a> `SSDKernel._plan_tmem_offsets`：`acc_shape_inter2`，`acc_stages`。 [ssd_kernel.py 第 3327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3327)

<a id="args-65aa00504feafb"></a> `SSDKernel._plan_tmem_offsets`：`acc_shape_intra1`，`intra1_acc_stages`。 [ssd_kernel.py 第 3291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3291)

<a id="args-97bfd326241a62"></a> `SSDKernel._plan_tmem_offsets`：`acc_shape_intra2`，`acc_stages`。 [ssd_kernel.py 第 3309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3309)

<a id="args-355288c7934d39"></a> `SSDKernel.mma_partition_c`：`acc_shape`，`acc_stages`。 [ssd_kernel.py 第 3779 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3779)

<a id="args-f3e02d1e8f9565"></a> `SSDKernel.pre_intra_make_delta`：`cute.append(cute.get(delta_linear_smem_layout, mode=[0]), extend_layout)`，`cute.get(delta_linear_smem_layout, mode=[1])`。 [ssd_kernel.py 第 3910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3910)

<a id="args-29818aca75f403"></a> `SSDKernel.pre_intra_make_delta`：`cute.get(delta_linear_smem_layout, mode=[0])`，`extend_layout`。 [ssd_kernel.py 第 3911 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3911)

<a id="args-0526ba473b2354"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_shape`，`num_acc_stage_overlapped`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1330)

<a id="args-cc099e471aef26"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_shape`，`self.num_acc_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1348)

<a id="args-688a9091b622ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_shape`，`num_acc_stage_overlapped`。 [dense_blockscaled_gemm_sm100.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L873)

<a id="args-9d1306aceb6fa0"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_shape`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm100.py 第 891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L891)

<a id="args-d16238fc94f357"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`：`layout[0][0]`，`layout[1]`。 [dense_blockscaled_gemm_sm103.py 第 2455 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2455)

<a id="args-83125a842772de"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`：`layout[0][1]`，`layout[2]`。 [dense_blockscaled_gemm_sm103.py 第 2456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2456)

<a id="args-fb213e54e58a4f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`：`part1`，`part3`。 [dense_blockscaled_gemm_sm103.py 第 2458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2458)

<a id="args-a9535a9f35731a"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_ab`：`part2`，`layout[3]`。 [dense_blockscaled_gemm_sm103.py 第 2457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2457)

<a id="args-3b2047dd4756fd"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`：`cute.group_modes(part1, 0, cute.rank(part1))`，`part2`。 [dense_blockscaled_gemm_sm103.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2471)

<a id="args-371d935d364360"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`：`layout[0][0]`，`layout[1]`。 [dense_blockscaled_gemm_sm103.py 第 2469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2469)

<a id="args-c75684ca1a341f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.adapt_layout_for_tma_sf`：`layout[0][1]`，`layout[2]`。 [dense_blockscaled_gemm_sm103.py 第 2470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2470)

<a id="args-2911eb11254f87"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`layout[0][0]`，`layout[1]`。 [dense_blockscaled_gemm_sm103.py 第 2441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2441)

<a id="args-167a6c74ede5bd"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`layout[0][1]`，`layout[2]`。 [dense_blockscaled_gemm_sm103.py 第 2442 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2442)

<a id="args-1ceb6442e07db5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`part1`，`part2`。 [dense_blockscaled_gemm_sm103.py 第 2443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2443)

<a id="args-5f59b31df055fb"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`result`，`layout[3]`。 [dense_blockscaled_gemm_sm103.py 第 2444 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2444)

<a id="args-ff19804687782f"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`result`，`layout[4]`。 [dense_blockscaled_gemm_sm103.py 第 2445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2445)

<a id="args-f3416376196b42"></a> `Sm103BlockScaledPersistentDenseGemmKernel.append_coalesce_layout`：`result`，`layout[5]`。 [dense_blockscaled_gemm_sm103.py 第 2446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2446)

<a id="args-dc5c209d3d81e4"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_shape`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm103.py 第 897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L897)

<a id="args-6f337b2675d7c6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`cute.append(tCtSF_compact[None, 0, 0].layout, cute.make_layout(1))`，`cute.make_layout(1)`。 [dense_blockscaled_gemm_sm103.py 第 1989 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1989)

<a id="args-4b1413fc10e5d6"></a> `Sm103BlockScaledPersistentDenseGemmKernel.mainloop_s2t_copy_and_partition`：`tCtSF_compact[None, 0, 0].layout`，`cute.make_layout(1)`。 [dense_blockscaled_gemm_sm103.py 第 1990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1990)

<a id="args-e56c7c6fa80f84"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_a`：`((mma_tiler_mnk[0] // cute.size(tiled_mma.thr_layout_vmnk.shape[0]), 16), 1, 8)`，`num_stages`。 [dense_blockscaled_gemm_sm103.py 第 1773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1773)

<a id="args-52b781419ebad5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_b`：`((mma_tiler_mnk[1] // cute.size(tiled_mma.thr_id.shape), 16), 1, 8)`，`num_stages`。 [dense_blockscaled_gemm_sm103.py 第 1816 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1816)

<a id="args-7a3c9cc4818567"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`sfa_smem_atom_layout.shape`，`num_stages`。 [dense_blockscaled_gemm_sm103.py 第 1893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1893)

<a id="args-83b322fbbada05"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfa`：`sfa_smem_atom_layout.stride`，`cute.size(cute.filter_zeros(sfa_smem_atom_layout))`。 [dense_blockscaled_gemm_sm103.py 第 1894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1894)

<a id="args-cec38dd73a9bd0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`sfb_smem_atom_layout.shape`，`num_stages`。 [dense_blockscaled_gemm_sm103.py 第 1956 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1956)

<a id="args-a731cb2a3c981e"></a> `Sm103BlockScaledPersistentDenseGemmKernel.sm103_make_smem_layout_sfb`：`sfb_smem_atom_layout.stride`，`cute.size(cute.filter_zeros(sfb_smem_atom_layout))`。 [dense_blockscaled_gemm_sm103.py 第 1957 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1957)

<a id="args-0ed1da6c5b8d5a"></a> `_Kernel.kernel`：`acc_shape`，`1`。 [test_ptx_umma_masked.py 第 150 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L150)

<a id="args-56bf4531d26cd4"></a> `alias_acc_as_tmem`：`shape`，`stage`。 [tmem.py 第 241 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L241)

<a id="args-23e16261f5a0ed"></a> `dKGemmKernel.kernel`：`acc_shape_dK`，`self.num_acc_stage`。 [flash_bwd_mla_dk_sm100.py 第 661 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L661)

<a id="args-844c044d3b8978"></a> `dKGemmKernel.kernel`：`cute.slice_(self.mma_tiler_dK, (None, None, 0))`，`1`，`up_to_rank=5`。 [flash_bwd_mla_dk_sm100.py 第 619 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L619)

<a id="args-97d1749f29e7ba"></a> `dQdQvGemmKernel.kernel`：`acc_k_shape`，`self.num_stages_acc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 674 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L674)

<a id="args-f5b67f634fc954"></a> `dQdQvGemmKernel.kernel`：`acc_v_shape`，`self.num_stages_acc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 666 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L666)

<a id="args-0736935ba5e199"></a> `kernel`：`acc_shape`，`acc_stage`。 [dense_gemm_6.py 第 204 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L204)

<a id="args-78d8025bd1b2be"></a> `make_fused_smem_layout_epi`：`epilog_shape`，`epi_stage`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L443)

<a id="args-fdb67ba9459cd5"></a> `make_smem_layout`：`shape`，`num_stages`。 [smem.py 第 148 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L148)

[返回cute.append 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
