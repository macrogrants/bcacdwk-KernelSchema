# cute.select · 调用时的参数与作用域（4）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-66accb39294b58"></a> `FlashAttentionForwardSm100.__call__`：`mQ.layout`，`mode=Q_layout_transpose`。 [flash_fwd_sm100.py 第 400 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L400)

<a id="args-4fe4a03a5d31c0"></a> `FlashAttentionForwardSm100.__call__`：`mV.layout`，`mode=V_layout_transpose`。 [flash_fwd_sm100.py 第 443 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L443)

<a id="args-537b95fcf18660"></a> `FlashAttentionForwardSm100.__call__`：`sK_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100.py 第 635 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L635)

<a id="args-e2b60fcf5cfe93"></a> `FlashAttentionForwardSm100.__call__`：`sO_layout`，`mode=[0, 1]`。 [flash_fwd_sm100.py 第 653 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L653)

<a id="args-1b8391e39a227f"></a> `FlashAttentionForwardSm100.__call__`：`sQ_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100.py 第 622 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L622)

<a id="args-a89a3fd8d20597"></a> `FlashAttentionForwardSm100.__call__`：`sV_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100.py 第 644 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L644)

<a id="args-c921f0277c192c"></a> `FlashAttentionForwardSm100.__call__`：`t.layout`，`mode=KV_layout_transpose`。 [flash_fwd_sm100.py 第 408 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L408)

<a id="args-3b7958c3c05e04"></a> `FlashAttentionForwardSm100.load`：`self.mma_tiler_pv`，`mode=[1, 2]`。 [flash_fwd_sm100.py 第 1407 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1407)

<a id="args-31388dc8a8351c"></a> `FlashAttentionForwardSm100.load`：`self.mma_tiler_qk`，`mode=[1, 2]`。 [flash_fwd_sm100.py 第 1404 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1404)

<a id="args-3680448f3cc94b"></a> `FlashAttentionForwardSm100Simple.__call__`：`layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100_trace.py 第 407 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L407)

<a id="args-9fcb275bd1b136"></a> `FlashAttentionForwardSm100Simple.__call__`：`mLSE.layout`，`mode=LSE_layout_transpose`。 [flash_fwd_sm100_trace.py 第 321 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L321)

<a id="args-44b89e605bcdfc"></a> `FlashAttentionForwardSm100Simple.__call__`：`mO.layout`，`mode=O_layout_transpose`。 [flash_fwd_sm100_trace.py 第 317 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L317)

<a id="args-2af29bbd0c1ac8"></a> `FlashAttentionForwardSm100Simple.__call__`：`mQ.layout`，`mode=Q_layout_transpose`。 [flash_fwd_sm100_trace.py 第 303 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L303)

<a id="args-34a07eeeefd895"></a> `FlashAttentionForwardSm100Simple.__call__`：`mV.layout`，`mode=V_layout_transpose`。 [flash_fwd_sm100_trace.py 第 329 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L329)

<a id="args-3a3247124d603f"></a> `FlashAttentionForwardSm100Simple.__call__`：`sK_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100_trace.py 第 436 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L436)

<a id="args-441d00b3aac23c"></a> `FlashAttentionForwardSm100Simple.__call__`：`sQ_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100_trace.py 第 426 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L426)

<a id="args-68b03c527be6a8"></a> `FlashAttentionForwardSm100Simple.__call__`：`sV_layout`，`mode=[0, 1, 2]`。 [flash_fwd_sm100_trace.py 第 445 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L445)

<a id="args-69eeddad13f2bc"></a> `FlashAttentionForwardSm100Simple.__call__`：`t.layout`，`mode=KV_layout_transpose`。 [flash_fwd_sm100_trace.py 第 309 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L309)

<a id="args-d2fa1a336b5eb7"></a> `FlashAttentionForwardSm100Simple.load`：`gQ.layout`，`mode=[0, 2, 1]`。 [flash_fwd_sm100_trace.py 第 1073 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1073)

<a id="args-96fa23fa9582cb"></a> `FlashAttentionForwardSm100Simple.load`：`self.mma_tiler_pv`，`mode=[1, 2]`。 [flash_fwd_sm100_trace.py 第 1084 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1084)

