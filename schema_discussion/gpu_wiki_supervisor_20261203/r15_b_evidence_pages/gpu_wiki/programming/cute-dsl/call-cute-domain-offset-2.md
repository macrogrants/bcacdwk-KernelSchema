# cute.domain_offset · 调用时的参数与作用域（2）

将逻辑访问域平移指定坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-722c6dd43f3e16"></a> `FFPAAttnFwdSm90SplitD.apply_score_mod`：`(m_block * self.tile_m, n_block * self.tile_n)`，`cS`。 [_fwd_d512_sm90.py 第 1861 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1861)

<a id="args-64ac00addb4864"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`(seqlen.offset_k, 0)`，`mK[None, None, num_head_kv]`。 [_fwd_generic_sm80.py 第 1357 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1357)

<a id="args-82a19b4354d567"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`(seqlen.offset_k, 0)`，`mV[None, None, num_head_kv]`。 [_fwd_generic_sm80.py 第 1359 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1359)

<a id="args-88043189b0a4c9"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`(seqlen.offset_q, 0)`，`mO[None, None, head_idx]`。 [_fwd_generic_sm80.py 第 1351 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1351)

<a id="args-9cad11f1592b5c"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`(seqlen.offset_q, 0)`，`mQ[None, None, head_idx]`。 [_fwd_generic_sm80.py 第 1349 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1349)

<a id="args-fb4e77ad19d12a"></a> `FlashAttentionBackwardPostprocess.kernel`：`(padded_offset_q * self.tile_hdim,)`，`mdQaccum[head_idx, None]`。 [flash_bwd_postprocess.py 第 353 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L353)

<a id="args-2a7d0effcdf567"></a> `FlashAttentionBackwardPostprocess.kernel`：`(seqlen.offset_q, 0)`，`mdQ[None, head_idx, None]`。 [flash_bwd_postprocess.py 第 352 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L352)

<a id="args-c7c696679d1230"></a> `FlashAttentionBackwardSm100.apply_score_mod`：`(cluster_n_block * cluster_tile_n, m_block * self.tile_m)`，`cS`。 [flash_bwd_sm100.py 第 2765 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2765)

<a id="args-28ceacb5a7d1d5"></a> `FlashAttentionBackwardSm100.apply_score_mod`：`(n_block * self.tile_n, m_block * self.tile_m)`，`cS`。 [flash_bwd_sm100.py 第 2758 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L2758)

<a id="args-90a557b34d8861"></a> `FlashAttentionBackwardSm100.compute_loop`：`(cluster_n_block * cluster_tile_n, m_block * self.tile_m)`，`cS_bwd`。 [flash_bwd_sm100.py 第 3202 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3202)

