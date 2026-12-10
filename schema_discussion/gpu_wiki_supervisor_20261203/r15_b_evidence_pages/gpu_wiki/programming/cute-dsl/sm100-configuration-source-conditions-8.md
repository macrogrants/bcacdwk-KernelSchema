# SM100 · 内核配置如何取值（8）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3e0fdf342b63f"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `self.topk_length // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1426)

<a id="rule-199d2d7dde8d8"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1425)

<a id="rule-4f81148cd7309"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block` 取 `n_block_max - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1522)

<a id="rule-5ef73be0e7133"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `非（const_expr(self.is_topk_gather)）`。块配置 `n_block_first` 取 `n_block_max - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1655)

<a id="rule-ad0315c1d9cee"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `非（const_expr(self.is_topk_gather)）`。块配置 `n_block` 取 `n_block_first - n_block_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1675)

<a id="rule-63a38b6832fa7"></a> `FlashAttentionMLAForwardSm100.load_cpasync`。分支 `非（const_expr(self.is_topk_gather)）`。块配置 `safe_n_block_first` 取 `n_block_first if num_n_blocks > 0 else 0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1657)

<a id="rule-cdc07f49b02b6"></a> `FlashAttentionMLAForwardSm100.mma`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2312)

<a id="rule-a6e146bd10564"></a> `FlashAttentionMLAForwardSm100.mma`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `topk_length_dynamic // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2306)

<a id="rule-3b34c69c13418"></a> `FlashAttentionMLAForwardSm100.mma`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2304)

<a id="rule-d88a2cc040534"></a> `FlashAttentionMLAForwardSm100.mma`。分支 `is_leader_cta`。块配置 `n_block` 取 `num_final_n_blocks - 1 - stage`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2382)

<a id="rule-ecbcf17cbf2e9"></a> `FlashAttentionMLAForwardSm100.mma`。分支 `is_leader_cta`。块配置 `num_final_n_blocks` 取 `self.num_stages_S if even_n_blocks else self.num_stages_S - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2380)

<a id="rule-8d6591cdcca80"></a> `FlashAttentionMLAForwardSm100.relay`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1314)

<a id="rule-c9a490ad58022"></a> `FlashAttentionMLAForwardSm100.relay`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `self.topk_length // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1307)

<a id="rule-5df6db4935fe7"></a> `FlashAttentionMLAForwardSm100.relay`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1306)

<a id="rule-78e956e0f1ac4"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % (self.num_softmax_threads // 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2513)

<a id="rule-4fad646b51662"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。块配置 `cta_m_block` 取 `cluster_m_block * self.cta_group_size + cta_rank_in_cluster`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2571)

<a id="rule-200f076cb93c5"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。块配置 `n_block` 取 `n_block_max - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2658)

<a id="rule-8cc9894ab3c66"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。块配置 `num_n_blocks` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2582)

<a id="rule-8b56d3bc5959e"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。分支 `const_expr((self.is_causal or self.is_local) and (not self.is_topk_gather))`。块配置 `num_masked_n_blocks` 取 `n_block_max - 1 - n_block_min_causal_local_mask`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2684)

<a id="rule-e2460e414c61b"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_max` 取 `self.topk_length // self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2575)

<a id="rule-3682483cb5b89"></a> `FlashAttentionMLAForwardSm100.softmax_loop`。分支 `const_expr(self.is_topk_gather)`。块配置 `n_block_min` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2574)

<a id="rule-4ab968c77a8a9"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L383)

<a id="rule-f84a66195cef8"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L382)

<a id="rule-8d86c4160606c"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `ScaleP_layout_transpose` 取 `[1, 2, 3, 0] if const_expr(mCuSeqlensQ is None) else [0, 1, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L399)

<a id="rule-ab25aa153bf16"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `dPsum_layout_transpose` 取 `[1, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L406)

<a id="rule-2b3fd3841ea52"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `mma_operand_layout_transpose` 取 `[1, 0, 2, 3] if const_expr(mCuSeqlensQ is None) else [1, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L430)