<a id="args-e5012577895731"></a> `FlashAttentionForwardSm100Simple.load`：`self.mma_tiler_qk`，`mode=[1, 2]`。 [flash_fwd_sm100_trace.py 第 1081 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1081)

<a id="args-88378d24aa6f2d"></a> `FlashAttentionForwardSm80.__call__`：`mLSE.layout`，`mode=LSE_layout_transpose`。 [flash_fwd.py 第 676 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L676)

<a id="args-4834dbda15f52e"></a> `FlashAttentionForwardSm80.__call__`：`t.layout`，`mode=KV_layout_transpose`。 [flash_fwd.py 第 671 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L671)

<a id="args-b58245a660ea34"></a> `FlashAttentionForwardSm80.__call__`：`t.layout`，`mode=QO_layout_transpose`。 [flash_fwd.py 第 667 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L667)

<a id="args-98e89a576f332f"></a> `FlashAttentionForwardSm90.__call__`：`layout`，`mode=[0, 1]`。 [flash_fwd_sm90.py 第 265 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L265)

<a id="args-1ec92b4fd9b8cc"></a> `FlashAttentionForwardSm90.__call__`：`self.sK_layout`，`mode=[0, 1]`。 [flash_fwd_sm90.py 第 291 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L291)

<a id="args-d594b4ca27c477"></a> `FlashAttentionForwardSm90.__call__`：`self.sV_layout`，`mode=[0, 1]`。 [flash_fwd_sm90.py 第 298 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L298)

<a id="args-f0f4d8ff401e68"></a> `FlashAttentionMLAForwardSm100.__call__`：`mIndexTopk.layout`，`mode=topk_layout_transpose`。 [flash_fwd_mla_sm100.py 第 429 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L429)

<a id="args-e00af5d835bf18"></a> `FlashAttentionMLAForwardSm100.__call__`：`mLSE.layout`，`mode=LSE_layout_transpose`。 [flash_fwd_mla_sm100.py 第 437 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L437)

<a id="args-a605b56b115576"></a> `FlashAttentionMLAForwardSm100.__call__`：`mRowMax.layout`，`mode=rowmax_layout_transpose`。 [flash_fwd_mla_sm100.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L446)

<a id="args-b186397eef0e9b"></a> `FlashAttentionMLAForwardSm100.__call__`：`mV.layout`，`mode=V_layout_transpose`。 [flash_fwd_mla_sm100.py 第 424 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L424)

<a id="args-c8997e47e72790"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.layout`，`mode=KV_layout_transpose`。 [flash_fwd_mla_sm100.py 第 416 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L416)

<a id="args-645c9753db500c"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.layout`，`mode=QO_layout_transpose`。 [flash_fwd_mla_sm100.py 第 410 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L410)

<a id="args-aed905a28d68f8"></a> `FlashAttentionMLAForwardSm100.__call__`：`sO_layout`，`mode=[0, 1]`。 [flash_fwd_mla_sm100.py 第 609 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L609)

<a id="args-ea34bdb9c21060"></a> `FlashAttentionMLAForwardSm100.__call__`：`sP_layout_out`，`mode=[0, 1]`。 [flash_fwd_mla_sm100.py 第 584 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L584)

<a id="args-5322921771ab73"></a> `FlashAttentionMLAForwardSm100.__call__`：`staged`，`mode=[0, 1, 2]`。 [flash_fwd_mla_sm100.py 第 504 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L504)

<a id="args-e9468c9956b6bb"></a> `FlashAttentionMLAForwardSm100.load`：`gV.layout`，`mode=[0, 1, 3, 2]`。 [flash_fwd_mla_sm100.py 第 1971 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1971)

<a id="args-edcd9d91c1a96a"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mIndexTopk.layout`，`mode=topk_layout_transpose`。 [flash_bwd_mla_sm100.py 第 414 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L414)

<a id="args-7e17e2e678ac68"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mScaleP.layout`，`mode=ScaleP_layout_transpose`。 [flash_bwd_mla_sm100.py 第 401 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L401)

