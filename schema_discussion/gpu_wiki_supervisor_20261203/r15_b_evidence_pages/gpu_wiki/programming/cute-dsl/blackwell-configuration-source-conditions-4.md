# BLACKWELL · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-6100ccb46645c"></a> `PersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilogue_warp_id))`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L301)

<a id="rule-9093a424117d7"></a> `PersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1041)

<a id="rule-d37a6e42ea881"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L338)

<a id="rule-0410fc82ef303"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L339)

<a id="rule-e9dcd94d7cb8a"></a> `PersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L344)

<a id="rule-14e483e61a9be"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `c_smem_layout` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L373)

<a id="rule-ec146c5800c1a"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L402)

<a id="rule-32d536201056e"></a> `PersistentDenseGemmKernel.check_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(self.mma_tiler_mn[0] // (2 if self.use_2cta_instrs else 1), self.mma_tiler_mn[1])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1276)

<a id="rule-34ec1e469d2c8"></a> `PersistentDenseGemmKernel.check_tensor_alignment.check_contiguous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1252)

<a id="rule-3a02c15cd94e7"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `a_tiler_mk` 取 `(cta_tile_shape_mnk[0], cta_tile_shape_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L563)

<a id="rule-51502911d5d2b"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `b_tiler_nk` 取 `(cta_tile_shape_mnk[1] // num_mma_ctas, cta_tile_shape_mnk[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L565)

<a id="rule-cde3624e53e6a"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L547)

<a id="rule-923c46bf0aacf"></a> `PersistentDenseGemmKernel.kernel`。屏障 `tmem_dealloc_barrier` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L629)

<a id="rule-d9b04ffd511dc"></a> `PersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilogue_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L610)

<a id="rule-143bd69c3d9f7"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L960)

<a id="rule-aa18ceb2ff3c3"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L838)

<a id="rule-573cff799c7bf"></a> `PipelineCpAsyncUmma._compute_is_leader_cta`。MMA 组织 `mma_coord_vmnk` 取 `(bidx % cute.size(cta_layout_vmnk, mode=[0]), bidx // cute.size(cta_layout_vmnk, mode=[0]), bidy, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L436)

<a id="rule-ddfdb3a089218"></a> `PipelineCpAsyncUmma._compute_peer_cta_mask`。cluster 配置 `block_in_cluster_coord_vmnk_peer` 取 `(cta_in_cluster_coord_vmnk[0] ^ 1, *cta_in_cluster_coord_vmnk[1:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L456)

<a id="rule-6d85ab7bd7cb8"></a> `PipelineTmaUmma._compute_is_leader_cta`。MMA 组织 `mma_coord_vmnk` 取 `(bidx % cute.size(cta_layout_vmnk, mode=[0]), bidx // cute.size(cta_layout_vmnk, mode=[0]), bidy, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L151)

<a id="rule-a57a87fdd7b21"></a> `PipelineTmaUmma._compute_mcast_arrival_mask`。cluster 配置 `block_in_cluster_coord_vmnk_peer` 取 `(cta_in_cluster_coord_vmnk[0] ^ 1, *cta_in_cluster_coord_vmnk[1:])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L114)

<a id="rule-386404ddae639"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。尺寸 `epi_tile_size` 取 `epi_tile_m * epi_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L828)

<a id="rule-3e74994075d6d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。线程数 `num_epilogue_threads` 取 `32 * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L829)

<a id="rule-ca75442f77da3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。几何形状 `new_shape` 取 `((tma_tensor_sfb.shape[0][0], ((2, 2), y)), tma_tensor_sfb.shape[1], tma_tensor_sfb.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L790)

<a id="rule-56dfe7684b6a5"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。步幅 `new_stride` 取 `((tma_tensor_sfb.stride[0][0], ((x, x), x_times_3)), tma_tensor_sfb.stride[1], tma_tensor_sfb.stride[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L797)

<a id="rule-b5e7cd2797875"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L390)

<a id="rule-bae55a39643fc"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L397)

<a id="rule-95d6c94ec81d9"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。warp 配置 `self.meta_load_warp_id` 取 `7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L401)

