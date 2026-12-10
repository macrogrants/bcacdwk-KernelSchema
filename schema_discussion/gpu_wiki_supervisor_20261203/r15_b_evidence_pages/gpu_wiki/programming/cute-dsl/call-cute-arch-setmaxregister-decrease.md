# cute.arch.setmaxregister_decrease · 调用时的参数与作用域

参与 warpgroup 归还寄存器预算，和配套使用者核对。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f8d1b80339f93f"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`self.load_register_requirement`。 [dense_gemm_bf16_fp4_blackwell.py 第 1036 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1036)

<a id="args-a0d5322b64d0a3"></a> `CPDeltaRuleFixupSm90.kernel`：`40`。 [delta_rule_cp_sm90.py 第 2183 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2183)

<a id="args-d05699365c9727"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`load_registers`。 [delta_rule_cp_sm90.py 第 1465 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1465)

<a id="args-392066d815654f"></a> `CPDeltaRulePrefillSm90.kernel`：`aux_mma_registers`。 [delta_rule_cp_sm90.py 第 3528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3528)

<a id="args-75aefe40f21b2f"></a> `CPDeltaRulePrefillSm90.kernel`：`load_registers`。 [delta_rule_cp_sm90.py 第 3469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3469)

<a id="args-59f777ce4f8aef"></a> `ChunkDeltaRuleFwdH.kernel`：`self.num_regs_others`。 [chunk_delta_h_sm100.py 第 897 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L897)

<a id="args-15aeb2e9c89425"></a> `ChunkDeltaRulePreScanFused.kernel`：`self.num_regs_others`。 [pre_scan.py 第 649 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L649)

<a id="args-78ed509a71f3b6"></a> `ChunkGlaFwdO.kernel`：`self.num_regs_others`。 [fwd_o_sm100.py 第 863 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L863)

<a id="args-900d3cbc75430e"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.num_regs_others`。 [chunk_wy_dqkg_sm100.py 第 2183 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2183)

<a id="args-eb3b513eb21f5f"></a> `DenseGemmKernel.kernel`：`self.load_register_requirement`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1863)

<a id="args-827e51a95b95ef"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`self.num_producer_regs`。 [_dkdv_d512_sm90.py 第 646 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L646)

<a id="args-4eb088c00bdc6d"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`self.num_producer_regs`。 [_dkdv_d384_sm90.py 第 851 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L851)

<a id="args-42935de486d428"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`self.num_producer_regs`。 [_dq_d512_sm90.py 第 655 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L655)

<a id="args-46f9c0d90e6806"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`self.num_producer_regs`。 [_dq_d384_sm90.py 第 757 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L757)

<a id="args-a53e645a3fec2f"></a> `FFPAAttnFwdSm90SplitD.kernel`：`self.num_producer_regs`。 [_fwd_d512_sm90.py 第 751 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L751)

<a id="args-517025c6a06946"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_empty`。 [flash_bwd_sm100.py 第 1425 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1425)

<a id="args-830d7ba337ed3f"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_load`。 [flash_bwd_sm100.py 第 1447 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1447)

<a id="args-bd221f408ea2ff"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_mma`。 [flash_bwd_sm100.py 第 1497 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1497)

<a id="args-90fbca86244512"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_mma if self.use_2cta_instrs else self.num_regs_empty`。 [flash_bwd_sm100.py 第 1430 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1430)

<a id="args-0f236ae84bee8e"></a> `FlashAttentionBackwardSm90.kernel`：`self.num_producer_regs`。 [flash_bwd_sm90.py 第 757 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L757)

<a id="args-e048b5689c0ce0"></a> `FlashAttentionForwardSm100.kernel`：`self.num_regs_correction`。 [flash_fwd_sm100.py 第 1312 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1312)

<a id="args-dcfac764a6c6b9"></a> `FlashAttentionForwardSm100.kernel`：`self.num_regs_other`。 [flash_fwd_sm100.py 第 1170 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1170)

<a id="args-d1ceaa0d7f6776"></a> `FlashAttentionForwardSm100Simple.kernel`：`self.num_regs_correction`。 [flash_fwd_sm100_trace.py 第 1003 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1003)

<a id="args-e53a4c8c3467ff"></a> `FlashAttentionForwardSm100Simple.kernel`：`self.num_regs_other`。 [flash_fwd_sm100_trace.py 第 880 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L880)

<a id="args-2368be48ed2393"></a> `FlashAttentionForwardSm90.kernel`：`self.num_producer_regs`。 [flash_fwd_sm90.py 第 581 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L581)

<a id="args-879f325b8d8039"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_cpasync`。 [flash_fwd_mla_sm100.py 第 1064 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1064)

