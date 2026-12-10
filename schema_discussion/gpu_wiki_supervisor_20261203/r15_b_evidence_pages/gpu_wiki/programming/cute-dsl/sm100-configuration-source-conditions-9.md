# SM100 · 内核配置如何取值（9）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-f2085c9a7bc0e"></a> `GemmSm100.__call__`。scale factor 配置 `(tma_atom_sfb, tma_tensor_sfb)` 取 `(None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L655)

<a id="rule-85598f4c4e5f0"></a> `GemmSm100.__call__`。坐标布局 `self.c_layout` 取 `LayoutEnum.from_tensor(mC) if mC is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L567)

<a id="rule-b8affca6e3819"></a> `GemmSm100.__call__`。坐标布局 `self.d_layout` 取 `LayoutEnum.from_tensor(mD) if mD is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L566)

<a id="rule-5755fe03513f1"></a> `GemmSm100.__call__`。数据类型 `self.c_dtype` 取 `mC.element_type if mC is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L560)

<a id="rule-8899d22ef40b0"></a> `GemmSm100.__call__`。数据类型 `self.d_dtype` 取 `mD.element_type if mD is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L559)

<a id="rule-18c1c3175363b"></a> `GemmSm100.__call__`。数据类型 `sf_dtype` 取 `self.sf_dtype if const_expr(self.blockscaled) else cutlass.Float8E8M0FNU`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L746)

<a id="rule-216b62da9b1b2"></a> `GemmSm100.__call__`。分支 `const_expr(self.blockscaled)；非（const_expr(cute.rank(mA) == 3)）；const_expr(varlen_m)`。几何形状 `sfa_shape` 取 `(mSFA.shape[1] * 128, mA.shape[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L594)

<a id="rule-d6cc22657b880"></a> `GemmSm100.__call__`。分支 `const_expr(self.blockscaled)；非（const_expr(cute.rank(mA) == 3)）；非（const_expr(varlen_m)）`。几何形状 `sfa_shape` 取 `(mA.shape[0], mSFA.shape[2] * 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L596)

<a id="rule-7bd4346b13464"></a> `GemmSm100.__call__`。分支 `const_expr(self.blockscaled)；非（const_expr(cute.rank(mB) == 3)）`。几何形状 `sfb_shape` 取 `(mB.shape[0], mSFB.shape[2] * 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L602)

<a id="rule-62536bb4939e0"></a> `GemmSm100.__init__`。warp 数 `self.epi_warps_per_accumulator` 取 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L198)

<a id="rule-0ffeae29c2c61"></a> `GemmSm100.__init__`。warp 数 `self.num_ab_load_warps` 取 `1 if not self.gather_A else 4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L195)

<a id="rule-661678ed4bb28"></a> `GemmSm100.__init__`。warp 配置 `extra_warp_ids` 取 `(self.a_prefetch_warp_id,) if self.gather_A else ()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L217)

<a id="rule-85dd3b37970d6"></a> `GemmSm100.__init__`。warp 配置 `self.a_prefetch_warp_id` 取 `self.scheduler_warp_id + 1 if self.gather_A else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L206)

<a id="rule-96728803c2a24"></a> `GemmSm100.__init__`。warp 配置 `self.ab_load_warp_id` 取 `self.mma_warp_id + 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L202)

<a id="rule-0a70fe24cb941"></a> `GemmSm100.__init__`。warp 配置 `self.epi_load_warp_id` 取 `self.ab_load_warp_id + self.num_ab_load_warps`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L203)

<a id="rule-3796b06b90e7b"></a> `GemmSm100.__init__`。调度 `self.scheduler_warp_id` 取 `self.epi_load_warp_id + 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L204)

<a id="rule-c275de588c0a5"></a> `GemmSm100.__init__`。分支 `非（len(mma_tiler_mnk) == 3）`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mnk, 0)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L180)