<a id="rule-dc0d739823b62"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L398)

<a id="rule-97ff5171109d2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `6`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L400)

<a id="rule-c05054c0bfbd6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L399)

<a id="rule-8a99a5e4f6617"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。线程数 `self.threads_per_cta` 取 `self.threads_per_warp * len((*self.epilog_warp_id, self.mma_warp_id, self.tma_warp_id, self.sched_warp_id, self.meta_load_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L403)

<a id="rule-a4325e9c7e71c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L402)

<a id="rule-02a9b44761529"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.__init__`。线程数 `self.threads_wo_sched` 取 `self.threads_per_warp * len((*self.epilog_warp_id, self.mma_warp_id, self.tma_warp_id, self.meta_load_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L412)

<a id="rule-0d952a9e9e2d1"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2384)

<a id="rule-dd9eeac004232"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。tile 配置 `num_tile_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2282)

<a id="rule-9411ff37bc729"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。数量 `num_ab_stage` 取 `(num_smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes + meta_smem_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2344)

<a id="rule-f204859f62762"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] == 256 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2276)

<a id="rule-33988317a7f41"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。数量 `num_c_stage` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2279)

<a id="rule-757858f5f57c4"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。数量 `num_meta_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2286)

<a id="rule-5589594cb2818"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._compute_stages`。缩放项 `scale_bytes` 取 `final_scale_dtype.width // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2290)

<a id="rule-d03cff8bf846d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L489)

<a id="rule-7c4c473fcc0ed"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。tile 配置 `self.mma_tiler_sfb` 取 `(self.mma_inst_shape_mn_sfb[0], self.mma_inst_shape_mn_sfb[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L496)

<a id="rule-bea4b046a6f1c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L490)

<a id="rule-c7346b8807816"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk_sfb` 取 `(self.mma_tiler_sfb[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler_sfb[1], self.mma_tiler_sfb[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L508)

<a id="rule-a21086c93fe1f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L502)

<a id="rule-18bb37dde7a4c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn_sfb` 取 `(self.mma_inst_shape_mn[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mn[1], 128))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L461)

<a id="rule-51cc11afeb2a6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn` 取 `(self.mma_tiler[0], self.mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L456)

<a id="rule-8e3519c180bc2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel._setup_attributes`。数量 `self.num_accumulator_tmem_cols` 取 `self.cta_tile_shape_mnk[1] * self.num_acc_stage if not self.overlapping_accum else self.cta_tile_shape_mnk[1] * 2 - self.num_sf_tmem_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L610)

<a id="rule-1eac0c2405d1b"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2595)

<a id="rule-6d6af8b8c2920"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1064)

<a id="rule-1a2d3a8d8cdba"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * self.threads_per_warp * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1103)

<a id="rule-dac8698e515c2"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `cutlass.const_expr(self.overlapping_accum)`。数量 `num_acc_stage_overlapped` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1328)

<a id="rule-eb107b9e45b42"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `tile_m_start` 取 `tile_info[0] * self.cta_tile_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2002)

<a id="rule-10b9b97350e0f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.overlapping_accum)`。tile 配置 `reverse_subtile` 取 `cutlass.Boolean(True) if acc_stage_index == 0 else cutlass.Boolean(False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2015)

<a id="rule-390cdefe83788"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.overlapping_accum)；reverse_subtile`。tile 配置 `real_subtile_idx` 取 `subtile_cnt - 1 - subtile_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2045)

<a id="rule-b4a86c8fff2ad"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.meta_load_warp_id`。tile 配置 `tile_m_start` 取 `tile_info[0] * self.cta_tile_shape_mnk[0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1890)

<a id="rule-a6ce512c8a9db"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.meta_load_warp_id`。缩放项 `sMetaScale[r, meta_stage]` 取 `alpha_val * token_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1920)

<a id="rule-743a42c75e734"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_info[0] // cute.size(tiled_mma.thr_id.shape), tile_info[1], tile_info[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1710)

