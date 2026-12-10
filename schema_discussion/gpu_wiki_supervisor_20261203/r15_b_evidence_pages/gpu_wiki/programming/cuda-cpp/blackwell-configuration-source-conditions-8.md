# BLACKWELL · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-69733c05d6efc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L677)

<a id="rule-a7ee4bea5b27e"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L683)

<a id="rule-ec9d6ce0c032b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L684)

<a id="rule-b7c4eb12c26e5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((self.mma_warp_id, self.tma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L686)

<a id="rule-769cafa4c14df"></a> `Sm100BlockScaledPersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L685)

<a id="rule-6d3a655c6a2b4"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2539)

<a id="rule-fce307eca34c1"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2497)

<a id="rule-9d23511696866"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] == 256 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2429)

<a id="rule-21e108f33cddc"></a> `Sm100BlockScaledPersistentDenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2432)

<a id="rule-ebe2294843b0a"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。MMA 组织 `mma_inst_bits_k` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L712)

<a id="rule-1d26e2a6382af"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L747)

<a id="rule-9d869e639e358"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler_sfb` 取 `(self.mma_inst_shape_mnk_sfb[0], self.mma_inst_shape_mnk_sfb[1], self.mma_inst_shape_mnk_sfb[2] * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L753)

<a id="rule-7f40665229e5b"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_inst_shape_mnk[0], self.mma_inst_shape_mnk[1], self.mma_inst_shape_mnk[2] * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L748)

<a id="rule-067973a5306ff"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L758)

<a id="rule-a363c3da67160"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mnk_sfb` 取 `(self.mma_inst_shape_mnk[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mnk[1], 128), self.mma_inst_shape_mnk[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L720)

<a id="rule-4e7e32db977b0"></a> `Sm100BlockScaledPersistentDenseGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mnk` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_bits_k // self.a_dtype.width)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L714)

<a id="rule-bd6025bd6aa66"></a> `Sm100BlockScaledPersistentDenseGemmKernel.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2720)

<a id="rule-6a7f0354d587b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1201)

<a id="rule-b48eec9916507"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `self.threads_per_warp * len(self.epilog_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1241)

<a id="rule-0bd65b5a9c7b6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `use_2cta_instrs；warp_idx == self.tma_warp_id`。线程数 `num_tmem_dealloc_threads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1260)

<a id="rule-22b17ea74cea5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `cur_tile_dim0_offset` 取 `cur_tile_coord[0] * self.mma_inst_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1921)

<a id="rule-3c8af8b60152c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `cur_tile_dim1_offset` 取 `cur_tile_coord[1] * self.mma_inst_shape_mnk[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1922)

<a id="rule-38587e7d87cf7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1861)

<a id="rule-6d1d4a5ae8a27"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `num_prev_subtiles` 取 `tile_sched.num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1927)

<a id="rule-14238f6c936e4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `epilog_threads` 取 `self.threads_per_warp * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1856)

<a id="rule-57287d9c836c4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `self.threads_per_warp * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1777)

<a id="rule-f79cb4832e91f"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.is_combine_fusion)`。步幅 `topk_stride` 取 `(0, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1945)

<a id="rule-c3d5e4c3b5cfc"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1639)

<a id="rule-b300501ef72a1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `self.threads_per_warp * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1562)

<a id="rule-cf1ffb48e7579"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1463)

<a id="rule-d08c53c7cc9d9"></a> `_compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L175)

<a id="rule-50792de56dd78"></a> `_compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L209)

<a id="rule-18ea02709a79c"></a> `_compute_stages`。数量 `num_acc_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L150)

<a id="rule-8e373825c1ad1"></a> `_compute_stages`。数量 `num_acc_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L184)

<a id="rule-533fba6be5090"></a> `_compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L153)

<a id="rule-5e223e0416ea3"></a> `_compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L187)

<a id="rule-cbb9a4dbda071"></a> `bench_fmha_blackwell`。数据类型 `init_dtype` 取 `torch.half if dtype.itemsize == 1 else dtype`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_blackwell_attention.py#L42)

<a id="rule-1574603e69103"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。对齐要求 `alignment_sf` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L34)

<a id="rule-ab955ed6966b7"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。尺寸 `tile_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L33)

<a id="rule-a30632b875d82"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `is_sm12x_supported(a.device)`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L74)

<a id="rule-5d5352a708dab"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `is_sm12x_supported(a.device)`。tile 配置 `tile_k_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L77)

