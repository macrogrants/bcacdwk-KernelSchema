# cute.copy · 调用时的参数与作用域（5）

以具体 atom、src 和 dst 发出搬运，参与线程与完成协议由该 atom 决定。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a437882fb12908"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`gmem_tiled_copy_LSE`，`tLSEgLSE[None, m, block]`，`tLSEsLSE[None, m, smem_pipe_write_q if cutlass.const_expr(self.num_stages_Q > 1) else 0]`。 [flash_bwd.py 第 1277 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1277)

<a id="args-abdf90b360d1a1"></a> `FlashAttentionBackwardSm80.load_Q_LSE`：`gmem_tiled_copy_Q`，`tQgQ[None, m, None, block]`，`tQsQ[None, m, None, smem_pipe_write_q if cutlass.const_expr(self.num_stages_Q) > 1 else 0]`，`pred=predicate`。 [flash_bwd.py 第 1266 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1266)

<a id="args-2c109317ffdd4f"></a> `FlashAttentionBackwardSm80.load_V`：`gmem_thr_copy`，`tVgV[None, n, None]`，`tVsV[None, n, None]`，`pred=predicate`。 [flash_bwd.py 第 1235 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1235)

<a id="args-57b9659913ed5a"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`gmem_tiled_copy_dO`，`tdOgdO[None, m, None, block]`，`tdOsdO[None, m, None, smem_pipe_write_q if cutlass.const_expr(self.num_stages_dO > 1) else 0]`，`pred=predicate`。 [flash_bwd.py 第 1310 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1310)

<a id="args-bab6b86ef7a1fa"></a> `FlashAttentionBackwardSm80.load_dO_dPsum`：`gmem_tiled_copy_dPsum`，`tdPsumgdPsum[None, m, block]`，`tdPsumsdPsum[None, m, smem_pipe_write_q if cutlass.const_expr(self.num_stages_dO > 1) else 0]`。 [flash_bwd.py 第 1321 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1321)

<a id="args-702dcd794f4911"></a> `FlashAttentionForwardBase.epilogue`：`gmem_tiled_copy_O`，`tOrO[None, rest_m, None]`，`tOgO[None, rest_m, None]`，`pred=tOpO[None, rest_m, None] if const_expr(self.check_hdim_v_oob) else None`。 [flash_fwd.py 第 440 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L440)

<a id="args-f52de00f5ad3a1"></a> `FlashAttentionForwardBase.epilogue`：`smem_copy_atom_O`，`taccOrO`，`taccOsO`。 [flash_fwd.py 第 360 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L360)

<a id="args-0cd83d3abc00ec"></a> `FlashAttentionForwardBase.load_K`：`gmem_tiled_copy`，`tKgK[None, None, None, block]`，`tKsK[None, None, None, smem_pipe_write if const_expr(self.num_stages > 1) else 0]`，`pred=tKpK if const_expr(self.check_hdim_oob) else None`。 [flash_fwd.py 第 521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L521)

<a id="args-291978d1443f0c"></a> `FlashAttentionForwardBase.load_K`：`gmem_tiled_copy`，`tKgK[None, n, None, block]`，`tKsK[None, n, None, smem_pipe_write if const_expr(self.num_stages > 1) else 0]`，`pred=tKpK[None, n, None] if const_expr(self.check_hdim_oob) else None`。 [flash_fwd.py 第 511 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L511)

<a id="args-3adb32db3a8726"></a> `FlashAttentionForwardBase.load_Q`：`gmem_thr_copy`，`tQgQ[None, m, None]`，`tQsQ[None, m, None]`，`pred=tQpQ[None, m, None] if const_expr(self.check_hdim_oob) else None`。 [flash_fwd.py 第 474 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L474)

<a id="args-1db5cb66658800"></a> `FlashAttentionForwardBase.load_V`：`gmem_tiled_copy`，`tVgV[None, None, None, block]`，`tVsV[None, None, None, smem_pipe_write if const_expr(self.num_stages > 1) else 0]`，`pred=tVpV if const_expr(self.check_hdim_v_oob) else None`。 [flash_fwd.py 第 571 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L571)

