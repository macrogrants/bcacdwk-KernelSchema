# cute.make_rmem_tensor · 调用时的参数与作用域（3）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-a296a1f1d31710"></a> `FFPAAttnFwdSm80SplitD.kernel`：`acc_shape_O`，`Float32`。 [_fwd_generic_sm80.py 第 487 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L487)

<a id="args-a25fc5a51f33f5"></a> `FFPAAttnFwdSm80SplitD.kernel`：`acc_shape_S`，`Float32`。 [_fwd_generic_sm80.py 第 526 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L526)

<a id="args-91c6646fe71fb9"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`tiled_mma_pv.partition_shape_C((self.tile_m, self.tile_hdimv))`，`Float32`。 [_fwd_d512_sm90.py 第 1046 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1046)

<a id="args-325bbb2440662d"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`tiled_mma_qk.partition_shape_C((self.tile_m, self.tile_n))`，`Float32`。 [_fwd_d512_sm90.py 第 1140 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1140)

<a id="args-3790048192d038"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`tiled_mma_pv.partition_shape_C((self.tile_m, self.tile_hdimv))`，`Float32`。 [_fwd_d512_sm90.py 第 1537 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1537)

<a id="args-2b621322853fc4"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`acc_shape_O`，`Float32`。 [_fwd_generic_sm80.py 第 1380 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1380)

<a id="args-3d3eb87eee7eec"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`acc_shape_S`，`Float32`。 [_fwd_generic_sm80.py 第 1427 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1427)

<a id="args-9b6c0d82e9b575"></a> `FlashAttentionBackwardPostprocess.kernel`：`acc_shape`，`cutlass.Float32`。 [flash_bwd_postprocess.py 第 511 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L511)

<a id="args-643e2d9eb220cb"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ.shape`，`cutlass.Float32`。 [flash_bwd_postprocess.py 第 399 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L399)

<a id="args-68fdcc0184635e"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_t2r_shape`，`Float32`。 [flash_bwd_postprocess.py 第 527 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L527)

<a id="args-0dbb14be60833c"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQsdQ_r2s.shape`，`self.dtype`。 [flash_bwd_postprocess.py 第 411 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L411)

<a id="args-e96bf3e79d91ff"></a> `FlashAttentionBackwardPreprocess.kernel`：`cute.size(tOrO, mode=[1])`，`Float32`。 [flash_bwd_preprocess.py 第 394 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L394)

<a id="args-c745e0fc693c5f"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScP_r2t.shape`，`Float32`。 [flash_bwd_sm100.py 第 3105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3105)

<a id="args-c77a2ce50a549f"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3054 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3054)

<a id="args-4cf4fbdbdff9c6"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r[None, 0, 0, 0].shape`，`Float32`。 [flash_bwd_sm100.py 第 3047 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3047)

<a id="args-6d464dde576b94"></a> `FlashAttentionBackwardSm100.compute_loop`：`tScS_t2r[None, 0, None, None].shape`，`Float32`。 [flash_bwd_sm100.py 第 3167 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3167)

<a id="args-1d6435d075b0e7"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tdQrdQ_t2r_shape`，`Float32`。 [flash_bwd_sm100.py 第 3593 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3593)

<a id="args-a0958c8866d59a"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKcdK_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3813 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3813)

<a id="args-b9c4bba7a90d94"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdKrdK_t2r.shape`，`self.dk_dtype`。 [flash_bwd_sm100.py 第 3831 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3831)

<a id="args-b88b1768e1416b"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVcdV_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3761 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3761)

<a id="args-07a28feb8fb203"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tdVrdV_t2r.shape`，`self.dv_dtype`。 [flash_bwd_sm100.py 第 3778 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3778)

<a id="args-0ba8efd9f49d5d"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVcdKV_t2r.shape`，`Float32`。 [flash_bwd_sm100.py 第 3979 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3979)

<a id="args-1910d100b34c80"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tdKVrdKV_t2r.shape`，`dtype`。 [flash_bwd_sm100.py 第 3995 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3995)

<a id="args-e1293a78ec5963"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`acc_shape_SdP`，`cutlass.Float32`。 [flash_bwd.py 第 894 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L894)

<a id="args-931c2934b87fe0"></a> `FlashAttentionBackwardSm80.compute_one_m_block.dQ_mma`：`acc_shape_dQ`，`cutlass.Float32`。 [flash_bwd.py 第 1008 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1008)

<a id="args-bb8d40509b571c"></a> `FlashAttentionBackwardSm80.kernel`：`acc_shape_dK`，`cutlass.Float32`。 [flash_bwd.py 第 644 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L644)

<a id="args-58f6f922645786"></a> `FlashAttentionBackwardSm80.kernel`：`acc_shape_dV`，`cutlass.Float32`。 [flash_bwd.py 第 645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L645)

<a id="args-c92b93d7035288"></a> `FlashAttentionForwardCombine.kernel`：`cute.size(tOcO, mode=[2])`，`Boolean`。 [flash_fwd_combine.py 第 472 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L472)

<a id="args-d9d3a874caf940"></a> `FlashAttentionForwardCombine.kernel`：`cute.size(ts2rrLSE, mode=[2])`，`Float32`。 [flash_fwd_combine.py 第 516 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L516)

<a id="args-2a3b0a8e75efac"></a> `FlashAttentionForwardCombine.kernel`：`cute.size(ts2rrLSE, mode=[2])`，`Int32`。 [flash_fwd_combine.py 第 519 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L519)

<a id="args-b1595b71232dc3"></a> `FlashAttentionForwardCombine.kernel`：`num_rows`，`Float32`。 [flash_fwd_combine.py 第 615 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L615)

