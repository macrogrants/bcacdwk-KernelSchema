# PORTABLE · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-65cf8e450e3f3"></a> `VarlenMTileScheduler._delinearize_work_idx`。cluster 配置 `(num_clusters_m, num_clusters_cumulative, clusters_in_problems)` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1095)

<a id="rule-47d15b4ca816a"></a> `VarlenMTileScheduler._delinearize_work_idx`。tile 配置 `tile_coord_mnkl` 取 `(pid_m, pid_n, None, batch_idx)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1148)

<a id="rule-3ba21be62d6d5"></a> `VarlenMTileScheduler._delinearize_work_idx`。块配置 `block_size` 取 `params.tile_shape_mn[0] * params.cluster_shape_mnk[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1090)

<a id="rule-badc001be32ae"></a> `VarlenMTileScheduler._delinearize_work_idx`。分支 `is_valid`。cluster 配置 `cluster_id_in_problem` 取 `next_tile_idx - num_work_idx_before_cur_batch`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1142)

<a id="rule-af421a6cbf681"></a> `VarlenMTileScheduler._delinearize_work_idx`。分支 `is_valid`。cluster 配置 `num_clusters_prev_lane` 取 `0 if batch_idx_in_problems == 0 else cute.arch.shuffle_sync(num_clusters_cumulative, batch_idx_in_problems - 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1135)

<a id="rule-68c3f6aa8f15b"></a> `VarlenMTileScheduler._delinearize_work_idx`。分支 `is_valid`。cluster 配置 `num_clusters` 取 `num_clusters_m * params.problem_shape_ncluster_mnl[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1104)

<a id="rule-59d14d385458b"></a> `VarlenMTileScheduler._delinearize_work_idx`。分支 `is_valid`。tile 配置 `problems_start_tile` 取 `problems_end_tile - clusters_in_problems`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1125)

<a id="rule-6539d99383b5b"></a> `VarlenMTileScheduler._delinearize_work_idx`。分支 `is_valid；batch_idx >= num_batch`。tile 配置 `problems_end_tile` 取 `next_tile_idx + 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1115)

<a id="rule-850e5b45c5c35"></a> `VarlenMTileScheduler._swizzle_cta`。分支 `const_expr(params.group_size_fdd is not None and params.group_size_tail_fdd is not None)`。cluster 配置 `num_clusters` 取 `num_clusters_m * params.problem_shape_ncluster_mnl[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1027)

<a id="rule-38515841f57fa"></a> `VarlenMTileScheduler._swizzle_cta`。分支 `group_id % 2 == 1`。cluster 配置 `ncluster_slow` 取 `params.problem_shape_ncluster_mnl[1] if params.raster_order == RasterOrder.AlongM else num_clusters_m`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1046)

<a id="rule-fd1d5cb3700e3"></a> `VarlenMTileScheduler._swizzle_cta`。分支 `非（const_expr(params.num_clusters_in_group_fdd is not None)）`。cluster 配置 `num_clusters_in_group` 取 `params.group_size * num_clusters_m`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L1022)

<a id="rule-a8892e59d9fa9"></a> `VarlenMTileScheduler.create`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L960)

<a id="rule-1a5c530654b8e"></a> `VarlenMTileScheduler.get_grid_shape`。cluster 配置 `total_clusters_m_max` 取 `(params.total_m + num_batch * (block_size - 1)) // block_size`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L995)

<a id="rule-ffaee8b35c175"></a> `VarlenMTileScheduler.get_grid_shape`。cluster 配置 `total_clusters_max` 取 `total_clusters_m_max * params.problem_shape_ncluster_mnl[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L996)

<a id="rule-bd5c56e428612"></a> `VarlenMTileScheduler.get_grid_shape`。块配置 `block_size` 取 `params.tile_shape_mn[0] * params.cluster_shape_mnk[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/tile_scheduler.py#L993)

<a id="rule-f02d23cfda5f9"></a> `VarlenManager.offset_batch_SFA`。tile 配置 `tile` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L136)

<a id="rule-34456e636c0b0"></a> `VarlenManager.offset_batch_SFA`。分支 `const_expr(self.varlen_m)`。tile 配置 `offset_tile` 取 `params.cu_seqlens_m[batch_idx] // tile + batch_idx`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L138)

