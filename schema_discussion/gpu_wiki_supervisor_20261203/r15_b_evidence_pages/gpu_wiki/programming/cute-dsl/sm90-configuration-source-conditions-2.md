# SM90 · 内核配置如何取值（2）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3bf4415f949f7"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_SdP_tail` 取 `(self.tile_m, self.tile_n, self.d_chunk_tail)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1575)

<a id="rule-755ad04f6ca4f"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_SdP` 取 `(self.tile_m, self.tile_n, self.d_chunk)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1571)

<a id="rule-4300d0c495758"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`。几何形状 `shape_mnk_dQ_half` 取 `(self.tile_m, self.dQ_n_half, self.tile_n)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1583)

<a id="rule-56fce9fba924a"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1647)

<a id="rule-219dcf1a337ed"></a> `FFPAAttnFwdSm90SplitD.__call__`。MMA 组织 `self.num_wg_mma` 取 `self.num_mma_threads // self.num_threads_per_warp_group`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L340)

<a id="rule-5bc9f17328ab7"></a> `FFPAAttnFwdSm90SplitD.__call__`。tile 配置 `make_tiled_tma_atom_fn` 取 `partial(make_packgqa_tiled_tma_atom, qhead_per_kvhead=self.qhead_per_kvhead, head_idx=2) if const_expr(self.pack_gqa) else cpasync.make_tiled_tma_atom`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L438)

<a id="rule-21b7354b2aac8"></a> `FFPAAttnFwdSm90SplitD.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L325)

<a id="rule-805b0bd3d45af"></a> `FFPAAttnFwdSm90SplitD.__call__`。坐标布局 `LSE_layout_transpose` 取 `[2, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 0]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L328)

<a id="rule-ad742f869251a"></a> `FFPAAttnFwdSm90SplitD.__call__`。坐标布局 `QO_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L322)

<a id="rule-456a5cb8bf82b"></a> `FFPAAttnFwdSm90SplitD.__call__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L336)

<a id="rule-366f57effdd21"></a> `FFPAAttnFwdSm90SplitD.__call__`。线程数 `self.num_threads` 取 `self.num_threads_per_warp_group * (self.num_wg_mma + 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L345)

<a id="rule-5d98a4c86bab5"></a> `FFPAAttnFwdSm90SplitD.__call__`。分支 `非（const_expr(mCuSeqlensQ is not None)）`。tile 调度方式 `TileScheduler` 取 `SingleTileScheduler if const_expr(not self.is_causal or self.is_local) else SingleTileLPTScheduler`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L489)

<a id="rule-efd00a083fe75"></a> `FFPAAttnFwdSm90SplitD.__init__`。MMA 组织 `self.mma_pv_is_rs` 取 `False`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L135)

<a id="rule-3341fff028b9a"></a> `FFPAAttnFwdSm90SplitD.__init__`。cluster 配置 `self.cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L140)

<a id="rule-9655d8fbc9f4e"></a> `FFPAAttnFwdSm90SplitD.__init__`。tile 配置 `self.tile_hdimv_half` 取 `self.tile_hdimv // 2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L152)

<a id="rule-253cb4805b815"></a> `FFPAAttnFwdSm90SplitD.__init__`。tile 配置 `self.tile_n` 取 `32`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L151)

<a id="rule-3dd4ac3b795c0"></a> `FFPAAttnFwdSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg1` 取 `240`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L170)

<a id="rule-5490abf406feb"></a> `FFPAAttnFwdSm90SplitD.__init__`。寄存器数 `self.num_mma_regs_wg2` 取 `240`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L171)

<a id="rule-5ba1d15141570"></a> `FFPAAttnFwdSm90SplitD.__init__`。流水级数 `self.num_stages_k` 取 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L156)

<a id="rule-a0bb88df5e85f"></a> `FFPAAttnFwdSm90SplitD.__init__`。流水级数 `self.num_stages_p` 取 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L161)

<a id="rule-3fcd1adadaeba"></a> `FFPAAttnFwdSm90SplitD.__init__`。流水级数 `self.num_stages_q` 取 `1`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L155)

<a id="rule-bb100907b3b27"></a> `FFPAAttnFwdSm90SplitD.__init__`。流水级数 `self.num_stages_sP_buf` 取 `3`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L168)

<a id="rule-3eefc25f42fdc"></a> `FFPAAttnFwdSm90SplitD.__init__`。流水级数 `self.num_stages_v` 取 `2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L157)