<a id="rule-575084c0ba751"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `kblock_coord` 取 `(None, None, kblock_idx, ab_consumer_state.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1797)

<a id="rule-5c00b26f2683e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `sf_kblock_coord` 取 `(None, None, kblock_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1805)

<a id="rule-5e52036ffc2c3"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.sched_warp_id；cutlass.const_expr(self.raster_along_m)`。tile 配置 `mma_tile_coord_m` 取 `cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1390)

<a id="rule-141bd3b25ee5f"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.sched_warp_id；非（cutlass.const_expr(self.raster_along_m)）`。tile 配置 `mma_tile_coord_m` 取 `cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1426)

<a id="rule-310f897eaf33e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_info[0] // cute.size(tiled_mma.thr_id.shape), tile_info[1], tile_info[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1506)

<a id="rule-de01de5c2cf1a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`。tile 配置 `num_tiles` 取 `m // tile_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2714)

<a id="rule-86e0006e6e11a"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.wrapper`。缩放项 `scale_k` 取 `k // scaling_vector_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2713)

<a id="rule-eb760dc9957a9"></a> `W4A16ActivationKernel.__init__`。线程数 `self.cta_threads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2974)

<a id="rule-c448d98130aec"></a> `W4A16FusedMoeKernel.__init__`。屏障 `self.barrier_count_off` 取 `self.sms * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2715)

<a id="rule-aef98db610641"></a> `W4A16FusedMoeKernel.__init__`。屏障 `self.barrier_sense_off` 取 `self.sms * 4 + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2716)

<a id="rule-0d25371349879"></a> `W4A16FusedMoeKernel._run_activation`。步幅 `stride` 取 `grid_x * Int32(self.cta_threads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2927)

<a id="rule-f6e95645a1c2c"></a> `W4A16FusedMoeKernel._zero_fc2_output`。步幅 `stride` 取 `grid_x * Int32(self.cta_threads)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2910)

<a id="rule-4e686f59fbb56"></a> `W4A16GemmKernel.__init__`。warp 数 `self.tb_n_warps` 取 `self.cta_n_blocks // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L425)

<a id="rule-2070b33173c4b"></a> `W4A16GemmKernel.__init__`。块配置 `sh_block_route_indices` 取 `self.moe_block_size // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L427)

<a id="rule-f8aa7e4ce2a16"></a> `W4A16GemmKernel.__init__`。块配置 `sh_block_topk_weights` 取 `self.moe_block_size // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L429)

<a id="rule-b9e6c76a6d41d"></a> `W4A16GemmKernel.__init__`。块配置 `sh_rd_block_route_indices` 取 `self.moe_block_size // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L428)

<a id="rule-0bf2354c9c212"></a> `W4A16GemmKernel.__init__`。步幅 `self.a_sh_stride` 取 `16 * self.cta_k_blocks // 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L407)

<a id="rule-61d456ad8f160"></a> `W4A16GemmKernel.__init__`。步幅 `self.b_sh_stride` 取 `self.cta_n_blocks * 16 * 16 // _PACK_FACTOR // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L416)

<a id="rule-23bd4d1e10bb0"></a> `W4A16GemmKernel.__init__`。步幅 `self.s_sh_stride` 取 `16 * self.cta_n_blocks // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L422)

<a id="rule-6940b2a81b6f5"></a> `W4A16GemmKernel.__init__`。线程布局 `self.b_thread_vecs` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L417)

<a id="rule-72bd2689f7cb3"></a> `W4A16GemmKernel.__init__`。线程数 `cta_threads` 取 `tile_n * tile_k // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L363)

<a id="rule-4374cd914fde1"></a> `W4A16GemmKernel._load_b_scale_registers`。warp 配置 `warp_id` 取 `tid // Int32(32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1833)

<a id="rule-8d1be33ed9b67"></a> `W4A16GemmKernel._load_b_scale_registers`。warp 配置 `warp_row` 取 `warp_id // Int32(self.tb_n_warps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1834)

<a id="rule-4e15b019a7586"></a> `W4A16GemmKernel._load_next_fragment_bundle`。分支 `非（cutlass.const_expr(kk + 1 < self.b_sh_wr_iters)）`。tile 配置 `next_tile` 取 `tile_idx + Int32(1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1930)

