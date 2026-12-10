# BLACKWELL · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-98ba181c2414e"></a> `_compact_static_get_work_tile`。cluster 配置 `cur_cluster_coord` 取 `(current_work_linear_idx // num_tiles_n - accum_tile_m, current_work_linear_idx % num_tiles_n, current_local_expert_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L167)

<a id="rule-62557b249c6e4"></a> `_compact_static_get_work_tile`。tile 配置 `tile_m_minus_one` 取 `tile_m - Int32(1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L149)

<a id="rule-543feb5b033ef"></a> `_compact_static_get_work_tile`。tile 配置 `tile_m_minus_one` 取 `tile_m - Int32(1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L147)

<a id="rule-f9b7a273ba443"></a> `_compact_unique_get_work_tile`。tile 配置 `cur_tile_coord` 取 `(cta_id_in_cluster[0], current_work_linear_idx % num_tiles_n, local_expert_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L192)

<a id="rule-b69f5499b5a55"></a> `_compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L179)

<a id="rule-c35e66afbeb27"></a> `_compute_stages`。数量 `num_acc_stage` 取 `2`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L154)

<a id="rule-cf3c2c7e6dae2"></a> `_compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L157)

<a id="rule-4d094ed5b8c16"></a> `_determine_blocks_per_sm`。寄存器项 `register_bytes` 取 `max(num_regs, 1) * int(cta_threads) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L179)

<a id="rule-6cf66fdbf3739"></a> `_dynamic_task_geometry`。tile 配置 `base_m_tiles` 取 `_align_up(routed_rows, tile_m) // tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1233)

<a id="rule-aa219c7b186c9"></a> `_get_dynamic_kernel`。tile 配置 `mma_tiler_mn` 取 `(_level_tile_m(activation_precision), _level_tile_n(activation_precision))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1523)

<a id="rule-e2d8665284788"></a> `_get_dynamic_kernel`。数据类型 `topk_ids_cutlass_dtype` 取 `cutlass.Int32 if topk_ids_dtype == torch.int32 else cutlass.Int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1571)

<a id="rule-9754bf1ff1bc4"></a> `_get_micro_kernel`。数据类型 `topk_ids_cutlass_dtype` 取 `cutlass.Int32 if topk_ids_dtype == torch.int32 else cutlass.Int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L807)

<a id="rule-34fb59b9afbba"></a> `_get_static_kernel`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L517)

<a id="rule-8a4ff19a937eb"></a> `_get_static_kernel`。数据类型 `topk_ids_cutlass_dtype` 取 `cutlass.Int32 if topk_ids_dtype == torch.int32 else cutlass.Int64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L571)

<a id="rule-3401c240d9358"></a> `_make_shape_config`。warp 配置 `rows_per_warp_fc1` 取 `i_chunk // _NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L131)

<a id="rule-ffbb4c998a556"></a> `_make_shape_config`。块配置 `fc1_chunks_per_block` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L129)

<a id="rule-920e08a747fda"></a> `_make_shape_config`。块配置 `inter_blocks` 取 `i_chunk // _BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L134)

<a id="rule-e9a51319c860d"></a> `_make_shape_config`。步幅 `smem_xh_stride` 取 `k_segments * (_BLOCK_SIZE // 2) + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L132)

<a id="rule-9c9a9e3f92c27"></a> `_process_nvfp4_packed_scales`。缩放项 `packed_scales[packed_scales < 2]` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L114)

<a id="rule-a36e157e5fbe6"></a> `_process_nvfp4_packed_scales`。缩放项 `packed_scales` 取 `packed_scales * 2 ** 7`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L113)

<a id="rule-1e62d26b5c245"></a> `_process_nvfp4_packed_scales`。缩放项 `packed_scales` 取 `packed_scales.view(torch.int16) << 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L115)

<a id="rule-bab58e3d9ec2b"></a> `_remake_shape_config_fc1`。warp 配置 `rows_per_warp_fc1` 取 `i_chunk // _NUM_WARPS`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L164)

