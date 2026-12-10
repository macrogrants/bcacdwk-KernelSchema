# BLACKWELL · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-33790c3fd2cec"></a> `MoEMicroKernel.kernel`。几何形状 `acc_shape` 取 `(sub_shape[0], sub_shape[1] * epi_m_scale, sub_shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1283)

<a id="rule-77189f59600d1"></a> `MoEMicroKernel.kernel`。块配置 `sf_blocks_per_row` 取 `cols // Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L994)

<a id="rule-a52e656f6f13e"></a> `MoEMicroKernel.kernel`。步幅 `expert_scale_stride` 取 `Int32(scale_storage.shape[0]) // num_experts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L999)

<a id="rule-c5c2a48cc4900"></a> `MoEMicroKernel.kernel`。步幅 `flat_stride` 取 `Int32(gdim_z) * Int32(self.threads_per_cta)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1001)

<a id="rule-94c058dd9ca3e"></a> `MoEMicroKernel.kernel`。缩放项 `epi_m_scale` 取 `self.tile_shape_mnk[0] // self.epi_tile[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1281)

<a id="rule-61f18e5fbba6f"></a> `MoEMicroKernel.kernel`。分支 `should_quantize > Int32(0)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1138)

<a id="rule-968eb3a39a6bd"></a> `MoEMicroKernel.kernel`。分支 `should_quantize > Int32(0)`。tile 配置 `m_tile_idx` 取 `packed_row // Int32(32 * 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1137)

<a id="rule-0aadc51a3abf8"></a> `MoEMicroKernel.kernel`。分支 `should_quantize > Int32(0)`。块配置 `block_start` 取 `sf_idx * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1108)

<a id="rule-ac4b25bfecaf0"></a> `MoEMicroKernel.kernel`。分支 `should_quantize > Int32(0)`。缩放项 `scale_idx` 取 `Int32(0) if cutlass.const_expr(self.share_expert_scales) else quant_expert_id`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1093)

<a id="rule-f8fc7bb389697"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaMPerEpiM` 取 `self.epi_tile[0] // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1563)

<a id="rule-4348a9bbbb800"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaNPerEpiN` 取 `self.epi_tile[1] // mma_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1564)

<a id="rule-b797828e782eb"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2087)

<a id="rule-fe184c92845a0"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。cluster 配置 `cluster_shape_mn` 取 `(Int32(self.cluster_shape_mn[0]), Int32(self.cluster_shape_mn[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1384)

<a id="rule-b2dcdbcaaf62b"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % cluster_shape_mn[0]), Int32(bidy % cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1388)

<a id="rule-e90df0d24a8b5"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `k_tile_idx` 取 `sf_block // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1943)

<a id="rule-eaef3be2b7be0"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_m` 取 `self.tile_shape_mnk[0] // cute.size(tRS_rGate, mode=[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1550)

<a id="rule-cc12a0bffaeee"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_n` 取 `self.tile_shape_mnk[1] // cute.size(tRS_rGate, mode=[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1551)

<a id="rule-9a2fc29df161f"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sa_tile_offset` 取 `tile_coord[0] % self.sa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1435)

<a id="rule-87a42da8adc8c"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfa_tile_offset` 取 `tile_coord[0] % self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1453)

<a id="rule-605571f66f0b9"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfb_tile_offset` 取 `intermediate_slice % self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1472)

<a id="rule-c907ae0441171"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `tile_coord` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1396)

<a id="rule-abfbe5054bdee"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `tile_m_base` 取 `tile_coord[0] * Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1433)

<a id="rule-b5a26ff96397d"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `tile_n_base_cur` 取 `output_tile_idx * Int32(self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2082)

<a id="rule-dde07e2af1ea7"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `valid_tile_rows` 取 `valid_rows - tile_m_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1498)

<a id="rule-26d5c36a8f0a6"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_epi_rows` 取 `valid_rows - tile_m_base - rows_offset - warp_m_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2118)

<a id="rule-5e68c235b1a8d"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_in_tile` 取 `Int32(tidx) >> Int32(5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1971)

<a id="rule-d4f4bb84209e0"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_m_base` 取 `(warp_in_tile >> Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1972)

<a id="rule-2df8c636f11d9"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_n_base` 取 `(warp_in_tile & Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1973)

<a id="rule-915616b2e0b66"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `block_start` 取 `sf_block * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1906)

<a id="rule-62e8b1e28bf7a"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `sf_block` 取 `quant_idx - local_row * sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1905)

