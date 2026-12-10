# SM100 · 内核配置如何取值（3）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0a3b6b27e5267"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdV_epi_tile` 取 `(self.tile_n, math.gcd(128 // (self.dk_dtype.width // 8), self.tile_hdimv // 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L412)

<a id="rule-a77cc745bf290"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdV_epi_tile` 取 `(self.tile_n, math.gcd(128 // (self.dk_dtype.width // 8), self.tile_hdimv // 2))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L415)

<a id="rule-cdb8d36c5f5cf"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdV_flat_epi_tile` 取 `self.tile_n * (self.tile_hdimv // 2) // self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L420)

<a id="rule-c4c7facac4445"></a> `FlashAttentionBackwardSm100._setup_smem_layout`。tile 配置 `self.sdV_flat_epi_tile` 取 `self.tile_n * (self.tile_hdimv // 2) // self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L423)

<a id="rule-8934025fe7d09"></a> `FlashAttentionBackwardSm100.apply_score_mod`。cluster 配置 `cluster_n_block` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2763)

<a id="rule-8e033ce2d4373"></a> `FlashAttentionBackwardSm100.apply_score_mod`。cluster 配置 `cluster_tile_n` 取 `self.tile_n * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2762)

<a id="rule-4442a99ef146a"></a> `FlashAttentionBackwardSm100.compute_loop`。cluster 配置 `cluster_n_block` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2981)

<a id="rule-0efc6afd7f822"></a> `FlashAttentionBackwardSm100.compute_loop`。cluster 配置 `n_block_for_cluster` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2974)

<a id="rule-97d3db767a8b3"></a> `FlashAttentionBackwardSm100.compute_loop`。tile 配置 `tileP_f32_like` 取 `self.cta_tiler[1] // 32 * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2892)

<a id="rule-c5d1f7dfdd98c"></a> `FlashAttentionBackwardSm100.compute_loop`。tile 配置 `tileP_f32_like` 取 `self.cta_tiler[1] // 32 * self.v_dtype.width`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2885)

<a id="rule-8290348113548"></a> `FlashAttentionBackwardSm100.compute_loop`。块配置 `is_full_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3033)

<a id="rule-663319db79a95"></a> `FlashAttentionBackwardSm100.compute_loop`。块配置 `m_block_oob` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3032)

<a id="rule-d366e320df152"></a> `FlashAttentionBackwardSm100.compute_loop`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3031)

<a id="rule-352a533d4d8e9"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。cluster 配置 `cluster_tile_n` 取 `self.tile_n * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3381)

<a id="rule-ce6255610eecd"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。cluster 配置 `cluster_tile_n` 取 `self.tile_n * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3369)

<a id="rule-2ad3fd72b5bac"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。块配置 `n_block_for_tile` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3382)

<a id="rule-6507459f3f883"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(not self.dKV_postprocess)；should_zero_dKV`。块配置 `n_block_for_tile` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3370)

<a id="rule-8bb5fb8a34455"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(self.score_mod_bwd is not None)`。cluster 配置 `cluster_n_block` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3200)

<a id="rule-06a9da1a3913b"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(self.score_mod_bwd is not None)`。cluster 配置 `cluster_tile_n` 取 `self.tile_n * self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3199)

<a id="rule-5555aa74db2e2"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(self.use_2cta_instrs)；tidx == 0`。cluster 配置 `peer_cta_rank_in_cluster` 取 `cta_rank_in_cluster ^ 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3281)

<a id="rule-ede47c328e6e4"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `const_expr(self.use_2cta_instrs)；tidx == 0`。cluster 配置 `peer_cta_rank_in_cluster` 取 `cta_rank_in_cluster ^ 1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3269)