<a id="args-d19118077faa4c"></a> `FlashAttentionForwardCombine.kernel`：`num_rows`，`cutlass.Int32`。 [flash_fwd_combine.py 第 453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L453)

<a id="args-014422dd545a58"></a> `FlashAttentionForwardCombine.kernel`：`num_rows`，`cutlass.Int64`。 [flash_fwd_combine.py 第 455 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L455)

<a id="args-1e4cf9920baf48"></a> `FlashAttentionForwardSm100.correction_epilogue`：`tOcO_t2r[None, 0, 0, i].shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2794)

<a id="args-de3188144b7f0c"></a> `FlashAttentionForwardSm100.correction_loop`：`tSrScale_t2r_shape`，`Float32`。 [flash_fwd_sm100.py 第 2480 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2480)

<a id="args-209230f931b208"></a> `FlashAttentionForwardSm100.correction_rescale`：`(tOrO_t2r_shape, frg_count)`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2712 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2712)

<a id="args-1a390b790128b1"></a> `FlashAttentionForwardSm100.correction_rescale`：`tOrO_t2r_shape`，`self.pv_acc_dtype`。 [flash_fwd_sm100.py 第 2714 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2714)

<a id="args-c677cd50b56546"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_load.partition_D(tScS).shape`，`self.qk_acc_dtype`。 [flash_fwd_sm100.py 第 2286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2286)

<a id="args-70857fce96c8f6"></a> `FlashAttentionForwardSm100.softmax_step`：`thr_tmem_store.partition_S(cute.make_identity_tensor(tScP_shape)).shape`，`Float32`。 [flash_fwd_sm100.py 第 2326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm100.py#L2326)

<a id="args-f393078bc803a1"></a> `FlashAttentionForwardSm80.compute_one_n_block`：`acc_shape_S`，`Float32`。 [flash_fwd.py 第 1117 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1117)

<a id="args-3d3a8168b1405e"></a> `FlashAttentionForwardSm80.kernel`：`acc_shape_O`，`Float32`。 [flash_fwd.py 第 862 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L862)

<a id="args-d7fa145010b16c"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tOicOi_t2r.shape`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 3018 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3018)

<a id="args-463606753fd80d"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`tScS_t2r.shape`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 2537 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2537)

<a id="args-fd9f6b62858260"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`(self.tile_n // 64,)`，`dtype=Uint32`。 [flash_fwd_mla_sm100.py 第 2806 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2806)

<a id="args-ff4adc4e3a06b2"></a> `FlashAttentionMLAForwardSm100.softmax_step`：`tSrS_t2r.shape`，`self.dtype_P`。 [flash_fwd_mla_sm100.py 第 2793 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2793)

<a id="args-a73181dc791d91"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tPsScaleP_cur.shape`，`dtype=self.dtype`。 [flash_bwd_mla_sm100.py 第 1875 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1875)

<a id="args-26250a270cd444"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tPsScaleP_cur.shape`，`dtype=self.dtype_scale`。 [flash_bwd_mla_sm100.py 第 1872 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1872)

<a id="args-0eed82b4fb5a12"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tdPcdP_t2r.shape`，`self.dtype`。 [flash_bwd_mla_sm100.py 第 1862 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1862)

<a id="args-9b1e77566b146a"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tdPcdP_t2r.shape`，`self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 1902 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1902)

<a id="args-6808c222d47f51"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`tdPsdPsum_cur.shape`，`dtype=self.dtype_scale`。 [flash_bwd_mla_sm100.py 第 1851 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1851)

<a id="args-5cea5d635a3cde"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`(gmem_rows_per_thread,)`，`dtype=self.dtype_index`。 [flash_bwd_mla_sm100.py 第 2060 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2060)

<a id="args-41043eec6d6130"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tdVrdV_cur_shape`，`self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 2084 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2084)

<a id="args-93cac53eb09916"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tdVrdV_out_shape`，`dtype=self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 2094 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2094)

<a id="args-5f091b8cbd0f83"></a> `FusedAddRMSNormQuantKernel.kernel`：`tXrX.shape`，`Float32`。 [fused_add_rmsnorm.py 第 730 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L730)

<a id="args-f9d08208d54c10"></a> `GatedDeltaNetChunkedKernel._invert_diagonal_NxN`：`(N,)`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2620 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2620)

<a id="args-10f5f43242305a"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(16,)`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2537 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2537)

<a id="args-cf7f0445ca821d"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(2, 16)`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2361)

<a id="args-1ad98a8cc0350e"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(2,)`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2377)

<a id="args-2b9ae93d7294e1"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(1, cute.size(tTR_tCcShared))`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3413)

<a id="args-0a21fc28b522a0"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`((tGcGate.shape[0][1],), tGcGate.shape[1])`，`cutlass.Boolean`。 [gated_delta_net_chunked.py 第 1886 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1886)

<a id="args-0c0b84ee98ec81"></a> `GemmActMixin.epi_visit_subtile`：`tRS_rD.layout.shape`，`self.acc_dtype`。 [gemm_act.py 第 179 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L179)

<a id="args-9ec1855c52d511"></a> `GemmDActMixin.epi_visit_subtile`：`tRS_rD.layout.shape`，`self.acc_dtype`。 [gemm_dact.py 第 61 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L61)

<a id="args-c9f1a6a5bf999d"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rXY_f16x2.layout`，`Float32`。 [gemm_dact.py 第 138 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L138)

<a id="args-55d76aeed24c7e"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rdXY_f32x2.layout`，`implicit_dtype`。 [gemm_dact.py 第 188 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L188)

<a id="args-90894ad695d7f1"></a> `GemmGatedMixin.epi_visit_subtile`：`tRS_rAuxOut_layout.shape`，`self.acc_dtype`。 [gemm_act.py 第 258 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L258)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
