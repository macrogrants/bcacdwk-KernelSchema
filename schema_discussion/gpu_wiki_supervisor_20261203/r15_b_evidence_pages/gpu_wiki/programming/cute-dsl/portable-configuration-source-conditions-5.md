# PORTABLE · 内核配置如何取值（5）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-a3b4113e06ef2"></a> `FlashAttentionForwardCombine._setup_attributes`。块配置 `k_block_gmem` 取 `128 if self.k_block_size % 128 == 0 else 64 if self.k_block_size % 64 == 0 else 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L90)

<a id="rule-62287bcc0ac10"></a> `FlashAttentionForwardCombine._setup_attributes`。块配置 `m_block_smem` 取 `128 if self.tile_m % 128 == 0 else 64 if self.tile_m % 64 == 0 else 32 if self.tile_m % 32 == 0 else 16 if self.tile_m % 16 == 0 else 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L125)

<a id="rule-e55b8cd5e734c"></a> `FlashAttentionForwardCombine._setup_attributes`。线程数 `gmem_threads_per_row` 取 `k_block_gmem // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L93)

<a id="rule-f62941bf56960"></a> `FlashAttentionForwardCombine._setup_attributes`。线程数 `self.smem_threads_per_col_lse` 取 `self.num_threads // m_block_smem`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L157)

<a id="rule-ccdbd4f82154d"></a> `FlashAttentionForwardSm80.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L658)

<a id="rule-fc350a5f2140d"></a> `FlashAttentionForwardSm80.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L665)

<a id="rule-7c043f038053d"></a> `FlashAttentionForwardSm80.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L657)

<a id="rule-739ed233f0ba7"></a> `FlashAttentionForwardSm80.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L664)

<a id="rule-9212a8003030b"></a> `FlashAttentionForwardSm80.__call__`。分支 `const_expr(mLSE is not None)`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L668)

<a id="rule-caffe3c7d0c7e"></a> `FlashAttentionForwardSm80.__call__`。分支 `const_expr(mLSE is not None)`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L675)

<a id="rule-2cc4937623567"></a> `FlashAttentionForwardSm80._get_smem_layout_atom`。坐标布局 `sP_layout_atom` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L578)

<a id="rule-2d3beb3b172f4"></a> `FlashAttentionForwardSm80._get_smem_layout_atom`。坐标布局 `sP_layout_atom` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L585)

<a id="rule-810bcca02e639"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkK_shape` 取 `(self.tile_n, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L808)

<a id="rule-235cef1eb0749"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkK_shape` 取 `(self.tile_n, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L815)

<a id="rule-330d0a6673aa2"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkQ_shape` 取 `(self.tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L807)

<a id="rule-927123f0a7bbe"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkQ_shape` 取 `(self.tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L814)

<a id="rule-01e9e43b7b3c2"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkV_shape` 取 `(self.tile_n, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L809)

<a id="rule-699d3e4f9417f"></a> `FlashAttentionForwardSm80.kernel`。几何形状 `blkV_shape` 取 `(self.tile_n, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L816)

<a id="rule-ce7e09f4da470"></a> `FlashAttentionForwardSm80.kernel`。分支 `const_expr(self.is_causal or self.is_local)`。块配置 `n_block` 取 `n_block_max - 2 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L1031)

<a id="rule-a2f75b80f223e"></a> `FlashAttentionForwardSm80.kernel`。分支 `const_expr(self.is_causal or self.is_local)`。块配置 `n_block` 取 `n_block_max - 2 - n_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1038)

<a id="rule-4a290a3b5c1cc"></a> `FlashAttnFunc.forward`。块配置 `block_sparse_tensors` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L1585)

<a id="rule-ffee06706d8b2"></a> `FlashAttnFunc.forward`。块配置 `block_sparse_tensors` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/interface.py#L1605)

<a id="rule-e047b60c40379"></a> `FmhaStaticTileScheduler.__init__`。块配置 `self._is_first_block` 取 `True`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L77)

<a id="rule-671ce748bc30f"></a> `FmhaStaticTileScheduler.advance_to_next_work`。块配置 `self._is_first_block` 取 `False`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L141)

<a id="rule-c237db6063a75"></a> `FmhaStaticTileScheduler.get_current_work`。tile 配置 `cur_tile_coord` 取 `(blk_coord[0], 0, (blk_coord[1], blk_coord[2]))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L127)

