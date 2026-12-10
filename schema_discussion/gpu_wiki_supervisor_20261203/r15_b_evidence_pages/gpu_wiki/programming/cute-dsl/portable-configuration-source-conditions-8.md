# PORTABLE · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a24d5b2264ce4"></a> `SingleTileVarlenScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1091)

<a id="rule-b0861fbc52530"></a> `SingleTileVarlenScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L719)

<a id="rule-2b5d726e8fd42"></a> `SingleTileVarlenScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L729)

<a id="rule-0125e96bb75c6"></a> `SingleTileVarlenScheduler.get_current_work`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(0))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L623)

<a id="rule-c8160eaa03bf7"></a> `SingleTileVarlenScheduler.get_current_work`。tile 配置 `next_tile_idx` 取 `self._tile_idx // params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L624)

<a id="rule-544bba5dd716f"></a> `SingleTileVarlenScheduler.get_current_work`。参与组或分组 `group_end_tile` 取 `m_blocks_in_group * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L621)

<a id="rule-7ee78d7823d9f"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `batch_idx >= params.num_batch`。batch 维 `(block, head_idx, batch_idx)` 取 `(Int32(0), Int32(0), Int32(params.num_batch))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L639)

<a id="rule-49a2efef9bb3b"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `batch_idx >= params.num_batch`。参与组或分组 `group_end_tile` 取 `next_tile_idx + 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L629)

<a id="rule-d37be6047f8ea"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）`。参与组或分组 `group_start_tile` 取 `group_end_tile - m_blocks_in_group * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L641)

<a id="rule-4a8610c603d2c"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）`。块配置 `mh_block` 取 `next_tile_idx - group_start_tile - num_m_blocks_prev_lane * params.num_head`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L657)

<a id="rule-81848ce48b33d"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）`。块配置 `num_m_blocks_prev_lane` 取 `0 if batch_idx_in_group == 0 else cute.arch.shuffle_sync(num_m_blocks_cumulative, batch_idx_in_group - 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L651)

<a id="rule-d6c8457ab19d6"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.cluster_shape_m > 1)`。块配置 `block` 取 `block * params.cluster_shape_m + bidx_in_cluster[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L706)

<a id="rule-19518a1151970"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `block` 取 `l2_mod // nheads_in_this_section`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L695)

<a id="rule-0f9bb34e1cba6"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)`。块配置 `num_n_blocks` 取 `num_m_blocks * params.tile_shape_mn[0] * params.cluster_shape_m // params.qhead_per_kvhead_packgqa // params.tile_shape_mn[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L663)

<a id="rule-bd64240cfbc4c"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）；cutlass.const_expr(params.lpt or params.head_swizzle)；cutlass.const_expr(params.lpt)`。块配置 `block` 取 `num_m_blocks - 1 - block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L699)

<a id="rule-44e9023f44d70"></a> `SingleTileVarlenScheduler.get_current_work`。分支 `非（batch_idx >= params.num_batch）；非（cutlass.const_expr(params.lpt or params.head_swizzle)）`。块配置 `block` 取 `mh_block - head_idx * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L702)

<a id="rule-8b3a981733f3f"></a> `SingleTileVarlenScheduler.get_grid_shape`。块配置 `total_blocks_max` 取 `(params.total_q + params.num_batch * (params.cluster_shape_m * params.tile_shape_mn[0] - 1)) // params.tile_shape_mn[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L917)

<a id="rule-161aecaf3d0af"></a> `SingleTileVarlenScheduler.get_grid_shape`。块配置 `total_blocks_max` 取 `(params.total_q + params.num_batch * (params.cluster_shape_m * params.tile_shape_mn[0] - 1)) // params.tile_shape_mn[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L581)

<a id="rule-0878e1104400c"></a> `SingleTileVarlenScheduler.get_grid_shape`。块配置 `total_blocks_max` 取 `(params.total_q + params.num_batch * (params.tile_shape_mn[0] - 1)) // params.tile_shape_mn[0]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/tile_scheduler.py#L600)

<a id="rule-015e566fc3f05"></a> `SingleTileVarlenScheduler.get_grid_shape`。块配置 `total_blocks_max` 取 `total_blocks_max // params.cluster_shape_m * params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L922)

<a id="rule-5c2b64fe29cc8"></a> `SingleTileVarlenScheduler.get_grid_shape`。块配置 `total_blocks_max` 取 `total_blocks_max // params.cluster_shape_m * params.cluster_shape_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L586)

<a id="rule-96eb1a0369454"></a> `Sm100FmhaClcDynamicTileScheduler.create`。cluster 配置 `cta_id_in_cluster` 取 `(Int32(bidx % params.cluster_shape_mn[0]), Int32(bidy % params.cluster_shape_mn[1]), Int32(0))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1546)

<a id="rule-9e3fc6a68ebeb"></a> `Sm100FmhaClcDynamicTileScheduler.work_tile_info_from_clc_response`。tile 配置 `cur_tile_coord` 取 `(m_idx + cta_idx_in_cluster, 0, (bid, hid))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1584)