<a id="rule-bd8060f787a80"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1787)

<a id="rule-21990a95d1b96"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。块配置 `n_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1131)

<a id="rule-97e4a02129517"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。分支 `n_block_count > 0`。块配置 `n_block_A` 取 `n_block_max - 2 - 2 * i_pair`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1234)

<a id="rule-82972b5d6464a"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。分支 `n_block_count > 0`。块配置 `n_block_B` 取 `n_block_max - 3 - 2 * i_pair`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1248)

<a id="rule-7aa93f3d2444d"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`。分支 `n_block_count > 0；has_tail`。块配置 `n_block_tail` 取 `n_block_max - 2 - 2 * pair_count`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1266)

<a id="rule-a349f785a06b7"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`。块配置 `n_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1569)

<a id="rule-a742e75a45b9a"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`。分支 `n_block_count > 0`。块配置 `n_block` 取 `n_block_max - 2 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1597)

<a id="rule-17f34980fb013"></a> `FFPAAttnFwdSm90SplitD.producer`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L854)

<a id="rule-76b7a85050262"></a> `FFPAAttnFwdSm90SplitD.producer`。分支 `is_tma_warp`。块配置 `n_block_count` 取 `n_block_max - n_block_min`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L892)

<a id="rule-971f8863c1314"></a> `FFPAAttnFwdSm90SplitD.producer`。分支 `is_tma_warp；n_block_count > 0`。块配置 `n_block` 取 `n_block_max - 1 - i_n`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L920)

<a id="rule-c42821038a812"></a> `FFPAAttnFwdSm90SplitDD384Aware.__init__`。tile 配置 `self.tile_hdimv_half` 取 `D384_AWARE_HEAD_DIM // 2`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d384_sm90.py#L64)

<a id="rule-5f2b314a1aae0"></a> `FlashAttentionBackwardSm90.__call__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L420)

<a id="rule-7a12dc811ce6a"></a> `FlashAttentionBackwardSm90.__call__`。线程数 `self.num_producer_threads` 取 `32`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L411)

<a id="rule-c2c5631f21a69"></a> `FlashAttentionBackwardSm90.__call__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L419)

<a id="rule-0f93a953aad1a"></a> `FlashAttentionBackwardSm90.__call__`。线程数 `self.num_threads_per_warp_group` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L410)

<a id="rule-0d904654cb934"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；const_expr(self.num_wg_dQ == 1)`。寄存器数 `self.num_mma_regs_wg0` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L425)

<a id="rule-528368ef0e7f0"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；const_expr(self.num_wg_dQ == 1)`。寄存器数 `self.num_mma_regs_wg0` 取 `256`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L416)

<a id="rule-0f7da95de10ba"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；const_expr(self.num_wg_dQ == 1)`。寄存器数 `self.num_mma_regs_wg1` 取 `224`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L426)

<a id="rule-e802c1a3d1c7b"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；const_expr(self.num_wg_dQ == 1)`。寄存器数 `self.num_mma_regs_wg1` 取 `224`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L417)

<a id="rule-96844c0bfc0d3"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；非（const_expr(self.num_wg_dQ == 1)）`。寄存器数 `self.num_mma_regs_wg0` 取 `240`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L428)

<a id="rule-42e3facb962c6"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；非（const_expr(self.num_wg_dQ == 1)）`。寄存器数 `self.num_mma_regs_wg0` 取 `240`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L419)

<a id="rule-6f924ae3fd150"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；非（const_expr(self.num_wg_dQ == 1)）`。寄存器数 `self.num_mma_regs_wg1` 取 `240`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L429)

<a id="rule-9cba8ce18a736"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.num_wg_mma == 2)；非（const_expr(self.num_wg_dQ == 1)）`。寄存器数 `self.num_mma_regs_wg1` 取 `240`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L420)

<a id="rule-ba3697fb9058d"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L547)

<a id="rule-4e0946bc4bb6f"></a> `FlashAttentionBackwardSm90.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L538)

<a id="rule-b6b31864eec63"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs_wg0` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L436)

<a id="rule-734b9645e27a5"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs_wg0` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L427)

<a id="rule-671b1ab0a66cc"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs_wg1` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L437)