<a id="rule-09eca4f1c7d69"></a> `GemmSm100._compute_stages`。坐标布局 `c_smem_layout_staged_one` 取 `sm100_utils.make_smem_layout_epi(c_dtype, c_layout, epi_tile, 1) if c_dtype is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2313)

<a id="rule-d63f908b796a1"></a> `GemmSm100._compute_stages`。坐标布局 `d_smem_layout_staged_one` 取 `sm100_utils.make_smem_layout_epi(d_dtype, d_layout, epi_tile, 1) if d_dtype is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2308)

<a id="rule-dd27b71ffde15"></a> `GemmSm100._compute_stages`。分支 `const_expr(not blockscaled)`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] > 256 else 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2279)

<a id="rule-bda6a4d6cb6fa"></a> `GemmSm100._compute_stages`。分支 `非（const_expr(not blockscaled)）`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] >= 256 else 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2281)

<a id="rule-e7a6c6d66aef9"></a> `GemmSm100._make_gather_A_copy`。warp 配置 `dma_warp_idx` 取 `warp_idx - self.ab_load_warp_id`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1719)

<a id="rule-18a794d6677ee"></a> `GemmSm100._setup_attributes`。MMA 组织 `mma_inst_bits_k` 取 `256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L259)

<a id="rule-e5c5baf056279"></a> `GemmSm100._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], self.mma_inst_shape_mnk[2] * mma_inst_tile_k)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L317)

<a id="rule-f80a08a40591d"></a> `GemmSm100._setup_attributes`。几何形状 `mma_inst_shape_n` 取 `self.mma_tiler[1] if self.mma_tiler[1] <= 256 else self.mma_tiler[1] // 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L261)

<a id="rule-5a8136e3297ee"></a> `GemmSm100._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(self.tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L330)

<a id="rule-15288d44e122e"></a> `GemmSm100._setup_attributes`。几何形状 `self.mma_inst_shape_mnk_sfb` 取 `(self.mma_inst_shape_mnk[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mnk[1], 128), self.mma_inst_shape_mnk[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L268)

<a id="rule-5f52e0b634731"></a> `GemmSm100._setup_attributes`。几何形状 `self.mma_inst_shape_mnk` 取 `(self.mma_tiler[0], mma_inst_shape_n, mma_inst_bits_k // self.a_dtype.width)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L262)

<a id="rule-4be9740c1ad0e"></a> `GemmSm100._setup_attributes`。坐标布局 `self.epi_c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L459)

<a id="rule-bc312dffec8fc"></a> `GemmSm100._setup_attributes`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L454)

<a id="rule-8fc10eac62924"></a> `GemmSm100._setup_attributes`。坐标布局 `tile_load_layout` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L369)

<a id="rule-2630f7ee41e94"></a> `GemmSm100._setup_attributes`。数据类型 `tile_load_dtype` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L370)

<a id="rule-6c0aee8d14386"></a> `GemmSm100._setup_attributes`。分支 `const_expr(not self.blockscaled)`。tile 配置 `self.tiled_mma_sfb` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L285)

<a id="rule-862d0b3df2c1f"></a> `GemmSm100._setup_attributes`。分支 `const_expr(self.blockscaled)`。tile 配置 `self.mma_tiler_sfb` 取 `(self.mma_inst_shape_mnk_sfb[0], self.mma_inst_shape_mnk_sfb[1], self.mma_inst_shape_mnk_sfb[2] * mma_inst_tile_k)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L323)

<a id="rule-0d70b5e476ff9"></a> `GemmSm100._setup_attributes`。分支 `const_expr(self.blockscaled)`。几何形状 `self.cta_tile_shape_mnk_sfb` 取 `(self.mma_tiler_sfb[0] // cute.size(self.tiled_mma.thr_id.shape), self.mma_tiler_sfb[1], self.mma_tiler_sfb[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L336)

<a id="rule-6ba54e8846fe1"></a> `GemmSm100._setup_attributes`。分支 `const_expr(self.cta_tile_shape_mnk[1] % cute.size(self.epi_tile[1]) != 0)`。tile 配置 `self.epi_tile` 取 `(self.epi_tile[0], cute.coalesce(epi_tile_n_layout))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L398)