<a id="rule-b6424c31c0df3"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `is_sm12x_supported(a.device)`。tile 配置 `tile_m_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L75)

<a id="rule-02fa3839b55c9"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `is_sm12x_supported(a.device)`。tile 配置 `tile_n_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L76)

<a id="rule-5b1231cb76ae1"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `非（is_sm12x_supported(a.device)）`。MMA 的 SM 参与数 `mma_sm_list` 取 `[1, 2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L80)

<a id="rule-1d85f0e3e04bd"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `非（is_sm12x_supported(a.device)）`。tile 配置 `tile_k_list` 取 `[128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L83)

<a id="rule-d0bb1c9f23e9c"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `非（is_sm12x_supported(a.device)）`。tile 配置 `tile_m_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L81)

<a id="rule-bd28131a338c5"></a> `bench_groupwise_grouped_gemm_mxfp4_blackwell`。分支 `非（is_sm12x_supported(a.device)）`。tile 配置 `tile_n_list` 取 `[64, 128, 192, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_mxfp4_blackwell.py#L82)

<a id="rule-b5e00dd1207b4"></a> `bench_groupwise_grouped_gemm_nvfp4_blackwell`。tile 配置 `tile_k_list` 取 `[128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_nvfp4_blackwell_geforce.py#L75)

<a id="rule-24d396f4cd382"></a> `bench_groupwise_grouped_gemm_nvfp4_blackwell`。tile 配置 `tile_m_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_nvfp4_blackwell_geforce.py#L73)

<a id="rule-23f43921db2c1"></a> `bench_groupwise_grouped_gemm_nvfp4_blackwell`。tile 配置 `tile_n_list` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_nvfp4_blackwell_geforce.py#L74)

<a id="rule-f8c36bf334ab5"></a> `bench_groupwise_grouped_gemm_nvfp4_blackwell`。对齐要求 `alignment_sf` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_nvfp4_blackwell_geforce.py#L36)

<a id="rule-e7c5cbcc50b48"></a> `bench_groupwise_grouped_gemm_nvfp4_blackwell`。尺寸 `tile_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_groupwise_grouped_gemm_nvfp4_blackwell_geforce.py#L35)

<a id="rule-fef1a99404c0a"></a> `create_scale_factor_tensor`。MMA 组织 `mma_permute_order` 取 `(3, 4, 1, 5, 2, 0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2850)

<a id="rule-38b61cda39f76"></a> `create_scale_factor_tensor`。几何形状 `mma_shape` 取 `(l, ceil_div(mn, atom_m[0] * atom_m[1]), ceil_div(sf_k, atom_k), atom_m[0], atom_m[1], atom_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2840)

<a id="rule-c6e41b27fdd85"></a> `create_scale_factor_tensor`。几何形状 `ref_shape` 取 `(l, mn, sf_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L2836)

<a id="rule-a7e04236fee0a"></a> `flash_kda_prefill`。分支 `scale is None`。缩放项 `scale` 取 `k.shape[-1] ** (-0.5)`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/kda/blackwell_fused_fwd.py#L313)

<a id="rule-37a8311d39cd3"></a> `gemm_common_config`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。A 以元素计的对齐数等于 128 除以 `ElementA` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L103)

<a id="rule-fe297d266ee3a"></a> `gemm_common_config`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。B 以元素计的对齐数等于 128 除以 `ElementB` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L107)

<a id="rule-839679b7578f3"></a> `gemm_common_config`。分支 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。C 以元素计的对齐数等于 128 除以 `ElementC` 的逻辑位宽，即该路径按 128 位访问对齐。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/95_blackwell_gemm_green_context/95_blackwell_gemm_green_context.cu#L111)

<a id="rule-0e2bb799c9ec3"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。屏障 `barrier_flag_local_ptr` 取 `make_ptr(cutlass.Int32, barrier_flag_local_data_ptr, cute.AddressSpace.gmem, assumed_align=16) if barrier_flag_local_data_ptr is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3384)

<a id="rule-461b85ce3679f"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `input_tensors is None；not enable_barrier_flag`。屏障 `barrier_flag_local_data_ptr` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3212)

<a id="rule-967bbe381ffc1"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `input_tensors is None；not enable_barrier_flag`。屏障 `barrier_flag_multicast_data_ptr` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3213)

<a id="rule-185b4a78490f7"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `非（input_tensors is None）`。屏障 `barrier_flag_local_data_ptr` 取 `barrier_flag_local_tensor_gpu.data_ptr() if barrier_flag_local_tensor_gpu is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3277)