<a id="rule-4386ec1ee0d6a"></a> `_remake_shape_config_fc1`。块配置 `inter_blocks` 取 `i_chunk // _BLOCK_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L167)

<a id="rule-603414f76792b"></a> `_remake_shape_config_fc1`。步幅 `smem_xh_stride` 取 `cfg.k_segments * (_BLOCK_SIZE // 2) + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L165)

<a id="rule-5580310e5dab1"></a> `_repack_4bit_no_perm`。tile 配置 `k_tiles` 取 `size_k // _PACKED_TILE_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L170)

<a id="rule-55f42f88545cd"></a> `_repack_4bit_no_perm`。tile 配置 `n_tiles` 取 `size_n // _PACKED_TILE_N_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L171)

<a id="rule-33c61c0c810bf"></a> `_repack_4bit_no_perm`。warp 配置 `warp_id` 取 `out_pos % 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L183)

<a id="rule-08ecffe49c322"></a> `_select_moe_mma_tiler_mn`。tile 配置 `coarse_tile` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L225)

<a id="rule-4b23e3bdaf272"></a> `_select_moe_mma_tiler_mn`。tile 配置 `coarse_tiles` 取 `(routed_rows + coarse_tile[0] - 1) // coarse_tile[0] * ((n + coarse_tile[1] - 1) // coarse_tile[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L226)

<a id="rule-e2cb842d069af"></a> `_select_tile_config`。块配置 `best_blocks_per_sm` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L240)

<a id="rule-c89c7afec11fc"></a> `_select_tile_config`。分支 `best_tile_config is None`。线程布局 `cta_thread_msg` 取 `'' if required_cta_threads is None else f', required_cta_threads={required_cta_threads}'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L273)

<a id="rule-1bacea4f9c029"></a> `_select_tile_config`。分支 `blocks_per_sm_limit > best_blocks_per_sm`。tile 配置 `best_tile_config` 取 `(tile_k, tile_n, cta_threads, blocks_per_sm_limit)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L271)

<a id="rule-9b64c3c51d8b4"></a> `_shared_memory_footprint`。块配置 `sh_block_meta_size` 取 `cta_m * 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L148)

<a id="rule-a269b3df2e0b6"></a> `_w4a16_workspace_geometry`。块配置 `blocks` 取 `(slots + int(block_size) - 1) // int(block_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1902)

<a id="rule-6820594822731"></a> `_w4a16_workspace_geometry`。块配置 `route_blocks` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L1891)

<a id="rule-01e400a37654b"></a> `bench_fmha_cutedsl`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / head_dim ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_blackwell_attention_cutedsl.py#L100)

<a id="rule-a608f5750f007"></a> `cluster_reduce`。分支 `warp_idx == 0`。warp 数 `num_warps` 取 `rows_per_block * warps_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3619)

<a id="rule-bdcced0d4901e"></a> `declare_ptx_smem_desc`。坐标布局 `tCrA_layout` 取 `tCrA_layout if const_expr(not is_ts) else cute.recast_layout(32, 16, tCrA_layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L988)

<a id="rule-62bfc078733e0"></a> `declare_ptx_smem_desc`。坐标布局 `tCrA_layout` 取 `tCrA_layout if const_expr(not is_ts) else cute.recast_layout(32, 16, tCrA_layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L963)

<a id="rule-e53e84e64f6d1"></a> `gemm_ptx`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L128)

<a id="rule-269640b7d73f4"></a> `gemm_ptx`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L108)

<a id="rule-194f2646448ce"></a> `gemm_ptx_loop`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else tCrA.layout`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L244)

<a id="rule-5b4b730718d81"></a> `gemm_ptx_loop`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else tCrA.layout`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L223)

<a id="rule-085115970a996"></a> `gemm_ptx_partial`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else tCrA.layout`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L416)

<a id="rule-b783366dd1d33"></a> `gemm_ptx_partial`。坐标布局 `sA_layout` 取 `sA.layout if sA is not None else tCrA.layout`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L394)