<a id="rule-59b1c39fa5f9b"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `is_full_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3035)

<a id="rule-f74ecfbf78590"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `m_block_oob` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3034)

<a id="rule-fd9db78b01cb3"></a> `FlashAttentionBackwardSm100.compute_loop`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3033)

<a id="rule-1a8ee3c05c575"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。几何形状 `tdQrdQ_shape` 取 `(self.dQ_reduce_ncol, self.tile_hdim // self.cta_group_size // self.dQ_reduce_ncol)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3605)

<a id="rule-03e0be15f8acd"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。几何形状 `tdQrdQ_shape` 取 `(self.dQ_reduce_ncol, self.tile_hdim // self.cta_group_size // self.dQ_reduce_ncol)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3547)

<a id="rule-ada71de2a9c75"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。参与组或分组 `n_block_cta_group` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3513)

<a id="rule-65da5ec8d4ea0"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。参与组或分组 `n_block_cta_group` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3472)

<a id="rule-67c4b83de6eea"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。块配置 `m_block_oob_upper` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3579)

<a id="rule-57c9c041389f4"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3578)

<a id="rule-454daa68dbbfe"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。流水级数 `expected_reduce_stages_t2r` 取 `self.dQaccum_reduce_stage_t2r // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3486)

<a id="rule-bfd33346e6aa5"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。流水级数 `expected_reduce_stages_t2r` 取 `self.dQaccum_reduce_stage_t2r // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3445)

<a id="rule-48f1c4321ea96"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。流水级数 `expected_reduce_stages` 取 `self.dQaccum_reduce_stage // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3490)

<a id="rule-cdaed5b872ab1"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。流水级数 `expected_reduce_stages` 取 `self.dQaccum_reduce_stage // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3449)

<a id="rule-32c3ff5458998"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。线程数 `num_reduce_threads` 取 `cute.arch.WARP_SIZE * len(self.reduce_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3472)

<a id="rule-263a700521084"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。线程数 `num_reduce_threads` 取 `cute.arch.WARP_SIZE * len(self.reduce_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3431)

<a id="rule-1eb1f8b6bac62"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `m_block` 取 `m_block_min + iter_idx`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3534)

<a id="rule-91a2b8921fbdd"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `epi_tile` 取 `self.sdK_epi_tile if const_expr(K_or_V == 'K') else self.sdV_epi_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3876)

<a id="rule-b404bbe7a3704"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `epi_tile` 取 `self.sdK_epi_tile if const_expr(K_or_V == 'K') else self.sdV_epi_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3817)

<a id="rule-2fc02681deb42"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `flat_epi_tile` 取 `self.sdK_flat_epi_tile if const_expr(K_or_V == 'K') else self.sdV_flat_epi_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3877)

<a id="rule-024ceebf69e80"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `flat_epi_tile` 取 `self.sdK_flat_epi_tile if const_expr(K_or_V == 'K') else self.sdV_flat_epi_tile`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3818)

<a id="rule-1207d89a3ad4b"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `tile_hdim` 取 `self.tile_hdim if const_expr(K_or_V == 'K') else self.tile_hdimv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3874)

<a id="rule-b1060b57851e1"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。tile 配置 `tile_hdim` 取 `self.tile_hdim if const_expr(K_or_V == 'K') else self.tile_hdimv`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3815)

<a id="rule-7c85764f1c9ba"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。数据类型 `dtype` 取 `self.dk_dtype if const_expr(K_or_V == 'K') else self.dv_dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3875)

<a id="rule-6595ceaba59aa"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。数据类型 `dtype` 取 `self.dk_dtype if const_expr(K_or_V == 'K') else self.dv_dtype`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3816)

<a id="rule-193a36c38552b"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。线程数 `num_compute_threads` 取 `cute.arch.WARP_SIZE * len(self.compute_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3880)

<a id="rule-094fbdf8baa75"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。线程数 `num_compute_threads` 取 `cute.arch.WARP_SIZE * len(self.compute_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3821)

<a id="rule-ecb2da4551b6c"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `非（const_expr(not self.dKV_postprocess)）`。流水级数 `num_epi_stages` 取 `self.num_epi_stages if const_expr(K_or_V == 'K') else self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3945)

<a id="rule-a34a11c4efe24"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`。分支 `非（const_expr(not self.dKV_postprocess)）`。流水级数 `num_epi_stages` 取 `self.num_epi_stages if const_expr(K_or_V == 'K') else self.num_epi_stages_v`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3885)

<a id="rule-7430126e9ab6c"></a> `FlashAttentionBackwardSm100.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1085)

<a id="rule-987b1289425d1"></a> `FlashAttentionBackwardSm100.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1075)

