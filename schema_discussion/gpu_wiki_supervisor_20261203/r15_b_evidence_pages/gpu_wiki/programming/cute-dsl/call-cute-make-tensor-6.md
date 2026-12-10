# cute.make_tensor · 调用时的参数与作用域（6）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-db32da99e579f1"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`sVaccum_ptr`，`sdVaccum_layout`。 [flash_bwd_sm90.py 第 1721 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1721)

<a id="args-260287e43f2ef8"></a> `FlashAttentionBackwardSm90.mma_one_m_block`：`acc_dQ.iterator`，`cute.make_layout(tdQsdQaccum.shape)`。 [flash_bwd_sm90.py 第 1592 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1592)

<a id="args-f6d65172ec1293"></a> `FlashAttentionForwardBase.epilogue`：`gLSE.iterator`，`gLSE_expanded_layout`。 [flash_fwd.py 第 375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L375)

<a id="args-e911adae897e93"></a> `FlashAttentionForwardCombine.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=LSE_layout_transpose)`。 [flash_fwd_combine.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L255)

<a id="args-576c11e5be7489"></a> `FlashAttentionForwardCombine.__call__`：`mLSE_partial.iterator`，`cute.select(mLSE_partial.layout, mode=LSE_partial_layout_transpose)`。 [flash_fwd_combine.py 第 248 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L248)

<a id="args-667ddc7337bb25"></a> `FlashAttentionForwardCombine.__call__`：`mO.iterator`，`cute.select(mO.layout, mode=O_layout_transpose)`。 [flash_fwd_combine.py 第 244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L244)

<a id="args-95014040db3f52"></a> `FlashAttentionForwardCombine.__call__`：`mO_partial.iterator`，`cute.select(mO_partial.layout, mode=O_partial_layout_transpose)`。 [flash_fwd_combine.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L240)

<a id="args-f0ca11d1749065"></a> `FlashAttentionForwardCombine.load_O_partial`：`o_gmem_ptr`，`cute.slice_(mO_cur_partial_layout, (0, None, None, 0))`。 [flash_fwd_combine.py 第 687 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L687)

<a id="args-35dc80afb22fb4"></a> `FlashAttentionForwardSm100.__call__`：`mLSE.iterator`，`cute.make_layout(shape_LSE_packed, stride=stride_LSE_packed)`。 [flash_fwd_sm100.py 第 597 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L597)

<a id="args-6674653eeed994"></a> `FlashAttentionForwardSm100.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=LSE_layout_transpose)`。 [flash_fwd_sm100.py 第 432 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L432)

<a id="args-91d7fa6ab70e62"></a> `FlashAttentionForwardSm100.__call__`：`mO.iterator`，`cute.make_layout(shape_O_packed, stride=stride_O_packed)`。 [flash_fwd_sm100.py 第 583 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L583)

<a id="args-3049e369035c96"></a> `FlashAttentionForwardSm100.__call__`：`mO.iterator`，`cute.select(mO.layout, mode=O_layout_transpose)`。 [flash_fwd_sm100.py 第 428 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L428)

<a id="args-ff58e2200f5d33"></a> `FlashAttentionForwardSm100.__call__`：`mQ.iterator`，`cute.make_layout(shape_Q_packed, stride=stride_Q_packed)`。 [flash_fwd_sm100.py 第 568 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L568)

<a id="args-7ea1957da5d6d9"></a> `FlashAttentionForwardSm100.__call__`：`mQ.iterator`，`cute.select(mQ.layout, mode=Q_layout_transpose)`。 [flash_fwd_sm100.py 第 399 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L399)

<a id="args-6e982e577402bb"></a> `FlashAttentionForwardSm100.__call__`：`mV.iterator`，`cute.select(mV.layout, mode=V_layout_transpose)`。 [flash_fwd_sm100.py 第 442 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L442)

<a id="args-cf3e9f631e2b97"></a> `FlashAttentionForwardSm100.__call__`：`t.iterator`，`cute.select(t.layout, mode=KV_layout_transpose)`。 [flash_fwd_sm100.py 第 407 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L407)