<a id="rule-db423d33cc894"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。坐标布局 `topk_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L412)

<a id="rule-b656166a6c1a6"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。块配置 `block_dim` 取 `(self.num_threads, 1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L607)

<a id="rule-f218fc9227de5"></a> `FlashAttentionSparseMLABackwardSm100.__call__`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L604)

<a id="rule-7097a03aad804"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(2, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L144)

<a id="rule-0ec60e494e19f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L145)

<a id="rule-42c582238b70b"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。cluster 配置 `self.cluster_tile_n` 取 `self.cta_group_size * self.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L153)

<a id="rule-2f1256f407b88"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.cta_tiler_mn` 取 `(self.tile_m // self.cta_group_size, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L152)

<a id="rule-2dc08f58bd5dc"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.mma_tiler_PtdOt` 取 `(self.cluster_tile_n, self.hdimv // self.num_hdimv_splits, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L171)

<a id="rule-9a329510a6a40"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.mma_tiler_VdO` 取 `(self.cluster_tile_n, self.tile_m, self.hdimv // self.num_hdimv_splits)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L166)

<a id="rule-ebbee635d681a"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.mma_tiler_dStQvt` 取 `(self.cluster_tile_n, self.hdimv // self.num_hdimv_splits, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L176)

<a id="rule-4fcb255b02507"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_P` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L156)

<a id="rule-65b65981a7ec9"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_Pt` 取 `(self.tile_n, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L157)

<a id="rule-d739c1807b415"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_dS` 取 `(self.tile_m, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L158)

<a id="rule-3dcded234ba8e"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_dSt` 取 `(self.tile_n, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L159)

<a id="rule-972d7ae834259"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_dV` 取 `(self.tile_n, 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L160)

<a id="rule-386daacd638e4"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。tile 配置 `self.tile_n` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L151)

<a id="rule-a847c77744bec"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 数 `self.num_warps` 取 `self.num_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L102)

<a id="rule-d75e1d1576ef9"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.cpasync_load_warp_indices` 取 `(12, 13, 14, 15)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L109)

<a id="rule-9815de2ea77b0"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.empty_warp_ids` 取 `()`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L110)

<a id="rule-6fe11da4be544"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.epilogue_warp_indices` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L104)

<a id="rule-8e4155e0f4996"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.load_warp_id` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L105)

<a id="rule-a4621546edaa1"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.mma_warp_id` 取 `9`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L106)

<a id="rule-0b00850423b2c"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.relay_warp_id` 取 `11`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L108)

<a id="rule-be7babc76a33e"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。warp 配置 `self.softmax_warp_indices` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L103)

<a id="rule-382d760b93b18"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。寄存器数 `self.num_regs_cpasync` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L119)

<a id="rule-567e02ead2604"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。寄存器数 `self.num_regs_epilogue` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L118)

<a id="rule-489a21a94b19f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。寄存器数 `self.num_regs_mma` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L116)

<a id="rule-54a967fc70c0c"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_epi_stages_dV` 取 `8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L214)

<a id="rule-b2ccbab287d50"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_P` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L203)

<a id="rule-59559570020e4"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_Pt` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L204)

<a id="rule-5b16065693d11"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_Qv` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L208)

<a id="rule-3128d1190aa83"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_Qvt` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L209)

<a id="rule-6a0cbb91d6cbc"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_V` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L201)

<a id="rule-08931f2bd06a6"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dO` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L202)

<a id="rule-def281ea75294"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dOt` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L207)

<a id="rule-c748831527ab6"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dP` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L211)

<a id="rule-cdfd7a530747f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dPsum` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L217)

<a id="rule-c541ebd573dab"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dPt` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L212)

<a id="rule-bc6d7aff2996d"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dS` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L205)

<a id="rule-e74904ab71ddb"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dSt` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L206)

<a id="rule-eceb89c04b23f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_dV` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L213)

<a id="rule-e103702eb4a36"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.num_stages_scaleP` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L216)

<a id="rule-704b7ee117f8b"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。流水级数 `self.sched_stages` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L76)

<a id="rule-4f061203ac35e"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程布局 `self.num_regs_per_thread` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L129)

<a id="rule-87ba31a52d47f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_cpasync_load_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L100)

<a id="rule-ec15204f8e00b"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_empty_threads` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L98)

