# cute.make_copy_atom · 调用时的参数与作用域（2）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1762592dfe839e"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L299)

<a id="args-18f573c7b649d5"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=2)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 305 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L305)

<a id="args-05c9187ecf25bd"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L302)

<a id="args-8ca0522a434f25"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L311)

<a id="args-a1a9c8f3a4b99f"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=1)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L123)

<a id="args-3dec477eace19e"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=1)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 126 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L126)

<a id="args-b734897ced92f0"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=1)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L129)

<a id="args-05410d7f68b6ba"></a> `CorrectionRole.rescale`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [correction.py 第 104 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L104)

<a id="args-2fcce61cfac9c9"></a> `CorrectionRole.rescale`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(corr_tile_size))`，`self.pv_acc_dtype`。 [correction.py 第 108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L108)

<a id="args-5c4222cb91f672"></a> `CorrectionRole.run`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(2))`，`self.qk_acc_dtype`。 [correction.py 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L314)

<a id="args-98ff6330bc69dc"></a> `CpasyncGatherKVManager.create`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`dtype`，`num_bits_per_copy=universal_copy_bits`。 [topk_gather_kv.py 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L90)

<a id="args-c299811da17469"></a> `DenseGemmKernel._make_cpasync_tiled_copy`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`dtype`，`num_bits_per_copy=copy_bits`。 [dense_blockscaled_gemm_sm120_b12x.py 第 709 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L709)

<a id="args-4707ae968a08de"></a> `DenseGemmKernel._make_scale_tiled_copy`：`cute.nvgpu.CopyUniversalOp()`，`dtype`，`num_bits_per_copy=copy_bits`。 [dense_blockscaled_gemm_sm120_b12x.py 第 730 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L730)

<a id="args-4ffb75dc982f20"></a> `DenseGemmKernel.epilogue`：`cute.nvgpu.CopyUniversalOp()`，`self.c_dtype`。 [dense_gemm.py 第 1094 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1094)

<a id="args-bc2adff05482e7"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.c_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1560 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1560)

<a id="args-15ecdda6280a77"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.sf_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1194)

<a id="args-4e5289050f9838"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1178)

<a id="args-4b1b0f0a937409"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.b_layout.is_n_major_b(), 4)`，`self.b_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1174)

<a id="args-2fed26a8337ef3"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(_is_m_major, 2)`，`self.c_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1555 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1555)

<a id="args-4b811337707b33"></a> `DenseGemmKernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(self.c_layout.is_m_major_c(), 2)`，`self.c_dtype`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1566)

<a id="args-131d6feb897763"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cute.nvgpu.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_dkdv_generic_sm80.py 第 190 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L190)

<a id="args-d00c0510a07e44"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.dkdv_storage_dtype`，`num_bits_per_copy=2 * self.dkdv_storage_dtype.width`。 [_dkdv_generic_sm80.py 第 410 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L410)

<a id="args-b2228dca47b941"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [_dkdv_generic_sm80.py 第 368 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L368)

<a id="args-7516d2f1fd87c4"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [_dkdv_generic_sm80.py 第 371 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L371)

<a id="args-3fae13e5947133"></a> `FFPAAttnBwdDQSm80SplitDGeneric._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cute.nvgpu.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_dq_generic_sm80.py 第 171 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L171)

<a id="args-ef8b85e9124932"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=2 * self.dtype.width`。 [_dq_generic_sm80.py 第 362 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L362)

<a id="args-6bfb6aad0d9c9d"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [_dq_generic_sm80.py 第 328 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L328)

<a id="args-c6cf4fe22d145a"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [_dq_generic_sm80.py 第 331 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L331)

<a id="args-0f2df3a14ffdcf"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cute.nvgpu.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_fwd_generic_sm80.py 第 233 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L233)

<a id="args-f709f4be4e40d9"></a> `FFPAAttnFwdSm80SplitD._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_fwd_generic_sm80.py 第 238 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L238)

<a id="args-418ff6caf4e226"></a> `FFPAAttnFwdSm80SplitD.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [_fwd_generic_sm80.py 第 493 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L493)

<a id="args-33ddca0c2d95f3"></a> `FFPAAttnFwdSm80SplitD.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [_fwd_generic_sm80.py 第 496 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L496)

<a id="args-a6da1d18a94a8d"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=2 * self.dtype.width`。 [_fwd_generic_sm80.py 第 920 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L920)

<a id="args-22063a6298283f"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cute.nvgpu.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_fwd_generic_sm80.py 第 1123 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1123)

<a id="args-e9d4dfd1707260"></a> `FFPAAttnSm80SplitDPersistQ._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [_fwd_generic_sm80.py 第 1128 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1128)

<a id="args-562ba726de36fe"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [_fwd_generic_sm80.py 第 1386 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1386)

<a id="args-50c5570da8febd"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [_fwd_generic_sm80.py 第 1389 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1389)