<a id="args-a728eef31cc899"></a> `FlashAttentionForwardSm100.correction_loop`：`lse_gmem_ptr`，`(1,)`。 [flash_fwd_sm100.py 第 2664 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2664)

<a id="args-8d03dc3cf2c14b"></a> `FlashAttentionForwardSm100.correction_loop`：`tStS.iterator + self.tmem_vec_offset[stage]`，`tStScale_layout`。 [flash_fwd_sm100.py 第 2513 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2513)

<a id="args-9be012f2b328d5"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOtO_r2t.iterator + i * corr_tile_size`，`tOtO_r2t.layout`。 [flash_fwd_sm100.py 第 2876 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2876)

<a id="args-9112d67805b86b"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOtO_t2r.iterator + i * corr_tile_size`，`tOtO_t2r.layout`。 [flash_fwd_sm100.py 第 2868 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2868)

<a id="args-e86018f1bd5552"></a> `FlashAttentionForwardSm100.kernel`：`cute.recast_ptr(sK.iterator, sV_layout.inner)`，`sV_layout.outer`。 [flash_fwd_sm100.py 第 1083 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1083)

<a id="args-5cb0648e5d9f5a"></a> `FlashAttentionForwardSm100.kernel`：`cute.recast_ptr(sQ.iterator, sO_layout.inner, self.o_dtype)`，`sO_layout.outer`。 [flash_fwd_sm100.py 第 1089 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1089)

<a id="args-1fef01d1657fb6"></a> `FlashAttentionForwardSm100.kernel`：`tOrP.iterator + self.tmem_p_offset[0] * tP_width_ratio`，`cute.append(tOrP.layout, cute.make_layout((self.s_stage,), stride=(tP_stage_stride,)))`。 [flash_fwd_sm100.py 第 1116 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1116)

<a id="args-ae85d12af2b141"></a> `FlashAttentionForwardSm100.kernel`：`tOtO.iterator + self.tmem_o_offset[0]`，`tOtO.layout`。 [flash_fwd_sm100.py 第 1107 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1107)

<a id="args-498f5bf4871916"></a> `FlashAttentionForwardSm100.kernel`：`tStS.iterator`，`tP_layout.outer`。 [flash_fwd_sm100.py 第 1108 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1108)

<a id="args-ab929f0a62be45"></a> `FlashAttentionForwardSm100.load_Q_non_tma`：`sQ_stage.iterator`，`cute.make_layout((sQ_stage.shape[0][0], (sQ_stage.shape[0][1], sQ_stage.shape[2])), stride=(sQ_stage.stride[0][0], (sQ_stage.stride[0][1], sQ_stage.stride[2])))`。 [flash_fwd_sm100.py 第 3002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3002)

<a id="args-0ea7deb873b5ff"></a> `FlashAttentionForwardSm100.offset_kv_smem`：`sX.iterator + offset`，`sX.layout`。 [flash_fwd_sm100.py 第 3213 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3213)

<a id="args-a1b22fdf68c848"></a> `FlashAttentionForwardSm100.softmax_loop`：`tSAcc.iterator + self.tmem_s_to_p_offset`，`tStP_layout`。 [flash_fwd_sm100.py 第 1978 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1978)

<a id="args-6b92ba481caa67"></a> `FlashAttentionForwardSm100.softmax_step`：`cute.recast_ptr(tSrP_r2t_f32.iterator, dtype=self.q_dtype)`，`tSrS_t2r.layout`。 [flash_fwd_sm100.py 第 2429 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2429)

<a id="args-308a1d505dd7e9"></a> `FlashAttentionForwardSm100Simple.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=LSE_layout_transpose)`。 [flash_fwd_sm100_trace.py 第 320 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L320)