<a id="rule-8b30556c7d038"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs_wg1` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L428)

<a id="rule-5437476e29ff5"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L438)

<a id="rule-bfeb9763d056a"></a> `FlashAttentionBackwardSm90.__call__`。分支 `非（const_expr(self.num_wg_mma == 2)）`。寄存器数 `self.num_mma_regs` 取 `160`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L429)

<a id="rule-be1b6e4134a1a"></a> `FlashAttentionBackwardSm90.__init__`。MMA 组织 `self.num_wg_mma` 取 `self.num_threads // 128 - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L106)

<a id="rule-9a041577b644b"></a> `FlashAttentionBackwardSm90.__init__`。MMA 组织 `self.num_wg_mma` 取 `self.num_threads // 128 - 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L105)

<a id="rule-95214bca2339e"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L254)

<a id="rule-63cdc595fcf04"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_SdP` 取 `(self.tile_m // atom_layout_SdP[0], self.tile_n // atom_layout_SdP[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L253)

<a id="rule-65f0a8f394ee8"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dK` 取 `(self.tile_n // atom_layout_dKV[0], self.tile_hdim // atom_layout_dKV[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L266)

<a id="rule-9f04c2f620982"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dK` 取 `(self.tile_n // atom_layout_dKV[0], self.tile_hdim // atom_layout_dKV[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L265)

<a id="rule-a2421d7f6d759"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.tile_hdim // atom_layout_dQ[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L288)

<a id="rule-1e03844ff6310"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dQ` 取 `(self.tile_m // atom_layout_dQ[0], self.tile_hdim // atom_layout_dQ[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L287)

<a id="rule-c3d2cea79eebb"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dV` 取 `(self.tile_n // atom_layout_dKV[0], self.tile_hdimv // atom_layout_dKV[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L267)

<a id="rule-48a78928bc73f"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。tile 配置 `tiler_mn_dV` 取 `(self.tile_n // atom_layout_dKV[0], self.tile_hdimv // atom_layout_dKV[1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L266)

<a id="rule-48995706a7d4d"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L253)

<a id="rule-cc6853e002010"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_SdP` 取 `(self.AtomLayoutMSdP, self.num_wg_mma // self.AtomLayoutMSdP, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L252)

<a id="rule-c9c77d2f4f31a"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_dKV` 取 `(self.AtomLayoutNdKV, self.num_wg_mma // self.AtomLayoutNdKV, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L265)

<a id="rule-1570f7fc776e8"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_dKV` 取 `(self.AtomLayoutNdKV, self.num_wg_mma // self.AtomLayoutNdKV, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L264)

<a id="rule-74c7315d6d9eb"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, self.num_wg_dQ // self.AtomLayoutMdQ, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L287)

<a id="rule-8ba68f41f5c4c"></a> `FlashAttentionBackwardSm90._get_tiled_mma`。坐标布局 `atom_layout_dQ` 取 `(self.AtomLayoutMdQ, self.num_wg_dQ // self.AtomLayoutMdQ, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L286)

<a id="rule-84ed29bf6feea"></a> `FlashAttentionBackwardSm90.dQaccum_store`。warp 配置 `warp_local_tidx` 取 `tidx % cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1785)

<a id="rule-ea99d4b242316"></a> `FlashAttentionBackwardSm90.dQaccum_store`。warp 配置 `warp_local_tidx` 取 `tidx % cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1750)

<a id="rule-d8f70fc685e03"></a> `FlashAttentionBackwardSm90.dQaccum_store`。分支 `process_tile；const_expr(not self.use_block_sparsity)`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1835)

<a id="rule-5d8e9c6e8f5d2"></a> `FlashAttentionBackwardSm90.dQaccum_store`。分支 `process_tile；const_expr(not self.use_block_sparsity)`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1800)

<a id="rule-bb7c8aedb2df5"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）`。几何形状 `sdKaccum_shape0` 取 `self.tile_n * self.tile_hdim // self.num_wg_mma`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1697)

<a id="rule-cd8d5c0496c8f"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）`。几何形状 `sdKaccum_shape0` 取 `self.tile_n * self.tile_hdim // self.num_wg_mma`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1677)

<a id="rule-c21b8dfe17914"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）`。几何形状 `sdVaccum_shape0` 取 `self.tile_n * self.tile_hdimv // self.num_wg_mma`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1698)

<a id="rule-916c86bbc5fd9"></a> `FlashAttentionBackwardSm90.epilogue_dKV`。分支 `非（const_expr(self.qhead_per_kvhead == 1)）`。几何形状 `sdVaccum_shape0` 取 `self.tile_n * self.tile_hdimv // self.num_wg_mma`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1678)