<a id="args-58f2b7fe9b4b88"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.layout`，`mode=KV_layout_transpose`。 [flash_bwd_mla_sm100.py 第 391 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L391)

<a id="args-5f856e552b7b82"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.layout`，`mode=QO_layout_transpose`。 [flash_bwd_mla_sm100.py 第 385 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L385)

<a id="args-6a15aa6e30756d"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.layout`，`mode=mma_operand_layout_transpose`。 [flash_bwd_mla_sm100.py 第 434 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L434)

<a id="args-b62790af0fa12a"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mdPsum.layout`，`mode=dPsum_layout_transpose`。 [flash_bwd_mla_sm100.py 第 408 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L408)

<a id="args-99517a80c7abb6"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`sdS_layout_staged`，`mode=[0, 1]`。 [flash_bwd_mla_sm100.py 第 548 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L548)

<a id="args-32fa1d09a62dd9"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.sP_layout_staged`，`mode=[0, 1]`。 [flash_bwd_mla_sm100.py 第 479 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L479)

<a id="args-ee94282937ac3b"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.sScaleP_layout_staged`，`mode=[0]`。 [flash_bwd_mla_sm100.py 第 481 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L481)

<a id="args-6effc84797ff00"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.sdPsum_layout_staged`，`mode=[0]`。 [flash_bwd_mla_sm100.py 第 483 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L483)

<a id="args-2dab69c044ebc0"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`staged`，`mode=[0, 1, 2]`。 [flash_bwd_mla_sm100.py 第 472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L472)

<a id="args-1f158fe7ef7381"></a> `GatedDeltaNetChunkedKernel.__call__`：`beta_smem_layout_staged`，`mode=[0]`。 [gated_delta_net_chunked.py 第 767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L767)

<a id="args-b2aeebbb4e2374"></a> `GatedDeltaNetChunkedKernel.__call__`：`cumsumlog_smem_layout_staged`，`mode=[0]`。 [gated_delta_net_chunked.py 第 766 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L766)

<a id="args-ab91e8c452b200"></a> `GatedDeltaNetChunkedKernel.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [gated_delta_net_chunked.py 第 732 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L732)

<a id="args-6a6e4b6b2e60fa"></a> `GatedDeltaNetChunkedKernel.__call__`：`o_smem_layout_staged`，`mode=[0, 1]`。 [gated_delta_net_chunked.py 第 769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L769)

<a id="args-b3c35e8c41ec0b"></a> `GatedDeltaNetChunkedKernel.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [gated_delta_net_chunked.py 第 731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L731)

<a id="args-787f080e36e5eb"></a> `GatedDeltaNetChunkedKernel.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [gated_delta_net_chunked.py 第 733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L733)

<a id="args-964924b18fbaae"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`sAinv.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2802)

<a id="args-8e0ead1a5e5c92"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`sC.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2800)

<a id="args-567886a704564a"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sAinv_full.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2898)

<a id="args-d2683441f1e0a5"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sC_full.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2895)

<a id="args-f36f55ddf5627b"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sAinv.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2693)

<a id="args-c596bd0d007b53"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sC.layout`，`mode=[1, 0]`。 [gated_delta_net_chunked.py 第 2691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2691)

<a id="args-432fcc08877f9f"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`self.mma_tiler_qkv`，`mode=[0, 1]`。 [gated_delta_net_chunked.py 第 3611 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3611)

<a id="args-9c1b7a538c3a29"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`self.mma_tiler_qk`，`mode=[0, 2]`。 [gated_delta_net_chunked.py 第 1703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1703)

<a id="args-6d5016205201b7"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`self.mma_tiler_qkv`，`mode=[0, 2]`。 [gated_delta_net_chunked.py 第 1705 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1705)

<a id="args-6d75347102c38a"></a> `GemmSm100.kernel`：`self.mma_tiler`，`[0, 2]`。 [gemm_sm100.py 第 1098 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1098)

<a id="args-e7b443501a95a6"></a> `GemmSm100.kernel`：`self.mma_tiler`，`[1, 2]`。 [gemm_sm100.py 第 1104 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1104)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
