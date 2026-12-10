# cute.make_copy_atom · 调用时的参数与作用域（1）

把拷贝操作与元素表示绑定成 copy atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dbb2fe04d97278"></a> `AddRMSNormFP4QuantKernel.kernel`：`cute.nvgpu.CopyUniversalOp()`，`mR.element_type`，`num_bits_per_copy=COPY_BITS`。 [add_rmsnorm_fp4quant.py 第 464 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L464)

<a id="args-07a6fe5b8c7b1c"></a> `AddRMSNormFP4QuantKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mX.element_type`，`num_bits_per_copy=COPY_BITS`。 [add_rmsnorm_fp4quant.py 第 457 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L457)

<a id="args-4b3116d69b8e42"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.nvgpu.warp.LdMatrix8x8x16bOp(self.a_layout.is_m_major_a(), 4)`，`self.a_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 676 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L676)

<a id="args-4d600a8c6a9e05"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.nvgpu.warp.StMatrix8x8x16bOp(self.c_layout.is_m_major_c(), 4)`，`self.c_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 909 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L909)

<a id="args-abbeb998d21756"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tmem_load_op`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2513 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2513)

<a id="args-214c3c736ebf6f"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tmem_copy_op`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2905 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2905)

<a id="args-8b529be3ec7c9c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.ALWAYS)`，`self.acc_dtype`，`num_bits_per_copy=self.acc_dtype.width`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1924 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1924)

<a id="args-890b073bc2df66"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(16))`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2083 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2083)

<a id="args-f73cb1e09a8564"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tcgen05.St32x32bOp(tcgen05.Repetition(32))`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2169 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2169)

<a id="args-b71585b8abbc29"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2227 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2227)

<a id="args-56ae1f3bccf52b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.ALWAYS)`，`self.acc_dtype`，`num_bits_per_copy=self.acc_dtype.width`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1076 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1076)

<a id="args-d5af50b47e9987"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.pv_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1823 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1823)

<a id="args-55ffce06f248d3"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(16))`，`self.pv_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1739 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1739)

<a id="args-aaae42c4a26b05"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tcgen05.St32x32bOp(tcgen05.Repetition(16))`，`self.pv_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1745 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1745)

<a id="args-38dc5469d5b84b"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(2))`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1719 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1719)

<a id="args-96fc10e49af527"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tcgen05.Ld32x32bOp(tcgen05.Repetition(32))`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1547 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1547)

<a id="args-4b44d51e1a1a0d"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tcgen05.St32x32bOp(tcgen05.Repetition(32))`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1641 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1641)

<a id="args-bd586313be33aa"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(2))`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1586 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1586)

<a id="args-5f0570dbfadfbd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2934 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2934)

<a id="args-fd195bafd53b23"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2566 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2566)

<a id="args-1afd0b6704cc39"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 3041 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3041)

<a id="args-776c784515d627"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.ALWAYS)`，`cutlass.Int32`，`num_bits_per_copy=cutlass.Int32.width`。 [mla_decode_fp16.py 第 1595 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1595)

<a id="args-1017aa4d87fd53"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 3102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3102)

<a id="args-38b9c7e690e09d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`cute.nvgpu.CopyUniversalOp()`，`self.q_dtype`，`num_bits_per_copy=universal_copy_bits`。 [mla_decode_fp16.py 第 2840 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2840)

<a id="args-18226105702f7a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2669 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2669)

<a id="args-d5264a434d6370"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tcgen05.copy.LdRed32x32bOp(tcgen05.copy.Repetition(64), redOp=tcgen05.TmemLoadRedOp.MAX)`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2721 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2721)

<a id="args-c3b7ffa508b549"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3360)

<a id="args-83d028dd414248"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2740 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2740)

<a id="args-7d6b32cb9dd8a1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3467)

<a id="args-d0a9db5d2d21cb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2810)

<a id="args-dd85fe1ba572fe"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(4))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2877 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2877)

<a id="args-22718b5f4fa0e2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3528)

<a id="args-ad86eadd50a72a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`cute.nvgpu.CopyUniversalOp()`，`self.q_dtype`，`num_bits_per_copy=universal_copy_bits`。 [mla_decode_fp8.py 第 3241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3241)

<a id="args-9cac191e271553"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tcgen05.copy.Ld32x32bOp(tcgen05.copy.Repetition(32))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3017 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3017)

<a id="args-f3964d61471cd8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tcgen05.copy.LdRed32x32bOp(tcgen05.copy.Repetition(64), redOp=tcgen05.TmemLoadRedOp.MAX)`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3072 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3072)

<a id="args-f5c37792795596"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`tcgen05.copy.St32x32bOp(tcgen05.copy.Repetition(1))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 2919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2919)

<a id="args-1051b010a5c9a4"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp()`，`mSFA_mkl.element_type`，`num_bits_per_copy=32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1612)

<a id="args-146206927d9b7f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.nvgpu.cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`mA_mkl.element_type`，`num_bits_per_copy=128`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1599 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1599)

<a id="args-e0c31fa5307c62"></a> `BlockScaledContiguousGatherGroupedGemmKernel.mainloop_s2t_copy_and_partition`：`tcgen05.Cp4x32x128bOp(self.cta_group)`，`self.sf_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1119)

