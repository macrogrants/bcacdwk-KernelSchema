# BLACKWELL · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-9cde92f252ec1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, kblock_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2311)

<a id="rule-642452691351d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.sched_warp_id；cutlass.const_expr(self.raster_along_m)`。tile 配置 `mma_tile_coord_m` 取 `cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1498)

<a id="rule-84563a5f7eb96"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.sched_warp_id；非（cutlass.const_expr(self.raster_along_m)）`。tile 配置 `mma_tile_coord_m` 取 `cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1534)

<a id="rule-4d78569b72c02"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.tma_b_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_info[0] // cute.size(tiled_mma.thr_id.shape), tile_info[1], tile_info[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1987)

<a id="rule-705fbb2f643d8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`。tile 配置 `num_tiles` 取 `m // tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3570)

<a id="rule-542cdec858a1d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.wrapper`。缩放项 `scale_k` 取 `k // scaling_vector_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3568)

<a id="rule-df5dd0711893b"></a> `MoEDirectMicroKernel.__call__`。屏障 `barrier_slots` 取 `m_val * Int32(cfg.num_topk + 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2503)

<a id="rule-26fd8f0ddcdac"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_narrow`。缩放项 `scale_lane` 取 `alpha_fc2 * router_w`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L590)

<a id="rule-ad85e0415b319"></a> `MoEDirectMicroKernel._m1_fc2_rowpair_wide`。缩放项 `scale_lane` 取 `alpha_fc2 * router_w`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L692)

<a id="rule-64174ebe25129"></a> `MoEDirectMicroKernel._m2_fc2_rowpair_narrow`。缩放项 `scale_lane` 取 `alpha_fc2 * router_w`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L833)

<a id="rule-7826bb37b7464"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_narrow`。缩放项 `scale_lane` 取 `alpha_fc2 * router_w`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L948)

<a id="rule-a6840ac171a8c"></a> `MoEDirectMicroKernel._m2_fc2_rowquad_wide`。缩放项 `scale_lane` 取 `alpha_fc2 * router_w`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1113)

<a id="rule-02aa8ccb8c002"></a> `MoEDirectMicroKernel.kernel`。warp 配置 `warp_id` 取 `tidx // Int32(32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1323)

<a id="rule-cc485eb45f81e"></a> `MoEDirectMicroKernel.kernel`。线程布局 `thread_byte_off` 取 `Int64(lane) * Int64(cfg.k_half // 32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1444)

<a id="rule-ccb4d1beb114a"></a> `MoEDirectMicroKernel.kernel`。分支 `cutlass.const_expr(cfg.k_segments != 2)；need_quant > Int32(0)；非（cutlass.const_expr(self.w4a16_mode)）；gs_fc1 != Float32(0.0)`。缩放项 `eff_scale` 取 `sf_val / gs_fc1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1426)

<a id="rule-5c49b2cf8aede"></a> `MoEDirectMicroKernel.kernel`。分支 `cutlass.const_expr(cfg.k_segments == 2)；fc1_task < fc1_task_count；非（cutlass.const_expr(self.w4a16_mode)）；gs_fc1_0 != Float32(0.0)`。缩放项 `eff_scale` 取 `sf_val / gs_fc1_0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1368)

<a id="rule-c083fa92829d3"></a> `MoEDirectMicroKernel.kernel`。分支 `cutlass.const_expr(cfg.k_segments == 2)；need_quant_next > Int32(0)；非（cutlass.const_expr(self.w4a16_mode)）；gs_fc1_next != Float32(0.0)`。缩放项 `eff_scale` 取 `sf_val / gs_fc1_next`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2202)

<a id="rule-c1ad1ba1822e0"></a> `MoEDirectMicroKernel.kernel`。分支 `cutlass.const_expr(self.dynamic_down_scale)；gs_fc2_eff != Float32(0.0)`。缩放项 `fc2_rescale` 取 `gs_fc2 / gs_fc2_eff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2248)

