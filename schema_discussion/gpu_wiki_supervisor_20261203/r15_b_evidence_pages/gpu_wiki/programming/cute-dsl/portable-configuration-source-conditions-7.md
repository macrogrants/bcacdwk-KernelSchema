# PORTABLE · 内核配置如何取值（7）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-10fff0807ac4b"></a> `RMSNormFP4QuantKernel._estimate_smem_bytes`。tile 配置 `tile_bytes` 取 `rows_per_block * cols_per_tile * elem_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L215)

<a id="rule-3b61f1735e784"></a> `RMSNormFP4QuantKernel._estimate_smem_bytes`。块配置 `rows_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L206)

<a id="rule-ee53ab6834b9e"></a> `RMSNormFP4QuantKernel._make_tv_layout`。几何形状 `shape` 取 `((threads_per_row, rows_per_block), (vec_size, num_vec_blocks))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L232)

<a id="rule-970a181817b64"></a> `RMSNormFP4QuantKernel._make_tv_layout`。步幅 `stride` 取 `((vec_size * rows_per_block, 1), (rows_per_block, rows_per_block * vec_size * threads_per_row))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L236)

<a id="rule-251b6c1274cd5"></a> `RMSNormFP4QuantKernel._smem_size_in_bytes`。tile 配置 `tile_bytes` 取 `self.rows_per_block * self.cols_per_tile * (self.dtype.width // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L245)

<a id="rule-e8ebef2523e9f"></a> `RMSNormFP4QuantKernel.kernel`。块配置 `row_in_block` 取 `tidx // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L351)

<a id="rule-ee82d2e761748"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M`。线程布局 `num_sf_per_thread` 取 `(num_sf_blocks_per_row + threads_per_row - 1) // threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L492)

<a id="rule-cbdca0b90367e"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row`。块配置 `block_start` 取 `sf_idx * block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L500)

<a id="rule-fbdef2acd68e1"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L534)

<a id="rule-93547801ecde1"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L527)

<a id="rule-926b1a8d2311b"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L543)

<a id="rule-9216933a9907f"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L544)

<a id="rule-56bd4d6093f0a"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；cutlass.const_expr(block_size == 16)；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L546)

<a id="rule-b1326618b7d6a"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `k_tile_idx` 取 `sf_idx // Int32(4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L623)

<a id="rule-20ef8acfc0aa3"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(self.output_swizzled)`。tile 配置 `m_tile_idx` 取 `actual_row_idx // Int32(128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L624)

<a id="rule-43b4f185f24b2"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(self.output_swizzled)`。步幅 `m_tile_stride` 取 `self.num_k_tiles * self.k_tile_stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L626)

<a id="rule-94c4dad3cd052"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；cutlass.const_expr(self.scale_format == 'ue8m0')`。缩放项 `scale_float` 取 `max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L602)

<a id="rule-58ae5c1b269a9"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `inv_scale` 取 `fp8_e4m3_to_f32_and_rcp(scale_fp8_u32) * global_scale_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L613)

<a id="rule-3a241f4ad0d4e"></a> `RMSNormFP4QuantKernel.kernel`。分支 `actual_row_idx < M；sf_idx < num_sf_blocks_per_row；非（cutlass.const_expr(block_size == 16)）；非（cutlass.const_expr(self.scale_format == 'ue8m0')）`。缩放项 `scale_float` 取 `global_scale_val * max_abs * fp4_max_rcp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L607)

<a id="rule-3f74cb8ee1797"></a> `ReductionBase._get_reduction_buffer_layout`。warp 数 `num_warps` 取 `cute.size(tv_layout, mode=[0]) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L53)

<a id="rule-0db6136b869f1"></a> `ReductionBase._get_reduction_buffer_layout`。warp 数 `warps_per_row` 取 `num_warps if cute.rank(tv_layout.shape[0]) == 1 else max(tv_layout.shape[0][0] // cute.arch.WARP_SIZE, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L54)

<a id="rule-75950cb17e3ff"></a> `ReductionBase._get_tiled_copy`。tile 配置 `tiler_mn` 取 `(num_threads // threads_per_row, vecsize * num_blocks_N * threads_per_row)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L48)

<a id="rule-fadc17138523f"></a> `ReductionBase._set_cluster_n`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L26)

<a id="rule-dc8b96492742b"></a> `RmsFinalReduce._set_cluster_n`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L44)

<a id="rule-a4db110e30323"></a> `RotaryKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.num_threads // threads_per_row * multiple, self.tile_d)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L86)

<a id="rule-73f0ba33054a4"></a> `RotaryKernel.__call__`。坐标布局 `x_layout_transpose` 取 `[0, 2, 1] if const_expr(self.is_varlen) else [1, 3, 2, 0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L96)

<a id="rule-fdbbcc627de54"></a> `RotaryKernel.__init__`。tile 配置 `self.tile_d` 取 `(dim + multiple - 1) // multiple * multiple`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L45)

<a id="rule-45a46df45d155"></a> `RotaryKernel.__init__`。tile 配置 `self.tile_h` 取 `2 if self.dim <= 96 else 1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L43)

<a id="rule-fe0459b5ac61a"></a> `RotaryKernel.__init__`。线程数 `self.num_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L42)

