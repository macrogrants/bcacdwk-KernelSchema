# PORTABLE · 内核配置如何取值（4）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4000f7d7e1b06"></a> `CrossEntropy.kernel`。cluster 配置 `cluster_y` 取 `const_expr(0) if const_expr(self.cluster_n == 1) else cute.arch.block_idx()[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L130)

<a id="rule-1ce1c6e99421f"></a> `CrossEntropy.kernel`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L157)

<a id="rule-73551f9f785dc"></a> `CrossEntropyBackward._get_tiled_copy`。tile 配置 `tiler_mn` 取 `(cols_per_block, vecsize * num_blocks_N * threads_per_row)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L413)

<a id="rule-f0c854d7d391f"></a> `CrossEntropyBackward._get_tiled_copy`。块配置 `cols_per_block` 取 `num_threads // threads_per_row`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L411)

<a id="rule-31a87e6385b5c"></a> `CrossEntropyBackward._get_tiled_copy`。线程数 `num_threads` 取 `128 if N <= 16384 else 256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L409)

<a id="rule-75caa59892ac2"></a> `CutezTraceSession.__post_init__`。块配置 `self.block_smem_bytes` 取 `self.block_available_bytes // self.blocks_per_sm`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L49)

<a id="rule-b6b63fb282ee8"></a> `CutezTraceSession.__post_init__`。块配置 `self.block_smem_bytes` 取 `self.block_smem_bytes // align * align`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L51)

<a id="rule-bd2d5e54a9a1f"></a> `CutezTraceSession.__post_init__`。块配置 `self.block_smem_words` 取 `self.block_smem_bytes // 8`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L54)

<a id="rule-38bb7a9418ab4"></a> `CutezTraceSession.__post_init__`。分支 `not self.enabled`。缓冲区 `self.buffer_tensor` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/session.py#L70)

<a id="rule-2c272d7f5efdc"></a> `DActLinearFunc.forward`。数据类型 `ctx.bias_dtype` 取 `bias.dtype if bias is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L305)

<a id="rule-7cbc51ff58327"></a> `EpiContext.__init__`。线程数 `self.num_epi_threads` 取 `gemm.num_epi_warps * cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L79)

<a id="rule-62b8e519b6ae2"></a> `EpilogueRole.run`。分支 `not continue_cond；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `curr_block_coord_o` 取 `(curr_block_coord[0], curr_block_coord[1], (curr_block_coord[2][0], 0))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L134)

<a id="rule-895a1c7faac3f"></a> `FFPAAttnBwdPreprocess._setup_attributes`。块配置 `gmem_k_block_size` 取 `128 if self.head_dim_v_padded % 128 == 0 else 64 if self.head_dim_v_padded % 64 == 0 else 32 if self.head_dim_v_padded % 32 == 0 else 16`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L106)

<a id="rule-e7081ed6e13b4"></a> `FFPAAttnBwdPreprocess._setup_attributes`。线程数 `threads_per_row` 取 `gmem_k_block_size // num_copy_elems`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L113)

<a id="rule-fd74606b953c2"></a> `FFPAAttnBwdPreprocess.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blk_shape` 取 `(self.tile_m, self.head_dim_v_padded)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L277)

<a id="rule-12233ecc7aee5"></a> `FFPAAttnBwdPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mdQaccum is not None)`。几何形状 `blkdQaccum_shape` 取 `(self.tile_m * self.head_dim_padded,)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L349)

<a id="rule-36244f52420c4"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `const_expr(self.arch // 10 in [8, 12])`。warp 数 `num_mma_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L93)

<a id="rule-c08d44fac3ecf"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `const_expr(self.arch // 10 in [8, 12])`。warp 数 `num_mma_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L93)

<a id="rule-e86b30684fb5f"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。MMA 组织 `num_wg_mma` 取 `self.num_threads // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L105)

<a id="rule-67db83e630234"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。MMA 组织 `num_wg_mma` 取 `self.num_threads // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L105)

<a id="rule-2afb559472abf"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.tile_hdim // atom_layout_dQ[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L107)

<a id="rule-2a95d6ea3f249"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.tile_hdim // atom_layout_dQ[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L107)

<a id="rule-e5c6f0a55c062"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, num_wg_mma // self.AtomLayoutMdQ)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L106)

<a id="rule-d4ba3dbef998b"></a> `FlashAttentionBackwardPostprocess._get_tiled_mma`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, num_wg_mma // self.AtomLayoutMdQ)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L106)

<a id="rule-0552fa647be37"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。线程数 `threads_per_row` 取 `math.gcd(128, self.tile_hdim) // num_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L180)

<a id="rule-13e4988d3a513"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。线程数 `threads_per_row` 取 `math.gcd(128, self.tile_hdim) // num_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L180)

<a id="rule-e1b69c75151bf"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。MMA 组织 `num_wg_mma` 取 `self.num_threads // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L159)

<a id="rule-31ec54faa2273"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。MMA 组织 `num_wg_mma` 取 `self.num_threads // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L159)

<a id="rule-c2dfdcdef220f"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。线程数 `num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L158)

<a id="rule-720098a3240f9"></a> `FlashAttentionBackwardPostprocess._setup_attributes`。分支 `非（const_expr(self.arch // 10 in [8, 12])）；const_expr(self.arch // 10 == 9)`。线程数 `num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L158)

<a id="rule-d32b25a019309"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)`。参与组或分组 `stage_groups` 取 `num_stages // row_groups`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L418)

<a id="rule-f4c9847b827f0"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)`。线程数 `threads_per_row_group` 取 `num_reduce_threads // row_groups`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L419)