<a id="rule-c2a97336da290"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_empty_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1126)

<a id="rule-e3c2542c30912"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_empty_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1116)

<a id="rule-2178a24f71f0c"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_full_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1125)

<a id="rule-3251a9e2141f8"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_full_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1115)

<a id="rule-9f5ee765a1888"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_leader_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1127)

<a id="rule-99cb96ce50bc7"></a> `FlashAttentionBackwardSm100.kernel`。分支 `非（const_expr(self.use_2cta_instrs)）`。cluster 配置 `dS_cluster_leader_mbar_ptr` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1117)

<a id="rule-bc239cfb18f44"></a> `FlashAttentionBackwardSm100.load`。参与组或分组 `n_block_cta_group` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1757)

<a id="rule-e24e3483aac3d"></a> `FlashAttentionBackwardSm100.load`。参与组或分组 `n_block_cta_group` 取 `n_block // self.cta_group_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L1754)

<a id="rule-8026bf2f16fe9"></a> `FlashAttentionBackwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `block_iter_count` 取 `m_block_max - m_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2374)

<a id="rule-5b889daf30ccb"></a> `FlashAttentionBackwardSm100.mma`。分支 `非（const_expr(self.use_block_sparsity)）`。块配置 `block_iter_count` 取 `m_block_max - m_block_min`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2371)

<a id="rule-8ed1d398ce028"></a> `FlashAttentionForwardSm100.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L502)

<a id="rule-4b77823d28d65"></a> `FlashAttentionForwardSm100.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L415)

<a id="rule-0596b0a5b4385"></a> `FlashAttentionForwardSm100.__call__`。cluster 配置 `self.cluster_shape_mnk` 取 `(*self.cluster_shape_mn, 1)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L504)

<a id="rule-403fb9a38a6d1"></a> `FlashAttentionForwardSm100.__call__`。tile 配置 `self.epi_tile` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L508)

<a id="rule-15de8b14f1e06"></a> `FlashAttentionForwardSm100.__call__`。tile 配置 `self.epi_tile` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L421)

<a id="rule-001980c99ed59"></a> `FlashAttentionForwardSm100.__call__`。tile 配置 `self.epi_tile` 取 `(self.m_block_size, self.head_dim_v_padded)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L510)

<a id="rule-7d66dff4d849c"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L420)

<a id="rule-dde05d906dda7"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L344)

<a id="rule-fb7e6a3f3189d"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `KV_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensK is None) else [0, 2, 1]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L403)

<a id="rule-41087770f0351"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `Q_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L417)

<a id="rule-ff16a9fad9adf"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `Q_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L341)

<a id="rule-dfe6f3dba40c2"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `Q_layout_transpose` 取 `[1, 3, 2, 0] if const_expr(mCuSeqlensQ is None) else [0, 2, 1]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L396)

<a id="rule-35396fdfa4ce9"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3] if const_expr(mCuSeqlensK is None) else [1, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L440)

<a id="rule-d64845e385530"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3] if const_expr(mCuSeqlensK is None) else [1, 0, 2]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L364)

<a id="rule-d945cddafccca"></a> `FlashAttentionForwardSm100.__call__`。坐标布局 `V_layout_transpose` 取 `[1, 0, 2, 3] if const_expr(mCuSeqlensK is None) else [1, 0, 2]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L439)

<a id="rule-0fe55184156f4"></a> `FlashAttentionForwardSm100.__call__`。块配置 `_num_block_divisor` 取 `self.cta_tiler[0] * (self.cta_group_size if not self.is_persistent and self.cta_group_size > 1 else 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L642)

<a id="rule-053e25b84165d"></a> `FlashAttentionForwardSm100.__call__`。块配置 `_num_block_divisor` 取 `self.cta_tiler[0] * (self.cta_group_size if not self.is_persistent and self.cta_group_size > 1 else 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L567)

