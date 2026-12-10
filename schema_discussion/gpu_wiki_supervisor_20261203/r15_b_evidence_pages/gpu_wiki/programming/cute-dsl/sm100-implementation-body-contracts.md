# SM100 · 配置、输入和返回的关系

本页仅使用可回原固定对象的源码事实。先在本地构建找到相同模板和配置，随后检查输入范围与输出。

<a id="body-46df744b426c59"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。该输入/中间配置 `self.load_compute_LSE_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L193)

<a id="body-30a364c43eeac1"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel._setup_attributes`。该输入/中间配置 `self.load_compute_sum_OdO_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L194)

<a id="body-482b688b9c055a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。该输入/中间配置 `stage_pos` 从 `n_pos // epi_cols_dKV` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3036)

<a id="body-2b45cf1caf1c6c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`。该输入/中间配置 `stage_pos` 从 `n_pos // epi_cols_dKV` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3082)

<a id="body-4053bf6e8062b5"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.dov_acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L146)

<a id="body-e7f729c834eac0"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.dsk_acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L147)

<a id="body-dfb8cbd2f88169"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.epi_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L148)

<a id="body-b22dc6931a1631"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.kt_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L144)

<a id="body-4cfa0eabe7192e"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.load_compute_LSE_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L149)

<a id="body-78481837d4ca97"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.load_compute_sum_OdO_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L150)

<a id="body-c80d354e04f136"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel._setup_attributes`。该输入/中间配置 `self.qk_acc_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L145)

<a id="body-ea4e1a409f7b24"></a> `BlackwellFusedMultiHeadAttentionForward._setup_attributes`。该输入/中间配置 `self.kv_stage` 从 `4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L157)

<a id="body-159f18328ef243"></a> `BlackwellFusedMultiHeadAttentionForward._setup_attributes`。该输入/中间配置 `self.qk_acc_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L158)

<a id="body-b961f287c8d62a"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.Q_stage` 从 `1 if self.use_2cta_instrs else 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L234)

<a id="body-8fe83225428a5d"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.Q_stage` 从 `1 if self.use_2cta_instrs else 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L237)

<a id="body-e3a3fc2b860a90"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dO_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L235)

<a id="body-f5a67efbfb3069"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dO_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L238)

<a id="body-476d6176e53ee6"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dQaccum_reduce_stage_t2r` 从 `self.tile_hdim // self.dQ_reduce_ncol_t2r` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L256)

<a id="body-54650774183949"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dQaccum_reduce_stage_t2r` 从 `self.tile_hdim // self.dQ_reduce_ncol_t2r` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L259)

<a id="body-71d61af8b6ff6c"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dQaccum_reduce_stage` 从 `self.tile_hdim // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L255)

<a id="body-6aa15b5923225c"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.dQaccum_reduce_stage` 从 `self.tile_hdim // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L258)

<a id="body-6176bab10aaf24"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdKVaccum_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L238)

<a id="body-ac64dab6ca1e51"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdKVaccum_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L241)

<a id="body-bfa2f6c37151e3"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `2 if not self.is_causal else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L244)

<a id="body-e805b8bb7ffca0"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `2 if not self.is_causal else 1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L247)

<a id="body-399b660aefa9aa"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `2 if self.deterministic else 4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L248)

<a id="body-73e07413c356e3"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `2 if self.deterministic else 4` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L251)

<a id="body-d0cfae93bd6d7d"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `64 // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L252)

<a id="body-ed0a910cf807cf"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.sdQaccum_stage` 从 `64 // self.dQ_reduce_ncol` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L255)

<a id="body-3df0fe45d694aa"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.single_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L236)

<a id="body-d59c527b63928c"></a> `FlashAttentionBackwardSm100._setup_attributes`。该输入/中间配置 `self.single_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L239)

<a id="body-00c42c3d27d4de"></a> `FlashAttentionBackwardSm100.compute_loop`。该输入/中间配置 `exchange_stage` 从 `cta_rank_in_cluster ^ 1 if const_expr(self.use_2cta_instrs) else Int32(0)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2953)

<a id="body-4571171700d48c"></a> `FlashAttentionBackwardSm100.compute_loop`。该输入/中间配置 `exchange_stage` 从 `cta_rank_in_cluster ^ 1 if const_expr(self.use_2cta_instrs) else Int32(0)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2946)

<a id="body-1e21bbe757a796"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。该输入/中间配置 `stage_offset` 从 `expected_reduce_stages * cta_rank_in_cluster if const_expr(self.use_2cta_instrs) else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3492)