<a id="args-d98ecf142e26ec"></a> `FlashAttentionBackwardSm100.compute_loop`：`(n_block * self.tile_n, m_block * self.tile_m)`，`cS_bwd`。 [flash_bwd_sm100.py 第 3191 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/flash_bwd_sm100.py#L3191)

<a id="args-66347b0e54d0af"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`(seqlen.padded_offset_q * self.tile_hdim,)`，`mdQaccum[None, head_idx]`。 [flash_bwd_sm100.py 第 3519 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3519)

<a id="args-5d0d88ba5d9f44"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`(seqlen.padded_offset_k * tile_hdim,)`，`mdKV[None, head_idx_kv]`。 [flash_bwd_sm100.py 第 3911 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3911)

<a id="args-5b7217084d869a"></a> `FlashAttentionBackwardSm100.load`：`(0, seqlen.offset_k, 0)`，`mKt`。 [flash_bwd_sm100.py 第 1784 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1784)

<a id="args-f28c7c97caf088"></a> `FlashAttentionBackwardSm100.load`：`(0, seqlen.offset_q)`，`mdO[None, None, head_idx]`。 [flash_bwd_sm100.py 第 1766 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1766)

<a id="args-537b3513357cb3"></a> `FlashAttentionBackwardSm100.load`：`(0, seqlen.offset_q, 0)`，`mQt`。 [flash_bwd_sm100.py 第 1777 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1777)

<a id="args-0627ba3752f526"></a> `FlashAttentionBackwardSm100.load`：`(seqlen.offset_q, 0, 0)`，`mdOt`。 [flash_bwd_sm100.py 第 1778 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1778)

<a id="args-603e9cf44da01d"></a> `FlashAttentionBackwardSm80.epilogue`：`(padded_offset_k * self.head_dim_padded,)`，`mdK[head_idx_kv, None]`。 [flash_bwd.py 第 1162 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1162)

<a id="args-c4263d84e623e5"></a> `FlashAttentionBackwardSm80.epilogue`：`(padded_offset_k * self.head_dim_v_padded,)`，`mdV[head_idx_kv, None]`。 [flash_bwd.py 第 1163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1163)

<a id="args-1748d0d46e0688"></a> `FlashAttentionBackwardSm80.epilogue`：`(seqlen.offset_k, 0)`，`t[None, head_idx_kv, None]`。 [flash_bwd.py 第 1100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1100)

<a id="args-0bf2af1993db46"></a> `FlashAttentionBackwardSm80.kernel`：`(padded_offset_q * self.head_dim_padded,)`，`mdQaccum[head_idx, None]`。 [flash_bwd.py 第 572 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L572)

<a id="args-9b18163fe06a13"></a> `FlashAttentionBackwardSm80.kernel`：`(padded_offset_q,)`，`mLSE[head_idx, None]`。 [flash_bwd.py 第 569 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L569)

<a id="args-64caf17ea5cc1b"></a> `FlashAttentionBackwardSm80.kernel`：`(padded_offset_q,)`，`mdPsum[head_idx, None]`。 [flash_bwd.py 第 571 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L571)

<a id="args-4f7832ee9cc9d2"></a> `FlashAttentionBackwardSm80.kernel`：`(seqlen.offset_k, 0)`，`t[None, head_idx_kv, None]`。 [flash_bwd.py 第 578 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L578)

<a id="args-c9d0b0ddb2f9a8"></a> `FlashAttentionBackwardSm80.kernel`：`(seqlen.offset_q, 0)`，`mQ[None, head_idx, None]`。 [flash_bwd.py 第 568 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L568)

<a id="args-33755c41923718"></a> `FlashAttentionBackwardSm80.kernel`：`(seqlen.offset_q, 0)`，`mdO[None, head_idx, None]`。 [flash_bwd.py 第 570 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L570)

<a id="args-f7ceb3ad54e786"></a> `FlashAttentionBackwardSm90.apply_score_mod`：`(n_block * self.tile_n, m_block * self.tile_m) if self.SdP_swapAB else (m_block * self.tile_m, n_block * self.tile_n)`，`cS`。 [flash_bwd_sm90.py 第 1033 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1033)

<a id="args-956549fe57a037"></a> `FlashAttentionBackwardSm90.apply_score_mod_bwd`：`(n_block * self.tile_n, m_block * self.tile_m) if self.SdP_swapAB else (m_block * self.tile_m, n_block * self.tile_n)`，`cS`。 [flash_bwd_sm90.py 第 1076 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1076)

<a id="args-1d6bf149cedf75"></a> `FlashAttentionBackwardSm90.dQaccum_store`：`(seqlen.padded_offset_q * self.tile_hdim,)`，`mdQaccum[None, head_idx]`。 [flash_bwd_sm90.py 第 1796 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1796)

<a id="args-287e14ebf62f02"></a> `FlashAttentionForwardCombine.kernel`：`(offset, 0)`，`mLSE`。 [flash_fwd_combine.py 第 580 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L580)

<a id="args-84a2281f805136"></a> `FlashAttentionForwardCombine.kernel`：`(offset, 0, 0)`，`mO`。 [flash_fwd_combine.py 第 651 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L651)

<a id="args-693a9b6d0fc091"></a> `FlashAttentionForwardSm100.apply_score_mod`：`(m_block * self.m_block_size, n_block * self.n_block_size)`，`cS`。 [flash_fwd_sm100.py 第 3257 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3257)

<a id="args-a357684ad86e4f"></a> `FlashAttentionForwardSm100.correction_loop`：`(offset,)`，`mLSE[None, head_idx, split_idx]`。 [flash_fwd_sm100.py 第 2777 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2777)

<a id="args-41925b53b8db94"></a> `FlashAttentionForwardSm100.correction_loop`：`(offset,)`，`mLSE[None, head_idx]`。 [flash_fwd_sm100.py 第 2781 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2781)

<a id="args-3dddb32f51cc10"></a> `FlashAttentionForwardSm100.load`：`(0, seqlen.offset_k)`，`mV[None, None, head_idx_kv]`。 [flash_fwd_sm100.py 第 1400 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1400)

<a id="args-1055b321fca516"></a> `FlashAttentionForwardSm100.load`：`(seqlen.offset_k, 0)`，`mK[None, None, head_idx_kv]`。 [flash_fwd_sm100.py 第 1397 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1397)

<a id="args-3e2f2ed08a748c"></a> `FlashAttentionForwardSm80.apply_score_mod`：`(m_block * self.tile_m, n_block * self.tile_n)`，`cS`。 [flash_fwd.py 第 1211 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1211)

<a id="args-cb1814c3a44eee"></a> `FlashAttentionForwardSm80.kernel`：`(seqlen.offset_k, 0)`，`mK[None, None, num_head_kv]`。 [flash_fwd.py 第 826 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L826)

<a id="args-b2af21b85b6a23"></a> `FlashAttentionForwardSm80.kernel`：`(seqlen.offset_k, 0)`，`mV[None, None, num_head_kv]`。 [flash_fwd.py 第 827 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L827)

<a id="args-8096f9c2a123c1"></a> `FlashAttentionForwardSm80.kernel`：`(seqlen.offset_q, 0)`，`mQ[None, None, num_head]`。 [flash_fwd.py 第 821 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L821)

<a id="args-628e370f315c78"></a> `FlashAttentionForwardSm90.apply_score_mod`：`(m_block * self.tile_m, n_block * self.tile_n)`，`cS`。 [flash_fwd_sm90.py 第 1505 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1505)

<a id="args-90b38e7e797478"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`(lse_offset,)`，`mLSE[None, head_idx]`。 [flash_fwd_mla_sm100.py 第 3068 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3068)

<a id="args-c85457a39e29f4"></a> `FlashAttentionMLAForwardSm100.load`：`(0, seqlen.offset_k)`，`mVt[None, None, head_idx_kv]`。 [flash_fwd_mla_sm100.py 第 1961 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1961)

<a id="args-0ee4b3e93d4ddb"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`(0, seqlen.offset_k)`，`mVt[None, None, head_idx_kv]`。 [flash_fwd_mla_sm100.py 第 1480 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1480)

<a id="args-15718e5c257f94"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`(q_offset, 0)`，`mRowMax[None, None, head_idx]`。 [flash_fwd_mla_sm100.py 第 2595 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2595)

<a id="args-c1f8c70b3b5ee0"></a> `FlashAttentionSparseMLABackwardSm100.load`：`offset`，`mQvt[None, None, head_idx]`。 [flash_bwd_mla_sm100.py 第 1360 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1360)

<a id="args-9a58be25934ec1"></a> `FlashAttentionSparseMLABackwardSm100.load`：`offset`，`mdOt[None, None, head_idx]`。 [flash_bwd_mla_sm100.py 第 1359 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1359)

<a id="args-ea2ac2a467af5c"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`(cutlass.Int32(0), chunk_offset)`，`tma_o.tma_tensor[None, None, head_idx]`。 [gated_delta_net_chunked.py 第 3614 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3614)

<a id="args-44d570f2d3562b"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`(chunk_offset,)`，`beta[None, head_idx]`。 [gated_delta_net_chunked.py 第 1834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1834)

<a id="args-061061035ae232"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`(chunk_offset,)`，`cute.make_identity_tensor(gate[None, head_idx].shape)`。 [gated_delta_net_chunked.py 第 1831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1831)

<a id="args-f8a70864ddff6e"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`(chunk_offset,)`，`gate[None, head_idx]`。 [gated_delta_net_chunked.py 第 1830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1830)

<a id="args-53cd7350540e33"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`(chunk_offset, cutlass.Int32(0))`，`tma_k.tma_tensor[None, None, head_idx]`。 [gated_delta_net_chunked.py 第 1712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1712)

<a id="args-e9ae8953b2d41d"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`(chunk_offset, cutlass.Int32(0))`，`tma_q.tma_tensor[None, None, head_idx]`。 [gated_delta_net_chunked.py 第 1744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1744)

<a id="args-d81ee53867f443"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`(cutlass.Int32(0), chunk_offset)`，`tma_v.tma_tensor[None, None, head_idx]`。 [gated_delta_net_chunked.py 第 1773 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1773)

<a id="args-06bcce25a9f1bf"></a> `KDAChunkwise.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_o`。 [kda_fully_fused_sm100_wip.py 第 4057 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4057)

<a id="args-0c6eece14fc222"></a> `KDAChunkwise.kernel`：`(0, tok_offset, (0, 0))`，`tma_tensor_v`。 [kda_fully_fused_sm100_wip.py 第 1530 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1530)

<a id="args-0f5b261cc595d8"></a> `KDAChunkwise.kernel`：`(tok_offset, (0, 0))`，`beta`。 [kda_fully_fused_sm100_wip.py 第 4150 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4150)

<a id="args-d016e7734dbdae"></a> `KDAChunkwise.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_g`。 [kda_fully_fused_sm100_wip.py 第 1531 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1531)

<a id="args-143ba2c9793d0f"></a> `KDAChunkwise.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_k`。 [kda_fully_fused_sm100_wip.py 第 1529 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1529)

<a id="args-d91089073a4c50"></a> `KDAChunkwise.kernel`：`(tok_offset, 0, (0, 0))`，`tma_tensor_q`。 [kda_fully_fused_sm100_wip.py 第 1528 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1528)

<a id="args-1ebf7d9d7352ea"></a> `LinearAttentionChunkwiseDecay.kernel`：`(0, bos, 0)`，`tma_tensor_o`。 [lightning_attn_sm100.py 第 2043 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2043)

<a id="args-f8920307990fc8"></a> `LinearAttentionChunkwiseDecay.kernel`：`(0, bos, 0)`，`tma_tensor_v`。 [lightning_attn_sm100.py 第 1270 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1270)

<a id="args-a2db9309fad3d9"></a> `LinearAttentionChunkwiseDecay.kernel`：`(bos, 0, 0)`，`tma_tensor_k`。 [lightning_attn_sm100.py 第 1268 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1268)

<a id="args-f9dc5cf053f1a6"></a> `LinearAttentionChunkwiseDecay.kernel`：`(bos, 0, 0)`，`tma_tensor_q`。 [lightning_attn_sm100.py 第 1266 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1266)

<a id="args-f2a010081ced72"></a> `LoaderRole.run`：`logical_offset_mK`，`mK_kdl`。 [loader_tma.py 第 211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L211)

[返回cute.domain_offset 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