<a id="args-a85c1b03f57621"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`cute.nvgpu.CopyR2GOp()`，`cutlass.Float32`，`num_bits_per_copy=64`。 [delta_rule_cp_sm90.py 第 1895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1895)

<a id="args-829b9e135ce1a3"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`。 [delta_rule_cp_sm90.py 第 1894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1894)

<a id="args-8e6bb141d9fa8b"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_gmem`：`cute.nvgpu.CopyUniversalOp()`，`self.acc_dtype`。 [delta_rule_cp_sm90.py 第 669 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L669)

<a id="args-d58f28fec95573"></a> `CPDeltaRuleMNPrecomputeSm90.store_acc_to_smem`：`warp.StMatrix8x8x16bOp(transpose=True, num_matrices=4)`，`self.dtype`。 [delta_rule_cp_sm90.py 第 648 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L648)

<a id="args-1803ffc8164d1f"></a> `CPDeltaRulePrefillSm90.cp_qk_and_t_epi`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.dtype`。 [delta_rule_cp_sm90.py 第 2510 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2510)

<a id="args-1207aacc9f673c"></a> `CPDeltaRuleTPrecomputeSm90.store_ikk_to_smem`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_cp_sm90.py 第 127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L127)

<a id="args-468347ec242f49"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`cute.nvgpu.CopyUniversalOp()`，`self.dtype`。 [delta_rule_cp_sm90.py 第 181 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L181)

<a id="args-eddd2c27819d72"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=4)`，`self.inverse_dtype`。 [delta_rule_cp_sm90.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L169)

<a id="args-d74179f4167135"></a> `ChunkDeltaRuleFwdH.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.io_dtype`，`num_bits_per_copy=universal_copy_bits`。 [chunk_delta_h_sm100.py 第 469 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L469)

<a id="args-179ee152bfad18"></a> `ChunkDeltaRuleFwdH.kernel`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(16), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [chunk_delta_h_sm100.py 第 1191 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1191)

<a id="args-2954744eb482cb"></a> `ChunkDeltaRuleFwdH.kernel`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [chunk_delta_h_sm100.py 第 1209 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1209)

<a id="args-062287e13a8f4a"></a> `ChunkDeltaRuleFwdH.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(16), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1225 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1225)

<a id="args-0016a36c2ddd11"></a> `ChunkDeltaRuleFwdH.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(8), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1258 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1258)

<a id="args-0d0fc855a7048a"></a> `ChunkDeltaRuleMerge.__call__`：`cpasync.CopyG2SOp(cache_mode=cpasync.LoadCacheMode.GLOBAL)`，`cutlass.Float32`，`num_bits_per_copy=_VEC * 32`。 [merge.py 第 181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L181)

<a id="args-e9db0abbd257f4"></a> `ChunkDeltaRuleMerge.__call__`：`cute.nvgpu.CopyUniversalOp()`，`cutlass.Float32`，`num_bits_per_copy=_VEC * 32`。 [merge.py 第 192 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L192)

<a id="args-2db92ab4d99cf3"></a> `ChunkDeltaRulePreScanFused.kernel`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(16), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [pre_scan.py 第 785 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L785)

<a id="args-0bac95bf944c17"></a> `ChunkDeltaRulePreScanFused.kernel`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(8), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [pre_scan.py 第 802 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L802)

<a id="args-8c17cf21a8e0e3"></a> `ChunkDeltaRulePreScanFused.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(16), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [pre_scan.py 第 817 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L817)

<a id="args-61412a429f1309"></a> `ChunkDeltaRulePreScanFused.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(8), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [pre_scan.py 第 827 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L827)

<a id="args-b82b4e24895f6a"></a> `ChunkGlaFwdO.__call__`：`cute.nvgpu.CopyUniversalOp()`，`self.io_dtype`，`num_bits_per_copy=universal_copy_bits`。 [fwd_o_sm100.py 第 585 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L585)

<a id="args-ceba5ee43098b1"></a> `ChunkGlaFwdO.kernel`：`tcgen05.Ld16x256bOp(tcgen05.Repetition(16), tcgen05.Pack.NONE)`，`self.acc_dtype`。 [fwd_o_sm100.py 第 1151 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1151)

<a id="args-79f98e52d7dc9d"></a> `ChunkGlaFwdO.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(16), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [fwd_o_sm100.py 第 1170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1170)

<a id="args-d2c5bdbcd78d86"></a> `ChunkGlaFwdO.kernel`：`tcgen05.St16x128bOp(tcgen05.Repetition(8), tcgen05.Unpack.NONE)`，`self.io_dtype`。 [fwd_o_sm100.py 第 1187 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1187)

<a id="args-a152ac45cd4d8a"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`warp.LdMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L204)

<a id="args-f14db007e161a2"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`warp.LdMatrix8x8x16bOp(transpose=True, num_matrices=2)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L207)

<a id="args-8e7f0419d458c9"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`warp.StMatrix8x8x16bOp(transpose=False, num_matrices=2)`，`cutlass.Float16`。 [collective_inverse_hmma.py 第 210 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L210)

[返回cute.make_copy_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