<a id="args-8a3fcc953c11ae"></a> `FlashAttentionForwardSm100Simple.__call__`：`mO.iterator`，`cute.select(mO.layout, mode=O_layout_transpose)`。 [flash_fwd_sm100_trace.py 第 316 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L316)

<a id="args-831228ef11a690"></a> `FlashAttentionForwardSm100Simple.__call__`：`mQ.iterator`，`cute.select(mQ.layout, mode=Q_layout_transpose)`。 [flash_fwd_sm100_trace.py 第 302 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L302)

<a id="args-d29621ecd1875b"></a> `FlashAttentionForwardSm100Simple.__call__`：`mV.iterator`，`cute.select(mV.layout, mode=V_layout_transpose)`。 [flash_fwd_sm100_trace.py 第 328 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L328)

<a id="args-4ef24870b826a7"></a> `FlashAttentionForwardSm100Simple.__call__`：`t.iterator`，`cute.select(t.layout, mode=KV_layout_transpose)`。 [flash_fwd_sm100_trace.py 第 308 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L308)

<a id="args-bb7828f0b00029"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tStS.iterator + self.tmem_vec_offset[stage]`，`tStScale_layout`。 [flash_fwd_sm100_trace.py 第 1956 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1956)

<a id="args-dae317c189290f"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOtO_r2t.iterator + i * corr_tile_size`，`tOtO_r2t.layout`。 [flash_fwd_sm100_trace.py 第 2216 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2216)

<a id="args-700bf6a7ad4717"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOtO_t2r.iterator + i * corr_tile_size`，`tOtO_t2r.layout`。 [flash_fwd_sm100_trace.py 第 2208 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2208)

<a id="args-8ae9a394750175"></a> `FlashAttentionForwardSm100Simple.kernel`：`cute.recast_ptr(sK.iterator, sV_layout.inner)`，`sV_layout.outer`。 [flash_fwd_sm100_trace.py 第 815 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L815)

<a id="args-618d94e3140327"></a> `FlashAttentionForwardSm100Simple.kernel`：`cute.recast_ptr(sQ.iterator, sO_layout.inner, self.o_dtype)`，`sO_layout.outer`。 [flash_fwd_sm100_trace.py 第 821 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L821)

<a id="args-29b52fbdd35c8b"></a> `FlashAttentionForwardSm100Simple.kernel`：`tOrP.iterator + self.tmem_p_offset[0] * tP_width_ratio`，`cute.append(tOrP.layout, cute.make_layout((self.s_stage,), stride=(tP_stage_stride,)))`。 [flash_fwd_sm100_trace.py 第 848 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L848)

<a id="args-fbe3aeec61f602"></a> `FlashAttentionForwardSm100Simple.kernel`：`tOtO.iterator + self.tmem_o_offset[0]`，`tOtO.layout`。 [flash_fwd_sm100_trace.py 第 839 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L839)

<a id="args-ec2a18ca49b1da"></a> `FlashAttentionForwardSm100Simple.kernel`：`tStS.iterator`，`tP_layout.outer`。 [flash_fwd_sm100_trace.py 第 840 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L840)

<a id="args-2894e7aaeb56c1"></a> `FlashAttentionForwardSm100Simple.load`：`gQ.iterator`，`cute.select(gQ.layout, mode=[0, 2, 1])`。 [flash_fwd_sm100_trace.py 第 1073 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1073)

<a id="args-61585959f063db"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tSAcc.iterator + self.tmem_s_to_p_offset`，`tStP_layout`。 [flash_fwd_sm100_trace.py 第 1614 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1614)

<a id="args-e4342c0ae1b47e"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`cute.recast_ptr(tSrP_r2t_f32.iterator, dtype=self.q_dtype)`，`tSrS_t2r.layout`。 [flash_fwd_sm100_trace.py 第 1873 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1873)

<a id="args-3f280c437dc6be"></a> `FlashAttentionForwardSm80.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=LSE_layout_transpose)`。 [flash_fwd.py 第 676 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L676)