<a id="rule-edae4b9dee5c2"></a> `GemmBase.epilogue`。tile 配置 `num_prev_subtiles` 取 `tile_scheduler.num_tiles_executed * epi_tile_num`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L118)

<a id="rule-01b7d8d1ffe79"></a> `GemmBase.get_scheduler_arguments`。分支 `const_expr(varlen_args.mCuSeqlensM is None)`。几何形状 `problem_shape_ntile_mnl` 取 `(cute.ceil_div(cute.size(mA, mode=[0]), self.cta_tile_shape_mnk[0]), cute.ceil_div(cute.size(mB, mode=[0]), self.cta_tile_shape_mnk[1]), num_problems)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L311)

<a id="rule-a7f4eafdefb81"></a> `GemmBase.get_scheduler_arguments`。分支 `非（const_expr(varlen_args.mCuSeqlensM is None)）`。几何形状 `problem_shape_ntile_mnl` 取 `(None, cute.ceil_div(cute.size(mB, mode=[0]), self.cta_tile_shape_mnk[1]), varlen_args.mCuSeqlensM.shape[0] - 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L327)

<a id="rule-a0841cfda9017"></a> `GemmDGatedMixin.epi_visit_subtile`。分支 `const_expr(tDrColVec is not None)；非（const_expr(self.arch != 100)）`。缩放项 `tRS_rD_scaled_mn[m, n]` 取 `tRS_rD_mn[m, n] * scale`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L157)

<a id="rule-e810da7a51d8e"></a> `GemmGatedMixin.epi_to_underlying_arguments`。几何形状 `self.cta_tile_shape_aux_out_mn` 取 `(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1] // 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L236)

<a id="rule-f9993a6041ecb"></a> `GemmSymmetricMixin.epilogue`。tile 配置 `num_prev_subtiles` 取 `tile_scheduler.num_tiles_executed * epi_tile_num`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L98)

<a id="rule-23c89e08e0aab"></a> `GemmSymmetricMixin.epilogue`。tile 配置 `square_tile_m` 取 `tile_coord_mnkl[0] // self.cluster_shape_mnk[0]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L102)

<a id="rule-0145584bd972e"></a> `GemmSymmetricMixin.epilogue`。tile 配置 `square_tile_n` 取 `tile_coord_mnkl[1] // self.cluster_shape_mnk[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L103)

<a id="rule-a89ccd155f100"></a> `GemmTmaBase._make_gmem_tiled_copy_A`。几何形状 `shape_dim_1` 取 `cute.size(self.cta_tile_shape_mnk[2]) // copy_elems`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L546)

<a id="rule-84c83024d6b75"></a> `GemmTmaBase._make_gmem_tiled_copy_A`。坐标布局 `value_layout` 取 `cute.make_layout((1, copy_elems)) if major_mode == LayoutEnum.ROW_MAJOR else cute.make_layout((copy_elems, 1))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L561)

<a id="rule-f53a9edca3979"></a> `GemmTmaBase._make_gmem_tiled_copy_A`。分支 `major_mode != LayoutEnum.ROW_MAJOR`。几何形状 `shape_dim_0` 取 `cute.size(self.cta_tile_shape_mnk[0]) // copy_elems`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L554)

