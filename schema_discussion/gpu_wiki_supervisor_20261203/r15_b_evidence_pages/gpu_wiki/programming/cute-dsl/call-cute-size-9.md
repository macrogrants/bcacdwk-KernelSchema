# cute.size · 调用时的参数与作用域（9）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-58825bea066ef2"></a> `KDAChunkwise.kernel`：`tQcMq_half`。 [kda_fully_fused_sm100_wip.py 第 2462 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2462)

<a id="args-118f034fb5d4ec"></a> `LinearAttentionChunkwise._compute_grid`：`o_shape[2][0]`。 [linear_attn_sm100.py 第 271 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L271)

<a id="args-d09b4453d92daa"></a> `LinearAttentionChunkwise._compute_grid`：`o_shape[2][1]`。 [linear_attn_sm100.py 第 273 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L273)

<a id="args-45997432158dde"></a> `LinearAttentionChunkwise.apply_mask`：`acc_qk`。 [linear_attn_sm100.py 第 1859 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1859)

<a id="args-a1d8e51cfcfab4"></a> `LinearAttentionChunkwise.exec_mma`：`tCrB`，`mode=[2]`。 [linear_attn_sm100.py 第 1946 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1946)

<a id="args-0dad4f754e5cc9"></a> `LinearAttentionChunkwiseDecay._compute_grid`：`o_shape[2][0]`。 [lightning_attn_sm100.py 第 323 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L323)

<a id="args-715dab8319f608"></a> `LinearAttentionChunkwiseDecay._compute_grid`：`o_shape[2][1]`。 [lightning_attn_sm100.py 第 325 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L325)

<a id="args-1c3f80b7b7d2a4"></a> `LinearAttentionChunkwiseDecay.apply_decay_mask`：`acc_qk`。 [lightning_attn_sm100.py 第 2542 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2542)

<a id="args-7ebf320d3e1e5c"></a> `LinearAttentionChunkwiseDecay.apply_inter_chunk_decay`：`acc_sq`。 [lightning_attn_sm100.py 第 2605 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2605)

<a id="args-0bcfa69f7314f0"></a> `LinearAttentionChunkwiseDecay.exec_mma`：`tCrB`，`mode=[2]`。 [lightning_attn_sm100.py 第 2699 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2699)

<a id="args-181129fd97482b"></a> `LinearAttentionChunkwiseDecay.kernel`：`tKcK_half`。 [lightning_attn_sm100.py 第 1829 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1829)

<a id="args-1d12ee3ff2ae66"></a> `LinearAttentionChunkwiseDecay.kernel`：`tOrO.shape[2]`。 [lightning_attn_sm100.py 第 2102 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2102)

<a id="args-14fd06e8626437"></a> `LinearAttentionChunkwiseDecay.kernel`：`tTR_rO`。 [lightning_attn_sm100.py 第 1903 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1903)

<a id="args-af5a0f4d7ef635"></a> `LinearAttentionChunkwiseDecay.kernel`：`tTR_rP`。 [lightning_attn_sm100.py 第 1861 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1861)

<a id="args-b6a8effef0a2bb"></a> `LinearAttentionChunkwiseDecay.scale_tmem_accumulator`：`tmem_acc`。 [lightning_attn_sm100.py 第 2585 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2585)

<a id="args-b16f4da93ed4bc"></a> `MLAComputeRole.softmax`：`tTR_rAcc`。 [mla_compute.py 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L260)

<a id="args-e353ba100864e8"></a> `MLACorrectionRole._epilogue_one_iter`：`tTR_rAcc`。 [mla_correction.py 第 348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L348)

<a id="args-69d935dfdd1772"></a> `MLACorrectionRole._rescale_one_iter`：`tTR_rAcc`。 [mla_correction.py 第 297 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L297)