<a id="args-c48d2a9fb4f7e9"></a> `FlashAttentionForwardSm80.__call__`：`t.iterator`，`cute.select(t.layout, mode=KV_layout_transpose)`。 [flash_fwd.py 第 671 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L671)

<a id="args-66db68ee2e7fb2"></a> `FlashAttentionForwardSm80.__call__`：`t.iterator`，`cute.select(t.layout, mode=QO_layout_transpose)`。 [flash_fwd.py 第 667 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L667)

<a id="args-4222a8e54d44a5"></a> `FlashAttentionForwardSm80.kernel`：`cute.recast_ptr(sQ.iterator, dtype=self.dtype)`，`sV_layout`。 [flash_fwd.py 第 842 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L842)

<a id="args-651be65eb1764b"></a> `FlashAttentionForwardSm80.kernel`：`sQ.iterator`，`sO_layout`。 [flash_fwd.py 第 1067 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1067)

<a id="args-ae76b9db65d1bb"></a> `FlashAttentionMLAForwardSm100.__call__`：`mIndexTopk.iterator`，`cute.select(mIndexTopk.layout, mode=topk_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 428 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L428)

<a id="args-cb69036e67fec4"></a> `FlashAttentionMLAForwardSm100.__call__`：`mLSE.iterator`，`cute.select(mLSE.layout, mode=LSE_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L437)

<a id="args-819859a332f13b"></a> `FlashAttentionMLAForwardSm100.__call__`：`mRowMax.iterator`，`cute.select(mRowMax.layout, mode=rowmax_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 445 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L445)

<a id="args-83c76c0d81aa3c"></a> `FlashAttentionMLAForwardSm100.__call__`：`mV.iterator`，`cute.select(mV.layout, mode=V_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 424 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L424)

<a id="args-cb4db25f9ae10b"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.iterator`，`cute.make_layout(mX.shape, stride=new_stride(mX))`。 [flash_fwd_mla_sm100.py 第 398 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L398)

<a id="args-db2a29bfb9470f"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=KV_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 416 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L416)

<a id="args-8c503f673137d5"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=QO_layout_transpose)`。 [flash_fwd_mla_sm100.py 第 410 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L410)

<a id="args-61a79fca730b59"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`mX_cur_copy_ki.iterator`，`tXsX_k.layout`。 [flash_fwd_mla_sm100.py 第 1820 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1820)

<a id="args-f179578d5a8933"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`x_gmem_ptr`，`cute.make_layout((head_dim,))`。 [flash_fwd_mla_sm100.py 第 1813 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1813)

<a id="args-00ee0a2d60737e"></a> `FlashAttentionMLAForwardSm100.kernel`：`cute.recast_ptr(sO_iterator, sO_layout.inner, self.dtype_O)`，`sO_layout.outer`。 [flash_fwd_mla_sm100.py 第 943 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L943)

<a id="args-3e87ce32f96acf"></a> `FlashAttentionMLAForwardSm100.kernel`：`tmem_ptr`，`tStS_fake.layout`。 [flash_fwd_mla_sm100.py 第 1130 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1130)

<a id="args-c303bd35e6f6df"></a> `FlashAttentionMLAForwardSm100.kernel`：`tmem_ptr + self.tmem_offset_O0`，`tOtO0_fake.layout`。 [flash_fwd_mla_sm100.py 第 1131 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1131)

<a id="args-e7425893422545"></a> `FlashAttentionMLAForwardSm100.kernel`：`tmem_ptr + self.tmem_offset_O1`，`tOtO1_fake.layout`。 [flash_fwd_mla_sm100.py 第 1132 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1132)

<a id="args-b27c6a94ee3aa9"></a> `FlashAttentionMLAForwardSm100.load`：`gV.iterator`，`cute.select(gV.layout, mode=[0, 1, 3, 2])`。 [flash_fwd_mla_sm100.py 第 1971 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1971)

<a id="args-788d8a5bba7a32"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mIndexTopk.iterator`，`cute.select(mIndexTopk.layout, mode=topk_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 413 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L413)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