<a id="rule-f4e3c47320aeb"></a> `GemmSm100._setup_attributes`。分支 `const_expr(self.cta_tile_shape_mnk[1] % cute.size(self.epi_tile[1]) != 0)`。warp 配置 `warp_n` 取 `2 if self.cta_tile_shape_mnk[0] == 64 and self.use_2cta_instrs else 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L393)

<a id="rule-fb0e8596a10f5"></a> `GemmSm100._setup_attributes`。分支 `self.mma_tiler[2] > 0`。tile 配置 `mma_inst_tile_k` 取 `self.mma_tiler[2] // self.mma_inst_shape_mnk[2]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L314)

<a id="rule-f442781221612"></a> `GemmSm100._setup_attributes`。分支 `非（const_expr(self.blockscaled)）`。cluster 配置 `self.cluster_layout_sfb_vmnk` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L355)

<a id="rule-3ea44df2c31aa"></a> `GemmSm100._setup_attributes`。分支 `非（const_expr(self.blockscaled)）`。tile 配置 `self.mma_tiler_sfb` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L329)

<a id="rule-08331faf363f3"></a> `GemmSm100._setup_attributes`。分支 `非（const_expr(self.blockscaled)）`。几何形状 `self.cta_tile_shape_mnk_sfb` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L342)

<a id="rule-d00a2f76e0213"></a> `GemmSm100._setup_attributes`。分支 `非（const_expr(self.blockscaled)）`。坐标布局 `(self.sfa_smem_layout_staged, self.sfb_smem_layout_staged)` 取 `(None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L478)

<a id="rule-0675bceca1b06"></a> `GemmSm100._setup_attributes`。分支 `非（self.mma_tiler[2] > 0）`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L316)

<a id="rule-7f6585640a866"></a> `GemmSm100.epi_smem_warp_shape_mnk`。warp 配置 `(warp_m, warp_n)` 取 `(2, 2) if self.cta_tile_shape_mnk[0] == 64 and self.use_2cta_instrs else (4, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L237)

<a id="rule-de6638b3ccc0c"></a> `GemmSm100.is_valid_mma_tiler_and_cluster_shape`。MMA 组织 `mma_inst_n` 取 `mma_tiler_mnk[1] if mma_tiler_mnk[1] <= 256 else mma_tiler_mnk[1] // 2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2551)

<a id="rule-fb27f221948f7"></a> `GemmSm100.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2620)

<a id="rule-89ea6d8b67d25"></a> `GemmSm100.kernel`。MMA 组织 `thr_mma_sfb` 取 `tiled_mma_sfb.get_slice(mma_tile_coord_v) if const_expr(self.blockscaled) else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1003)

<a id="rule-228d81cea03ca"></a> `GemmSm100.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L918)

<a id="rule-ad936b0a62134"></a> `GemmSm100.kernel`。屏障 `epi_load_barrier` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1029)

<a id="rule-c407a7498960c"></a> `GemmSm100.kernel`。分支 `const_expr(self.gather_A)；warp_idx == self.a_prefetch_warp_id；非（const_expr(varlen_m)）；0 < k_tile_cnt`。tile 配置 `k_tile` 取 `k_tile_cnt - 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1340)

<a id="rule-83652a355e647"></a> `GemmSm100.kernel`。分支 `const_expr(self.is_persistent or self.gather_A)；warp_idx == self.scheduler_warp_id`。调度 `is_scheduler_warp` 取 `True`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1270)

<a id="rule-b737906994ef3"></a> `GemmSm100.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `tiled_copy_s2r` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1585)

<a id="rule-815769cc81a31"></a> `GemmSm100.kernel`。分支 `warp_idx >= self.ab_load_warp_id and warp_idx < self.ab_load_warp_id + self.num_ab_load_warps`。cluster 配置 `block_in_cluster_coord_sfb_vmnk` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1051)

<a id="rule-86e8a4c46a976"></a> `GemmSm100.kernel`。分支 `warp_idx >= self.ab_load_warp_id and warp_idx < self.ab_load_warp_id + self.num_ab_load_warps`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_coord_mnkl[0] // cute.size(tiled_mma.thr_id.shape), tile_coord_mnkl[1], tile_coord_mnkl[3])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1087)

