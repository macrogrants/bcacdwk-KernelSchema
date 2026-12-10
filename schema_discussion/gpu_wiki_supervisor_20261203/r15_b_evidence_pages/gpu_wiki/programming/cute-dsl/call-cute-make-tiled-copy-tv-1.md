# cute.make_tiled_copy_tv · 调用时的参数与作用域（1）

按 tv 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1af2ef21920e1c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：copy atom为 `a_atom_copy`，目标分片/映射为 `a_thread_layout`，值或线程布局为 `a_value_layout`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1606 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1606)

<a id="args-627c015374dd6a"></a> `ChunkDeltaRuleFwdH.__call__`：copy atom为 `atom_universal_copy`，目标分片/映射为 `vnew_thr_layout`，值或线程布局为 `vnew_val_layout`。 [chunk_delta_h_sm100.py 第 484 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L484)

<a id="args-3a48f07de78b31"></a> `ChunkDeltaRuleMerge.__call__`：copy atom为 `copy_atom`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [merge.py 第 188 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L188)

<a id="args-fa7ea57cc080b5"></a> `ChunkDeltaRuleMerge.__call__`：copy atom为 `store_atom`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [merge.py 第 197 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L197)

<a id="args-95f164f92bebe8"></a> `ChunkGlaFwdO.__call__`：copy atom为 `atom_universal_copy`，目标分片/映射为 `o_thr_layout`，值或线程布局为 `o_val_layout`。 [fwd_o_sm100.py 第 601 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L601)

<a id="args-7b031d56696709"></a> `CpasyncGatherKVManager.create`：copy atom为 `atom_async_copy`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [topk_gather_kv.py 第 100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L100)

<a id="args-9c329eba009b4b"></a> `DenseGemmKernel._make_cpasync_tiled_copy`：copy atom为 `atom_async_copy`，目标分片/映射为 `t_layout`，值或线程布局为 `v_layout`。 [dense_blockscaled_gemm_sm120_b12x.py 第 722 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L722)

<a id="args-bb09fa40055ed0"></a> `DenseGemmKernel._make_scale_tiled_copy`：copy atom为 `atom_async_copy`，目标分片/映射为 `cute.make_layout((self.num_threads_per_warp,))`，值或线程布局为 `cute.make_layout((copy_bits // dtype.width,))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L735)

<a id="args-466dcf99cf79e1"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQK_layout`，值或线程布局为 `value_layout`。 [_dkdv_generic_sm80.py 第 204 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L204)

<a id="args-9f81f8ebcad622"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tVdO_layout`，值或线程布局为 `value_layout`。 [_dkdv_generic_sm80.py 第 207 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L207)

<a id="args-80fd02d0e486c7"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQK_layout`，值或线程布局为 `value_layout`。 [_dq_generic_sm80.py 第 185 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L185)

<a id="args-49c5424aa2901c"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tVdO_layout`，值或线程布局为 `value_layout`。 [_dq_generic_sm80.py 第 188 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L188)

<a id="args-b41dea2ebd02d6"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tK_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 257 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L257)

<a id="args-a9d5999a85dc4b"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQ_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 254 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L254)

<a id="args-a47a877cbf4b05"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tV_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 260 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L260)

<a id="args-84195e8de6cd7d"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tO_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 263 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L263)

<a id="args-45e190ebc64a7d"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tK_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 1147 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1147)

<a id="args-bf540dce87df93"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQ_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 1144 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1144)

<a id="args-737d20ebecfe4f"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tV_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 1150 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1150)

<a id="args-8659bd233756cc"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tO_layout`，值或线程布局为 `vQKV_layout`。 [_fwd_generic_sm80.py 第 1153 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1153)

<a id="args-cfffbbad513fdd"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：copy atom为 `atom_async_copy_accum`，目标分片/映射为 `cute.make_layout(self.num_threads)`，值或线程布局为 `cute.make_layout(async_copy_elems_accum)`。 [flash_bwd_postprocess.py 第 146 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L146)