<a id="rule-1795c28d3267f"></a> `MoEDirectMicroKernel.kernel`。分支 `tidx < Int32(cfg.inter_blocks)；非（cutlass.const_expr(self.w4a16_mode)）；gs_fc2_eff != Float32(0.0)`。缩放项 `eff_scale` 取 `sf_val / gs_fc2_eff`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2284)

<a id="rule-25f7487b3ac66"></a> `MoEDirectMicroKernel.kernel`。分支 `非（cutlass.const_expr(cfg.k_segments == 8)）；cutlass.const_expr(cfg.k_segments == 6)`。缩放项 `scale_lane_mod` 取 `lane_seg_base % Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1637)

<a id="rule-1a6615eed2c98"></a> `MoEDirectMicroKernel.kernel`。分支 `非（cutlass.const_expr(cfg.k_segments == 8)）；cutlass.const_expr(cfg.k_segments == 6)`。缩放项 `scale_pair_off` 取 `Int64(lane_seg_base // Int32(4)) * Int64(512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1636)

<a id="rule-59e8fecdf13c4"></a> `MoEDirectMicroKernel.kernel`。分支 `非（cutlass.const_expr(cfg.k_segments == 8)）；非（cutlass.const_expr(cfg.k_segments == 6)）；非（cutlass.const_expr(cfg.k_segments == 12)）；非（cutlass.const_expr(cfg.k_segments == 2)）`。缩放项 `scale_col` 取 `lane * Int32(cfg.k_segments) + Int32(seg)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2097)

<a id="rule-e657bf4a9d847"></a> `MoEDynamicKernel.__call__`。tile 配置 `gate_tile_cnt` 取 `Int32(b_w13.shape[0]) // Int32(self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L617)

<a id="rule-96b4a01a56d5f"></a> `MoEDynamicKernel.__call__`。分支 `self.is_gated`。tile 配置 `gate_tile_cnt` 取 `gate_tile_cnt // Int32(2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L619)

<a id="rule-6fd54b4bdea26"></a> `MoEDynamicKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L294)

<a id="rule-3da5ce9f63517"></a> `MoEDynamicKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L293)

<a id="rule-b52ce3d324a7d"></a> `MoEDynamicKernel.__init__`。tile 配置 `self.epi_tile` 取 `(mma_tiler_mn[0], mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L295)

<a id="rule-9e595c4ad79ba"></a> `MoEDynamicKernel.__init__`。tile 配置 `tile_k` 取 `sf_vec_size * 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L291)

<a id="rule-18d351fe06f7c"></a> `MoEDynamicKernel.__init__`。warp 数 `self.num_mma_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L297)

<a id="rule-28c6474494c82"></a> `MoEDynamicKernel.__init__`。几何形状 `self.tile_shape_mnk` 取 `(mma_tiler_mn[0], mma_tiler_mn[1], tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L292)

<a id="rule-10d15ded1880a"></a> `MoEDynamicKernel.__init__`。寄存器项 `self.load_register_requirement` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L316)

<a id="rule-a9af83e02d2fa"></a> `MoEDynamicKernel.__init__`。寄存器项 `self.mma_register_requirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L317)

<a id="rule-ab9c17f577654"></a> `MoEDynamicKernel.__init__`。线程数 `self.num_threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L299)

<a id="rule-ff10d06abb4ee"></a> `MoEDynamicKernel.__init__`。线程数 `self.threads_per_cta` 取 `(self.num_mma_warps + 1) * self.num_threads_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L300)

<a id="rule-b62a630a3b248"></a> `MoEDynamicKernel._setup_attributes`。tile 配置 `k_tile_cnt` 取 `self._hidden_size // self.tile_shape_mnk[2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L386)

<a id="rule-2444c9ef01dbf"></a> `MoEDynamicKernel._setup_attributes`。tile 配置 `self.num_m_tiles` 取 `self.tile_shape_mnk[0] // (16 * 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L354)