<a id="rule-c6ed8ccebb2d9"></a> `GemmSm100.load_AB_gather_A`。分支 `0 < k_tile_cnt`。tile 配置 `k_tile` 取 `k_tile_cnt - 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1812)

<a id="rule-a9357ceacce07"></a> `GemmSm100.make_acc_pipeline`。线程数 `num_acc_consumer_threads` 取 `self.num_epi_warps * (2 if self.use_2cta_instrs else 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2169)

<a id="rule-915eaf2b4efb0"></a> `GemmSm100.make_sched_pipeline`。warp 数 `warps_per_cta` 取 `self.num_ab_load_warps + len((self.mma_warp_id, *self.epilog_warp_id, self.scheduler_warp_id, *extra_warp_ids))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2193)

<a id="rule-1d43b97803d1c"></a> `GemmSm100.make_sched_pipeline`。warp 配置 `extra_warp_ids` 取 `(self.a_prefetch_warp_id,) if self.gather_A else ()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2192)

<a id="rule-9701b4b820d57"></a> `GemmSm100.mma`。分支 `is_leader_cta；const_expr(blockscaled)`。块配置 `sf_kblock_coord` 取 `(None, None, k_blk_idx)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1928)

<a id="rule-05620767cf904"></a> `dKGemmKernel.__call__`。cluster 配置 `cluster_shape_mnl` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L344)

<a id="rule-dc6d961d8caa2"></a> `dKGemmKernel.__call__`。tile 配置 `mma_inst_tile_k` 取 `4 if self.heads == 64 else 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L179)

<a id="rule-58f6b54a18eec"></a> `dKGemmKernel.__call__`。tile 配置 `self.epi_tile_dK` 取 `(cute.make_layout(128), cute.make_layout(32))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L210)

<a id="rule-3f4549b1a3ec8"></a> `dKGemmKernel.__call__`。tile 配置 `self.mma_tiler_dK` 取 `(self.mma_tiler_dK[0], self.mma_tiler_dK[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L180)

<a id="rule-18b19f442b011"></a> `dKGemmKernel.__call__`。几何形状 `self.cta_tile_shape_mnk_dK` 取 `(self.mma_tiler_dK[0] // self.atom_thr_size, self.mma_tiler_dK[1], self.mma_tiler_dK[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L185)

<a id="rule-71dcf7300e187"></a> `dKGemmKernel.__call__`。数量 `self.num_I_stage` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L239)

<a id="rule-0f9b9a30e1e0c"></a> `dKGemmKernel.__call__`。数量 `self.num_Q_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L226)

<a id="rule-cacd0f7889847"></a> `dKGemmKernel.__call__`。数量 `self.num_acc_stage` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L221)

<a id="rule-1a768322f7949"></a> `dKGemmKernel.__call__`。数量 `self.num_c_stage` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L234)

<a id="rule-5345631381717"></a> `dKGemmKernel.__call__`。数量 `self.num_clc_stage` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L336)

<a id="rule-f009ad8107977"></a> `dKGemmKernel.__call__`。数量 `self.num_dS_stage` 取 `(smem_capacity // self.occupancy - (mbar_helpers_bytes + dK_bytes + Q_bytes + I_bytes)) // dS_bytes_per_stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L254)

<a id="rule-8cba084780599"></a> `dKGemmKernel.__init__`。tile 配置 `self.mma_tiler_dK` 取 `(self.cta_tile_shape_mnk[0] * self.atom_thr_size, self.cta_tile_shape_mnk[1], 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L102)

<a id="rule-34750eeb3bd2e"></a> `dKGemmKernel.__init__`。warp 配置 `self.epilogue_warp_id` 取 `[0, 1, 2, 3]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L111)

<a id="rule-49b07e3efbde0"></a> `dKGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L112)

<a id="rule-0544e77e745e7"></a> `dKGemmKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `6`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L114)

<a id="rule-fad154a27d13d"></a> `dKGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L113)

<a id="rule-acf475b4f4cc1"></a> `dKGemmKernel.__init__`。几何形状 `self.cta_tile_shape_mnk` 取 `(128, 64, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L101)

<a id="rule-3881f2638106c"></a> `dKGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len([self.mma_warp_id, self.tma_warp_id, self.sched_warp_id, *self.epilogue_warp_id])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L115)

