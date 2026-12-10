# SM100 · 内核配置如何取值（36）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f1d70a16c732d"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1814)

<a id="rule-950db9f13961d"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] == 256 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1762)

<a id="rule-b060aa15c2dac"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1765)

<a id="rule-8dc9fa0143801"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。MMA 组织 `mma_inst_bits_k` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L155)

<a id="rule-5d836a421c7b6"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L192)

<a id="rule-be483ecabdb87"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler_sfb` 取 `(self.mma_inst_shape_mnk_sfb[0], self.mma_inst_shape_mnk_sfb[1], self.mma_inst_shape_mnk_sfb[2] * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L198)

<a id="rule-712a1510cb2e4"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_inst_shape_mnk[0], self.mma_inst_shape_mnk[1], self.mma_inst_shape_mnk[2] * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L193)

<a id="rule-a5b046e11e03f"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk_sfb` 取 `(self.mma_tiler_sfb[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler_sfb[1], self.mma_tiler_sfb[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L208)

<a id="rule-59847b30422e6"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L203)

<a id="rule-b2340dfc5d35a"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mnk_sfb` 取 `(self.mma_inst_shape_mnk[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mnk[1], 128), self.mma_inst_shape_mnk[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L163)

<a id="rule-bfa001f9ddc9e"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mnk` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_bits_k // self.a_dtype.width)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L157)

<a id="rule-3bc7478309975"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。数量 `self.num_accumulator_tmem_cols` 取 `self.cta_tile_shape_mnk[1] * self.num_acc_stage if not self.overlapping_accum else self.cta_tile_shape_mnk[1] * 2 - self.num_sf_tmem_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L300)

<a id="rule-c1dad5080fc3e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2019)

<a id="rule-6a9bc6f204157"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L648)

<a id="rule-39b66c92f01e3"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L688)

<a id="rule-6af9a750c80ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.overlapping_accum)`。数量 `num_acc_stage_overlapped` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L871)

<a id="rule-29c192c0bccde"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `use_2cta_instrs；warp_idx == self.tma_warp_id`。线程数 `num_tmem_dealloc_threads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L705)

<a id="rule-b6c71562b0703"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1381)

<a id="rule-e5b7ca90ec0d3"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `num_prev_subtiles` 取 `tile_sched.num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1428)

<a id="rule-3dd6d77925776"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `epilog_threads` 取 `32 * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1478)

<a id="rule-7d5bb100eb70c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `epilog_threads` 取 `32 * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1520)

<a id="rule-bbf8f30dc893e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1319)

<a id="rule-189fc89e15b9f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.overlapping_accum)`。tile 配置 `reverse_subtile` 取 `cutlass.Boolean(True) if acc_stage_index == 0 else cutlass.Boolean(False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1402)

<a id="rule-0d2f551a5d4ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.overlapping_accum)；reverse_subtile`。tile 配置 `real_subtile_idx` 取 `self.cta_tile_shape_mnk[1] // self.epi_tile_n - 1 - subtile_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1434)

<a id="rule-a3f4d9973eb21"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1148)

<a id="rule-bc7aa9ad68b12"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1075)

<a id="rule-78fc5938f4839"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L929)

<a id="rule-c30129d857077"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id；cutlass.const_expr(self.use_prefetch)；k_block < k_block_cnt - self.prefetch_dist`。块配置 `future_k_block` 取 `ab_producer_state.count + self.prefetch_dist`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1028)

<a id="rule-8f2c89840f11e"></a> `Sm100DenseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L53)

<a id="rule-8b3c56949885e"></a> `Sm100DenseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L53)

<a id="rule-17ee1b49e2de0"></a> `Sm100DenseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L51)

<a id="rule-9e17f5729989a"></a> `Sm100DenseGemmTmaUmmaCarveout`。屏障 `LoadOrderBarrierStorage` 取 `sizeof(typename cutlass::OrderedSequenceBarrier<1,2>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L51)

<a id="rule-5334fdfcdc277"></a> `Sm100DenseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L47)

<a id="rule-cba04120664fb"></a> `Sm100DenseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L47)

<a id="rule-457fb757b8a65"></a> `Sm100DenseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L47)

