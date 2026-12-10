# cute.make_layout · 调用时的参数与作用域（7）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-67507dfe8c9015"></a> `FlashAttentionForwardBase._setup_attributes`：`(1, async_copy_elems)`。 [flash_fwd.py 第 293 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L293)

<a id="args-040e39c81650a6"></a> `FlashAttentionForwardBase.epilogue`：`(self.tile_hdimv,)`，`stride=(0,)`。 [flash_fwd.py 第 373 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L373)

<a id="args-474fdbd28eba46"></a> `FlashAttentionForwardBase.epilogue`：`1`。 [flash_fwd.py 第 407 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L407)

<a id="args-bd09b5a9b90929"></a> `FlashAttentionForwardCombine._setup_attributes`：`(1, async_copy_elems)`。 [flash_fwd_combine.py 第 106 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L106)

<a id="args-d95f60a4cb4f85"></a> `FlashAttentionForwardCombine._setup_attributes`：`1`。 [flash_fwd_combine.py 第 147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L147)

<a id="args-856136f8a23d77"></a> `FlashAttentionForwardSm100.__call__`：`(*sK_layout.outer.shape[:-1], self.kv_stage)`，`stride=(*sK_layout.outer.stride[:-1], stage_stride)`。 [flash_fwd_sm100.py 第 541 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L541)

<a id="args-5603f9b529dbf7"></a> `FlashAttentionForwardSm100.__call__`：`(*sV_layout.outer.shape[:-1], self.kv_stage)`，`stride=(*sV_layout.outer.stride[:-1], stage_stride)`。 [flash_fwd_sm100.py 第 549 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L549)

<a id="args-c94d4281a2dd67"></a> `FlashAttentionForwardSm100.__call__`：`(1, async_copy_elems)`。 [flash_fwd_sm100.py 第 672 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L672)