<a id="rule-2893a8417695a"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)`。参与组或分组 `stage_groups` 取 `num_stages // row_groups`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L418)

<a id="rule-6baff7790eabd"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)`。线程数 `threads_per_row_group` 取 `num_reduce_threads // row_groups`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L419)

<a id="rule-97d5db88be874"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)）`。tile 配置 `tiled_copy_t2r` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L506)

<a id="rule-a50914cc07ba8"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 == 10 and self.use_2cta_instrs)）`。几何形状 `tile_shape` 取 `(self.tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_postprocess.py#L504)

<a id="rule-de00c9102f8ab"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)）`。tile 配置 `tiled_copy_t2r` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L506)

<a id="rule-4f4c197183167"></a> `FlashAttentionBackwardPostprocess.kernel`。分支 `work_tile.is_valid_tile；非（const_expr(self.arch // 10 in [10, 11] and self.use_2cta_instrs)）`。几何形状 `tile_shape` 取 `(self.tile_m, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L504)

<a id="rule-b2014eafdf938"></a> `FlashAttentionBackwardPreprocess.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L189)

<a id="rule-10d834fe86a74"></a> `FlashAttentionBackwardPreprocess.__call__`。坐标布局 `rowmax_layout_transpose` 取 `[1, 2, 3, 0] if const_expr(mCuSeqlensQ is None) else [0, 1, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L210)

<a id="rule-087d859d0993d"></a> `FlashAttentionBackwardPreprocess.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L262)

<a id="rule-8960e6818e399"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。块配置 `gmem_k_block_size` 取 `128 if self.head_dim_v_padded % 128 == 0 else 64 if self.head_dim_v_padded % 64 == 0 else 32 if self.head_dim_v_padded % 32 == 0 else 16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L112)

<a id="rule-ca9d5991bb108"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。块配置 `gmem_k_block_size` 取 `128 if self.head_dim_v_padded % 128 == 0 else 64 if self.head_dim_v_padded % 64 == 0 else 32 if self.head_dim_v_padded % 32 == 0 else 16`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L101)

<a id="rule-442fea8a1f3b4"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。线程数 `threads_per_row` 取 `gmem_k_block_size // num_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L122)

<a id="rule-11c3efecaaba6"></a> `FlashAttentionBackwardPreprocess._setup_attributes`。线程数 `threads_per_row` 取 `gmem_k_block_size // num_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L111)

<a id="rule-f0f4766283838"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blk_shape` 取 `(self.tile_m, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L355)

<a id="rule-6ee7e4e1d3ae4"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blk_shape` 取 `(self.tile_m, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L269)

<a id="rule-fd86b238d3caa"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mRowMax is not None)；const_expr(self.tile_m == self.num_threads) or tidx < self.tile_m`。缩放项 `scale` 取 `0.0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L461)

<a id="rule-ae6ad0d347642"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mRowMax is not None)；const_expr(self.tile_m == self.num_threads) or tidx < self.tile_m；row_max != -Float32.inf and lse != -Float32.inf`。缩放项 `scale` 取 `softmax_scale_log2 * row_max - lse_log2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L463)

<a id="rule-8f34c014a38b0"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mdQaccum is not None)`。几何形状 `blkdQaccum_shape` 取 `(self.tile_m * self.head_dim_padded,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L425)

<a id="rule-2989281e0d4f3"></a> `FlashAttentionBackwardPreprocess.kernel`。分支 `work_tile.is_valid_tile；const_expr(mdQaccum is not None)`。几何形状 `blkdQaccum_shape` 取 `(self.tile_m * self.head_dim_padded,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_preprocess.py#L335)

<a id="rule-59743c5cc877c"></a> `FlashAttentionBackwardSm80.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * math.log2(math.e)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L433)

<a id="rule-002bde7771157"></a> `FlashAttentionBackwardSm80.__init__`。warp 数 `num_mma_warps` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L89)

<a id="rule-93856b379f6ca"></a> `FlashAttentionBackwardSm80.__init__`。warp 数 `num_mma_warps` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L94)

<a id="rule-54306c72d23af"></a> `FlashAttentionBackwardSm80._get_tiled_mma`。warp 数 `num_mma_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L301)