<a id="rule-1d9de29c9c463"></a> `MoEDynamicKernel._setup_attributes`。tile 配置 `self.num_n_tiles` 取 `self.tile_shape_mnk[1] // (8 * 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L355)

<a id="rule-aa52f339d61ce"></a> `MoEDynamicKernel._setup_attributes`。块配置 `self.num_k_blocks` 取 `self.tile_shape_mnk[2] // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L356)

<a id="rule-6468714aee4b8"></a> `MoEDynamicKernel.kernel`。tile 配置 `gate_tile_cnt` 取 `intermediate_tile_cnt // Int32(2) if self.is_gated else intermediate_tile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1651)

<a id="rule-7f852d42ee5db"></a> `MoEDynamicKernel.kernel`。tile 配置 `num_k_tiles` 取 `(cols + Int32(63)) // Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L946)

<a id="rule-6a697cd97e530"></a> `MoEDynamicKernel.kernel`。几何形状 `acc_shape` 取 `(sub_shape[0], sub_shape[1] * epi_m_scale, sub_shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1638)

<a id="rule-454a525e7692b"></a> `MoEDynamicKernel.kernel`。块配置 `sf_blocks_per_row` 取 `cols // Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L938)

<a id="rule-587624a86bbea"></a> `MoEDynamicKernel.kernel`。步幅 `flat_stride` 取 `Int32(gdim_z) * Int32(self.threads_per_cta)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L945)

<a id="rule-1c0ac6b3a7344"></a> `MoEDynamicKernel.kernel`。缩放项 `epi_m_scale` 取 `self.tile_shape_mnk[0] // self.epi_tile[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1636)

<a id="rule-20f4c222f272a"></a> `MoEDynamicKernel.kernel`。分支 `has_task > Int32(0)`。tile 配置 `tile_m_base_cache` 取 `task_m_tile_idx_cache * Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1814)

<a id="rule-397a839b2df7f"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；full_tile_publish_enabled > Int32(0)；lane_id == Int32(0)`。tile 配置 `phys_tile` 取 `phys_row // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1267)

<a id="rule-676bf091fd32e"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；lane_id == Int32(0)`。tile 配置 `phys_tile` 取 `expert_tile_base[expert_id] + row // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1101)

<a id="rule-73f3773055555"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1170)

<a id="rule-b8758288e596b"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。tile 配置 `phys_tile` 取 `phys_row // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1132)

<a id="rule-ebebaec35381b"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。tile 配置 `tile_row` 取 `phys_row - phys_tile * Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1133)

<a id="rule-5ccb63bee3534"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。块配置 `block_start` 取 `sf_idx * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1148)

<a id="rule-8281286cb2337"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。缩放项 `route_scale_base[cache_slot]` 取 `phys_tile * num_k_tiles * Int32(32 * 4 * 4) + tile_row % Int32(32) * Int32(4 * 4) + tile_row % Int32(32 * 4) // Int32(32) * Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1139)

<a id="rule-ed0f3e73354bb"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；num_topk == Int32(8)`。缩放项 `scale_k_base` 取 `k_tile_idx * Int32(32 * 4 * 4) + sf_idx % Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1171)

<a id="rule-284a47aa9b31b"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；非（num_topk == Int32(8)）`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1235)

<a id="rule-a8b2979e11f00"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；非（num_topk == Int32(8)）`。tile 配置 `phys_tile` 取 `phys_row // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1219)

<a id="rule-d53cfb6e3d669"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；非（num_topk == Int32(8)）`。tile 配置 `tile_row` 取 `phys_row - phys_tile * Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1222)

<a id="rule-6df96d11e0e83"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；非（num_topk == Int32(8)）`。块配置 `block_start` 取 `sf_idx * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1191)

<a id="rule-6fe29aff6c61d"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；cutlass.const_expr(self.share_input_across_experts)；token_idx < num_tokens；非（num_topk == Int32(8)）`。缩放项 `scale_offset` 取 `phys_tile * num_k_tiles * Int32(32 * 4 * 4) + k_tile_idx * Int32(32 * 4 * 4) + outer_m_idx * Int32(4 * 4) + inner_m_idx * Int32(4) + inner_k_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1241)