<a id="rule-5b81efa8bc440"></a> `dKGemmKernel.__init__`。分支 `self.topk % 256 == 1`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L94)

<a id="rule-74acbad829cb2"></a> `dKGemmKernel.__init__`。分支 `非（self.topk % 256 == 1）`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L97)

<a id="rule-358d8c42f48a3"></a> `dKGemmKernel.check_can_implement.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1173)

<a id="rule-9096dc83cfb41"></a> `dKGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % self.atom_thr_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L449)

<a id="rule-48832da97f886"></a> `dKGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilogue_warp_id) * (2 if self.use_2cta_instrs else 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L496)

<a id="rule-354757fdcd5c0"></a> `dKGemmKernel.kernel`。线程数 `num_clc_consumer_threads` 取 `32 * (1 + cluster_size * (1 + len(self.epilogue_warp_id) + 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L512)

<a id="rule-691f28558e436"></a> `dKGemmKernel.kernel`。分支 `非（warp_idx == self.tma_warp_id）；非（warp_idx == self.sched_warp_id and is_first_cta_in_cluster）；非（warp_idx == self.mma_warp_id）；warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(m_tile, n_tile, token)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L958)

<a id="rule-2085eac093f67"></a> `dKGemmKernel.kernel`。分支 `非（warp_idx == self.tma_warp_id）；非（warp_idx == self.sched_warp_id and is_first_cta_in_cluster）；非（warp_idx == self.mma_warp_id）；warp_idx < self.mma_warp_id`。tile 配置 `num_subtiles_executed` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L911)

<a id="rule-43bb9eb353e6d"></a> `dQdQvGemmKernel.__call__`。tile 配置 `self.epi_tile_dQ` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L248)

<a id="rule-801a936040154"></a> `dQdQvGemmKernel.__call__`。几何形状 `self.cta_tile_shape_dQv` 取 `(self.mma_tiler_dQv[0], self.mma_tiler_dQv[1], self.mma_tiler_dQv[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L226)

<a id="rule-edcb30d65a53a"></a> `dQdQvGemmKernel.__call__`。坐标布局 `(sK_layout, sdQ_layout)` 取 `(None, None)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L283)

<a id="rule-586c84fb6ffd4"></a> `dQdQvGemmKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 2)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L70)

<a id="rule-592bbcb0d1621"></a> `dQdQvGemmKernel.__init__`。tile 配置 `self.mma_tiler_dQ` 取 `(self.nheads, self.head_dim_k, self.tile_k)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L71)

<a id="rule-c69ab4a74b350"></a> `dQdQvGemmKernel.__init__`。tile 配置 `self.mma_tiler_dQv` 取 `(self.nheads, self.head_dim_v // 2, self.tile_k)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L72)

<a id="rule-0a2e230903c21"></a> `dQdQvGemmKernel.__init__`。tile 配置 `self.tile_k` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L68)

<a id="rule-14e6696324a26"></a> `dQdQvGemmKernel.__init__`。warp 配置 `self.epilogue_warp_ids` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L82)

<a id="rule-1318f0d75e8da"></a> `dQdQvGemmKernel.__init__`。warp 配置 `self.kv_load_warp_ids` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L83)

<a id="rule-2c2137eca1fb0"></a> `dQdQvGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L84)

<a id="rule-7ac9d8af514e8"></a> `dQdQvGemmKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L86)

<a id="rule-fbcb413865953"></a> `dQdQvGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L85)

<a id="rule-eb3616c713aa3"></a> `dQdQvGemmKernel.__init__`。数量 `self.num_mainloop_iters` 取 `self.top_k // self.tile_k`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L73)

<a id="rule-964e08666d3b8"></a> `dQdQvGemmKernel.__init__`。流水级数 `self.num_stages_KV` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L115)

<a id="rule-831f68f3b76f3"></a> `dQdQvGemmKernel.__init__`。流水级数 `self.num_stages_acc` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L116)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