<a id="body-cd7d29f20cf07b"></a> `FlashAttentionBackwardSm100.dQacc_reduce`。该输入/中间配置 `stage_offset` 从 `expected_reduce_stages * cta_rank_in_cluster if const_expr(self.use_2cta_instrs) else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3451)

<a id="body-92cd780f104c19"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `kv_stage` 从 `(224 * 1024 - smem_size_q_o) // smem_size_kv_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L325)

<a id="body-8e229505eed4a0"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `kv_stage` 从 `(224 * 1024 - smem_size_q_o) // smem_size_kv_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L276)

<a id="body-b88a291c9721fd"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `kv_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L332)

<a id="body-28a7e1b5003a06"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `kv_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L354)

<a id="body-11e9bfcd8a3a3e"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `kv_stage` 从 `3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L279)

<a id="body-884453ec9f952d"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `self.s_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L335)

<a id="body-0ad0c7664dd195"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `self.s_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L357)

<a id="body-a96cfaee0125ae"></a> `FlashAttentionForwardSm100._setup_attributes`。该输入/中间配置 `self.s_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L282)

<a id="body-8a12ebbbeacc8a"></a> `FlashAttentionForwardSm100.correction_loop`。该输入/中间配置 `gO_stage` 从 `gO[None, None, stage] if const_expr(gO is not None) else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2553)

<a id="body-535b7b733922aa"></a> `FlashAttentionForwardSm100.correction_loop`。该输入/中间配置 `gO_stage` 从 `gO[None, None, stage] if const_expr(gO is not None) else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2321)

<a id="body-977b61968715dd"></a> `FlashAttentionForwardSm100.correction_loop`。该输入/中间配置 `stats[stage]` 从 `(row_sum, row_max, acc_O_mn_row_is_zero_or_nan)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2688)

<a id="body-e5a2e9952d7a14"></a> `FlashAttentionForwardSm100.correction_loop`。该输入/中间配置 `stats[stage]` 从 `(row_sum, row_max, acc_O_mn_row_is_zero_or_nan)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2546)

<a id="body-e216c6a0250355"></a> `FlashAttentionForwardSm100.correction_loop`。该输入/中间配置 `stats[stage]` 从 `(row_sum, row_max, acc_O_mn_row_is_zero_or_nan)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2315)

<a id="body-0c8a0a5a0273de"></a> `FlashAttentionForwardSm100.epilogue_s2g`。该输入/中间配置 `gO_stage` 从 `gO[None, None, stage] if const_expr(gO is not None) else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2925)

<a id="body-3b6313e940014d"></a> `FlashAttentionForwardSm100.epilogue_s2g`。该输入/中间配置 `gO_stage` 从 `gO[None, None, stage] if const_expr(gO is not None) else None` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2691)

<a id="body-5556eb2a80d70b"></a> `FlashAttentionForwardSm100.load_KV`。该输入/中间配置 `(stage, phase)` 从 `(producer_state.index, producer_state.phase)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3164)

<a id="body-3b8d55285d2712"></a> `FlashAttentionForwardSm100.load_KV`。该输入/中间配置 `(stage, phase)` 从 `(producer_state.index, producer_state.phase)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3029)

<a id="body-d3dac13c427b76"></a> `FlashAttentionForwardSm100.load_KV`。该输入/中间配置 `(stage, phase)` 从 `(producer_state.index, producer_state.phase)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_fwd_sm100.py#L2764)

<a id="body-a1d862be6a9177"></a> `FlashAttentionForwardSm100Simple.__init__`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L117)

<a id="body-8554ca8c020317"></a> `FlashAttentionForwardSm100Simple.__init__`。该输入/中间配置 `self.q_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L115)

<a id="body-60b7cee3089795"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。该输入/中间配置 `kv_stage` 从 `(224 * 1024 - smem_size_q_o) // smem_size_kv_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L257)

<a id="body-75188ba895a11b"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。该输入/中间配置 `kv_stage` 从 `(224 * 1024 - smem_size_q_o) // smem_size_kv_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L249)

<a id="body-fa404539111402"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。该输入/中间配置 `self.kv_stage` 从 `kv_stage - 3` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L258)

<a id="body-cc954636412cfa"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。该输入/中间配置 `self.s_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L260)

<a id="body-f445020f1046d4"></a> `FlashAttentionForwardSm100Simple._setup_attributes`。该输入/中间配置 `self.s_stage` 从 `2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L252)

<a id="body-6c057b9bd7f26c"></a> `FlashAttentionForwardSm100Simple.correction_loop`。该输入/中间配置 `stats[stage]` 从 `(row_sum, row_max, acc_O_mn_row_is_zero_or_nan)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2082)