<a id="rule-3b8ee21bb8220"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；非（cutlass.const_expr(self.share_input_across_experts)）；pair_idx < total_pairs`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1369)

<a id="rule-948654589aadf"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；非（cutlass.const_expr(self.share_input_across_experts)）；pair_idx < total_pairs`。块配置 `block_start` 取 `sf_idx * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1338)

<a id="rule-c96cabc697c68"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；非（cutlass.const_expr(self.share_input_across_experts)）；pair_idx < total_pairs`。缩放项 `scale_offset` 取 `phys_tile * num_k_tiles * Int32(32 * 4 * 4) + k_tile_idx * Int32(32 * 4 * 4) + outer_m_idx * Int32(4 * 4) + inner_m_idx * Int32(4) + inner_k_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1373)

<a id="rule-26c95dc2ed4b8"></a> `MoEDynamicKernel.kernel`。分支 `非（batch_base >= producer_limit）；非（cutlass.const_expr(self.share_input_across_experts)）；pair_idx < total_pairs；lane_id == Int32(0)`。tile 配置 `phys_tile` 取 `expert_tile_base[expert_id] + row // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1309)

<a id="rule-f5a692442ecd2"></a> `MoEDynamicKernel.kernel`。分支 `非（full_tile_publish_enabled == Int32(0)）；is_cta_leader > Int32(0)；prev_done == Int32(gdim_z) - Int32(1)；rem != Int32(0)`。tile 配置 `partial_m_tile` 取 `expert_tile_base[expert_flush] + rows // Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1486)

<a id="rule-eca9f6a2d081f"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。MMA 组织 `MmaMPerEpiM` 取 `self.epi_tile[0] // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1876)

<a id="rule-3353cbba8fd31"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。MMA 组织 `MmaNPerEpiN` 取 `self.epi_tile[1] // mma_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1877)

<a id="rule-448a15e66cd6c"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2404)

<a id="rule-1e5ef3f93ce9a"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。tile 配置 `k_tile_idx` 取 `sf_block // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2270)

<a id="rule-8324c124b6f9c"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_m` 取 `self.tile_shape_mnk[0] // cute.size(tRS_rGate, mode=[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1868)

<a id="rule-fdf1b4eb8d470"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_n` 取 `self.tile_shape_mnk[1] // cute.size(tRS_rGate, mode=[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1869)

<a id="rule-c5cd2cf95e925"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。tile 配置 `tile_n_base_cur` 取 `output_tile_idx * Int32(self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2395)

<a id="rule-3af59752acd23"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。tile 配置 `tile_vec_cols` 取 `Int32(64) // Int32(8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2440)

<a id="rule-7e33270221a8d"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。warp 配置 `warp_epi_rows` 取 `valid_rows - rows_offset - warp_m_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2434)

<a id="rule-b4c4ad8dff300"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。warp 配置 `warp_in_tile` 取 `Int32(tidx) >> Int32(5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2298)

<a id="rule-e121f426e0e86"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。warp 配置 `warp_m_base` 取 `(warp_in_tile >> Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2299)

<a id="rule-ee7f13a861488"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。warp 配置 `warp_n_base` 取 `(warp_in_tile & Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2300)

<a id="rule-2d69a20c3f02e"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。块配置 `block_start` 取 `sf_block * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2229)

<a id="rule-8b80f11895337"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps`。块配置 `sf_block` 取 `quant_idx - local_row * sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2228)

<a id="rule-09987633d3207"></a> `MoEDynamicKernel.kernel`。分支 `非（has_task == Int32(0)）；warp_idx < self.num_mma_warps；epi_m_valid > Int32(0)`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2179)

<a id="rule-2ea77f2ad90fc"></a> `MoEMicroKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L399)