<a id="args-2b37c791527c87"></a> `FlashAttentionForwardBase.load_V`：`gmem_tiled_copy`，`tVgV[None, n, None, block]`，`tVsV[None, n, None, smem_pipe_write if const_expr(self.num_stages > 1) else 0]`，`pred=predicate`。 [flash_fwd.py 第 562 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L562)

<a id="args-86d8a07e961f05"></a> `FlashAttentionForwardCombine.kernel`：`gmem_thr_copy_LSE`，`mLSE_partial_cur_copy[None, si]`，`tLSEsLSE[None, s, m]`。 [flash_fwd_combine.py 第 431 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L431)

<a id="args-ad8da786b7643c"></a> `FlashAttentionForwardCombine.kernel`：`gmem_thr_copy_O`，`rO[None, m, k]`，`mO_cur_copy[None, k_idx]`。 [flash_fwd_combine.py 第 665 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L665)

<a id="args-2b174b9df86a8e"></a> `FlashAttentionForwardCombine.kernel`：`s2r_tiled_copy_LSE`，`ts2rrLSE`，`ts2rsLSE`。 [flash_fwd_combine.py 第 563 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L563)

<a id="args-593c0cc1f8ca33"></a> `FlashAttentionForwardCombine.kernel`：`s2r_tiled_copy_LSE`，`ts2rsLSE`，`ts2rrLSE`。 [flash_fwd_combine.py 第 510 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L510)

<a id="args-bfea18b1730eff"></a> `FlashAttentionForwardCombine.load_O_partial`：`gmem_tiled_copy_O_partial`，`mO_partial_cur_copy[None, k_idx, split]`，`tOsO_partial_cur[None, m, k]`。 [flash_fwd_combine.py 第 694 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L694)

<a id="args-871f51ef57c53b"></a> `FlashAttentionForwardSm100._store_O_to_gmem`：`gmem_tiled_copy_O`，`tOrO[None, rest_m, None]`，`tOgO[None, rest_m, None]`，`pred=tOpO[None, rest_m, None] if const_expr(self.check_hdim_v_oob) else None`。 [flash_fwd_sm100.py 第 3025 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3025)

<a id="args-f85a64c7d5f73c"></a> `FlashAttentionForwardSm100.correction_epilogue`：`tiled_tmem_load`，`tOtO_t2r_i`，`tOrO_frg`。 [flash_fwd_sm100.py 第 2966 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2966)

<a id="args-eac478032607f0"></a> `FlashAttentionForwardSm100.correction_rescale`：`thr_tmem_load`，`tOtO_t2r_i`，`tOrO_frg`。 [flash_fwd_sm100.py 第 2871 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2871)

<a id="args-3beb2c0fe30fe2"></a> `FlashAttentionForwardSm100.correction_rescale`：`thr_tmem_store`，`tOrO_frg`，`tOtO_r2t_i`。 [flash_fwd_sm100.py 第 2879 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2879)

<a id="args-396482eeca3789"></a> `FlashAttentionForwardSm100.load_KV`：`tma_atom`，`tXgX_cur`，`tXsX_cur`，`tma_bar_ptr=pipeline_kv.producer_get_barrier(producer_state)`。 [flash_fwd_sm100.py 第 3193 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3193)

<a id="args-a738f6e6d0e0f5"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_load`，`tStS_t2r`，`tSrS_t2r`。 [flash_fwd_sm100.py 第 2386 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2386)

<a id="args-ceb2e30efd69ba"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_store`，`tSrP_r2t_f32[None, None, i]`，`tStP_r2t[None, None, i]`。 [flash_fwd_sm100.py 第 2445 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2445)

<a id="args-1868e3d409f9bb"></a> `FlashAttentionForwardSm100Simple._store_O_to_gmem`：`gmem_tiled_copy_O`，`tOrO[None, rest_m, None]`，`tOgO[None, rest_m, None]`。 [flash_fwd_sm100_trace.py 第 2342 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2342)

<a id="args-b44f74fc270784"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`tiled_tmem_load`，`tOtO_t2r_i`，`tOrO_frg`。 [flash_fwd_sm100_trace.py 第 2308 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2308)