<a id="rule-7c2ef2c438704"></a> `FlashAttentionBackwardSm90.kernel`。分支 `非（warp_idx < 4）；非（const_expr(self.num_wg_dQ == self.num_wg_mma)）`。warp 配置 `warp_idx_in_mma` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) - 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L839)

<a id="rule-69773c49f206c"></a> `FlashAttentionBackwardSm90.kernel`。分支 `非（warp_idx < 4）；非（const_expr(self.num_wg_dQ == self.num_wg_mma)）`。warp 配置 `warp_idx_in_mma` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) - 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L824)

<a id="rule-e6622e70650f9"></a> `FlashAttentionBackwardSm90.load`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L874)

<a id="rule-47bc679abab7d"></a> `FlashAttentionBackwardSm90.load`。warp 配置 `warp_idx_in_wg` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L859)

<a id="rule-2e5fa845fbe38"></a> `FlashAttentionBackwardSm90.load`。分支 `warp_idx_in_wg == 0；const_expr(not self.use_block_sparsity)`。块配置 `total_m_block_cnt` 取 `m_block_max - m_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L933)

<a id="rule-c018dfdc90b5b"></a> `FlashAttentionBackwardSm90.load`。分支 `warp_idx_in_wg == 0；const_expr(not self.use_block_sparsity)`。块配置 `total_m_block_cnt` 取 `m_block_max - m_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L918)

<a id="rule-e3e7e7285ece3"></a> `FlashAttentionBackwardSm90.mma`。MMA 组织 `mma_dsk_fn` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1198)

<a id="rule-e32a16de1f6ac"></a> `FlashAttentionBackwardSm90.mma`。MMA 组织 `mma_dsk_fn` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1181)

<a id="rule-1a819ca6aeb1e"></a> `FlashAttentionBackwardSm90.mma`。MMA 组织 `wg_mma_dQ` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1149)

<a id="rule-af7b7f50938a7"></a> `FlashAttentionBackwardSm90.mma`。MMA 组织 `wg_mma_dQ` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1132)

<a id="rule-61ced1d4fbef0"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_S` 取 `(self.tile_m, self.tile_n, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1154)

<a id="rule-d9520359b5290"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_S` 取 `(self.tile_m, self.tile_n, self.tile_hdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1137)

<a id="rule-726e468198e1d"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dK` 取 `(self.tile_n, self.tile_hdim, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1185)

<a id="rule-5e63d7a26d33d"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dK` 取 `(self.tile_n, self.tile_hdim, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1168)

<a id="rule-4ed3d2964fa7e"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dP` 取 `(self.tile_m, self.tile_n, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1162)

<a id="rule-7bcbbd21dbe40"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dP` 取 `(self.tile_m, self.tile_n, self.tile_hdimv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1145)

<a id="rule-079de549095ef"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dQ` 取 `(self.tile_m, self.tile_hdim, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1197)

<a id="rule-a9a97a56432ad"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dQ` 取 `(self.tile_m, self.tile_hdim, self.tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1180)

<a id="rule-2b45e26012a77"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dV` 取 `(self.tile_n, self.tile_hdimv, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1172)

<a id="rule-cb70eb9a00e56"></a> `FlashAttentionBackwardSm90.mma`。几何形状 `shape_mnk_dV` 取 `(self.tile_n, self.tile_hdimv, self.tile_m)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm90.py#L1155)

<a id="rule-3bcf8e4f33460"></a> `FlashAttentionForwardSm90.__call__`。MMA 组织 `self.num_wg_mma` 取 `self.num_mma_threads // self.num_threads_per_warp_group`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm90.py#L208)

<a id="rule-96f87918a7b96"></a> `FlashAttentionForwardSm90.__call__`。MMA 组织 `self.num_wg_mma` 取 `self.num_mma_threads // self.num_threads_per_warp_group`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L209)

[返回SM90 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-907c823e8)