<a id="rule-70d2a76939909"></a> `MoEMicroKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L398)

<a id="rule-c4e69fc16e6e8"></a> `MoEMicroKernel.__init__`。tile 配置 `self.epi_tile` 取 `(mma_tiler_mn[0], mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L400)

<a id="rule-9f485c1444af5"></a> `MoEMicroKernel.__init__`。tile 配置 `tile_k` 取 `sf_vec_size * 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L389)

<a id="rule-30fe69d02edba"></a> `MoEMicroKernel.__init__`。warp 数 `self.num_mma_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L402)

<a id="rule-2320c731c3403"></a> `MoEMicroKernel.__init__`。几何形状 `self.sa_tile_shape_mk` 取 `(max(128, mma_tiler_mn[0]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L391)

<a id="rule-4c0b2401fac8c"></a> `MoEMicroKernel.__init__`。几何形状 `self.sfa_tile_shape_mk` 取 `(max(128, mma_tiler_mn[0]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L393)

<a id="rule-24f6cb676569a"></a> `MoEMicroKernel.__init__`。几何形状 `self.sfb_tile_shape_nk` 取 `(max(128, mma_tiler_mn[1]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L395)

<a id="rule-6b2a0e7478549"></a> `MoEMicroKernel.__init__`。几何形状 `self.tile_shape_mnk` 取 `(mma_tiler_mn[0], mma_tiler_mn[1], tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L390)

<a id="rule-fa0d41425b826"></a> `MoEMicroKernel.__init__`。块配置 `self.sa_tiles_per_block` 取 `self.sa_tile_shape_mk[0] // mma_tiler_mn[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L392)

<a id="rule-5ae217ad2263f"></a> `MoEMicroKernel.__init__`。块配置 `self.sfa_tiles_per_block` 取 `self.sfa_tile_shape_mk[0] // mma_tiler_mn[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L394)

<a id="rule-d762c298cbfac"></a> `MoEMicroKernel.__init__`。块配置 `self.sfb_tiles_per_block` 取 `self.sfb_tile_shape_nk[0] // mma_tiler_mn[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L396)

<a id="rule-f94e4fd9165dd"></a> `MoEMicroKernel.__init__`。寄存器项 `self.load_register_requirement` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L417)

<a id="rule-8c444b0e0722c"></a> `MoEMicroKernel.__init__`。寄存器项 `self.mma_register_requirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L418)

<a id="rule-e4b28a5e88bf2"></a> `MoEMicroKernel.__init__`。线程数 `self.num_threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L404)

<a id="rule-74fa64a63eba8"></a> `MoEMicroKernel.__init__`。线程数 `self.threads_per_cta` 取 `(self.num_mma_warps + 1) * self.num_threads_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L405)

<a id="rule-ca73186c1ead3"></a> `MoEMicroKernel._setup_attributes`。tile 配置 `k_tile_cnt` 取 `self._hidden_size // self.tile_shape_mnk[2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L572)

<a id="rule-51bdf394ec895"></a> `MoEMicroKernel._setup_attributes`。tile 配置 `self.num_m_tiles` 取 `self.tile_shape_mnk[0] // (16 * 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L539)

<a id="rule-54b2f50c8dd15"></a> `MoEMicroKernel._setup_attributes`。tile 配置 `self.num_n_tiles` 取 `self.tile_shape_mnk[1] // (8 * 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L540)

<a id="rule-183839ff7ce05"></a> `MoEMicroKernel._setup_attributes`。块配置 `self.num_k_blocks` 取 `self.tile_shape_mnk[2] // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L541)

<a id="rule-e01c269b650f8"></a> `MoEMicroKernel.kernel`。tile 配置 `gate_tile_cnt` 取 `intermediate_tile_cnt // Int32(2) if self.is_gated else intermediate_tile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1296)

<a id="rule-5302074138214"></a> `MoEMicroKernel.kernel`。tile 配置 `num_k_tiles` 取 `(cols + Int32(63)) // Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1002)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
