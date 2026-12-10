# cute.size · 调用时的参数与作用域（7）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3bafd6a11cea24"></a> `FlashAttentionForwardSm100.kernel`：`tiled_mma_qk.thr_id.shape`。 [flash_fwd_sm100.py 第 917 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L917)

<a id="args-5dbba8d4859b8f"></a> `FlashAttentionForwardSm100.softmax_step`：`tStP_r2t.shape[2]`。 [flash_fwd_sm100.py 第 2444 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2444)

<a id="args-82b85a07909354"></a> `FlashAttentionForwardSm100Simple.__call__`：`mK.shape[0]`。 [flash_fwd_sm100_trace.py 第 487 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L487)

<a id="args-bba8c774107e9a"></a> `FlashAttentionForwardSm100Simple.__call__`：`mQ.shape[0]`。 [flash_fwd_sm100_trace.py 第 476 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L476)

<a id="args-89f31b46702335"></a> `FlashAttentionForwardSm100Simple.__call__`：`mQ.shape[2]`。 [flash_fwd_sm100_trace.py 第 479 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L479)

<a id="args-1a70967bc61d0c"></a> `FlashAttentionForwardSm100Simple.__call__`：`mQ.shape[3]`。 [flash_fwd_sm100_trace.py 第 482 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L482)

<a id="args-78c1627f1c6795"></a> `FlashAttentionForwardSm100Simple.__call__`：`self.cluster_shape_mnk`。 [flash_fwd_sm100_trace.py 第 603 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L603)

<a id="args-2d6cccba0e9416"></a> `FlashAttentionForwardSm100Simple._store_O_to_gmem`：`tOrO.shape[1]`。 [flash_fwd_sm100_trace.py 第 2337 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2337)

<a id="args-68037415889d6d"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`tOrO_frg`。 [flash_fwd_sm100_trace.py 第 2309 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2309)

<a id="args-d072f73666bf68"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tOrO_frg`。 [flash_fwd_sm100_trace.py 第 2212 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2212)

<a id="args-c45263eefe82c1"></a> `FlashAttentionForwardSm100Simple.kernel`：`tiled_mma_qk.thr_id.shape`。 [flash_fwd_sm100_trace.py 第 670 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L670)

<a id="args-109c73e57511bc"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`tStP_r2t.shape[2]`。 [flash_fwd_sm100_trace.py 第 1887 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1887)

<a id="args-ac41f28a4d9762"></a> `FlashAttentionForwardSm80.__call__`：`mQ.shape[0]`。 [flash_fwd.py 第 695 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L695)

<a id="args-e49491b95e7c77"></a> `FlashAttentionForwardSm80.__call__`：`mQ.shape[2]`。 [flash_fwd.py 第 689 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L689)

<a id="args-8d426f835cc769"></a> `FlashAttentionForwardSm90.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [flash_fwd_sm90.py 第 328 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L328)

<a id="args-42e7e9a6da9735"></a> `FlashAttentionForwardSm90.__call__`：`mK.shape[0]`。 [flash_fwd_sm90.py 第 330 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L330)

<a id="args-84ecd5d8345539"></a> `FlashAttentionForwardSm90.__call__`：`mQ.shape[0]`。 [flash_fwd_sm90.py 第 324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L324)

<a id="args-55cbf948dcd11d"></a> `FlashAttentionForwardSm90.__call__`：`mQ.shape[2]`。 [flash_fwd_sm90.py 第 325 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L325)

<a id="args-892ffab9f38347"></a> `FlashAttentionForwardSm90.__call__`：`mQ.shape[3]`。 [flash_fwd_sm90.py 第 326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L326)

<a id="args-452c116a477e16"></a> `FlashAttentionForwardSm90.mma`：`sink_val`。 [flash_fwd_sm90.py 第 1238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1238)