<a id="args-08c388a21c497a"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_epilogue`。 [flash_fwd_mla_sm100.py 第 1203 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1203)

<a id="args-af2e5942e859f3"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_load`。 [flash_fwd_mla_sm100.py 第 1048 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1048)

<a id="args-e23f2bed9bad57"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_mma`。 [flash_fwd_mla_sm100.py 第 1125 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1125)

<a id="args-79595ffebd226e"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_other`。 [flash_fwd_mla_sm100.py 第 1029 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1029)

<a id="args-44483671196340"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_cpasync`。 [flash_bwd_mla_sm100.py 第 921 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L921)

<a id="args-8bb14eac4358e7"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_epilogue`。 [flash_bwd_mla_sm100.py 第 1045 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1045)

<a id="args-d515703d31915f"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_load`。 [flash_bwd_mla_sm100.py 第 909 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L909)

<a id="args-05f0a2e36372b0"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_mma`。 [flash_bwd_mla_sm100.py 第 974 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L974)

<a id="args-84a61f8627d6a2"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_other`。 [flash_bwd_mla_sm100.py 第 892 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L892)

<a id="args-a2a08a91158cc2"></a> `GatedDeltaNetChunkedKernel.kernel`：`self.num_regs_other`。 [gated_delta_net_chunked.py 第 1371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1371)

<a id="args-aa9778dac76fd3"></a> `GemmSm100.kernel`：`self.num_regs_other`。 [gemm_sm100.py 第 1048 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1048)

<a id="args-ea217037d6a0a7"></a> `GemmSm120.kernel`：`self.num_regs_load`。 [gemm_sm120.py 第 255 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L255)

<a id="args-2c60e13ed8141d"></a> `GemmSm90.kernel`：`self.num_regs_load`。 [gemm_sm90.py 第 652 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L652)

<a id="args-9a75c01a6a52af"></a> `GroupedQueryAttentionDecode.decode`：`mma_tma_regs`。 [gqa_decode.py 第 887 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L887)

<a id="args-a7de20de2135a0"></a> `GroupedQueryAttentionDecode.decode`：`softmax_regs`。 [gqa_decode.py 第 1167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1167)

<a id="args-e79d0a0e4cf685"></a> `GroupedQueryAttentionDecodePaged.decode`：`mma_tma_regs`。 [gqa_decode_paged.py 第 971 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L971)

<a id="args-7f979e543a9d64"></a> `GroupedQueryAttentionDecodePaged.decode`：`softmax_regs`。 [gqa_decode_paged.py 第 1360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1360)

<a id="args-06aecebfbcaeae"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.num_regs_other`。 [lightning_attn_sm100.py 第 1237 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1237)

<a id="args-0552382c81ca56"></a> `MoEDynamicKernel.kernel`：`self.load_register_requirement`。 [moe_dynamic_kernel.py 第 1737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1737)

<a id="args-c0baf17fb3f770"></a> `MoEMicroKernel.kernel`：`self.load_register_requirement`。 [moe_micro_kernel.py 第 2214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2214)

<a id="args-5d75e5b9f6721c"></a> `MoEStaticKernel.kernel`：`self.load_register_requirement`。 [moe_static_kernel.py 第 2116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L2116)

<a id="args-13262cd87ba879"></a> `SSDKernel.kernel`：`self.num_regs_epilogue_warps`。 [ssd_kernel.py 第 1133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1133)

<a id="args-79980f9d8f327e"></a> `SSDKernel.kernel`：`self.num_regs_uniform_warps`。 [ssd_kernel.py 第 956 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L956)

<a id="args-598a67026b72d6"></a> `_FullyFusedDeltaRuleSm120.kernel`：`load_registers`。 [delta_rule_sm120.py 第 1843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1843)

<a id="args-d6ddf93852461f"></a> `_FullyFusedDeltaRuleSm90.kernel`：`aux_mma_registers`。 [delta_rule_sm90.py 第 2229 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2229)

<a id="args-2f5af49df8d98f"></a> `_FullyFusedDeltaRuleSm90.kernel`：`load_registers`。 [delta_rule_sm90.py 第 2169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2169)

<a id="args-ec16cdf13a0f2d"></a> `dQdQvGemmKernel.kernel`：`self.num_regs_other`。 [flash_bwd_mla_dq_dqv_sm100.py 第 697 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L697)

[返回cute.arch.setmaxregister_decrease 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