<a id="body-5e59c6bcbc4056"></a> `FlashAttentionForwardSm100Simple.correction_loop`。该输入/中间配置 `stats[stage]` 从 `(row_sum, row_max, acc_O_mn_row_is_zero_or_nan)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L1982)

<a id="body-22f53202b9218e"></a> `FlashAttentionForwardSm100Simple.load_KV`。该输入/中间配置 `(stage, phase)` 从 `(producer_state.index, producer_state.phase)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2441)

<a id="body-8511827097174a"></a> `FlashAttentionForwardSm100Simple.load_KV`。该输入/中间配置 `(stage, phase)` 从 `(producer_state.index, producer_state.phase)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_simple.py#L2338)

<a id="body-dba913ea832615"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。该输入/中间配置 `stage_out` 从 `4 * split + 2 * w + i % 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2097)

<a id="body-58526b7276f259"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`。该输入/中间配置 `stage` 从 `4 * split + 2 * wg_half + i % 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2089)

<a id="body-8dcfbd54386c2a"></a> `GemmSm100._compute_stages`。该输入/中间配置 `ab_bytes_per_stage` 从 `cute.size_in_bytes(a_dtype, a_smem_layout_staged_one) + cute.size_in_bytes(b_dtype, b_smem_layout_staged_one)` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2332)

<a id="body-6d87820c829680"></a> `GemmSm100._compute_stages`。该输入/中间配置 `ab_stage` 从 `remaining_bytes // ab_bytes_per_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2360)

<a id="body-26dae2e10faadb"></a> `GemmSm100._compute_stages`。该输入/中间配置 `d_bytes_per_stage` 从 `cute.size_in_bytes(d_dtype, d_smem_layout_staged_one) if d_dtype is not None else 0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2344)

<a id="body-8de4fa945daea0"></a> `GemmSm100._compute_stages`。该输入/中间配置 `epi_bytes_per_stage` 从 `d_bytes_per_stage + epi_smem_bytes.d_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2347)

<a id="body-7d3eab22ed3d8a"></a> `GemmSm100._compute_stages`。该输入/中间配置 `epi_c_stage` 从 `0 if c_dtype is None and (not has_tile_load) else 4 if cute.size(epi_tile[1]) <= 16 else 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2289)

<a id="body-d04b4fc1e3abf8"></a> `GemmSm100._compute_stages`。该输入/中间配置 `epi_stage` 从 `4 if cute.size(epi_tile[1]) <= 16 else 2` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2284)

<a id="body-957f671240b629"></a> `GemmSm100._setup_attributes`。该输入/中间配置 `self.a_prefetch_stage` 从 `0 if not self.gather_A else 2 if varlen_args.mCuSeqlensM is not None else self.ab_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L431)

<a id="body-786a5eb2a70602"></a> `GemmSm100._setup_attributes`。该输入/中间配置 `self.sched_stage` 从 `1` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L430)

<a id="body-accff67bed2fa9"></a> `GemmSm100.kernel`。该输入/中间配置 `acc_stage_idx` 从 `acc_producer_state.phase ^ 1 if const_expr(self.overlap_accum_sf) else acc_producer_state.index` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1489)

<a id="body-d4c6125f25cec7"></a> `GemmSm100.kernel`。该输入/中间配置 `epi_acc_stage` 从 `acc_consumer_state.index if const_expr(not self.overlap_accum_sf) else acc_consumer_state.phase` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1607)

<a id="body-bc106671a17aa8"></a> `dKGemmKernel.kernel`。该输入/中间配置 `sI_read_stage` 从 `(sI_read_stage + 1) % self.num_I_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L982)

<a id="body-ba7400d01b6bce"></a> `dKGemmKernel.kernel`。该输入/中间配置 `sI_read_stage` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L926)

<a id="body-453b53134a606b"></a> `dKGemmKernel.kernel`。该输入/中间配置 `sI_write_stage` 从 `(sI_write_stage + 1) % self.num_I_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L938)

<a id="body-31bda52f3dc05c"></a> `dKGemmKernel.kernel`。该输入/中间配置 `sI_write_stage` 从 `(sI_write_stage + 1) % self.num_I_stage` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L950)

<a id="body-0b7e197caea487"></a> `dKGemmKernel.kernel`。该输入/中间配置 `sI_write_stage` 从 `0` 得到。这是本次函数的取值路径，不能转作硬件额定上限。 [具体调用点](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L927)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)