<a id="args-c2dca471299a2a"></a> `FlashAttentionMLAForwardSm100.__call__`：`mCuSeqlensQ.shape[0] - 1`。 [flash_fwd_mla_sm100.py 第 641 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L641)

<a id="args-f7329add64a8ee"></a> `FlashAttentionMLAForwardSm100.__call__`：`mQv.shape[0]`。 [flash_fwd_mla_sm100.py 第 646 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L646)

<a id="args-a40059e459c50c"></a> `FlashAttentionMLAForwardSm100.__call__`：`mQv.shape[2]`。 [flash_fwd_mla_sm100.py 第 647 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L647)

<a id="args-ccd81c2d866b2d"></a> `FlashAttentionMLAForwardSm100.__call__`：`mQv.shape[3]`。 [flash_fwd_mla_sm100.py 第 640 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L640)

<a id="args-d7be94dd3c4aae"></a> `FlashAttentionMLAForwardSm100.__call__`：`mV.shape[0]`。 [flash_fwd_mla_sm100.py 第 650 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L650)

<a id="args-960438a340e59b"></a> `FlashAttentionMLAForwardSm100.correction_rescale`：`tOrO_t2r_frg`。 [flash_fwd_mla_sm100.py 第 3155 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3155)

<a id="args-a8689238d50483"></a> `FlashAttentionMLAForwardSm100.correction_rescale`：`tOtO_t2r`，`mode=[2]`。 [flash_fwd_mla_sm100.py 第 3150 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3150)

<a id="args-2768705ad62c35"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`tXsX`，`mode=[1]`。 [flash_fwd_mla_sm100.py 第 1797 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1797)

<a id="args-3b627667ab64a1"></a> `FlashAttentionMLAForwardSm100.cpasync_paged_load_KV`：`tXsX`，`mode=[2]`。 [flash_fwd_mla_sm100.py 第 1816 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1816)

<a id="args-af3f1acf9cc7e3"></a> `FlashAttentionMLAForwardSm100.kernel`：`tiled_mma_QvV.thr_id.shape`。 [flash_fwd_mla_sm100.py 第 810 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L810)

<a id="args-259351cb3b46b1"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`mV.shape[0]`。 [flash_fwd_mla_sm100.py 第 1573 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1573)

<a id="args-bf14b9193f12c5"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`rBitmask`。 [flash_fwd_mla_sm100.py 第 2808 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2808)

<a id="args-48bdf8836ee4ba"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mV.shape[0]`。 [flash_bwd_mla_sm100.py 第 565 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L565)

<a id="args-7fa3040c599b8f"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mdO.shape[0]`。 [flash_bwd_mla_sm100.py 第 561 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L561)

<a id="args-4f093444eec08e"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mdO.shape[2]`。 [flash_bwd_mla_sm100.py 第 562 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L562)

<a id="args-d4b485f08dd81e"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mdO.shape[3]`。 [flash_bwd_mla_sm100.py 第 559 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L559)

<a id="args-845800b279b5fa"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`：`sX.shape[0]`。 [flash_bwd_mla_sm100.py 第 1955 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1955)

<a id="args-6cde70865196ef"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`rP_nm.shape[0]`。 [flash_bwd_mla_sm100.py 第 1880 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1880)

<a id="args-7ec47be612199e"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`rdP_nm.shape[0]`。 [flash_bwd_mla_sm100.py 第 1912 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1912)

<a id="args-66f4fb1609c018"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tSR_sdV.shape[1]`。 [flash_bwd_mla_sm100.py 第 2035 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2035)

<a id="args-f9e5c3b81581ae"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tdVrdV_cur_shape`。 [flash_bwd_mla_sm100.py 第 2079 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2079)

<a id="args-dbb7735333e4eb"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tdVtdV_t2r.shape[2]`。 [flash_bwd_mla_sm100.py 第 2075 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2075)