<a id="rule-a5ad96864c947"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。缩放项 `scale_idx` 取 `Int32(0) if cutlass.const_expr(self.share_expert_scales) else weight_expert_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1832)

<a id="rule-61dc9de146e73"></a> `MoEMicroKernel.kernel`。分支 `warp_idx < self.num_mma_warps；epi_m_valid > Int32(0)`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1856)

<a id="rule-08210112ad261"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。cluster 配置 `cluster_shape_mn` 取 `(Int32(self.cluster_shape_mn[0]), Int32(self.cluster_shape_mn[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2217)

<a id="rule-30716f3602964"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % cluster_shape_mn[0]), Int32(bidy % cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2221)

<a id="rule-d2bd4bd45262d"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sa_tile_coord_m` 取 `tc[0] // self.sa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2270)

<a id="rule-2219bce62e80e"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfa_tile_coord_m` 取 `tc[0] // self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2272)

<a id="rule-9ab0143f8056a"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfb_gate_tile_coord` 取 `gate_slice // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2292)

<a id="rule-93a522f0a8ba8"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfb_up_tile_coord` 取 `intermediate_slice // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2282)

<a id="rule-21bc32497ae39"></a> `MoEMicroKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `tile_coord` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2229)

<a id="rule-2e48a9224fbb1"></a> `MoEStaticKernel.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L369)

<a id="rule-ad41ffb23f5f5"></a> `MoEStaticKernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L368)

<a id="rule-f893e5dbcfa9f"></a> `MoEStaticKernel.__init__`。tile 配置 `self.epi_tile` 取 `(mma_tiler_mn[0], mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L370)

<a id="rule-18a1126d7bdc6"></a> `MoEStaticKernel.__init__`。tile 配置 `tile_k` 取 `sf_vec_size * 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L359)

<a id="rule-9df94c1329649"></a> `MoEStaticKernel.__init__`。warp 数 `self.num_mma_warps` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L372)

<a id="rule-5f85c2b62bc41"></a> `MoEStaticKernel.__init__`。几何形状 `self.sa_tile_shape_mk` 取 `(max(128, mma_tiler_mn[0]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L361)

<a id="rule-d1a68f728c501"></a> `MoEStaticKernel.__init__`。几何形状 `self.sfa_tile_shape_mk` 取 `(max(128, mma_tiler_mn[0]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L363)

<a id="rule-bbcb5418369f7"></a> `MoEStaticKernel.__init__`。几何形状 `self.sfb_tile_shape_nk` 取 `(max(128, mma_tiler_mn[1]), tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L365)

<a id="rule-796991c9330fb"></a> `MoEStaticKernel.__init__`。几何形状 `self.tile_shape_mnk` 取 `(mma_tiler_mn[0], mma_tiler_mn[1], tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L360)

<a id="rule-1eefaab147d97"></a> `MoEStaticKernel.__init__`。块配置 `self.sa_tiles_per_block` 取 `self.sa_tile_shape_mk[0] // mma_tiler_mn[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L362)

<a id="rule-fb04bf6d69707"></a> `MoEStaticKernel.__init__`。块配置 `self.sfa_tiles_per_block` 取 `self.sfa_tile_shape_mk[0] // mma_tiler_mn[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L364)

<a id="rule-2cfe514c4299a"></a> `MoEStaticKernel.__init__`。块配置 `self.sfb_tiles_per_block` 取 `self.sfb_tile_shape_nk[0] // mma_tiler_mn[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L366)

<a id="rule-8f83b89e3b9e9"></a> `MoEStaticKernel.__init__`。寄存器项 `self.load_register_requirement` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L387)

<a id="rule-b6820a262545b"></a> `MoEStaticKernel.__init__`。寄存器项 `self.mma_register_requirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L388)

<a id="rule-51041aa02c8f5"></a> `MoEStaticKernel.__init__`。线程数 `self.num_threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L374)

<a id="rule-1190ce26ed9c0"></a> `MoEStaticKernel.__init__`。线程数 `self.threads_per_cta` 取 `(self.num_mma_warps + 1) * self.num_threads_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L375)

<a id="rule-c36587b1d12ec"></a> `MoEStaticKernel._setup_attributes`。tile 配置 `k_tile_cnt` 取 `self._hidden_size // self.tile_shape_mnk[2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L542)

<a id="rule-716cbe9120b50"></a> `MoEStaticKernel._setup_attributes`。tile 配置 `self.num_m_tiles` 取 `self.tile_shape_mnk[0] // (16 * 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L509)

<a id="rule-7b818f732dc93"></a> `MoEStaticKernel._setup_attributes`。tile 配置 `self.num_n_tiles` 取 `self.tile_shape_mnk[1] // (8 * 2)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L510)

<a id="rule-55408e0171eb5"></a> `MoEStaticKernel._setup_attributes`。块配置 `self.num_k_blocks` 取 `self.tile_shape_mnk[2] // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L511)

<a id="rule-88d391f7e7879"></a> `MoEStaticKernel.kernel`。tile 配置 `gate_tile_cnt` 取 `intermediate_tile_cnt // Int32(2) if self.is_gated else intermediate_tile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1245)

<a id="rule-88be537816029"></a> `MoEStaticKernel.kernel`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1088)

<a id="rule-cfe73a1fb3786"></a> `MoEStaticKernel.kernel`。tile 配置 `m_tile_idx` 取 `row // Int32(32 * 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1087)

<a id="rule-2bbb779222208"></a> `MoEStaticKernel.kernel`。tile 配置 `num_k_tiles` 取 `(cols + Int32(63)) // Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L973)

