# cute.make_rmem_tensor_like · 调用时的参数与作用域（1）

按参照布局在寄存器构造工作 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f281b37e791614"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`tRG_gdK[None, 0, None]`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2847 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2847)

<a id="args-a5934d34f4a4a8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue_write_zero`：`tdQgdQ_staged[None, 0, None, 0]`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2309 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2309)

<a id="args-b3658b431868a5"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`cute.append(cute.make_layout(tTMEM_LOADcO[None, 0, 0].shape), cute.make_layout(2, stride=cute.size(tTMEM_LOADcO[None, 0, 0].shape)))`，`self.pv_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1754 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1754)

<a id="args-03560abf7b74f6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCrSFC`，`cutlass.Float32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2461)

<a id="args-7a29f2c57f9e9f"></a> `CrossEntropy.kernel`：`tXgX`。 [cross_entropy.py 第 149 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L149)

<a id="args-e2c6b491a9368d"></a> `CrossEntropy.kernel`：`tXrX`，`Float32`。 [cross_entropy.py 第 256 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L256)

<a id="args-406315323294ac"></a> `CrossEntropyBackward.kernel`：`tXrX`，`Boolean`。 [cross_entropy.py 第 538 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L538)

<a id="args-acbf72e78ba37b"></a> `CrossEntropyBackward.kernel`：`thr`。 [cross_entropy.py 第 496 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L496)

<a id="args-40b906f5fe44cc"></a> `FFPAAttnBwdPreprocess.kernel`：`tOgO`。 [_bwd_preprocess.py 第 293 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L293)

<a id="args-9865844e5e55fa"></a> `FFPAAttnBwdPreprocess.kernel`：`tOgdO`。 [_bwd_preprocess.py 第 294 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L294)

<a id="args-74650d80c43d2e"></a> `FFPAAttnBwdPreprocess.kernel`：`tdQgdQaccum`。 [_bwd_preprocess.py 第 353 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L353)

<a id="args-85f95ab7295067"></a> `FlashAttentionBackwardPreprocess.kernel`：`tOgO`。 [flash_bwd_preprocess.py 第 371 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L371)

<a id="args-251f87d5363a44"></a> `FlashAttentionBackwardPreprocess.kernel`：`tOgdO`。 [flash_bwd_preprocess.py 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L372)

<a id="args-82167168ca02a8"></a> `FlashAttentionBackwardPreprocess.kernel`：`tdQgdQaccum`。 [flash_bwd_preprocess.py 第 429 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_preprocess.py#L429)

<a id="args-b80525632e90d6"></a> `FlashAttentionForwardCombine.kernel`：`tOrO`，`self.dtype`。 [flash_fwd_combine.py 第 645 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L645)

<a id="args-6a103163558309"></a> `FlashAttentionForwardCombine.kernel`：`tOrO_partial`，`Float32`。 [flash_fwd_combine.py 第 606 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L606)

<a id="args-4b87a52227728d"></a> `FlashAttentionForwardCombine.kernel`：`tOsO_partial[None, None, None, 0]`。 [flash_fwd_combine.py 第 605 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L605)

<a id="args-40de7bb26260e2"></a> `FlashAttentionForwardCombine.kernel`：`ts2rsLSE`。 [flash_fwd_combine.py 第 509 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L509)

<a id="args-284c42bb2aefb7"></a> `FlashAttentionForwardSm90.first_half_block_overlap`：`tOrP_acc`，`self.dtype`。 [flash_fwd_sm90.py 第 1307 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1307)

<a id="args-714147e2eb95d9"></a> `FlashAttentionForwardSm90.mma`：`softmax.row_max`，`Float32`。 [flash_fwd_sm90.py 第 1012 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1012)

<a id="args-a0640c43f8c1a1"></a> `FlashAttentionForwardSm90.mma_one_n_block`：`tOrP_acc`，`self.dtype`。 [flash_fwd_sm90.py 第 1387 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1387)

<a id="args-f958c195f9b491"></a> `FlashAttentionForwardSm90.mma_one_n_block_intrawg_overlap`：`tOrP_acc`，`self.dtype`。 [flash_fwd_sm90.py 第 1459 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L1459)

<a id="args-07777bfd8ff749"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`tOrOs_r2g_f32[split]`，`self.dtype_O`。 [flash_fwd_mla_sm100.py 第 3026 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3026)

<a id="args-5bce6d118d58aa"></a> `FlashAttentionMLAForwardSm100.correction_rescale`：`tOcO_t2r[None, None, 0]`，`self.dtype_acc`。 [flash_fwd_mla_sm100.py 第 3148 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L3148)

<a id="args-7c8e51f3a73b00"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`tDCrDC_a`，`mat_32x32.element_type`。 [gated_delta_net_chunked.py 第 2827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2827)

<a id="args-3c15a38d1ef71f"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`tOrO_cv`，`mat_32x32.element_type`。 [gated_delta_net_chunked.py 第 2834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2834)

<a id="args-534bd60010cc22"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`tDCrDC_a`，`mat_64x64.element_type`。 [gated_delta_net_chunked.py 第 2924 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2924)

<a id="args-ebdfd16533439d"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`tOrO_cv`，`mat_64x64.element_type`。 [gated_delta_net_chunked.py 第 2931 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2931)

<a id="args-fe928cacf5f172"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`tDCrDC_a`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2734 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2734)

<a id="args-85ada5e65f4e8a"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`tOrO_cv[(None, 0), None, None]`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2741 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2741)

<a id="args-5403d1aa732153"></a> `GatedDeltaNetChunkedKernel._invert_diagonal_NxN`：`row_f16`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2622)

<a id="args-5d0fb5318f7638"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tRT_tCcState`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2976 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2976)