<a id="rule-a0019ffefe1af"></a> `RotaryKernel.compile`。几何形状 `x_shape` 取 `(total_seqlen_sym, nheads_sym, x_dim_sym) if is_varlen else (batch_sym, seqlen_sym, nheads_sym, x_dim_sym)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L307)

<a id="rule-6a0ee1dc6c9f1"></a> `RotaryKernel.kernel`。tile 配置 `tiler_cossin` 取 `(tiler_mn[0], tiler_mn[1] // 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L149)

<a id="rule-798f341733680"></a> `RotaryKernel.kernel`。tile 配置 `tiler_mnh` 取 `(tiler_mn[0], tiler_mn[1], self.tile_h)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L148)

<a id="rule-bd6b2612578dc"></a> `RotaryKernel.kernel`。分支 `const_expr(self.is_varlen)`。几何形状 `cX_shape` 取 `(max_seqlen, cX_cols)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L169)

<a id="rule-c7e3f93231e61"></a> `RotaryKernel.kernel`。分支 `非（const_expr(self.is_varlen)）`。几何形状 `cX_shape` 取 `(mX.shape[0], cX_cols)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L174)

<a id="rule-13bc815a26bc3"></a> `RowVecReduce.end_loop`。分支 `const_expr(epi_coord[0] == epi_tile_shape[0] - 1)`。tile 配置 `limit_m_tiles` 取 `param.shape[1] if not varlen_manager.varlen_m else param.shape[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1082)

<a id="rule-49219e4743f7e"></a> `RowVecReduce.end_loop`。分支 `const_expr(epi_coord[0] == epi_tile_shape[0] - 1)`。tile 配置 `tiled_copy` 取 `tiled_copy_t2r if tiled_copy_t2r is not None else tiled_copy_r2s`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1017)

<a id="rule-30a59482315bd"></a> `SeqlenInfoQK.create`。块配置 `block_idx_offset` 取 `mCuBlockIdxOffsets[batch_idx] if const_expr(mCuBlockIdxOffsets is not None) else m_block_offset * num_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L126)

<a id="rule-40c6cecb813b5"></a> `SeqlenInfoQK.create`。块配置 `m_block_offset` 取 `0 if const_expr(mCuTotalMBlocks is None) else mCuTotalMBlocks[batch_idx]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L124)

<a id="rule-df5fed81e528f"></a> `SeqlenInfoQK.create`。块配置 `num_n_blocks` 取 `(seqlen_k + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/seqlen_info.py#L125)

<a id="rule-a3d5c9c96ab11"></a> `SigmoidAttention.__init__`。缩放项 `self.scale` 取 `scale * math.log2(math.exp(1.0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L550)

<a id="rule-7610cec8657ed"></a> `SigmoidTanhAttention.__init__`。缩放项 `self.half_scale` 取 `scale / 2.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/variant.py#L594)

<a id="rule-d3f3c8d1f8b6a"></a> `SingleTileLPTBwdScheduler.get_current_work`。cluster 配置 `cluster_idx` 取 `self._tile_idx // self.params.cluster_shape_mn[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L740)

<a id="rule-c01fdf71b7d62"></a> `SingleTileLPTBwdScheduler.get_current_work`。cluster 配置 `cluster_idx` 取 `self._tile_idx // self.params.cluster_shape_mn[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L460)

<a id="rule-c3973a9e94937"></a> `SingleTileLPTBwdScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L746)

<a id="rule-c60b789b78e9b"></a> `SingleTileLPTBwdScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L466)

<a id="rule-00a3f4b1faf45"></a> `SingleTileLPTBwdScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L456)