<a id="args-737cbff5a185e1"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.tiled_mma_qk.thr_id`。 [mla_loader_fp8.py 第 85 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L85)

<a id="args-dd74f5e21c6a00"></a> `MLALoaderRole._setup_tma_partitions`：`qk_params.tiled_mma_qk.thr_id`。 [mla_loader.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L247)

<a id="args-af1e5b72efd784"></a> `MLAMmaFP8Role._gemm_qk_latent_one_stage`：`qk_params.tSrQ.shape[2]`。 [mla_mma_fp8.py 第 165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L165)

<a id="args-a1aaf94476041a"></a> `MLAMmaRole._gemm_qk_latent_one_stage`：`qk_params.tSrQ.shape[2]`。 [mla_mma.py 第 183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L183)

<a id="args-6ccd4a68de02b1"></a> `MLAStaticTileScheduler.__init__`：`grid_shape`，`loc=loc`，`ip=ip`。 [mla_helpers.py 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L202)

<a id="args-a81948761dfa2c"></a> `MLAStaticTileScheduler.__init__`：`self.persistent_blk_layout`，`loc=loc`，`ip=ip`。 [mla_helpers.py 第 200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L200)

<a id="args-635aea08f15a30"></a> `MLAStaticTileScheduler.get_grid_shape`：`grid_shape`，`loc=loc`，`ip=ip`。 [mla_helpers.py 第 226 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L226)

<a id="args-abd5e2cb40d25e"></a> `MLAStaticTileScheduler.get_grid_shape`：`params.cluster_shape_mnk`。 [mla_helpers.py 第 225 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L225)

<a id="args-2095cda6517b33"></a> `Mamba2SSDTileScheduler._get_current_work_for_linear_idx`：`self.params.problem_shape_ntiles`，`loc=loc`，`ip=ip`。 [ssd_tile_scheduler.py 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_tile_scheduler.py#L170)

<a id="args-0d62001dc2ae65"></a> `Mamba2SSDTileScheduler.create`：`grid_dim`，`loc=loc`，`ip=ip`。 [ssd_tile_scheduler.py 第 139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_tile_scheduler.py#L139)

<a id="args-41e5b1e9dbdb8e"></a> `MaskedScheduler.create`：`grid_dim`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L258)

<a id="args-e3d073de0bd9f6"></a> `MaskedSchedulerParams.get_grid_shape`：`self.problem_layout_ncluster_mnl`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 179 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L179)

<a id="args-3c39e507667772"></a> `MatmulSpec.mma_tiler_mnk`：`tiled_mma.thr_id.shape`。 [tensor_spec.py 第 996 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L996)

<a id="args-cd11e6c6ad3d0b"></a> `MatrixInverse64x64.convert_layout_c_to_a`：`c_layout.shape[0]`。 [inv.py 第 84 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L84)

<a id="args-213d312aec7447"></a> `MatrixInverse64x64.convert_layout_c_to_a`：`tiled_mma.tv_layout_A.shape[1]`。 [inv.py 第 85 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L85)

<a id="args-61d289028ab26b"></a> `MmaRole.gemm_pv`：`tOrP`，`mode=[2]`。 [mma.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L172)

<a id="args-a7856580106cad"></a> `MmaRole.gemm_qk`：`tSrQ_slice`，`mode=[2]`。 [mma.py 第 149 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L149)

<a id="args-4b003138774057"></a> `MoEDynamicKernel.kernel`：`gA`，`mode=[3]`。 [moe_dynamic_kernel.py 第 1646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1646)

<a id="args-bb40be8ccb6795"></a> `MoEDynamicKernel.kernel`：`gB_down`，`mode=[2]`。 [moe_dynamic_kernel.py 第 1656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1656)

<a id="args-fe458e691ab0b7"></a> `MoEDynamicKernel.kernel`：`gB_w13_tiled`，`mode=[2]`。 [moe_dynamic_kernel.py 第 1650 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1650)

<a id="args-453eae15084736"></a> `MoEDynamicKernel.kernel`：`tCrA`，`mode=[1]`。 [moe_dynamic_kernel.py 第 1878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1878)

<a id="args-bc182361da6135"></a> `MoEDynamicKernel.kernel`：`tCrA`，`mode=[2]`。 [moe_dynamic_kernel.py 第 1685 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1685)

<a id="args-2162ed7bdce1b7"></a> `MoEDynamicKernel.kernel`：`tCrB`，`mode=[1]`。 [moe_dynamic_kernel.py 第 1879 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1879)

<a id="args-559e856418fe2a"></a> `MoEDynamicKernel.kernel`：`tRS_rD_slice`。 [moe_dynamic_kernel.py 第 2188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2188)

<a id="args-c559e0696ca145"></a> `MoEDynamicKernel.kernel`：`tRS_rGate`，`mode=[1]`。 [moe_dynamic_kernel.py 第 1868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1868)

<a id="args-f750ab3cfbeb54"></a> `MoEDynamicKernel.kernel`：`tRS_rGate`，`mode=[2]`。 [moe_dynamic_kernel.py 第 1869 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1869)

<a id="args-3293c69b07feec"></a> `MoEDynamicKernel.kernel`：`tRS_sD`，`mode=[3]`。 [moe_dynamic_kernel.py 第 2173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2173)

<a id="args-748f5e5dd0dbf0"></a> `MoEDynamicKernel.kernel`：`tiled_mma.permutation_mnk[0]`。 [moe_dynamic_kernel.py 第 1702 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1702)

<a id="args-115df3ab8d5bd1"></a> `MoEDynamicKernel.kernel`：`tiled_mma.permutation_mnk[1]`。 [moe_dynamic_kernel.py 第 1710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1710)

<a id="args-4553b5edbc4dad"></a> `MoEDynamicKernel.kernel`：`tiled_mma.permutation_mnk[2]`。 [moe_dynamic_kernel.py 第 1703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1703)

<a id="args-2dd639c22ea3ff"></a> `MoEMicroKernel.kernel`：`gA`，`mode=[3]`。 [moe_micro_kernel.py 第 1291 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1291)

<a id="args-7cdb528a060cf4"></a> `MoEMicroKernel.kernel`：`gB_down`，`mode=[2]`。 [moe_micro_kernel.py 第 1301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1301)

<a id="args-6d0ef0ba6644a7"></a> `MoEMicroKernel.kernel`：`gB_w13_tiled`，`mode=[2]`。 [moe_micro_kernel.py 第 1295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1295)

<a id="args-ae7c9b441f6939"></a> `MoEMicroKernel.kernel`：`tCrA_full`，`mode=[2]`。 [moe_micro_kernel.py 第 1335 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1335)

<a id="args-cfad13ad17b949"></a> `MoEMicroKernel.kernel`：`tRS_rD_slice`。 [moe_micro_kernel.py 第 1865 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1865)

<a id="args-f8822bb88cf06b"></a> `MoEMicroKernel.kernel`：`tRS_rGate`，`mode=[1]`。 [moe_micro_kernel.py 第 1550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1550)

<a id="args-92d59ef4bf9026"></a> `MoEMicroKernel.kernel`：`tRS_rGate`，`mode=[2]`。 [moe_micro_kernel.py 第 1551 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1551)

<a id="args-1c27ee442c538b"></a> `MoEMicroKernel.kernel`：`tRS_sD`，`mode=[3]`。 [moe_micro_kernel.py 第 1852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1852)

<a id="args-f8ffc22833acb1"></a> `MoEMicroKernel.kernel`：`tiled_mma.permutation_mnk[0]`。 [moe_micro_kernel.py 第 1354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1354)

<a id="args-1397a80ea69222"></a> `MoEMicroKernel.kernel`：`tiled_mma.permutation_mnk[1]`。 [moe_micro_kernel.py 第 1362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1362)

<a id="args-b08c497bb80afd"></a> `MoEMicroKernel.kernel`：`tiled_mma.permutation_mnk[2]`。 [moe_micro_kernel.py 第 1355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1355)

<a id="args-2fa2b1c5e595c6"></a> `MoEStaticKernel.kernel`：`gA`，`mode=[3]`。 [moe_static_kernel.py 第 1240 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1240)

<a id="args-80c52b445e73cb"></a> `MoEStaticKernel.kernel`：`gB_down`，`mode=[2]`。 [moe_static_kernel.py 第 1250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1250)

<a id="args-dcb621b4b21227"></a> `MoEStaticKernel.kernel`：`gB_w13_tiled`，`mode=[2]`。 [moe_static_kernel.py 第 1244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1244)

<a id="args-19e1be58ad0e52"></a> `MoEStaticKernel.kernel`：`tCrA_full`，`mode=[2]`。 [moe_static_kernel.py 第 1284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1284)

<a id="args-be4c24bae78bd0"></a> `MoEStaticKernel.kernel`：`tRS_rD_slice`。 [moe_static_kernel.py 第 1782 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1782)

<a id="args-e6941e98484cdb"></a> `MoEStaticKernel.kernel`：`tRS_rGate`，`mode=[1]`。 [moe_static_kernel.py 第 1477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1477)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