<a id="rule-db6d98ad1b9ed"></a> `FlashAttentionBackwardSm80._get_tiled_mma`。warp 数 `num_mma_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L308)

<a id="rule-1ae666b9c086a"></a> `FlashAttentionBackwardSm80._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L241)

<a id="rule-bc85e997ff681"></a> `FlashAttentionBackwardSm80._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L248)

<a id="rule-7007b3a9b5282"></a> `FlashAttentionBackwardSm80._setup_attributes`。几何形状 `tVdO_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L250)

<a id="rule-2a6e10eb38a11"></a> `FlashAttentionBackwardSm80._setup_attributes`。几何形状 `tVdO_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L257)

<a id="rule-0ced60b4a9412"></a> `FlashAttentionBackwardSm80._setup_attributes`。坐标布局 `self.sLSEMma_layout` 取 `sLSEMma_layout if not self.SdP_swapAB else sLSEMma_layout_transposed`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L222)

<a id="rule-89113eb29b3c8"></a> `FlashAttentionBackwardSm80._setup_attributes`。坐标布局 `self.sLSEMma_layout` 取 `sLSEMma_layout if not self.SdP_swapAB else sLSEMma_layout_transposed`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L229)

<a id="rule-e735fde6e76a5"></a> `FlashAttentionBackwardSm80.compute_one_m_block.load_Q_next`。块配置 `m_block_next` 取 `m_block + (self.num_stages_Q - 1 if cutlass.const_expr(self.num_stages_Q > 1) else 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L868)

<a id="rule-2fd7e5b49efb7"></a> `FlashAttentionBackwardSm80.compute_one_m_block.load_Q_next`。块配置 `m_block_next` 取 `m_block + (self.num_stages_Q - 1 if cutlass.const_expr(self.num_stages_Q > 1) else 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L880)

<a id="rule-e76ec642e35f4"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `cutlass.const_expr(self.qhead_per_kvhead == 1)`。几何形状 `blkdK_shape` 取 `(self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L1060)

<a id="rule-f29b14e48c4b3"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `cutlass.const_expr(self.qhead_per_kvhead == 1)`。几何形状 `blkdK_shape` 取 `(self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1102)

<a id="rule-5dab70c5c6eb5"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `cutlass.const_expr(self.qhead_per_kvhead == 1)`。几何形状 `blkdV_shape` 取 `(self.n_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L1061)

<a id="rule-d172188c7a035"></a> `FlashAttentionBackwardSm80.epilogue`。分支 `cutlass.const_expr(self.qhead_per_kvhead == 1)`。几何形状 `blkdV_shape` 取 `(self.n_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1103)

<a id="rule-fc690c2e7c0e9"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkK_shape` 取 `(self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L548)

<a id="rule-8d63c61edad77"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkK_shape` 取 `(self.n_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L556)

<a id="rule-2c55b56630b22"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkQ_shape` 取 `(self.m_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L547)

<a id="rule-4fc7b2681f250"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkQ_shape` 取 `(self.m_block_size, self.head_dim_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L555)

<a id="rule-0094cf6c086e2"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkV_shape` 取 `(self.n_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L549)

<a id="rule-a53d2dea5c6bc"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkV_shape` 取 `(self.n_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L557)

<a id="rule-b30926b4f3b1b"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkdO_shape` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L550)

<a id="rule-67507d7cff89b"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。几何形状 `blkdO_shape` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L558)

<a id="rule-aec7ffa4bd130"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。块配置 `m_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd.py#L536)

<a id="rule-e5b0d6dc25710"></a> `FlashAttentionBackwardSm80.kernel`。分支 `work_tile.is_valid_tile`。块配置 `m_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L544)