<a id="rule-853bd0b1ea51e"></a> `VarlenManager.offset_batch_SFA`。分支 `非（const_expr(self.varlen_m)）；const_expr(self.varlen_k)`。tile 配置 `offset_tile` 取 `params.cu_seqlens_k[batch_idx] // tile + batch_idx`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L141)

<a id="rule-41f50bd456fd6"></a> `VarlenManager.offset_batch_SFB`。tile 配置 `tile` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L149)

<a id="rule-81921ec17b107"></a> `VarlenManager.offset_batch_SFB`。分支 `const_expr(self.varlen_k)`。tile 配置 `offset_tile` 取 `params.cu_seqlens_k[batch_idx] // tile + batch_idx`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/varlen_utils.py#L151)

<a id="rule-824a4662826f5"></a> `VecReduce._smem_warps`。warp 数 `warps` 取 `warp_shape_mnk[self._reduce_dim()] if warp_shape_mnk is not None else 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L826)

<a id="rule-49894da7fe39d"></a> `WarpSchedule.softmax_warpgroup_count`。warp 数 `total_softmax_warps` 取 `len(self.softmax0_warp_ids) + len(self.softmax1_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/warp_schedule.py#L77)

<a id="rule-24c98c632fcfc"></a> `_bf16_fp4_cute_dsl_tactic_configs`。tile 配置 `tile_k` 取 `128 if k % 128 == 0 else 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L291)

<a id="rule-e4d5268a5e511"></a> `_build_block_sparse_masks_for_bwd`。tile 配置 `sparse_tile_m` 取 `2 * tile_m if COMPUTE_CAPABILITY == 10 else tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2040)

<a id="rule-bac0365c1cbdf"></a> `_check_and_expand_block`。分支 `idx.ndim == 4 and idx.shape[3] <= expected_index_shape[3]`。几何形状 `expected_index_shape` 取 `(*expected_index_shape[:3], idx.shape[3])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L250)

<a id="rule-74bfa06a1b98f"></a> `_check_can_implement`。tile 配置 `mma_pv_tiler_mn` 取 `(128, 256)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L85)

<a id="rule-28bb78218201f"></a> `_check_can_implement`。tile 配置 `mma_pv_tiler_mn` 取 `(128, 256)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L77)

<a id="rule-7790b4ec10ac3"></a> `_check_can_implement`。tile 配置 `mma_qk_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L84)

<a id="rule-c59ae0041fb97"></a> `_check_can_implement`。tile 配置 `mma_qk_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L76)

<a id="rule-a6ac5a4f03018"></a> `_compare_block_sparsity`。块配置 `last_m_block` 取 `(seqlen_q - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L72)

<a id="rule-52c6ff8f01bfc"></a> `_compare_block_sparsity`。块配置 `last_m_block` 取 `(seqlen_q - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L72)

<a id="rule-0c05fcbb838ea"></a> `_compare_block_sparsity`。块配置 `last_n_block` 取 `(seqlen_k - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_block_sparsity.py#L73)

<a id="rule-eab59e1da93e4"></a> `_compare_block_sparsity`。块配置 `last_n_block` 取 `(seqlen_k - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L73)

<a id="rule-aa9ee1382a7d6"></a> `_compare_block_sparsity_varlen`。块配置 `last_m_block` 取 `(sq - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L546)

<a id="rule-2f3ea923efd96"></a> `_compare_block_sparsity_varlen`。块配置 `last_n_block` 取 `(sk - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L547)

<a id="rule-98c811d3f6b5c"></a> `_compile_bwd_preprocess`。缩放项 `mScaleP` 取 `fake_tensor(Float32, mScaleP.shape, divisibility=1) if has_scaleP else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1196)

<a id="rule-eb25e56fd9e95"></a> `_compile_gemm_act`。几何形状 `pa_shape` 取 `(m, pa_n) if varlen_m else (m, pa_n, l)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L410)

<a id="rule-2da9bbda4fc65"></a> `_compile_gemm_dact`。几何形状 `pa_shape` 取 `(m, n) if varlen_m else (m, n, l)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L273)

<a id="rule-11897ff273831"></a> `_compile_gemm_norm_act`。几何形状 `pa_shape` 取 `(m, pa_n) if varlen_m else (m, pa_n, l)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L223)

<a id="rule-c92f186f11519"></a> `_compile_rmsnorm_bwd`。几何形状 `batch_shape` 取 `(batch_sym, head_sym) if per_head else (batch_sym,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1215)