<a id="rule-b4c7db73894bc"></a> `Sm100DenseGemmTmaUmmaCarveout`。流水模式 `AccumulatorPipelineStorage` 取 `sizeof(typename cutlass::PipelineUmmaAsync<AccumulatorPipelineStageCount>::SharedStorage)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm100_pipeline_carveout.inl#L47)

<a id="rule-c7549ebaf7129"></a> `Sm100EpilogueDescriptor`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1351)

<a id="rule-732823b2013ac"></a> `Sm100EpilogueDescriptor`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1324)

<a id="rule-9f8ad46c0a35a"></a> `Sm100EpilogueDescriptor`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1323)

<a id="rule-2a82e58d8b6c2"></a> `Sm100EpilogueDescriptor`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1324)

<a id="rule-28d03978f4c16"></a> `Sm100EpilogueDescriptor`。MMA 组织 `Is2SmMma` 取 `is_base_of_v<TmaWarpSpecialized2Sm, Schedule> &#124;&#124; is_base_of_v<NoSmemWarpSpecialized2Sm, Schedule>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1372)

<a id="rule-9c9c416e40002"></a> `Sm100EpilogueDescriptor`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1363)

<a id="rule-a2fad54279513"></a> `Sm100EpilogueDescriptor`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1336)

<a id="rule-452a600efd32a"></a> `Sm100EpilogueDescriptor`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1335)

<a id="rule-ff872d22e9a5a"></a> `Sm100EpilogueDescriptor`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1336)

<a id="rule-7e1d4769d98f7"></a> `Sm100EpilogueDescriptor`。tile 配置 `EpiTiles` 取 `size(shape_div(take<0,2>(CtaTileShape_MNK{}), EpilogueTileShape_MN{}))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/epilogue/collective/builders/sm100_builder.inl#L1384)

<a id="rule-45e5eb7f819b8"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-e77867cf34485"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-9c4beebf113bd"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-288488f77f3fe"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-c3db2bd258b79"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-d9dca2551deec"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumComputeWarps` 取 `8`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L91)

<a id="rule-df2209fcbc565"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-0bff66ff11060"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L93)

<a id="rule-0dfaec4e52996"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-0caff9e7b72a9"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-de50c5ad65cee"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-71a44fb398111"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumReduceWarps` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L92)

<a id="rule-04d73a50c0e1f"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-0d43dfa7390ef"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-effa89a616fbd"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-7c8c91a2f48cc"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-ce05178a54df6"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-749cf57d96020"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。warp 数 `kNumWarps` 取 `kNumComputeWarps + kNumReduceWarps + 4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-635394688d589"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-7b20a2f55415f"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L116)

<a id="rule-bc1151bf0c117"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-30bec79012846"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-d98377918e86c"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-1852344636908"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。块配置 `MinBlocksPerMultiprocessor` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L115)

<a id="rule-14f34a5a9e33d"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-8a2c13636f901"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-788130a4388ec"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-a3d1c20865a14"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-53edeadd9d38b"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-4e506500ff04e"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。对齐要求 `Alignment` 取 `128 / sizeof_bits_v<Element>`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L119)

<a id="rule-8691b8364a75e"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L189)

<a id="rule-bf4e3008258ff"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L190)

<a id="rule-2fff88ac3670a"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="rule-8338b41445ec6"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="rule-1730e887bc005"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="rule-84156011711f7"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesComputeSmem` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L191)

<a id="rule-95bcfbeed00d0"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L200)

<a id="rule-1d256db7fedf8"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L201)

<a id="rule-4cd86845d8722"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L202)

<a id="rule-4f028ab155b5e"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L202)

<a id="rule-d920cc79c51c7"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L202)

<a id="rule-76cab8f913839"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStagesReduceTmaStore` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L202)

<a id="rule-9c47f5ba1e51f"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-b2fffd2e582eb"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L121)

<a id="rule-183774f537363"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-c968ac02d3688"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-27ba1f00c9599"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-b7abc4b6d69cc"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。流水级数 `kStages` 取 `2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L120)

<a id="rule-baf457a3163cc"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/ping-pong-scheduling/full/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-31f09418416c4"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm100/prefill/dense/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L118)

<a id="rule-91e1f3f214903"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-bd793b204915f"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-04d949a8a8eea"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

<a id="rule-4317cfaf3dfc8"></a> `Sm100FmhaBwdKernelTmaWarpSpecialized`。线程数 `MaxThreadsPerBlock` 取 `NumThreadsPerWarp * kNumWarps`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/kernel/sm100_fmha_bwd_kernel_tma_warpspecialized.hpp#L117)

[返回SM100 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-d9935fe34)