<a id="rule-cf859c502421f"></a> `SingleTileLPTBwdScheduler.get_current_work`。分支 `cutlass.const_expr(params.cluster_shape_mn[0] > 1)`。块配置 `block` 取 `block * params.cluster_shape_mn[0] + bidx_in_cluster[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L757)

<a id="rule-da0e1c5aebce2"></a> `SingleTileLPTBwdScheduler.get_current_work`。分支 `cutlass.const_expr(params.cluster_shape_mn[0] > 1)`。块配置 `block` 取 `block * params.cluster_shape_mn[0] + bidx_in_cluster[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L477)

<a id="rule-fc8de501f6137"></a> `SingleTileLPTBwdScheduler.get_current_work`。分支 `cutlass.const_expr(params.spt)`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L754)

<a id="rule-00fcf9fa0a2bf"></a> `SingleTileLPTBwdScheduler.get_current_work`。分支 `cutlass.const_expr(params.spt)`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L474)

<a id="rule-9ddfe1509fcfb"></a> `SingleTileLPTBwdScheduler.get_current_work`。分支 `cutlass.const_expr(params.spt)`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L465)

<a id="rule-29330d1493175"></a> `SingleTileLPTScheduler.clc_work_to_coords`。分支 `const_expr(self.params.cluster_shape_m > 1 and (not self.params.use_cluster_idx))`。块配置 `block_idx` 取 `block_idx * self.params.cluster_shape_m + bidx_in_cluster[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L567)

<a id="rule-c2e05c028a682"></a> `SingleTileLPTScheduler.clc_work_to_coords`。分支 `const_expr(self.params.cluster_shape_m > 1)`。块配置 `block_idx` 取 `block_idx // self.params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L552)

<a id="rule-923a4637c65f9"></a> `SingleTileLPTScheduler.clc_work_to_coords`。分支 `const_expr(self.params.lpt)`。块配置 `block_idx` 取 `num_block - 1 - block_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L559)

<a id="rule-60a8de73899a4"></a> `SingleTileLPTScheduler.clc_work_to_coords`。分支 `const_expr(self.params.lpt)；const_expr(self.params.cluster_shape_m > 1 and (not self.params.use_cluster_idx))`。块配置 `num_block` 取 `self.params.num_block // self.params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L556)

<a id="rule-5fe91bd1c2b5e"></a> `SingleTileLPTScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L585)

<a id="rule-76b46739bbc82"></a> `SingleTileLPTScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L343)

<a id="rule-fc681b7937bec"></a> `SingleTileLPTScheduler.get_current_work`。块配置 `(block, bidhb_residual)` 取 `(0, 0)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L310)

<a id="rule-6c91fd701a211"></a> `SingleTileLPTScheduler.get_current_work`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L351)

<a id="rule-5786e6949780f"></a> `SingleTileLPTScheduler.get_current_work`。分支 `const_expr(params.lpt)`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L594)

<a id="rule-bf0017f8c5f47"></a> `SingleTileLPTScheduler.get_current_work`。分支 `const_expr(params.lpt)`。块配置 `block` 取 `params.num_block - 1 - block`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L319)

<a id="rule-6eeb53e031a28"></a> `SingleTileScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L199)

<a id="rule-8f52c9ee8f66d"></a> `SingleTileScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L87)

<a id="rule-2047141dc488e"></a> `SingleTileScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L141)

<a id="rule-3bcf732f6da0d"></a> `SingleTileScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L265)

<a id="rule-b2de069e5a2f0"></a> `SingleTileScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L143)

<a id="rule-b72228e71b61f"></a> `SingleTileScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L182)

<a id="rule-ca1caab501930"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `kv_block_size` 取 `(args.headdim + args.headdim_v) * args.element_size * args.tile_shape_mn[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L821)

<a id="rule-45b5ee41c7d30"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `kv_block_size` 取 `(args.headdim + args.headdim_v) * args.element_size * args.tile_shape_mn[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L531)

<a id="rule-f84384e62408c"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `kv_block_size` 取 `(args.headdim + args.headdim_v) * args.element_size * args.tile_shape_mn[1]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L534)

<a id="rule-2708ba7742cad"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `max_kvblock_in_l2` 取 `size_l2 // kv_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L827)

<a id="rule-a98f523961ea7"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `max_kvblock_in_l2` 取 `size_l2 // kv_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L535)

<a id="rule-69afe453e2682"></a> `SingleTileVarlenScheduler.Params.create`。块配置 `max_kvblock_in_l2` 取 `size_l2 // kv_block_size`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L539)

<a id="rule-40e6575e6cd2f"></a> `SingleTileVarlenScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L863)

<a id="rule-2d639e690f0d7"></a> `SingleTileVarlenScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L560)