<a id="args-10bad035825e1c"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tRT_tCcState`，`self.state_dtype`。 [gated_delta_net_chunked.py 第 2977 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2977)

<a id="args-53f8a06cb0bd0b"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tTR_tCcState`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3063 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3063)

<a id="args-df41d3dbf19b92"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tTR_tCcState`，`self.state_dtype`。 [gated_delta_net_chunked.py 第 3064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3064)

<a id="args-be67acb8dd7784"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tCrAI`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2536 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2536)

<a id="args-8a2c43105cfa37"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tCsAI`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2535)

<a id="args-df2252e8d21fb6"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tKKrKK`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2407)

<a id="args-e6472ff2560f60"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tQKrQK`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 2447 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2447)

<a id="args-711e3770dd91cb"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tTR_tScS`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 2405 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2405)

<a id="args-5749c299cfdca2"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tRT_tCcShared_inp`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3268)

<a id="args-f42e32aaed85c7"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tRT_tCcState_inp`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3213)

<a id="args-25df2fa0ad231f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tRT_tCcV`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3445)

<a id="args-4d3bbc80257512"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_rDv`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3528)

<a id="args-1e2ca9866dab37"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_rNv`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3504)

<a id="args-126e46a90391bc"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tCcQS`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3300)

<a id="args-797a30ee508d04"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tCcShared`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3441)

<a id="args-195ccfc0ef5822"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tCcState`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3186 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3186)

<a id="args-273bb8ff8a334f"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tCcState`，`self.state_dtype`。 [gated_delta_net_chunked.py 第 3187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3187)

<a id="args-0f61a3c6ecdb17"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tOcO`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 3549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3549)

<a id="args-8cd3bf6f5de172"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tTR_tOrO`，`self.io_dtype`。 [gated_delta_net_chunked.py 第 3550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3550)

<a id="args-9b31c94d6778b6"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`tGgGate`，`self.acc_dtype`。 [gated_delta_net_chunked.py 第 1877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1877)

<a id="args-ddd1991b15e370"></a> `GemmActMixin.epi_convert_aux_out`：`tRS_rAuxOut`，`self.aux_out_dtype`。 [gemm_act.py 第 159 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L159)

<a id="args-9e1b7b6ed04752"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rD`。 [gemm_dact.py 第 142 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L142)

<a id="args-6e66b74bb2830c"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rD`，`Float32`。 [gemm_dact.py 第 141 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L141)

<a id="args-cdec94f6e0dcda"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rXY_f32x2`，`Float32`。 [gemm_dact.py 第 140 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L140)

<a id="args-219cafbebb80a2"></a> `GemmSqReduceMixin.epi_visit_subtile`：`tRS_rD`。 [gemm_sq_reduce.py 第 112 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sq_reduce.py#L112)

<a id="args-22a72300a5414b"></a> `GroupedQueryAttentionDecode.decode`：`colmax`。 [gqa_decode.py 第 1324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1324)

<a id="args-bf4e38f1ed510b"></a> `GroupedQueryAttentionDecode.decode`：`sM`。 [gqa_decode.py 第 1292 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1292)

<a id="args-2b3edc12e20c61"></a> `GroupedQueryAttentionDecodePaged.decode`：`colmax`。 [gqa_decode_paged.py 第 1558 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1558)

<a id="args-23f60cf1ed332c"></a> `GroupedQueryAttentionDecodePaged.decode`：`sM`。 [gqa_decode_paged.py 第 1494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1494)

<a id="args-01b1a23b73b672"></a> `HadamardTransform.kernel`：`tOgO`，`tXrO.element_type`。 [hadamard.py 第 784 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L784)

<a id="args-218c8c9a8febcb"></a> `HadamardTransform.kernel`：`tXgO[..., 0]`。 [hadamard.py 第 704 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L704)

<a id="args-19f0a01e6de7a7"></a> `HadamardTransform.kernel`：`tXgX[..., 0]`。 [hadamard.py 第 703 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L703)

<a id="args-cdeeba5e8578f5"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`tOrO_cv`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 5218 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5218)

[返回cute.make_rmem_tensor_like 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