<a id="rule-a91c357bf50b6"></a> `Sm100FmhaClcDynamicTileSchedulerParams.__init__`。几何形状 `self.problem_shape_ntile_mnl` 取 `(problem_shape_mbh[0], 1, problem_shape_mbh[1] * problem_shape_mbh[2])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1429)

<a id="rule-1e7466ffb0a76"></a> `Sm100FmhaStaticTileScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1232)

<a id="rule-ba5b9025ee62b"></a> `Sm100FmhaStaticTileScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1344)

<a id="rule-86a91546fa85a"></a> `Sm100FmhaStaticTileScheduler.get_current_work`。tile 配置 `cur_tile_coord` 取 `(blk_coord[0], 0, (blk_coord[1], blk_coord[2]))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1318)

<a id="rule-8c4e017118627"></a> `Sm100FusedMask.get_trip_start`。分支 `cutlass.const_expr(mask_type is Sm100MaskEnum.WINDOW_MASK or mask_type is Sm100MaskEnum.WINDOW_MASK_INFERENCE)；cutlass.const_expr(window_size_left is not None)`。块配置 `tmp_blocks_k` 取 `idx_k // tile_shape[1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1208)

<a id="rule-06e72f79b1111"></a> `Sm100FusedMask.get_trip_start`。分支 `cutlass.const_expr(mask_type is Sm100MaskEnum.WINDOW_MASK_BWD or mask_type is Sm100MaskEnum.WINDOW_MASK_BWD_INFERENCE)；cutlass.const_expr(window_size_right is not None)`。块配置 `tmp_blocks_q` 取 `idx_q // tile_shape[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L1217)

<a id="rule-a427b61e57c3e"></a> `Softmax._set_cluster_n`。cluster 配置 `max_cluster` 取 `8 if arch.major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L51)

<a id="rule-ace7f3e688ffa"></a> `Softmax._set_cluster_n`。分支 `arch < Arch.sm_90`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L48)

<a id="rule-6d24cf909ea9c"></a> `Softmax.finalize`。缩放项 `row_scale[r]` 取 `cute.arch.rcp_approx(row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0) * final_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L217)

<a id="rule-2ce38df7b12c1"></a> `Softmax.finalize`。缩放项 `row_scale[r]` 取 `cute.arch.rcp_approx(row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0) * final_scale`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L143)

<a id="rule-53e7cf5595215"></a> `Softmax.finalize`。缩放项 `row_scale[r]` 取 `cute.arch.rcp_approx(row_sum[r] if not acc_O_mn_row_is_zero_or_nan else 1.0) * final_scale`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L153)

<a id="rule-81507f5dd6cc6"></a> `Softmax.kernel`。cluster 配置 `cluster_y` 取 `const_expr(0) if const_expr(self.cluster_n == 1) else cute.arch.block_idx()[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L100)

<a id="rule-4efb847c3f521"></a> `Softmax.kernel`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L130)

<a id="rule-cb81f9a4e06d3"></a> `Softmax.kernel`。几何形状 `shape` 取 `(cute.size(mX, mode=[0]), self.N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L102)

<a id="rule-5b92c0dddc326"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L168)

<a id="rule-fb2641ac77089"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L94)

<a id="rule-7b0f5907cf7ab"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L100)

<a id="rule-7162e86b3ed27"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_scale[r]` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L173)

<a id="rule-1f713a26d8c01"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_scale[r]` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L99)

<a id="rule-079ff229a115a"></a> `Softmax.online_softmax`。分支 `cutlass.const_expr(is_first)`。缩放项 `row_scale[r]` 取 `1.0`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L105)

<a id="rule-f371af3a064c7"></a> `Softmax.online_softmax`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L175)

<a id="rule-959085969f6d4"></a> `Softmax.online_softmax`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L101)

<a id="rule-b5d861b771910"></a> `Softmax.online_softmax`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `row_max_cur_scaled` 取 `row_max_cur * scale_log2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/softmax.py#L107)

<a id="rule-f42b87f2a67fc"></a> `SoftmaxBackward._set_cluster_n`。cluster 配置 `max_cluster` 取 `8 if arch.major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L235)

<a id="rule-c769098df2c13"></a> `SoftmaxBackward._set_cluster_n`。分支 `arch < Arch.sm_90`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L232)