<a id="rule-51b66b417b59f"></a> `SingleTileVarlenScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L568)

<a id="rule-ee94b859e9211"></a> `SingleTileVarlenScheduler._varlen_coord_map`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L960)

<a id="rule-1261b399d6630"></a> `SingleTileVarlenScheduler._varlen_coord_map`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L642)

<a id="rule-460609e12da1b"></a> `SingleTileVarlenScheduler._varlen_coord_map`。tile 配置 `next_tile_idx` 取 `self._tile_idx // params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L961)

<a id="rule-c5aad41330928"></a> `SingleTileVarlenScheduler._varlen_coord_map`。参与组或分组 `group_end_tile` 取 `m_blocks_in_group * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L958)

<a id="rule-c3c0b8f16d315"></a> `SingleTileVarlenScheduler._varlen_coord_map`。参与组或分组 `group_end_tile` 取 `m_blocks_in_group * params.num_head`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L641)

<a id="rule-2e5fed1023f05"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `batch_idx >= params.num_batch`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(params.num_batch))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L976)

<a id="rule-9a4364e876d3e"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `batch_idx >= params.num_batch`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(params.num_batch))`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L659)

<a id="rule-4095bf2c71a7e"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `batch_idx >= params.num_batch`。参与组或分组 `group_end_tile` 取 `next_tile_idx + 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L966)

<a id="rule-525d018116049"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `batch_idx >= params.num_batch`。参与组或分组 `group_end_tile` 取 `next_tile_idx + 1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L649)

<a id="rule-9da039ad2cf96"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。参与组或分组 `group_start_tile` 取 `group_end_tile - m_blocks_in_group * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L978)

<a id="rule-02a8a7eb61954"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。参与组或分组 `group_start_tile` 取 `group_end_tile - m_blocks_in_group * params.num_head`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L661)

<a id="rule-0fd38708a8b54"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。块配置 `mh_block` 取 `next_tile_idx - group_start_tile - num_m_blocks_prev_lane * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L994)

<a id="rule-dabf0ff13225a"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。块配置 `mh_block` 取 `next_tile_idx - group_start_tile - num_m_blocks_prev_lane * params.num_head`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L676)

<a id="rule-68a3feb46aa8f"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。块配置 `num_m_blocks_prev_lane` 取 `0 if batch_idx_in_group == 0 else cute.arch.shuffle_sync(num_m_blocks_cumulative, batch_idx_in_group - 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L988)

<a id="rule-80b5200a6a0bb"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）`。块配置 `num_m_blocks_prev_lane` 取 `0 if batch_idx_in_group == 0 else cute.arch.shuffle_sync(num_m_blocks_cumulative, batch_idx_in_group - 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L671)

<a id="rule-fd8bd6e5b3c87"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.cluster_shape_m > 1 and (not params.use_cluster_idx))`。块配置 `block` 取 `block * params.cluster_shape_m + bidx_in_cluster[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1043)

<a id="rule-bed1f5cbc83f2"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `block` 取 `l2_mod // nheads_in_this_section`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1032)

<a id="rule-2b9308980f7c9"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `block` 取 `l2_mod // nheads_in_this_section`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L703)

<a id="rule-cf4f2ac1e53ef"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `num_n_blocks` 取 `num_m_blocks * params.tile_shape_mn[0] * params.cluster_shape_m // params.qhead_per_kvhead_packgqa // params.tile_shape_mn[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1000)

<a id="rule-cb1f7429c287f"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `num_n_blocks` 取 `num_m_blocks * params.tile_shape_mn[0] // params.qhead_per_kvhead_packgqa // params.tile_shape_mn[1]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L680)

<a id="rule-32f73370b0821"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)；cutlass.const_expr(params.lpt)`。块配置 `block` 取 `num_m_blocks - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1036)

<a id="rule-be78b99738a24"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)；cutlass.const_expr(params.lpt)`。块配置 `block` 取 `num_m_blocks - 1 - block`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L707)

<a id="rule-017fc69956c25"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；非（cutlass.const_expr(params.lpt or params.head_swizzle)）`。块配置 `block` 取 `mh_block - head_idx * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1039)

<a id="rule-1c3e40c094e0a"></a> `SingleTileVarlenScheduler._varlen_coord_map`。分支 `非（batch_idx >= params.num_batch）；非（cutlass.const_expr(params.lpt or params.head_swizzle)）`。块配置 `block` 取 `mh_block - head_idx * num_m_blocks`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L710)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