<a id="args-90398bfad6f43a"></a> `FmhaStaticTileScheduler.__init__`：`grid_shape`，`loc=loc`，`ip=ip`。 [persistent.py 第 78 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L78)

<a id="args-d7338b32fd7357"></a> `FmhaStaticTileScheduler.__init__`：`self._problem_shape_mbh`，`loc=loc`，`ip=ip`。 [persistent.py 第 76 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L76)

<a id="args-e90d64751917f3"></a> `FmhaStaticTileScheduler.get_grid_shape`：`params.problem_shape_mbh`，`loc=loc`，`ip=ip`。 [persistent.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/persistent.py#L95)

<a id="args-5882712bd51dda"></a> `GDNTileScheduler._get_current_work_for_linear_idx`：`self.params.total_tiles`，`loc=loc`，`ip=ip`。 [gated_delta_net_tile_scheduler.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_tile_scheduler.py#L233)

<a id="args-2dd28fab936c8c"></a> `GDNTileScheduler.create`：`grid_dim`，`loc=loc`，`ip=ip`。 [gated_delta_net_tile_scheduler.py 第 208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_tile_scheduler.py#L208)

<a id="args-1d095a5b7554dd"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tCrAI`。 [gated_delta_net_chunked.py 第 2553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2553)

<a id="args-66f2daa685c951"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tTR_tScS`。 [gated_delta_net_chunked.py 第 2363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2363)

<a id="args-eaf654587993fe"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_rKS`。 [gated_delta_net_chunked.py 第 3456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3456)

<a id="args-9a46220d04f206"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tCcShared`。 [gated_delta_net_chunked.py 第 3413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3413)

<a id="args-95e975315c91e5"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tGpGate`。 [gated_delta_net_chunked.py 第 1889 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1889)

<a id="args-f41301546835b6"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tGrGate`。 [gated_delta_net_chunked.py 第 1901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1901)

<a id="args-3f48269ec81a80"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tCrAinv_B`，`mode=[2]`。 [gated_delta_net_chunked.py 第 2169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2169)

<a id="args-2e1ee17f6a9ca9"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tCrK_A`，`mode=[2]`。 [gated_delta_net_chunked.py 第 2094 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2094)

<a id="args-2952c202e71788"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tCrKt_B`，`mode=[2]`。 [gated_delta_net_chunked.py 第 2216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2216)

<a id="args-75308b23903b4f"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tCrQkv_A`，`mode=[2]`。 [gated_delta_net_chunked.py 第 2191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2191)

<a id="args-0bddf6569c681e"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tCrS_A`，`mode=[2]`。 [gated_delta_net_chunked.py 第 2133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2133)

<a id="args-39254b8d283d51"></a> `GemmActMixin.epi_make_aux_out_copy_atom_r2s`：`params.epi_tile_mAuxOut`，`mode=[1]`。 [gemm_act.py 第 97 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L97)

<a id="args-d95803be8dd225"></a> `GemmActMixin.epi_visit_subtile`：`tRS_rAuxOut`。 [gemm_act.py 第 181 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L181)

<a id="args-f8a98843aa17e7"></a> `GemmBase.epilogue`：`epi_tile_shape`。 [gemm_base.py 第 117 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L117)

<a id="args-f1b01fad3843a3"></a> `GemmBase.get_scheduler_arguments`：`mA`，`mode=[0]`。 [gemm_base.py 第 312 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L312)

<a id="args-5dcc3d663583b5"></a> `GemmBase.get_scheduler_arguments`：`mB`，`mode=[0]`。 [gemm_base.py 第 313 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L313)

<a id="args-951eb73289590c"></a> `GemmDActMixin.epi_visit_subtile`：`tRS_rAuxOut`。 [gemm_dact.py 第 63 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L63)

<a id="args-e32b1a4007c3b0"></a> `GemmDGatedMixin.epi_visit_subtile`：`tDrColVec_mn`，`mode=[0]`。 [gemm_dact.py 第 152 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L152)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