<a id="rule-4fc4cab03f2c9"></a> `FlashAttentionBenchmark._calculate_flops`。分支 `非（config.is_local）；config.use_mask_mod；非（config.mask_mod_name in ['identity', 'identity_partial']）；非（config.mask_mod_name in ['causal', 'block_causal']）；非（config.mask_mod_name == 'sliding_window'）；config.mask_mod_name == 'block_diagonal'`。块配置 `block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L467)

<a id="rule-3efe6f8c4a4f6"></a> `FlashAttentionBenchmark._calculate_flops`。分支 `非（config.is_local）；config.use_mask_mod；非（config.mask_mod_name in ['identity', 'identity_partial']）；非（config.mask_mod_name in ['causal', 'block_causal']）；非（config.mask_mod_name == 'sliding_window'）；config.mask_mod_name == 'block_diagonal'`。块配置 `num_blocks` 取 `(config.seqlen_k + block_size - 1) // block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L468)

<a id="rule-41eff11379ee2"></a> `FlashAttentionBenchmark._compile_kernel`。块配置 `blocksparse_tensors_cute` 取 `to_cute_block_sparse_tensors(tensors['block_sparse_tensors']) if 'block_sparse_tensors' in tensors else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L380)

<a id="rule-9aed30cb91f61"></a> `FlashAttentionBenchmark._compile_kernel`。数据类型 `dtype_map` 取 `{torch.float16: cutlass.Float16, torch.bfloat16: cutlass.BFloat16, torch.float32: cutlass.Float32}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L310)

<a id="rule-9d53b88d4a7fd"></a> `FlashAttentionBenchmark._compile_kernel`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(config.headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L337)

<a id="rule-5c14c7ec35e15"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；config.use_varlen`。块配置 `max_blocks` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L283)

<a id="rule-fd40d37032433"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；config.use_varlen`。块配置 `n_blocks_k` 取 `(seq_len_k + config.tile_n - 1) // config.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L292)

<a id="rule-dbc23f3976a26"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；config.use_varlen`。块配置 `n_blocks_q` 取 `(seq_len_q + config.tile_m - 1) // config.tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L291)

<a id="rule-a361c97d8941c"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；非（config.use_varlen）`。块配置 `max_blocks` 取 `n_blocks_k * n_blocks_q * config.nheads * config.batch_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L297)

<a id="rule-78b7f700773b7"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；非（config.use_varlen）`。块配置 `n_blocks_k` 取 `(config.seqlen_k + config.tile_n - 1) // config.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L295)

<a id="rule-9c361dc5da369"></a> `FlashAttentionBenchmark._create_tensors`。分支 `config.use_mask_mod；blocksparse_torch_tensors is not None；config.verbose；非（config.use_varlen）`。块配置 `n_blocks_q` 取 `(config.seqlen_q + config.tile_m - 1) // config.tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L296)

<a id="rule-e377f0c24b1f1"></a> `FlashAttentionBenchmark._validate_config`。对齐要求 `alignment` 取 `16 // config.dtype.itemsize`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_mask_mod.py#L119)

<a id="rule-6f7672fa3b032"></a> `FlashAttentionForwardBase._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L254)

<a id="rule-63104d2790a99"></a> `FlashAttentionForwardBase._setup_attributes`。几何形状 `tQK_shape_dim_1` 取 `sQ_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L261)

<a id="rule-12f43039a88cc"></a> `FlashAttentionForwardBase._setup_attributes`。几何形状 `tV_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L271)

<a id="rule-f7eb39ab1fba0"></a> `FlashAttentionForwardBase._setup_attributes`。几何形状 `tV_shape_dim_1` 取 `sV_layout_atom.outer.shape[1] // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L278)

<a id="rule-53a16d1a0178c"></a> `FlashAttentionForwardBase._setup_attributes`。分支 `非（const_expr(sP_layout_atom is not None)）`。坐标布局 `self.sP_layout` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd.py#L233)

<a id="rule-a9279d5c059f3"></a> `FlashAttentionForwardBase._setup_attributes`。分支 `非（const_expr(sP_layout_atom is not None)）`。坐标布局 `self.sP_layout` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L240)

<a id="rule-bc1719c1f9f2c"></a> `FlashAttentionForwardCombine.__call__`。坐标布局 `LSE_layout_transpose` 取 `[1, 2, 0] if const_expr(cu_seqlens is None) else [0, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L253)

<a id="rule-c017048b6041c"></a> `FlashAttentionForwardCombine.__call__`。坐标布局 `LSE_partial_layout_transpose` 取 `[2, 0, 3, 1] if const_expr(cu_seqlens is None) else [1, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L247)

<a id="rule-a9e1349396e58"></a> `FlashAttentionForwardCombine.__call__`。坐标布局 `O_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(cu_seqlens is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L243)

<a id="rule-7748320bf3bc9"></a> `FlashAttentionForwardCombine.__call__`。坐标布局 `O_partial_layout_transpose` 取 `[2, 4, 0, 3, 1] if const_expr(cu_seqlens is None) else [1, 3, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L236)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