<a id="rule-4383e7b8a5869"></a> `gemm_ptx_partial`。坐标布局 `tCrA_layout` 取 `tCrA.layout if const_expr(not is_ts) else cute.recast_layout(32, tCrA.element_type.width, tCrA.layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L451)

<a id="rule-546e0331e5428"></a> `gemm_ptx_partial`。坐标布局 `tCrA_layout` 取 `tCrA.layout if const_expr(not is_ts) else cute.recast_layout(32, tCrA.element_type.width, tCrA.layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L428)

<a id="rule-bd3f25a88af2e"></a> `gemm_ptx_precomputed`。坐标布局 `tCrA_layout` 取 `tCrA_layout if const_expr(not is_ts) else cute.recast_layout(32, 16, tCrA_layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L821)

<a id="rule-6e392633f9afc"></a> `gemm_ptx_precomputed`。坐标布局 `tCrA_layout` 取 `tCrA_layout if const_expr(not is_ts) else cute.recast_layout(32, 16, tCrA_layout)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/blackwell_helpers.py#L796)

<a id="rule-735e1973e8769"></a> `hooked_PersistentTileSchedulerParams_init`。分支 `非（swizzle_size == 1）`。cluster 配置 `self.cluster_shape_m_fdd` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L271)

<a id="rule-bc12d5914e27f"></a> `hooked_PersistentTileSchedulerParams_init`。分支 `非（swizzle_size == 1）`。cluster 配置 `self.cluster_shape_m_fdd` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L271)

<a id="rule-e09c566f07508"></a> `hooked_PersistentTileSchedulerParams_init`。分支 `非（swizzle_size == 1）`。cluster 配置 `self.cluster_shape_n_fdd` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L272)

<a id="rule-6c315412de323"></a> `hooked_PersistentTileSchedulerParams_init`。分支 `非（swizzle_size == 1）`。cluster 配置 `self.cluster_shape_n_fdd` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L272)

<a id="rule-c3009936aa463"></a> `max_w4a16_route_capacity`。块配置 `route_blocks` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L205)

<a id="rule-74ed685ca8490"></a> `normalize_expert_block_scales`。块配置 `cols_blocks` 取 `int(cols) // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L124)

<a id="rule-c95ac090a82d9"></a> `pack_topk_routes_by_expert`。块配置 `max_route_blocks` 取 `(max_packed_routes + int(block_size) - 1) // int(block_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_route_pack.py#L168)

<a id="rule-afc3d86b3de49"></a> `plan_w4a16_buffers`。块配置 `route_blocks` 取 `(route_slots + block_size_m - 1) // block_size_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_host.py#L252)

<a id="rule-b9bf1d059f961"></a> `prepare_tensors`。数据类型 `a_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(a_dtype) else torch_dtype(a_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1436)

<a id="rule-c6f34de91e69e"></a> `prepare_tensors`。数据类型 `b_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(b_dtype) else torch_dtype(b_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1437)

<a id="rule-d6c1a6433d702"></a> `prepare_tensors`。数据类型 `c_storage_dtype` 取 `torch.uint8 if is_fp8_dtype(c_dtype) else torch_dtype(c_dtype)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L1438)

<a id="rule-8a18781ef026d"></a> `quant_dequant_2`。缩放项 `inv_scale` 取 `Float32(1.0) / eff_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L2924)

<a id="rule-2446727cce8e9"></a> `quantize_block_fp4`。缩放项 `scale_float` 取 `max_abs * global_scale_val / Float32(FLOAT4_E2M1_MAX)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3872)

<a id="rule-ef154523aa678"></a> `quantize_block_fp4_fast`。分支 `global_scale_val != Float32(0.0)`。缩放项 `scale_float` 取 `global_scale_val * (max_abs * fp4_max_rcp)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L3895)

<a id="rule-46039decbf1a9"></a> `quantize_grouped_nvfp4_torch`。缩放项 `output_scale` 取 `1.0 / (scale * (1.0 / global_scale[group_idx]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_fp4_helpers.py#L164)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