<a id="args-2715ad049a8bba"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=2 * self.dtype.width`。 [_fwd_generic_sm80.py 第 1791 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1791)

<a id="args-e1f638de23d4a2"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`Float32`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd_postprocess.py 第 139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L139)

<a id="args-1071d401f664ed"></a> `FlashAttentionBackwardPostprocess._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`Float32`，`num_bits_per_copy=128`。 [flash_bwd_postprocess.py 第 161 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L161)

<a id="args-d178500c55eba9"></a> `FlashAttentionBackwardPostprocess.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=128`。 [flash_bwd_postprocess.py 第 548 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L548)

<a id="args-facde3e9d62089"></a> `FlashAttentionBackwardPostprocess.kernel`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(self.dQ_reduce_ncol))`，`Float32`。 [flash_bwd_postprocess.py 第 384 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L384)

<a id="args-d09d00c209c5aa"></a> `FlashAttentionBackwardSm100.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.dk_dtype`，`num_bits_per_copy=128`。 [flash_bwd_sm100.py 第 589 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L589)

<a id="args-01f88bf88f3f79"></a> `FlashAttentionBackwardSm100.compute_loop`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`Float32`。 [flash_bwd_sm100.py 第 2905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2905)

<a id="args-e16aaf6ea1e24f"></a> `FlashAttentionBackwardSm100.compute_loop`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(16))`，`Float32`。 [flash_bwd_sm100.py 第 2908 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2908)

<a id="args-508642f4554742"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(self.dQ_reduce_ncol_t2r))`，`Float32`。 [flash_bwd_sm100.py 第 3478 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3478)

<a id="args-7d215f94b148a8"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`cute.nvgpu.CopyUniversalOp()`，`self.dk_dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd_sm100.py 第 3819 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3819)

<a id="args-e7f112cab923e1"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`cute.nvgpu.CopyUniversalOp()`，`self.dv_dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd_sm100.py 第 3767 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3767)

<a id="args-412b527e5eece8"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(16))`，`Float32`。 [flash_bwd_sm100.py 第 3743 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3743)

<a id="args-9733e2b70c0423"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(self.dK_reduce_ncol))`，`Float32`。 [flash_bwd_sm100.py 第 3949 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3949)

<a id="args-fadcca4544c920"></a> `FlashAttentionBackwardSm100.load`：`cpasync.CopyBulkG2SOp()`，`Float32`。 [flash_bwd_sm100.py 第 1897 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1897)

<a id="args-03b0cbd34ca3cd"></a> `FlashAttentionBackwardSm80._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd.py 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L279)

<a id="args-b4b1a06650d69b"></a> `FlashAttentionBackwardSm80._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd.py 第 238 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L238)

<a id="args-f3f1715928c56a"></a> `FlashAttentionBackwardSm80._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`，`num_bits_per_copy=cutlass.Float32.width`。 [flash_bwd.py 第 286 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L286)

<a id="args-5b8f149e02a1d7"></a> `FlashAttentionBackwardSm80._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_bwd.py 第 244 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L244)

<a id="args-9713c8c35e8936"></a> `FlashAttentionBackwardSm80.epilogue`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=2 * self.dtype.width`。 [flash_bwd.py 第 1084 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L1084)

<a id="args-57916a116c07c8"></a> `FlashAttentionBackwardSm80.kernel`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=2 * self.dtype.width`。 [flash_bwd.py 第 694 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L694)

<a id="args-25860b60538eaf"></a> `FlashAttentionBackwardSm80.kernel`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [flash_bwd.py 第 667 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L667)

<a id="args-b80fbb91ae5019"></a> `FlashAttentionBackwardSm80.kernel`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [flash_bwd.py 第 670 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L670)

<a id="args-8a28b05c3cea20"></a> `FlashAttentionBackwardSm90._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`Float32`，`num_bits_per_copy=128`。 [flash_bwd_sm90.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L242)

<a id="args-84a6a642f4fdd8"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`cute.nvgpu.CopyUniversalOp()`，`Float32`，`num_bits_per_copy=128`。 [flash_bwd_sm90.py 第 1723 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1723)

<a id="args-2ca455ebef7573"></a> `FlashAttentionForwardBase._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd.py 第 249 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L249)

<a id="args-ec93e32dae09c7"></a> `FlashAttentionForwardBase._setup_attributes`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd.py 第 255 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L255)

<a id="args-5b497f2acb53ab"></a> `FlashAttentionForwardCombine._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.ALWAYS)`，`Float32`，`num_bits_per_copy=lse_copy_bits`。 [flash_fwd_combine.py 第 138 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L138)

<a id="args-fe72063995874e"></a> `FlashAttentionForwardCombine._setup_attributes`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`self.dtype_partial`，`num_bits_per_copy=universal_copy_bits`。 [flash_fwd_combine.py 第 97 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L97)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