<a id="rule-e8c6dea7a71ce"></a> `GemmTmaBase.make_epi_store_pipeline`。线程数 `num_epi_threads` 取 `self.num_epi_warps * cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L692)

<a id="rule-34edd04ca2e8f"></a> `GroupedQueryAttentionDecode.__call__`。cluster 配置 `cluster_x` 取 `kv_splits if self.do_atomic_red else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L442)

<a id="rule-4db37bb7885e1"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `blk_tile_n` 取 `blk_tile_h * blk_tile_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L258)

<a id="rule-ccda24ebf2bc2"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `blk_tile_shpd` 取 `(blk_tile_s, blk_tile_h, blk_tile_p, blk_tile_d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L251)

<a id="rule-7837579ccb9fd"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `min_mma_tile_n` 取 `16 if mma_dtype.width == 8 else 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L257)

<a id="rule-0c611e339b1d1"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `mma_tile_k` 取 `128 * 8 // mma_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L255)

<a id="rule-994a8c76d9ba1"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `mma_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L254)

<a id="rule-67d960643bdf4"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `mma_tile_mnk` 取 `(mma_tile_m, mma_tile_n, mma_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L260)

<a id="rule-b113da3319f8d"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `tiles_sm` 取 `blk_tile_s // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L263)

<a id="rule-830bd9c977c08"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `tma_tile_mnk` 取 `(mma_tile_m, tma_tile_n, mma_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L382)

<a id="rule-80821ed24fe2d"></a> `GroupedQueryAttentionDecode.__call__`。tile 配置 `tma_tile_n` 取 `(blk_tile_h, mma_tile_n // blk_tile_h)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L381)

<a id="rule-6419d1b4b9369"></a> `GroupedQueryAttentionDecode.__call__`。对齐要求 `alignment_bits` 取 `1024 - smem_alloc_bits % 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L331)

<a id="rule-d2b6c61f1b1cc"></a> `GroupedQueryAttentionDecode.__call__`。流水级数 `kv_stages` 取 `remaining_bits // mk_stage_bits`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L335)

<a id="rule-148fcc6cffbc9"></a> `GroupedQueryAttentionDecode.__call__`。流水级数 `max_s_stages` 取 `(tmem_capacity_cols - tmem_alloc_cols) // tmem_s_stage_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L303)

<a id="rule-e81e2a07ef23e"></a> `GroupedQueryAttentionDecode.__call__`。缩放项 `scale_s_log2_e` 取 `scale_s * log2_e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L435)

<a id="rule-9f87860d12043"></a> `GroupedQueryAttentionDecode.__init__`。线程数 `self.threads_per_cta` 取 `4 * warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L88)

<a id="rule-077d18ad2ada1"></a> `GroupedQueryAttentionDecode.decode`。tile 配置 `blk_tile_hp` 取 `(blk_tile_h, blk_tile_p)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L551)

<a id="rule-3bd6532b8394c"></a> `GroupedQueryAttentionDecode.decode`。tile 配置 `blk_tile_n` 取 `blk_tile_h * blk_tile_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L552)

<a id="rule-341b27008e867"></a> `GroupedQueryAttentionDecode.decode`。tile 配置 `blk_tile_nm` 取 `(None, mma_tile_n, mma_tile_m * tiles_sm)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L779)

<a id="rule-a8b32a34137dc"></a> `GroupedQueryAttentionDecode.decode`。tile 配置 `tiles_sk` 取 `blk_tile_s // mma_tile_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L555)

<a id="rule-3d14f1eb048a8"></a> `GroupedQueryAttentionDecode.decode`。tile 配置 `tiles_sm` 取 `blk_tile_s // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L554)

<a id="rule-0acd8b1f8686c"></a> `GroupedQueryAttentionDecode.decode`。warp 配置 `init_warp` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L613)

<a id="rule-d75679e33d0e8"></a> `GroupedQueryAttentionDecode.decode`。warp 配置 `mma_kq_warp_id` 取 `warpgroup_id * warpgroup_warps + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L571)

<a id="rule-a7ade3419bb70"></a> `GroupedQueryAttentionDecode.decode`。warp 配置 `mma_vp_warp_id` 取 `warpgroup_id * warpgroup_warps + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L572)