<a id="args-1c19459cb69f04"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`thr_tmem_load`，`tOtO_t2r_i`，`tOrO_frg`。 [flash_fwd_sm100_trace.py 第 2211 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2211)

<a id="args-fa8a6e64e75e97"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`thr_tmem_store`，`tOrO_frg`，`tOtO_r2t_i`。 [flash_fwd_sm100_trace.py 第 2219 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2219)

<a id="args-c2066a65fb5b79"></a> `FlashAttentionForwardSm100Simple.load_KV`：`tma_atom`，`tXgX_cur`，`tXsX_cur`，`tma_bar_ptr=pipeline_kv.producer_get_barrier(producer_state)`。 [flash_fwd_sm100_trace.py 第 2450 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2450)

<a id="args-d46247b923248b"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`thr_tmem_load`，`tStS_t2r`，`tSrS_t2r`。 [flash_fwd_sm100_trace.py 第 1845 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1845)

<a id="args-d723b8010ab1da"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`thr_tmem_store`，`tSrP_r2t_f32[None, None, i]`，`tStP_r2t[None, None, i]`。 [flash_fwd_sm100_trace.py 第 1889 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1889)

<a id="args-e705c1c6b68547"></a> `FlashAttentionForwardSm80.kernel.preprocess_Q`：`smem_thr_copy_Q`，`tSsQ`，`tSrQ_copy_view`。 [flash_fwd.py 第 968 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L968)

<a id="args-b534128a0ffb2c"></a> `FlashAttentionForwardSm90.first_half_block_overlap`：`smem_copy_params.smem_thr_copy_P`，`tPrP`，`smem_copy_params.tPsP`。 [flash_fwd_sm90.py 第 1313 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1313)

<a id="args-235713436590ad"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`smem_copy_params.smem_thr_copy_P`，`tPrP`，`smem_copy_params.tPsP`。 [flash_fwd_sm90.py 第 1396 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1396)

<a id="args-40d4d062e346d0"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`smem_copy_params.smem_thr_copy_P`，`tPrP`，`smem_copy_params.tPsP`。 [flash_fwd_sm90.py 第 1468 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1468)

<a id="args-e05226455681cf"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`thr_tiled_copy_O_r2g`，`tOrOs_r2g[split]`，`tOgO[None, None, None, split]`。 [flash_fwd_mla_sm100.py 第 3099 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3099)

<a id="args-ead9a1917d307b"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`thr_tiled_copy_O_r2g`，`tOrOs_r2g[split]`，`tOsO[None, None, None, sO_idx]`。 [flash_fwd_mla_sm100.py 第 3111 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3111)

<a id="args-b28868ca835b13"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`thr_tmem_load_O`，`tOtOs_t2r[split]`，`tOrOs_t2r[split]`。 [flash_fwd_mla_sm100.py 第 3087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3087)

<a id="args-adaf9fd3c2ab1c"></a> `FlashAttentionMLAForwardSm100.correction_rescale`：`thr_tmem_load`，`tOtO_t2r_cur`，`tOrO_t2r_frg`。 [flash_fwd_mla_sm100.py 第 3154 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3154)

<a id="args-4175fa0e7a71be"></a> `FlashAttentionMLAForwardSm100.correction_rescale`：`thr_tmem_store`，`tOrO_t2r_frg`，`tOtO_r2t_cur`。 [flash_fwd_mla_sm100.py 第 3159 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3159)

<a id="args-15dd2932f2e7c7"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`paged_kv_manager.gmem_tiled_copy_KV`，`mX_cur_copy_ki`，`tXsX_k`，`pred=should_load`。 [flash_fwd_mla_sm100.py 第 1821 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1821)

<a id="args-228af863c23ecf"></a> `FlashAttentionMLAForwardSm100.load_inner`：`tma_atom`，`tXgX`，`tXsX`，`tma_bar_ptr=tma_bar_ptr`。 [flash_fwd_mla_sm100.py 第 2148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2148)