<a id="rule-497d6ba4226b7"></a> `MoEStaticKernel.kernel`。几何形状 `acc_shape` 取 `(sub_shape[0], sub_shape[1] * epi_m_scale, sub_shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1232)

<a id="rule-17c8849fa20a9"></a> `MoEStaticKernel.kernel`。块配置 `block_start` 取 `sf_idx * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1058)

<a id="rule-636d889871801"></a> `MoEStaticKernel.kernel`。块配置 `sf_blocks_per_row` 取 `cols // Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L964)

<a id="rule-4068b11c46344"></a> `MoEStaticKernel.kernel`。步幅 `expert_scale_stride` 取 `Int32(scale_storage.shape[0]) // num_experts`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L969)

<a id="rule-ce3f2b750a599"></a> `MoEStaticKernel.kernel`。步幅 `flat_stride` 取 `Int32(gdim_z) * Int32(self.threads_per_cta)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L972)

<a id="rule-4a5104b3e3b88"></a> `MoEStaticKernel.kernel`。缩放项 `epi_m_scale` 取 `self.tile_shape_mnk[0] // self.epi_tile[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1230)

<a id="rule-1903a3941ad2a"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaMPerEpiM` 取 `self.epi_tile[0] // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1485)

<a id="rule-1def6fa1c26b8"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaNPerEpiN` 取 `self.epi_tile[1] // mma_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1486)

<a id="rule-97fcdfa9ca751"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2004)

<a id="rule-aed702b5fa694"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。cluster 配置 `cluster_shape_mn` 取 `(Int32(self.cluster_shape_mn[0]), Int32(self.cluster_shape_mn[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1333)

<a id="rule-d9f23a2182260"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % cluster_shape_mn[0]), Int32(bidy % cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1337)

<a id="rule-c91656523e48d"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `k_tile_idx` 取 `sf_block // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1860)

<a id="rule-f5e00147405cd"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_m` 取 `self.tile_shape_mnk[0] // cute.size(tRS_rGate, mode=[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1477)

<a id="rule-8008c2c6bba52"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_n` 取 `self.tile_shape_mnk[1] // cute.size(tRS_rGate, mode=[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1478)

<a id="rule-b832f38b3fd6d"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sa_tile_offset` 取 `tile_coord[0] % self.sa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1367)

<a id="rule-8c224a202c617"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfa_tile_offset` 取 `tile_coord[0] % self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1385)

<a id="rule-ddd8fc23112a2"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `sfb_tile_offset` 取 `intermediate_slice % self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1404)

<a id="rule-9b9badf5df845"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `tile_m_base` 取 `tile_coord[0] * Int32(self.tile_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1365)

<a id="rule-a8304291f973e"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `tile_n_base_cur` 取 `output_tile_idx * Int32(self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1999)

<a id="rule-39d0393709007"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `valid_tile_rows` 取 `valid_rows - tile_m_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1430)

<a id="rule-4d7b9a04e1abf"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_epi_rows` 取 `valid_rows - tile_m_base - rows_offset - warp_m_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2035)

<a id="rule-4e5f531feda88"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_in_tile` 取 `Int32(tidx) >> Int32(5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1888)

<a id="rule-85c4357d051b1"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_m_base` 取 `(warp_in_tile >> Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1889)

<a id="rule-c04332040719b"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。warp 配置 `warp_n_base` 取 `(warp_in_tile & Int32(1)) * Int32(64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1890)

<a id="rule-b2e16d3af5650"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `block_start` 取 `sf_block * Int32(16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1823)

<a id="rule-550c83cbe9409"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `sf_block` 取 `quant_idx - local_row * sf_blocks_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1822)

<a id="rule-b5cbae579de21"></a> `MoEStaticKernel.kernel`。分支 `warp_idx < self.num_mma_warps；epi_m_valid > Int32(0)`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1773)

<a id="rule-51034cf0119ee"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。cluster 配置 `cluster_shape_mn` 取 `(Int32(self.cluster_shape_mn[0]), Int32(self.cluster_shape_mn[1]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2119)

<a id="rule-12641ebd1efda"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % cluster_shape_mn[0]), Int32(bidy % cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2123)

<a id="rule-9243c386ca716"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sa_tile_coord_m` 取 `tc[0] // self.sa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2151)

<a id="rule-5fc2e6d1b5206"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfa_tile_coord_m` 取 `tc[0] // self.sfa_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2153)

<a id="rule-117f0701f9c8c"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfb_gate_tile_coord` 取 `gate_slice // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2171)

<a id="rule-c98c8bd81061e"></a> `MoEStaticKernel.kernel`。分支 `非（warp_idx < self.num_mma_warps）；warp_idx == self.tma_load_warp_id`。tile 配置 `sfb_up_tile_coord` 取 `intermediate_slice // self.sfb_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2161)

<a id="rule-15ea764f2499b"></a> `PersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L288)

<a id="rule-e3a35b325eca4"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.epilogue_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L298)

<a id="rule-37c6de11f54a9"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L299)

<a id="rule-834b140625691"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L300)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