<a id="rule-28feabaa9ab51"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_epilogue_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L95)

<a id="rule-fdf16b6b5641f"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_load_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L96)

<a id="rule-499fbdcb8bd7c"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_mma_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L97)

<a id="rule-7c70f9f12cd99"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_relay_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L99)

<a id="rule-10ff39cc301d5"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_softmax_threads` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L94)

<a id="rule-0e05c8c8d92ae"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。线程数 `self.num_threads` 取 `512`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L101)

<a id="rule-08c8358b7385a"></a> `FlashAttentionSparseMLABackwardSm100.__init__`。调度 `self.clc_scheduler_warp_id` 取 `10`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L107)

<a id="rule-812420ea305c1"></a> `FlashAttentionSparseMLABackwardSm100._get_shared_storage_cls`。流水级数 `self.sched_stages` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L299)

<a id="rule-7b3fc56bc0136"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`。流水级数 `num_stages` 取 `sX.shape[1] if const_expr(cute.rank(sX) > 1) else 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1956)

<a id="rule-eea67164ddccd"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % (self.num_softmax_threads // 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1763)

<a id="rule-d3cebe297ddda"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。参与组或分组 `num_n_block_groups` 取 `self.topk_length // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1834)

<a id="rule-dcddbace1e9bd"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`。块配置 `n_block` 取 `2 * n_block_group + cta_rank_in_cluster`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1855)

<a id="rule-e00a36e0f2a42"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。tile 配置 `num_epi_subtiles` 取 `self.hdimv // self.num_hdimv_splits // num_cols_per_store`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2072)

<a id="rule-79cff8c8101b0"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。warp 数 `num_epi_warps` 取 `self.num_epilogue_threads // 32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1994)

<a id="rule-b5643facea082"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % num_epi_warps`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1997)

<a id="rule-d7a768b2b9ff7"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。几何形状 `tdVrdV_out_shape` 取 `tSR_sdV[None, None, None, 0].shape + (2,)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2081)

<a id="rule-1b717c9f1db8e"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。参与组或分组 `num_n_block_groups` 取 `self.topk_length // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2043)

<a id="rule-27c03663b3595"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。块配置 `n_block` 取 `2 * n_block_group + cta_rank_in_cluster`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2058)

<a id="rule-3dc729c438040"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps_per_cta` 取 `self.num_threads // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L854)

<a id="rule-8e6effbdee14a"></a> `FlashAttentionSparseMLABackwardSm100.kernel`。分支 `const_expr(self.use_clc_scheduler)`。warp 数 `num_clc_consumer_warps` 取 `num_clc_consumer_warps_per_cta * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L855)

<a id="rule-8032ce368134b"></a> `FlashAttentionSparseMLABackwardSm100.load`。参与组或分组 `num_n_block_groups` 取 `self.topk_length // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1343)

<a id="rule-9b481bbeb20a2"></a> `FlashAttentionSparseMLABackwardSm100.load`。块配置 `n_block` 取 `2 * n_block_group + cta_rank_in_cluster`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1450)

<a id="rule-fd9182d92abd9"></a> `FlashAttentionSparseMLABackwardSm100.load`。缩放项 `gScaleP` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1362)

<a id="rule-6f19db1c728cb"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % (self.num_cpasync_load_threads // 32)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1180)

<a id="rule-8d54543af8311"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`。参与组或分组 `num_n_block_groups` 取 `self.topk_length // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1198)

<a id="rule-f00fd29bed3fa"></a> `FlashAttentionSparseMLABackwardSm100.mma`。参与组或分组 `num_n_block_groups` 取 `topk_length_dynamic // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1639)

<a id="rule-225ea832c587c"></a> `FlashAttentionSparseMLABackwardSm100.relay`。参与组或分组 `num_n_block_groups` 取 `self.topk_length // self.cluster_tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1129)

<a id="rule-bd669a4448b5a"></a> `GemmSm100.__call__`。scale factor 配置 `(tma_atom_sfa, tma_tensor_sfa)` 取 `(None, None)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L654)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