<a id="rule-acdcc1ec9f144"></a> `GroupedQueryAttentionDecode.decode`。warp 配置 `tma_kv_warp_id` 取 `warpgroup_id * warpgroup_warps + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L573)

<a id="rule-044d365b289f8"></a> `GroupedQueryAttentionDecode.decode`。warp 配置 `tma_qo_warp_id` 取 `warpgroup_id * warpgroup_warps + 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L574)

<a id="rule-13860886de4a9"></a> `GroupedQueryAttentionDecode.decode`。参与组或分组 `softmax_warpgroups` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L578)

<a id="rule-ada01780781eb"></a> `GroupedQueryAttentionDecode.decode`。参与组或分组 `warpgroup_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L570)

<a id="rule-9e0bbeefc762f"></a> `GroupedQueryAttentionDecode.decode`。参与组或分组 `warpgroup_tidx` 取 `tidx % warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L611)

<a id="rule-1269bbd283917"></a> `GroupedQueryAttentionDecode.decode`。参与组或分组 `warpgroup_widx` 取 `warp_idx % warpgroup_warps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L612)

<a id="rule-eb7e2dddcf867"></a> `GroupedQueryAttentionDecode.decode`。寄存器数 `mma_tma_regs` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L592)

<a id="rule-ce13407bce7e0"></a> `GroupedQueryAttentionDecode.decode`。线程布局 `max_hw_regs_per_wg_thread` 取 `64 * 1024 // warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L591)

<a id="rule-f0045eceadf73"></a> `GroupedQueryAttentionDecode.decode`。线程布局 `max_sw_regs_per_wg_thread` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L590)

<a id="rule-09babaca36c7b"></a> `GroupedQueryAttentionDecode.decode`。分支 `非（exit_early）；warp_idx == tma_kv_warp_id`。tile 配置 `prefetch_tiles` 取 `prefetch_iters * kv_splits`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L941)

<a id="rule-5c020e0d77881"></a> `GroupedQueryAttentionDecode.gemm_view_bsh`。几何形状 `mT_shape` 取 `((h_g, s_q), (h_k, b))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L180)

<a id="rule-22b4b68fd9219"></a> `GroupedQueryAttentionDecode.gemm_view_bsh`。步幅 `mT_stride` 取 `((stride_h, stride_s), (stride_h * h_g, stride_b))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L181)

<a id="rule-f29942bd04fc9"></a> `GroupedQueryAttentionDecode.gqa_pack`。几何形状 `gqa_shape` 取 `(b_partial, (h_g, s_q), h_k, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L159)

<a id="rule-e59254198bac6"></a> `GroupedQueryAttentionDecode.gqa_pack`。步幅 `gqa_stride` 取 `(stride_b, (stride_h, stride_s), stride_h * h_g, stride_d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L160)

<a id="rule-54308936a4bfa"></a> `GroupedQueryAttentionDecode.reduction_cluster`。线程数 `dsmem_store_threads` 取 `colmax_bits // copy_vec_bits`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1707)

<a id="rule-781899b38373e"></a> `GroupedQueryAttentionDecode.reduction_epilogue`。tile 配置 `blk_tile_n` 取 `blk_tile_h * blk_tile_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1662)

<a id="rule-125161937f9bb"></a> `GroupedQueryAttentionDecodePaged.__call__`。cluster 配置 `cluster_x` 取 `kv_splits if self.do_atomic_red else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L432)

<a id="rule-abc37bbcdd54c"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `blk_tile_n` 取 `blk_tile_h * blk_tile_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L213)

<a id="rule-970e23d6285b1"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `blk_tile_shpd` 取 `(blk_tile_s, blk_tile_h, blk_tile_p, blk_tile_d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L206)