<a id="rule-92a18f1037a3a"></a> `SoftmaxBackward.kernel`。cluster 配置 `cluster_y` 取 `const_expr(0) if const_expr(self.cluster_n == 1) else cute.arch.block_idx()[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L287)

<a id="rule-593bec6d5f315"></a> `SoftmaxBackward.kernel`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L323)

<a id="rule-0c03d6649d83c"></a> `SoftmaxBackward.kernel`。几何形状 `shape` 取 `(cute.size(mdY, mode=[0]), self.N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L290)

<a id="rule-fb5ac11ae71ff"></a> `SoftmaxRole.__init__`。tile 配置 `self.epi_tile` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L94)

<a id="rule-35044b156bb5d"></a> `SoftmaxRole.__init__`。坐标布局 `self.o_layout` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L93)

<a id="rule-e474da66ddfd1"></a> `SoftmaxRole.run`。tile 配置 `tilePlikeFP32` 取 `self.qk_mma_tiler[1] // 32 * self.o_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L494)

<a id="rule-2d4ddfbed2a15"></a> `SoftmaxRole.run`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * (len(self.softmax0_warp_ids) if stage == 0 else len(self.softmax1_warp_ids)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L482)

<a id="rule-04dbb07a43772"></a> `SoftmaxRole.run`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * (len(self.softmax0_warp_ids) if stage == 0 else len(self.softmax1_warp_ids)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L511)

<a id="rule-7f01a1aea4f3a"></a> `SoftmaxRole.softmax_epilog`。tile 配置 `epi_subtile` 取 `(self.epi_tile[0], corr_tile_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L406)

<a id="rule-460b0507565e3"></a> `SoftmaxRole.softmax_epilog`。warp 数 `num_warps` 取 `len(self.softmax0_warp_ids) if stage == 0 else len(self.softmax1_warp_ids)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L401)

<a id="rule-c200212c8a13f"></a> `SoftmaxRole.softmax_epilog`。几何形状 `pv_tiled_mma_shape` 取 `(self.pv_mma_tiler[0], self.pv_mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L386)

<a id="rule-0d42d81cb3125"></a> `SoftmaxRole.softmax_epilog`。尺寸 `corr_tile_size` 取 `32 * 8 // self.o_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L390)

<a id="rule-a5bda64582ddb"></a> `SoftmaxRole.softmax_epilog`。线程布局 `thread_idx` 取 `tidx % (self.threads_per_warp * num_warps)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L404)

<a id="rule-ff8aae0ed74c5"></a> `SoftmaxRole.step`。tile 配置 `frg_tile` 取 `cute.size(tTMEM_LOADrS) // frg_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L208)

<a id="rule-df25b962fc2eb"></a> `SoftmaxRole.step`。tile 配置 `kv_tile_idx` 取 `cS[0][1] // self.qk_mma_tiler[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L146)

<a id="rule-b9004025c2d58"></a> `SoftmaxRole.step`。tile 配置 `tilePlikeFP32` 取 `self.qk_mma_tiler[1] // Float32.width * self.o_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L180)

<a id="rule-4762decfa0c5c"></a> `SoftmaxRole.step`。分支 `cutlass.const_expr(not self.has_logits_transform)`。tile 配置 `frg_tile_r` 取 `cute.size(tTMEM_LOADrS) // reduction_unroll`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L324)

<a id="rule-467747c96519e"></a> `SoftmaxRole.step`。分支 `cutlass.const_expr(not self.has_logits_transform)`。缩放项 `acc_scale_` 取 `scale * (old_row_max - row_max_safe)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L311)

<a id="rule-66161429a8f7c"></a> `SoftmaxRole.step`。分支 `cutlass.const_expr(not self.has_logits_transform)`。缩放项 `acc_scale` 取 `cute.arch.exp2(acc_scale_) * 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L313)

<a id="rule-19cd3bd886ed2"></a> `SoftmaxSm100.apply_exp2_convert`。tile 配置 `frg_tile` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L357)

<a id="rule-214a5a71b1e96"></a> `SoftmaxSm100.apply_exp2_convert`。tile 配置 `frg_tile` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L247)

<a id="rule-16fac76fc7a70"></a> `SoftmaxSm100.scale_apply_exp2_convert`。tile 配置 `frg_tile` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L416)

<a id="rule-bfe3fec60b3c9"></a> `SoftmaxSm100.scale_apply_exp2_convert`。tile 配置 `frg_tile` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L306)

<a id="rule-1676b6c001cf2"></a> `SoftmaxSm100.scale_apply_exp2_convert`。缩放项 `minus_row_max_scaled` 取 `-row_max * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L399)

<a id="rule-6c9c528d26af7"></a> `SoftmaxSm100.scale_apply_exp2_convert`。缩放项 `minus_row_max_scaled` 取 `-row_max * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L289)