<a id="args-62ae0988caca43"></a> `FlashAttentionForwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_fwd_sm100.py 第 506 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L506)

<a id="args-d265c822ade34f"></a> `FlashAttentionForwardSm100.__call__`：`shape_LSE_packed`，`stride=stride_LSE_packed`。 [flash_fwd_sm100.py 第 599 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L599)

<a id="args-fc247c2cb6856d"></a> `FlashAttentionForwardSm100.__call__`：`shape_O_packed`，`stride=stride_O_packed`。 [flash_fwd_sm100.py 第 584 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L584)

<a id="args-9a800c69a35ae3"></a> `FlashAttentionForwardSm100.__call__`：`shape_Q_packed`，`stride=stride_Q_packed`。 [flash_fwd_sm100.py 第 569 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L569)

<a id="args-36c246c60cd39b"></a> `FlashAttentionForwardSm100.correction_epilogue`：`(self.m_block_size, corr_tile_size)`。 [flash_fwd_sm100.py 第 2926 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2926)

<a id="args-97dcee88d27aa6"></a> `FlashAttentionForwardSm100.correction_loop`：`(self.m_block_size, 1)`。 [flash_fwd_sm100.py 第 2510 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2510)

<a id="args-575dc993bd6995"></a> `FlashAttentionForwardSm100.correction_rescale`：`(self.m_block_size, corr_tile_size)`。 [flash_fwd_sm100.py 第 2853 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2853)

<a id="args-5aa5a1e3e5c749"></a> `FlashAttentionForwardSm100.epilogue_s2g`：`1`。 [flash_fwd_sm100.py 第 3085 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3085)

<a id="args-13d9349b7b42ec"></a> `FlashAttentionForwardSm100.kernel`：`(self.s_stage,)`，`stride=(tP_stage_stride,)`。 [flash_fwd_sm100.py 第 1120 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1120)

<a id="args-f63f0da7ce731e"></a> `FlashAttentionForwardSm100.kernel`：`self.cluster_shape_mnk`。 [flash_fwd_sm100.py 第 910 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L910)

<a id="args-7b16479afdc17a"></a> `FlashAttentionForwardSm100.kernel`：`self.q_stage * self.m_block_size * 2`。 [flash_fwd_sm100.py 第 1095 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1095)

<a id="args-aceb9c00418dfd"></a> `FlashAttentionForwardSm100.load`：`1`。 [flash_fwd_sm100.py 第 1422 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1422)

<a id="args-5b5c9824f47cca"></a> `FlashAttentionForwardSm100.load_Q_non_tma`：`(sQ_stage.shape[0][0], (sQ_stage.shape[0][1], sQ_stage.shape[2]))`，`stride=(sQ_stage.stride[0][0], (sQ_stage.stride[0][1], sQ_stage.stride[2]))`。 [flash_fwd_sm100.py 第 3004 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L3004)

<a id="args-c0ae49a40a2eb3"></a> `FlashAttentionForwardSm100.softmax_loop`：`(self.m_block_size, 1)`。 [flash_fwd_sm100.py 第 1969 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1969)

<a id="args-cd7d2d43295e14"></a> `FlashAttentionForwardSm100.softmax_loop`：`(self.m_block_size, tilePlikeFP32)`。 [flash_fwd_sm100.py 第 1976 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1976)

<a id="args-4e0102ee81d48b"></a> `FlashAttentionForwardSm100Simple.__call__`：`(1, async_copy_elems)`。 [flash_fwd_sm100_trace.py 第 466 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L466)

<a id="args-a1bec2a0fab580"></a> `FlashAttentionForwardSm100Simple.__call__`：`self.cluster_shape_mnk`。 [flash_fwd_sm100_trace.py 第 379 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L379)

<a id="args-a39b73a135c6fc"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`(self.m_block_size, corr_tile_size)`。 [flash_fwd_sm100_trace.py 第 2266 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2266)

<a id="args-27035c9e4e9a75"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`(self.m_block_size, 1)`。 [flash_fwd_sm100_trace.py 第 1953 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1953)

<a id="args-a5f1eed450af38"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`(self.m_block_size, corr_tile_size)`。 [flash_fwd_sm100_trace.py 第 2192 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2192)

<a id="args-d02a44947668cc"></a> `FlashAttentionForwardSm100Simple.kernel`：`(self.s_stage,)`，`stride=(tP_stage_stride,)`。 [flash_fwd_sm100_trace.py 第 852 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L852)

<a id="args-89c0c7ad1c6d38"></a> `FlashAttentionForwardSm100Simple.kernel`：`self.cluster_shape_mnk`。 [flash_fwd_sm100_trace.py 第 663 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L663)

<a id="args-573e53a28bce6c"></a> `FlashAttentionForwardSm100Simple.kernel`：`self.q_stage * self.m_block_size * 2`。 [flash_fwd_sm100_trace.py 第 827 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L827)

<a id="args-b29a418973c6bd"></a> `FlashAttentionForwardSm100Simple.load`：`1`。 [flash_fwd_sm100_trace.py 第 1099 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1099)

<a id="args-709498d6863aad"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`(self.m_block_size, 1)`。 [flash_fwd_sm100_trace.py 第 1598 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1598)

<a id="args-2ad067c9ac7ab7"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`(self.m_block_size, tilePlikeFP32)`。 [flash_fwd_sm100_trace.py 第 1612 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1612)

<a id="args-68826053051e3f"></a> `FlashAttentionForwardSm90.load`：`1`。 [flash_fwd_sm90.py 第 689 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L689)

<a id="args-9d44f462a2326d"></a> `FlashAttentionForwardSm90.mma`：`self.num_wg_mma`，`stride=self.num_threads_per_warp_group`。 [flash_fwd_sm90.py 第 967 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L967)

<a id="args-e3d67c1154d594"></a> `FlashAttentionMLAForwardSm100.__call__`：`(1, self.hdimv // self.num_hdimv_splits // self.cta_group_size)`。 [flash_fwd_mla_sm100.py 第 623 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L623)

<a id="args-860ac66b44ee34"></a> `FlashAttentionMLAForwardSm100.__call__`：`(64, 2)`，`stride=(1, 64)`。 [flash_fwd_mla_sm100.py 第 622 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L622)

<a id="args-bf3c814985f707"></a> `FlashAttentionMLAForwardSm100.__call__`：`(self.cta_tile_m, self.cta_group_size)`。 [flash_fwd_mla_sm100.py 第 507 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L507)

<a id="args-8caf019efda4a2"></a> `FlashAttentionMLAForwardSm100.__call__`：`(self.cta_tile_m, self.num_stages_sm_stats)`。 [flash_fwd_mla_sm100.py 第 508 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L508)

<a id="args-18507bd6ebe48f"></a> `FlashAttentionMLAForwardSm100.__call__`：`(self.tile_n // 32, self.num_stages_bitmask)`。 [flash_fwd_mla_sm100.py 第 509 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L509)

<a id="args-e96d5be5a79ea8"></a> `FlashAttentionMLAForwardSm100.__call__`：`mX.shape`，`stride=new_stride(mX)`。 [flash_fwd_mla_sm100.py 第 398 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L398)

<a id="args-6f38896287a9c2"></a> `FlashAttentionMLAForwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_fwd_mla_sm100.py 第 523 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L523)

<a id="args-37207979640cce"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`1`。 [flash_fwd_mla_sm100.py 第 3034 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3034)

<a id="args-4167eecb1031c7"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`(head_dim,)`。 [flash_fwd_mla_sm100.py 第 1813 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1813)

<a id="args-3b3a87f5fc87b0"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.cluster_shape_mnk`。 [flash_fwd_mla_sm100.py 第 807 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L807)

<a id="args-7d0b34252b2aff"></a> `FlashAttentionMLAForwardSm100.load`：`1`。 [flash_fwd_mla_sm100.py 第 1921 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1921)

<a id="args-9780e9d1c4cc30"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`1`。 [flash_fwd_mla_sm100.py 第 2610 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2610)

<a id="args-e9d724519164d5"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`(self.tile_m, self.num_stages_dPsum)`。 [flash_bwd_mla_sm100.py 第 482 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L482)

<a id="args-0f36cfe13f23a5"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`(self.tile_m, self.num_stages_scaleP)`。 [flash_bwd_mla_sm100.py 第 480 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L480)

<a id="args-fb46974475c248"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.shape`，`stride=new_stride(mX)`。 [flash_bwd_mla_sm100.py 第 375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L375)

<a id="args-39faac2d6345d8"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`self.cluster_shape_mnk`。 [flash_bwd_mla_sm100.py 第 501 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L501)

<a id="args-d864e89cf20417"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`：`(self.tile_m, self.cluster_tile_n, num_stages)`，`stride=(1, 0, self.tile_m)`。 [flash_bwd_mla_sm100.py 第 1959 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1959)

<a id="args-971b429c55da3a"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`1`。 [flash_bwd_mla_sm100.py 第 1843 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1843)

<a id="args-206e326917d237"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.cluster_shape_mnk`。 [flash_bwd_mla_sm100.py 第 699 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L699)

<a id="args-e4bdfb001aa7a0"></a> `FlashAttentionSparseMLABackwardSm100.load`：`1`。 [flash_bwd_mla_sm100.py 第 1405 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1405)

<a id="args-ed628d0c0a3a65"></a> `FmhaStaticTileScheduler.__init__`：`params.problem_shape_mbh`，`loc=loc`，`ip=ip`。 [persistent.py 第 73 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L73)

<a id="args-fee6ee01d6ce76"></a> `FusedAddRMSNormKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [fused_add_rmsnorm.py 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L204)

<a id="args-87cd37139decb9"></a> `FusedAddRMSNormKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [fused_add_rmsnorm.py 第 275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L275)

<a id="args-25b4f177fa9fa9"></a> `FusedAddRMSNormKernel.kernel`：`(rows_per_block, warps_per_row)`。 [fused_add_rmsnorm.py 第 268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L268)

<a id="args-41b02243f2bf4f"></a> `FusedAddRMSNormKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [fused_add_rmsnorm.py 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L296)

<a id="args-d8d0a8560d67d9"></a> `FusedAddRMSNormQuantKernel.__call__`：`tv_shape`，`stride=tv_stride`。 [fused_add_rmsnorm.py 第 519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L519)

<a id="args-cb91ccb2a6789a"></a> `FusedAddRMSNormQuantKernel.kernel`：`(rows_per_block, (warps_per_row, cluster_n))`。 [fused_add_rmsnorm.py 第 597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L597)

<a id="args-84f160e2c9eafb"></a> `FusedAddRMSNormQuantKernel.kernel`：`(rows_per_block, warps_per_row)`。 [fused_add_rmsnorm.py 第 590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L590)

<a id="args-70ed945a060839"></a> `FusedAddRMSNormQuantKernel.kernel`：`(tiler_mn[0],)`，`stride=(0,)`。 [fused_add_rmsnorm.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L618)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