<a id="rule-0cdbe99a57dd1"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `min_mma_tile_n` 取 `16 if mma_dtype.width == 8 else 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L212)

<a id="rule-45770fdb74618"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `mma_tile_k` 取 `128 * 8 // mma_dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L210)

<a id="rule-4080d56b83478"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `mma_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L209)

<a id="rule-259ba249fe9a9"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `mma_tile_mnk` 取 `(mma_tile_m, mma_tile_n, mma_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L215)

<a id="rule-09ea3a7725d5a"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `tiles_sm` 取 `blk_tile_s // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L218)

<a id="rule-c9e6b4b12007b"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `tma_tile_mnk` 取 `(mma_tile_m, tma_tile_n, mma_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L372)

<a id="rule-003e0e18ed1fc"></a> `GroupedQueryAttentionDecodePaged.__call__`。tile 配置 `tma_tile_n` 取 `(blk_tile_h, mma_tile_n // blk_tile_h)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L371)

<a id="rule-ee3699c48fbb6"></a> `GroupedQueryAttentionDecodePaged.__call__`。对齐要求 `alignment_bits` 取 `1024 - smem_alloc_bits % 1024`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L297)

<a id="rule-8b25a5a9e1ba2"></a> `GroupedQueryAttentionDecodePaged.__call__`。流水级数 `kv_stages` 取 `remaining_bits // mk_stage_bits`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L301)

<a id="rule-17bbd4488e670"></a> `GroupedQueryAttentionDecodePaged.__call__`。流水级数 `max_s_stages` 取 `(tmem_capacity_cols - tmem_alloc_cols) // tmem_s_stage_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L261)

<a id="rule-2f574880c7a46"></a> `GroupedQueryAttentionDecodePaged.__call__`。缩放项 `log2_threshold_scale_factor` 取 `Float32(cute.math.log2(threshold_scale_factor)) if enable_blasst else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L423)

<a id="rule-2bccbe6fdb90b"></a> `GroupedQueryAttentionDecodePaged.__call__`。缩放项 `scale_s_log2_e` 取 `scale_s * log2_e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L417)

<a id="rule-3f587b9503b42"></a> `GroupedQueryAttentionDecodePaged.__init__`。线程数 `self.threads_per_cta` 取 `(2 + softmax_warpgroups) * warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L107)

<a id="rule-c84902beddba7"></a> `GroupedQueryAttentionDecodePaged.decode`。tile 配置 `blk_tile_hp` 取 `(blk_tile_h, blk_tile_p)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L555)

<a id="rule-6a73b09dcf4e3"></a> `GroupedQueryAttentionDecodePaged.decode`。tile 配置 `blk_tile_n` 取 `blk_tile_h * blk_tile_p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L556)

<a id="rule-44ac44f497026"></a> `GroupedQueryAttentionDecodePaged.decode`。tile 配置 `blk_tile_nm` 取 `(None, mma_tile_n, mma_tile_m * tiles_sm)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L836)

<a id="rule-c3bd8efcf6696"></a> `GroupedQueryAttentionDecodePaged.decode`。tile 配置 `tiles_sk` 取 `blk_tile_s // mma_tile_k`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L559)

<a id="rule-49343c4587282"></a> `GroupedQueryAttentionDecodePaged.decode`。tile 配置 `tiles_sm` 取 `blk_tile_s // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L558)

<a id="rule-63c2a17189b59"></a> `GroupedQueryAttentionDecodePaged.decode`。warp 配置 `init_warp` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L626)

<a id="rule-24bed4c45cd0e"></a> `GroupedQueryAttentionDecodePaged.decode`。warp 配置 `mma_kq_warp_id` 取 `warpgroup_id * warpgroup_warps + 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L581)

<a id="rule-8ed23a0a946f7"></a> `GroupedQueryAttentionDecodePaged.decode`。warp 配置 `mma_vp_warp_id` 取 `warpgroup_id * warpgroup_warps + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L582)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