<a id="rule-160caa821dacb"></a> `SoftmaxSm100.scale_subtract_rowmax`。缩放项 `row_max_scaled` 取 `row_max * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L337)

<a id="rule-ff9696fffe559"></a> `SoftmaxSm100.scale_subtract_rowmax`。缩放项 `row_max_scaled` 取 `row_max * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L229)

<a id="rule-c50d0a29df9ce"></a> `SoftmaxSm100.update_row_max`。分支 `cutlass.const_expr(is_first)`。缩放项 `acc_scale` 取 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L306)

<a id="rule-e210c7afcb493"></a> `SoftmaxSm100.update_row_max`。分支 `cutlass.const_expr(is_first)`。缩放项 `acc_scale` 取 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L198)

<a id="rule-a38ae71f598ed"></a> `SoftmaxSm100.update_row_max`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `acc_scale_` 取 `(row_max_old - row_max_safe) * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L311)

<a id="rule-c021b4b8a9981"></a> `SoftmaxSm100.update_row_max`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `acc_scale_` 取 `(row_max_old - row_max_safe) * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L203)

<a id="rule-6dca3408e5cf0"></a> `SoftmaxSm100.update_row_max`。分支 `非（cutlass.const_expr(is_first)）；cutlass.const_expr(self.rescale_threshold > 0.0)；acc_scale_ >= -self.rescale_threshold`。缩放项 `acc_scale` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L317)

<a id="rule-d668c01caff2c"></a> `SoftmaxSm100.update_row_max`。分支 `非（cutlass.const_expr(is_first)）；cutlass.const_expr(self.rescale_threshold > 0.0)；acc_scale_ >= -self.rescale_threshold`。缩放项 `acc_scale` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/softmax.py#L209)

<a id="rule-cce04cc6a2ffa"></a> `SoftmaxSm100.update_row_max_from_local`。分支 `cutlass.const_expr(is_first)`。缩放项 `acc_scale` 取 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L287)

<a id="rule-13a87ed59349f"></a> `SoftmaxSm100.update_row_max_from_local`。分支 `非（cutlass.const_expr(is_first)）`。缩放项 `acc_scale_` 取 `(row_max_old - row_max_safe) * self.scale_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L291)

<a id="rule-453d5400646b8"></a> `SoftmaxSm100.update_row_max_from_local`。分支 `非（cutlass.const_expr(is_first)）；cutlass.const_expr(self.rescale_threshold > 0.0)；acc_scale_ >= -self.rescale_threshold`。缩放项 `acc_scale` 取 `1.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L297)

<a id="rule-5c2d7719ddfbb"></a> `StaticPersistentTileScheduler.Params.create`。cluster 配置 `total_blocks_cluster` 取 `num_block_cluster * args.num_head * args.num_batch`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L300)

<a id="rule-935d76e11bee8"></a> `StaticPersistentTileScheduler.Params.create`。cluster 配置 `total_blocks_cluster` 取 `num_block_cluster * args.num_head * args.num_batch`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/tile_scheduler.py#L174)

<a id="rule-370097432dd95"></a> `TailDirectStorePlan.build`。几何形状 `gmem_shape` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L264)

<a id="rule-13fe6be6f3863"></a> `TailDirectStorePlan.build`。几何形状 `run_shape` 取 `1 << width`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L275)

<a id="rule-4ff76b94859a7"></a> `TailDirectStorePlan.build`。几何形状 `thr_shape` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L266)

<a id="rule-98e705864bbc5"></a> `TailDirectStorePlan.build`。几何形状 `val_shape` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L268)

<a id="rule-13ec61ca23eae"></a> `TailDirectStorePlan.build`。步幅 `gmem_stride` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L265)

<a id="rule-18bc39fdeca16"></a> `TailDirectStorePlan.build`。步幅 `run_stride` 取 `1 << order_offset`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L276)

<a id="rule-a697f859f2a74"></a> `TailDirectStorePlan.build`。步幅 `thr_stride` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L267)

<a id="rule-e9550b766f147"></a> `TailDirectStorePlan.build`。步幅 `val_stride` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L269)

<a id="rule-1d4589c936b0a"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_2d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L191)

<a id="rule-13402865a00f3"></a> `TestAddRMSNormFP4QuantCuteDSL.test_add_rmsnorm_fp4quant_3d`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L245)

<a id="rule-821bf4d55e6ff"></a> `TestAddRMSNormFP4QuantCuteDSL.test_large_batch`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L308)

<a id="rule-0c624bbfb1104"></a> `TestAddRMSNormFP4QuantMXFP4.test_mxfp4_basic`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L359)

<a id="rule-13b5ec8b48025"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_add_rmsnorm_fp4_quant_cute_dsl.py#L1086)

<a id="rule-6cf13f0c9186f"></a> `TestAutoAllocation.test_auto_allocation_2d_nvfp4`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/norm/test_rmsnorm_fp4_quant_cute_dsl.py#L1110)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