<a id="args-715198eeb84a9b"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`smem_store_thr`，`rP_smem_view`，`sP_smem_view[None, None, None, producer_state_P.index]`。 [flash_fwd_mla_sm100.py 第 2851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2851)

<a id="args-91883be45b3e8e"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`tmem_load_thr`，`tStS_t2r_staged[stage]`，`tSrS_t2r`。 [flash_fwd_mla_sm100.py 第 2797 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2797)

<a id="args-3c78f4af5f6f0d"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tiled_copy_r2s`，`rPt_copy_view`，`tRS_sdSt_cur`。 [flash_bwd_mla_sm100.py 第 1927 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1927)

<a id="args-bc35bf2d4907f7"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tiled_copy_r2s`，`rPt_copy_view`，`tSR_sPt_cur`。 [flash_bwd_mla_sm100.py 第 1885 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1885)

<a id="args-9de3b4238e4f76"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tiled_copy_s2r`，`tSR_sPt_cur`，`rPt_copy_view`。 [flash_bwd_mla_sm100.py 第 1866 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1866)

<a id="args-e6f1adc1620ed6"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tiled_copy_t2r`，`tdPtdP_t2r`，`tdPrdP_t2r`。 [flash_bwd_mla_sm100.py 第 1903 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1903)

<a id="args-c1c7ebb33fb546"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tiled_copy_r2s`，`tRS_rdV_cur`，`tRS_sdV[None, None, None, stage]`。 [flash_bwd_mla_sm100.py 第 2090 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2090)

<a id="args-17f872da0acfcd"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tiled_copy_s2r`，`tSR_sdV[None, None, None, stage_out]`，`tSR_rdV[None, None, None, w]`。 [flash_bwd_mla_sm100.py 第 2098 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2098)

<a id="args-f3ed6501bd307e"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tiled_copy_t2r`，`tdVtdV_t2r[None, None, i]`，`tdVrdV_cur`。 [flash_bwd_mla_sm100.py 第 2085 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2085)

<a id="args-584f3f3e1779d8"></a> `FlashAttentionSparseMLABackwardSm100.load_inner`：`copy_atom`，`tXgX`，`tXsX`，`mbar_ptr=mbar_ptr`。 [flash_bwd_mla_sm100.py 第 1492 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1492)

<a id="args-7619032334a5b7"></a> `FlashAttentionSparseMLABackwardSm100.load_inner`：`copy_atom`，`tXgX`，`tXsX`，`tma_bar_ptr=mbar_ptr`。 [flash_bwd_mla_sm100.py 第 1494 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1494)

<a id="args-e1a78233ef4a36"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_async`，`tRgR`，`tRsR`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L363)

<a id="args-8b9f49967d22ae"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 362 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L362)

<a id="args-4e5fe061659952"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_store`，`tXrO`，`tRgO`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 388 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L388)

<a id="args-2e8555d45e005a"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_store`，`tXrO`，`tXgO`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L411)

<a id="args-b8ddc69cef9fb6"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_sync`，`tRgR`，`tRrR`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L377)

<a id="args-8832a38984d7c1"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_sync`，`tWgW`，`tWrW`，`pred=tWpW`。 [fused_add_rmsnorm.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L366)

<a id="args-aa59db0590f7fe"></a> `FusedAddRMSNormKernel.kernel`：`copy_atom_sync`，`tXgX`，`tXrX`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L376)

<a id="args-c30b9acf103da5"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_async`，`tRgR`，`tRsR`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 685 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L685)

<a id="args-8cf42ed10881cc"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_async`，`tXgX`，`tXsX`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 684 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L684)

<a id="args-e71c27170f1fce"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_store`，`tRrO`，`tRgO`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L710)

<a id="args-c8f82598e8be95"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_sync`，`tRgR`，`tRrR`，`pred=tXpX`。 [fused_add_rmsnorm.py 第 699 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L699)

<a id="args-5f6b347fcaa97a"></a> `FusedAddRMSNormQuantKernel.kernel`：`copy_atom_sync`，`tWgW`，`tWrW`，`pred=tWpW`。 [fused_add_rmsnorm.py 第 688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L688)

[返回cute.copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