<a id="rule-54b823e4dbf66"></a> `_compile_rmsnorm_bwd`。几何形状 `dw_shape` 取 `(batch_partial_sym, head_sym, N) if per_head else (batch_partial_sym, N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1225)

<a id="rule-3053e6af600c0"></a> `_compile_rmsnorm_bwd`。几何形状 `weight_shape` 取 `(head_sym, N) if per_head else (N,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1222)

<a id="rule-85207877e00fd"></a> `_compile_rmsnorm_bwd`。数据类型 `all_dtypes` 取 `[dtype, dout_dtype, dx_dtype, dres_dtype, dres_out_dtype]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1216)

<a id="rule-3b63e56107f9f"></a> `_compile_rmsnorm_fwd`。几何形状 `batch_shape` 取 `(batch_sym, head_sym) if per_head else (batch_sym,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L431)

<a id="rule-2ab3918cc840d"></a> `_compile_rmsnorm_fwd`。几何形状 `weight_shape` 取 `(head_sym, N) if per_head else (N,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L438)

<a id="rule-fbe94e5455d4e"></a> `_compile_rmsnorm_fwd`。数据类型 `all_dtypes` 取 `[dtype, out_dtype, res_dtype, weight_dtype, bias_dtype, res_out_dtype]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L432)

<a id="rule-eec5a89b24404"></a> `_cross_entropy_backward`。数据类型 `weight_dtype` 取 `torch2cute_dtype_map[weight.dtype] if weight is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L612)

<a id="rule-727ce5cd849b9"></a> `_cute_dsl_bf16_fp4_runner.CuteDslBf16Fp4Runner.forward`。分支 `tactic < 0`。流水模式 `(pipeline_depth, use_fp16_mma, tile_swizzle)` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L402)

<a id="rule-0ef09378f6d6b"></a> `_cute_dsl_pack_fp4_weight`。tile 配置 `k_half_in_tile` 取 `tc_row_half[:, None] + byte_k_half_offset[None, :]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L229)

<a id="rule-ccdfaebc17b7a"></a> `_cute_dsl_pack_fp4_weight`。tile 配置 `k_half_per_tile` 取 `_CUTE_DSL_PACK_TILE_K // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L209)

<a id="rule-e878f35befbbb"></a> `_cute_dsl_pack_fp4_weight`。tile 配置 `k_tiles` 取 `k // _CUTE_DSL_PACK_TILE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L207)

<a id="rule-453ebc9771a8f"></a> `_cute_dsl_pack_fp4_weight`。tile 配置 `n_in_tile` 取 `base_n[:, None] + byte_n_offset`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L230)

<a id="rule-d634b54de8fa7"></a> `_cute_dsl_pack_fp4_weight`。tile 配置 `n_tiles` 取 `n // _CUTE_DSL_PACK_TILE_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L208)

<a id="rule-28574c426bb0e"></a> `_cute_dsl_pack_fp4_weight`。warp 配置 `n_warp_idx` 取 `u32_pos // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L216)

<a id="rule-6431730860c57"></a> `_flash_attn_bwd`。tile 配置 `q_subtile_factor` 取 `sparse_q // m_block_size if sparse_q is not None else 2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1457)

<a id="rule-c856ee26fa4a8"></a> `_flash_attn_bwd`。tile 配置 `subtile_factor` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1099)

<a id="rule-65411831743d3"></a> `_flash_attn_bwd`。tile 配置 `subtile_factor` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L893)

<a id="rule-d813877bda41d"></a> `_flash_attn_bwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1658)

<a id="rule-07bfa50055289"></a> `_flash_attn_bwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1281)

<a id="rule-8927e1567634b"></a> `_flash_attn_bwd`。块配置 `block_sparse_broadcast_pattern` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1172)

<a id="rule-9cd861330a832"></a> `_flash_attn_bwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1659)

<a id="rule-9151e40ae2c7d"></a> `_flash_attn_bwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1282)

<a id="rule-5d0b96352c688"></a> `_flash_attn_bwd`。块配置 `normalized_block_sparse_tensors` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1173)

<a id="rule-96d1cdd8a6ee2"></a> `_flash_attn_bwd`。块配置 `num_n_blocks` 取 `seqlen_k_rounded // n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1460)