<a id="args-51a6b170a79613"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Float32, num_bits_per_copy=128)`，目标分片/映射为 `cute.make_layout((num_threads_per_warp_group, num_wg_mma))`，值或线程布局为 `cute.make_layout(128 // Float32.width)`。 [flash_bwd_postprocess.py 第 160 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L160)

<a id="args-d39145fa3f8cd3"></a> `FlashAttentionBackwardPostprocess.kernel`：copy atom为 `copy_atom_r2s_dQ`，目标分片/映射为 `thr_layout_r2s_dQ`，值或线程布局为 `val_layout_r2s_dQ`。 [flash_bwd_postprocess.py 第 553 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L553)

<a id="args-0f61814906a319"></a> `FlashAttentionBackwardSm100.__call__`：copy atom为 `copy_atom_r2s_dKV`，目标分片/映射为 `thr_layout_r2s_dKV`，值或线程布局为 `val_layout_r2s_dKV`。 [flash_bwd_sm100.py 第 594 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L594)

<a id="args-53753c4274c796"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQK_layout`，值或线程布局为 `vQKVdO_layout`。 [flash_bwd.py 第 270 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L270)

<a id="args-0388155ae7b0dc"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tVdO_layout`，值或线程布局为 `vQKVdO_layout`。 [flash_bwd.py 第 271 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L271)

<a id="args-b6ee7d29c653c9"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `atom_async_copy_accum`，目标分片/映射为 `cute.make_layout(self.num_threads)`，值或线程布局为 `cute.make_layout(async_copy_elems_accum)`。 [flash_bwd.py 第 291 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L291)

<a id="args-0782313ab3178e"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tQK_layout`，值或线程布局为 `vQKVdO_layout`。 [flash_bwd.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L272)

<a id="args-90aa2233df5767"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tVdO_layout`，值或线程布局为 `vQKVdO_layout`。 [flash_bwd.py 第 273 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L273)

<a id="args-4f590fe39c4cd7"></a> `FlashAttentionBackwardSm80._setup_attributes`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), cutlass.Float32, num_bits_per_copy=cutlass.Float32.width)`，目标分片/映射为 `cute.make_layout(self.num_threads)`，值或线程布局为 `cute.make_layout(1)`。 [flash_bwd.py 第 296 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L296)

<a id="args-54c640d80772dc"></a> `FlashAttentionBackwardSm90._setup_attributes`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Float32, num_bits_per_copy=128)`，目标分片/映射为 `cute.make_layout((self.num_threads_per_warp_group, self.num_wg_dQ))`，值或线程布局为 `cute.make_layout(128 // Float32.width)`。 [flash_bwd_sm90.py 第 241 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L241)