<a id="rule-5a8f8d1c5c1d6"></a> `FlashAttentionForwardSm100.__call__`。线程数 `self.num_epilogue_threads` 取 `cute.arch.WARP_SIZE * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L616)

<a id="rule-36feab1ce5468"></a> `FlashAttentionForwardSm100.__call__`。线程数 `self.num_epilogue_threads` 取 `cute.arch.WARP_SIZE * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L529)

<a id="rule-df331acf00d1a"></a> `FlashAttentionForwardSm100.__call__`。线程数 `self.num_epilogue_threads` 取 `cute.arch.WARP_SIZE * len(self.epilogue_warp_ids)`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L650)

<a id="rule-260909f87253d"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `LSE_layout_transpose` 取 `[3, 2, 1, 0] if const_expr(mCuSeqlensQ is None) else [2, 1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L427)

<a id="rule-93866e02cfb7c"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `LSE_layout_transpose` 取 `[3, 2, 1, 0] if const_expr(mCuSeqlensQ is None) else [2, 1, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L351)

<a id="rule-bb687d37d00dc"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `LSE_layout_transpose` 取 `[3, 2, 1, 0] if const_expr(mCuSeqlensQ is None) else [2, 1, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L416)

<a id="rule-40f9fc8454cfa"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `O_layout_transpose` 取 `[2, 4, 3, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 3, 2, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L426)

<a id="rule-b33ba9582cd26"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `O_layout_transpose` 取 `[2, 4, 3, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 3, 2, 0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L350)

<a id="rule-61f83abb9bfaf"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.is_split_kv)`。坐标布局 `O_layout_transpose` 取 `[2, 4, 3, 1, 0] if const_expr(mCuSeqlensQ is None) else [1, 3, 2, 0]`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L413)

<a id="rule-1b05540d541f7"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)`。几何形状 `shape_O_packed` 取 `((self.qhead_per_kvhead, mO.shape[0]), mO.shape[1], mK.shape[2], *mO.shape[3:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L571)

<a id="rule-e39bc5ed8d1eb"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)`。几何形状 `shape_Q_packed` 取 `((self.qhead_per_kvhead, mQ.shape[0]), mQ.shape[1], mK.shape[2], *mQ.shape[3:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L556)

<a id="rule-112d0db0cdf08"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)`。步幅 `stride_O_packed` 取 `((mO.stride[2], mO.stride[0]), mO.stride[1], mO.stride[2] * self.qhead_per_kvhead, *mO.stride[3:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L577)

<a id="rule-bb6465681bace"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)`。步幅 `stride_Q_packed` 取 `((mQ.stride[2], mQ.stride[0]), mQ.stride[1], mQ.stride[2] * self.qhead_per_kvhead, *mQ.stride[3:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L562)

<a id="rule-66476c35496ae"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)；const_expr(mLSE is not None)`。几何形状 `shape_LSE_packed` 取 `((self.qhead_per_kvhead, mLSE.shape[0]), mK.shape[2], *mLSE.shape[2:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L587)

<a id="rule-9abba9e8e4987"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.pack_gqa)；const_expr(mLSE is not None)`。步幅 `stride_LSE_packed` 取 `((mLSE.stride[1], mLSE.stride[0]), mLSE.stride[1] * self.qhead_per_kvhead, *mLSE.stride[2:])`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L592)

<a id="rule-5e67844d47ef3"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale_log2` 取 `softmax_scale * LOG2_E`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L766)

<a id="rule-6170d2291daf2"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.score_mod is None)`。缩放项 `softmax_scale` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L767)

<a id="rule-868b2b8c5d09e"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.use_tma_O)`。tile 配置 `gmem_tiled_copy_O` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L621)

<a id="rule-57e8e1d07a8ad"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.use_tma_O)`。tile 配置 `gmem_tiled_copy_O` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L534)

<a id="rule-2d810eeb0c28a"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.use_tma_O)`。tile 配置 `gmem_tiled_copy_O` 取 `None`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L655)

<a id="rule-5162057bf0d81"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.use_tma_Q)`。tile 配置 `gmem_tiled_copy_Q` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L584)

<a id="rule-291b734616418"></a> `FlashAttentionForwardSm100.__call__`。分支 `const_expr(self.use_tma_Q)`。tile 配置 `gmem_tiled_copy_Q` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L497)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