<a id="rule-f78beaec517d2"></a> `_flash_attn_bwd`。块配置 `num_n_blocks` 取 `seqlen_k_rounded // n_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1102)

<a id="rule-6d3ecf324e019"></a> `_flash_attn_bwd`。块配置 `num_n_blocks` 取 `seqlen_k_rounded // n_block_size`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L896)

<a id="rule-e6cb124d51fee"></a> `_flash_attn_bwd`。对齐要求 `alignment` 取 `16 // q.element_size()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1504)

<a id="rule-b5f477abe4485"></a> `_flash_attn_bwd`。对齐要求 `alignment` 取 `16 // q.element_size()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1146)

<a id="rule-680feebe37417"></a> `_flash_attn_bwd`。对齐要求 `alignment` 取 `16 // q.element_size()`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L943)

<a id="rule-9cb97b90db47e"></a> `_flash_attn_bwd`。数量 `num_aux_tensors` 取 `len(aux_tensors) if aux_tensors else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1652)

<a id="rule-f05ef22d5c31e"></a> `_flash_attn_bwd`。数量 `num_aux_tensors` 取 `len(aux_tensors) if aux_tensors else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1276)

<a id="rule-017df201f3875"></a> `_flash_attn_bwd`。数量 `num_aux_tensors` 取 `len(aux_tensors) if aux_tensors else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1164)

<a id="rule-6da0c8cfe7a3d"></a> `_flash_attn_bwd`。线程数 `num_threads` 取 `256 if arch // 10 == 9 else 128`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1410)

<a id="rule-de65332a53937"></a> `_flash_attn_bwd`。线程数 `num_threads` 取 `384`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1158)

<a id="rule-40d661ecd6a70"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。cluster 配置 `cluster_size` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1380)

<a id="rule-f75ebbb4bf01d"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。cluster 配置 `cluster_size` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1022)

<a id="rule-a1000abe2cb44"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutMSdP` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1376)

<a id="rule-979dcff27e766"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutMSdP` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1018)

<a id="rule-56c79829c7951"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutMdQ` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1378)

<a id="rule-e069ed3c443c4"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutMdQ` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1020)

<a id="rule-35ceae45b5d5e"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutNdKV` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1377)

<a id="rule-23ee5afce087c"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。坐标布局 `AtomLayoutNdKV` 取 `4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1019)

<a id="rule-d9f7e296aca5a"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。块配置 `m_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1365)

<a id="rule-87cf92d820176"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。块配置 `m_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1007)

<a id="rule-143b3b995b8c8"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。块配置 `n_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1366)

<a id="rule-d7954c383e31d"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。块配置 `n_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1008)

<a id="rule-ef2e7bd1bbb43"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1382)

<a id="rule-1b3740526d220"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12`。线程数 `num_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1024)

<a id="rule-76629c83705e1"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；head_dim <= 64`。流水级数 `num_stages_Q` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1368)

<a id="rule-46a347ce6ad40"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；head_dim <= 64`。流水级数 `num_stages_Q` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1010)

<a id="rule-1d3c2a27dd5fb"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；head_dim <= 64`。流水级数 `num_stages_dO` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1369)

<a id="rule-c7bb980c86c11"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；head_dim <= 64`。流水级数 `num_stages_dO` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1011)

<a id="rule-c04bc7c7ddc77"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；非（head_dim <= 64）`。流水级数 `num_stages_Q` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1371)

<a id="rule-e5cffe9905cdb"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；非（head_dim <= 64）`。流水级数 `num_stages_Q` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1013)

<a id="rule-3ba1eea997ae7"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；非（head_dim <= 64）`。流水级数 `num_stages_dO` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L1372)

<a id="rule-6c35bcd7906bd"></a> `_flash_attn_bwd`。分支 `arch // 10 == 12；非（head_dim <= 64）`。流水级数 `num_stages_dO` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1014)

<a id="rule-e0d1ecc0d5560"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。cluster 配置 `cluster_size` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L821)

<a id="rule-1f4cf6ea5adf5"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。坐标布局 `AtomLayoutMSdP` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L818)

<a id="rule-662c5509fba55"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。坐标布局 `AtomLayoutMdQ` 取 `1`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L820)

<a id="rule-d2d5eaf636d91"></a> `_flash_attn_bwd`。分支 `arch // 10 == 9`。坐标布局 `AtomLayoutNdKV` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L819)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