<a id="rule-7cc153ea19326"></a> `W4A16GemmKernel._prefetch_lookahead_tile`。tile 配置 `fetch_tile` 取 `tile_idx + Int32(_STAGES - 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2241)

<a id="rule-1c64e52c9960f"></a> `W4A16GemmKernel._run_persistent_gemm`。tile 配置 `global_mn_tiles` 取 `route_blocks * n_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L664)

<a id="rule-6de3228450de6"></a> `W4A16GemmKernel._run_persistent_gemm`。块配置 `route_blocks` 取 `packed_route_count[Int32(0)].to(Int32) // Int32(self.moe_block_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L660)

<a id="rule-f10c5e56e6741"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `global_mn_tiles > grid_x`。tile 配置 `tail_mn_tiles` 取 `global_mn_tiles - global_mn_tiles // grid_x * grid_x`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L669)

<a id="rule-c5a3a1c1b6a3f"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)`。tile 配置 `output_n_tile` 取 `work_mn_tile - route_block_idx * n_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L698)

<a id="rule-3f8e7d54104a5"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)`。块配置 `route_block_idx` 取 `work_mn_tile // n_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L697)

<a id="rule-1eff231d0fb34"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；in_tail_region == Int32(0)`。tile 配置 `global_mn_tile` 取 `work_mn_tile + tail_mn_base`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L709)

<a id="rule-1ffedcec94487"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；in_tail_region == Int32(0)`。tile 配置 `output_n_tile` 取 `global_mn_tile - route_block_idx * n_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L711)

<a id="rule-8e27a1362c37b"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；in_tail_region == Int32(0)`。tile 配置 `reduce_k_tile` 取 `cta_iter_start - work_mn_tile * k_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L708)

<a id="rule-769f142f5a722"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；in_tail_region == Int32(0)`。tile 配置 `work_mn_tile` 取 `cta_iter_start // k_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L707)

<a id="rule-5450edaa0f8d7"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；in_tail_region == Int32(0)`。块配置 `route_block_idx` 取 `global_mn_tile // n_tiles`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L710)

<a id="rule-be2dc6995b3cc"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；work_mn_tile < tail_mn_tiles and iters > Int32(0)`。计数 `reduce_tile_count` 取 `iters * (cta + Int32(1)) - (k_tiles * work_mn_tile + reduce_k_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L714)

<a id="rule-242302296c8fc"></a> `W4A16GemmKernel._run_persistent_gemm`。分支 `非（in_tail_region == Int32(0) and full_grid_mn_iters > Int32(0)）；work_mn_tile < tail_mn_tiles and iters > Int32(0)；reduce_k_tile + reduce_tile_count > k_tiles`。计数 `reduce_tile_count` 取 `k_tiles - reduce_k_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L720)

<a id="rule-e2a228eb12da9"></a> `W4A16GemmKernel._tile_stream_offsets`。缩放项 `scales_expert_off` 取 `scales_expert_stride * expert_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1003)

<a id="rule-e40f0256f0b11"></a> `W4A16TopKSumKernel.__init__`。线程数 `self.cta_threads` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L3038)

<a id="rule-746e389f8bd4d"></a> `_compact_static_get_work_tile`。batch 维 `batch_m_tiles` 取 `(batch_rows + tile_m_minus_one) // tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L153)

<a id="rule-2049c3ffacbae"></a> `_compact_static_get_work_tile`。batch 维 `batch_m_tiles` 取 `(batch_rows + tile_m_minus_one) // tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L151)

<a id="rule-f51e8b8c944b1"></a> `_compact_static_get_work_tile`。cluster 配置 `cur_cluster_coord` 取 `(current_work_linear_idx // num_tiles_n - accum_tile_m, current_work_linear_idx % num_tiles_n, current_local_expert_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L169)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