<a id="rule-7b69856f16e8d"></a> `get_cute_dsl_compiled_masked_gemm_kernel.get_cute_pointers`。分支 `非（input_tensors is None）`。屏障 `barrier_flag_multicast_data_ptr` 取 `barrier_flag_multicast_tensor_gpu.data_ptr() if barrier_flag_multicast_tensor_gpu is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3282)

<a id="rule-07eb5d8ba08aa"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L446)

<a id="rule-7cddea01b8943"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L510)

<a id="rule-cd9f440f6cb72"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L642)

<a id="rule-1adce3e8350ba"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L605)

<a id="rule-24bec09f234c5"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L667)

<a id="rule-e5fbbbcb4b9bb"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L647)

<a id="rule-ad793afaf3ec9"></a> `host_function`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L690)

<a id="rule-fe086d428d45a"></a> `host_function`。tile 配置 `epi_tile` 取 `(cute.make_layout(128), cute.make_layout(64))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L618)

<a id="rule-bf1ba191b9988"></a> `host_function`。tile 配置 `epi_tile` 取 `(cute.make_layout(128), cute.make_layout(64))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L661)

<a id="rule-535bc97964766"></a> `host_function`。tile 配置 `mma_tiler_mnk` 取 `(*mma_tiler_mn, mma_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L563)

<a id="rule-156192e9b9455"></a> `host_function`。tile 配置 `mma_tiler_mnk` 取 `(*mma_tiler_mn, mma_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L606)

<a id="rule-0053c59b27395"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L429)

<a id="rule-04b99f2dc642a"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L533)

<a id="rule-8980949bde51e"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L609)

<a id="rule-4411a73e5aa23"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L671)

<a id="rule-206cff4b6c776"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L648)

<a id="rule-2ec92c672efa4"></a> `host_function`。几何形状 `cta_tile_shape_mnk` 取 `(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1], mma_tiler_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_8_tracer.py#L691)

<a id="rule-ff8fbd36cbe8f"></a> `host_function`。坐标布局 `c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L577)

<a id="rule-b096e1b3d462b"></a> `host_function`。坐标布局 `c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L653)

<a id="rule-9efc703e247a7"></a> `host_function`。坐标布局 `c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L715)

<a id="rule-f4bbecb40815b"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(bidx // cute.size(tiled_mma.thr_id.shape), bidy, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L133)

<a id="rule-8bea39575efab"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(bidx // cute.size(tiled_mma.thr_id.shape), bidy, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L135)

<a id="rule-7d6375ae6863e"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(bidx, bidy, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L110)

<a id="rule-2daeee64ed886"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(bidx, bidy, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L109)

<a id="rule-89ed54b1f87dc"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(bidx, bidy, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L122)

<a id="rule-c53799f1e9872"></a> `kernel`。MMA 组织 `mma_coord_mnk` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L277)

<a id="rule-c7aa719a04859"></a> `kernel`。tile 配置 `(tiled_copy_r2s, tRS_rC, tRS_sC)` 取 `(None, None, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L298)

<a id="rule-91f4957d32e9f"></a> `kernel`。tile 配置 `(tiled_copy_r2s, tRS_rC, tRS_sC)` 取 `(None, None, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L337)

<a id="rule-5cfb16f5e79c7"></a> `kernel`。tile 配置 `(tiled_copy_r2s, tRS_rC, tRS_sC)` 取 `(None, None, None)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L348)

<a id="rule-5652417932d9d"></a> `kernel`。tile 配置 `epi_tiler` 取 `((cute.size(tCtAcc, mode=[0, 0]), cute.size(tCtAcc, mode=[0, 1]) // subtile_cnt),)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L216)

<a id="rule-b2964ac8dc8c0"></a> `kernel`。tile 配置 `epi_tiler` 取 `((cute.size(tCtAcc, mode=[0, 0]), cute.size(tCtAcc, mode=[0, 1]) // subtile_cnt),)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L253)

<a id="rule-694a8fe39ea91"></a> `kernel`。tile 配置 `epi_tiler` 取 `(cute.size(tCtAcc, mode=[0, 0]), cute.size(tCtAcc, mode=[0, 1]) // subtile_cnt)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L274)

<a id="rule-949e42211d467"></a> `kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L137)

<a id="rule-51e0517e684b8"></a> `kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L139)

<a id="rule-a2d3895c83928"></a> `kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L148)

<a id="rule-86db301b34a82"></a> `kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7.py#L159)

[返回BLACKWELL 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-2797aa103)