<a id="args-e991fc1b890848"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Float32, num_bits_per_copy=128)`，目标分片/映射为 `cute.make_layout((self.num_threads_per_warp_group, self.num_wg_mma))`，值或线程布局为 `cute.make_layout(128 // Float32.width)`。 [flash_bwd_sm90.py 第 1722 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1722)

<a id="args-88425363890714"></a> `FlashAttentionForwardBase._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tK_layout`，值或线程布局为 `vQKV_layout`。 [flash_fwd.py 第 297 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L297)

<a id="args-5c12b9ab00d1cb"></a> `FlashAttentionForwardBase._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tQ_layout`，值或线程布局为 `vQKV_layout`。 [flash_fwd.py 第 296 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L296)

<a id="args-766f4825dbd6a1"></a> `FlashAttentionForwardBase._setup_attributes`：copy atom为 `atom_async_copy`，目标分片/映射为 `tV_layout`，值或线程布局为 `vQKV_layout`。 [flash_fwd.py 第 298 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L298)

<a id="args-861d435b9b79aa"></a> `FlashAttentionForwardBase._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tO_layout`，值或线程布局为 `vO_layout`。 [flash_fwd.py 第 300 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L300)

<a id="args-ed81c9dd1441a3"></a> `FlashAttentionForwardCombine._setup_attributes`：copy atom为 `atom_async_copy_lse`，目标分片/映射为 `tLSE_layout`，值或线程布局为 `vLSE_layout`。 [flash_fwd_combine.py 第 148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L148)

<a id="args-c12d223ab2f7a2"></a> `FlashAttentionForwardCombine._setup_attributes`：copy atom为 `atom_async_copy_partial`，目标分片/映射为 `tOpartial_layout`，值或线程布局为 `vOpartial_layout`。 [flash_fwd_combine.py 第 107 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L107)

<a id="args-6ea5c7ba4f5e6b"></a> `FlashAttentionForwardCombine._setup_attributes`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tOpartial_layout`，值或线程布局为 `vOpartial_layout`。 [flash_fwd_combine.py 第 117 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L117)

<a id="args-9b04bd7424d687"></a> `FlashAttentionForwardCombine._setup_attributes`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Float32)`，目标分片/映射为 `s2r_layout_atom_lse`，值或线程布局为 `cute.make_layout(1)`。 [flash_fwd_combine.py 第 164 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L164)

<a id="args-9459f77e2ed237"></a> `FlashAttentionForwardSm100.__call__`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tO_layout`，值或线程布局为 `vO_layout`。 [flash_fwd_sm100.py 第 673 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L673)

<a id="args-0114f0afd728cc"></a> `FlashAttentionForwardSm100Simple.__call__`：copy atom为 `atom_universal_copy`，目标分片/映射为 `tO_layout`，值或线程布局为 `vO_layout`。 [flash_fwd_sm100_trace.py 第 467 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L467)

<a id="args-abf54090556177"></a> `FlashAttentionMLAForwardSm100.__call__`：copy atom为 `atom=atom_universal_copy`，目标分片/映射为 `thr_layout=thread_layout_O_r2g`，值或线程布局为 `val_layout=value_layout_O_r2g`。 [flash_fwd_mla_sm100.py 第 626 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L626)

<a id="args-045296d5f3741c"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：copy atom为 `atom_beta_g2s`，目标分片/映射为 `thread_layout`，值或线程布局为 `value_layout`。 [gated_delta_net_chunked.py 第 1861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1861)

<a id="args-420866ea502d36"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：copy atom为 `atom_gate_g2r`，目标分片/映射为 `thread_layout`，值或线程布局为 `value_layout`。 [gated_delta_net_chunked.py 第 1849 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1849)

<a id="args-0b26bb1cf860c0"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：copy atom为 `atom_async_copy`，目标分片/映射为 `thread_layout`，值或线程布局为 `value_layout`。 [gemm_base.py 第 566 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L566)

<a id="args-c6d9d7195f14f7"></a> `HadamardTransform.__call__`：copy atom为 `copy_atom`，目标分片/映射为 `tail_store_thr_layout`，值或线程布局为 `tail_store_val_layout`。 [hadamard.py 第 658 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L658)

<a id="args-1e5821195a40b5"></a> `KDAChunkwise.make_s2r_partitions_prologue`：copy atom为 `copy_atom_s2r_x`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [kda_fully_fused_sm100_wip.py 第 5823 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5823)

<a id="args-2e75a056a85234"></a> `KDAChunkwise.make_s2r_partitions_v`：copy atom为 `copy_atom_s2r_x`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [kda_fully_fused_sm100_wip.py 第 5778 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5778)

<a id="args-9c94934b9213b5"></a> `KDAChunkwise.scale_M_inverse_with_beta`：copy atom为 `copy_atom_r2s_x`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [kda_fully_fused_sm100_wip.py 第 4884 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4884)

<a id="args-c9705e5803ea82"></a> `KDAChunkwise.scale_M_inverse_with_beta`：copy atom为 `copy_atom_s2r_x`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [kda_fully_fused_sm100_wip.py 第 4841 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4841)

<a id="args-9f4c948e1f8afd"></a> `LinearAttentionChunkwiseDecay.kernel`：copy atom为 `atom_universal_copy_o`，目标分片/映射为 `o_thr_layout`，值或线程布局为 `o_val_layout`。 [lightning_attn_sm100.py 第 2013 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2013)

<a id="args-3501af8b8ecd09"></a> `PagedKVManager.create`：copy atom为 `atom_async_copy`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [paged_kv.py 第 87 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L87)

<a id="args-5dafc279ca646d"></a> `PersistentDenseGemmKernel.kernel`：copy atom为 `copy_atom_load`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [gemm_allreduce_two_shot.py 第 1411 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1411)

<a id="args-1a286714d09e47"></a> `SSDKernel.pre_inter_smem_load_and_partition_b`：copy atom为 `copy_atom_s2r_b`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [ssd_kernel.py 第 4013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4013)

<a id="args-09a03826c7597f"></a> `dKGemmKernel.__call__`：copy atom为 `copy_atom_I`，目标分片/映射为 `tI`，值或线程布局为 `vI`。 [flash_bwd_mla_dk_sm100.py 第 333 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L333)

<a id="args-0bdf049d6dd4f3"></a> `dKGemmKernel.__call__`：copy atom为 `copy_atom_dK`，目标分片/映射为 `thr_layout_dK`，值或线程布局为 `val_layout_dK`。 [flash_bwd_mla_dk_sm100.py 第 323 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L323)

<a id="args-17188d4f27957f"></a> `gather_k_get_tma_copy_fn`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Int32, num_bits_per_copy=128)`，目标分片/映射为 `cute.make_layout(num_warps)`，值或线程布局为 `cute.make_layout(4)`。 [copy_utils.py 第 1452 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1452)

<a id="args-f3d0a469cbfe53"></a> `gather_m_get_tma_copy_fn`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), Int32, num_bits_per_copy=128)`，目标分片/映射为 `cute.make_layout(num_warps)`，值或线程布局为 `cute.make_layout(4)`。 [copy_utils.py 第 1403 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1403)

<a id="args-dad60d24fa50d9"></a> `load_h_chunk_async`：copy atom为 `atom_async_copy`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [recurrent_kda.py 第 159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L159)

<a id="args-c8432077e1ed81"></a> `load_qkvg_async`：copy atom为 `atom_async`，目标分片/映射为 `thr_layout`，值或线程布局为 `val_layout`。 [recurrent_kda.py 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L235)

<a id="args-17c61f6cf5f266"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [gdn_decode_nontranspose.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L637)

<a id="args-b672b1c13dc2ff"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [gdn_decode_pretranspose.py 第 836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L836)

<a id="args-9e63237646d33f"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout_small`，值或线程布局为 `val_layout_small`。 [gdn_decode_nontranspose.py 第 557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L557)

<a id="args-75a5dcce07aff1"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：copy atom为 `copy_atom`，目标分片/映射为 `thread_layout`，值或线程布局为 `val_layout`。 [gdn_decode_pretranspose.py 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L729)

[返回cute.make_tiled_copy_tv 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
