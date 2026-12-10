# cute.arch.make_warp_uniform · 调用时的参数与作用域（1）

将值以 warp 一致形式供后续运算使用。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f5a9121b9b2eb6"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_gemm_bf16_fp4_blackwell.py 第 497 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L497)

<a id="args-e646fb75c1520a"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`warp_idx`。 [dense_gemm_bf16_fp4_blackwell.py 第 488 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L488)

<a id="args-87f47ab5001bd8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`cute.arch.block_idx_in_cluster()`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1131 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1131)

<a id="args-f72eaaa2fa8ede"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`cute.arch.warp_idx()`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 843 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L843)

<a id="args-e80d4e4cad4def"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`cute.arch.warp_idx()`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2926 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2926)

<a id="args-cc739e4566dbed"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.mma_2cta`：`cute.arch.block_idx_in_cluster()`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2130 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2130)

<a id="args-1090d2da8c48bc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`cute.arch.block_idx_in_cluster()`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2208 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2208)

<a id="args-0a28b3c71a0437"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`cute.arch.warp_idx()`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2214 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2214)

<a id="args-eef150f90f8e07"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 642 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L642)

<a id="args-868a60bc6b98d0"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.arch.warp_idx()`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 626 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L626)

<a id="args-7e6137619faa77"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.arch.block_idx_in_cluster()`。 [sm100_hd256_2cta_fmha_forward.py 第 600 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L600)

<a id="args-3b5522d9b4a395"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.arch.warp_idx()`。 [prefill.py 第 383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L383)

<a id="args-ac03134151f455"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp16.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1422)

<a id="args-a053877af68c7e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp16.py 第 927 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L927)

<a id="args-8e26d732c59dc4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp8.py 第 1652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1652)

<a id="args-3491da79e071b7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp8.py 第 1038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1038)

<a id="args-945aceea4ee3fd"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`cute.arch.warp_idx()`。 [mla_decode.py 第 646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L646)

<a id="args-b3dea351c4abc3"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`cute.arch.warp_idx()`。 [mla_decode.py 第 355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L355)

<a id="args-5d76c51112f1eb"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp8.py 第 665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L665)

<a id="args-04357157bd00a2"></a> `BlackwellMultiLatentAttentionForwardFP8.split_kv_kernel`：`cute.arch.warp_idx()`。 [mla_decode_fp8.py 第 359 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L359)

<a id="args-7a2c17281847f4"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1192)

<a id="args-5a2646c046eee3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`warp_idx`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1173)

<a id="args-7d71a51e37166d"></a> `CPDeltaRuleFixupSm90.kernel`：`cute.arch.warp_idx()`。 [delta_rule_cp_sm90.py 第 2096 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2096)

<a id="args-6027ec50b4d66b"></a> `CPDeltaRuleFixupSm90.kernel`：`tidx // 128`。 [delta_rule_cp_sm90.py 第 2097 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2097)

<a id="args-03b16df92ad35b"></a> `CPDeltaRuleFixupSm90.kernel`：`warp_idx % 4`。 [delta_rule_cp_sm90.py 第 2142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2142)

<a id="args-f054f50c879df2"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`cute.arch.warp_idx()`。 [delta_rule_cp_sm90.py 第 1322 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1322)

<a id="args-1cfe8d3ad96310"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`tidx // THREADS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 1323 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1323)

<a id="args-e90ab5249e5c5e"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`warp_idx % 4`。 [delta_rule_cp_sm90.py 第 1392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1392)

<a id="args-2829a3707c36fc"></a> `CPDeltaRulePrefillSm90.kernel`：`cute.arch.warp_idx()`。 [delta_rule_cp_sm90.py 第 3252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3252)

<a id="args-445e4811ed961d"></a> `CPDeltaRulePrefillSm90.kernel`：`tidx // THREADS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3253)

<a id="args-e369b4f06a0592"></a> `CPDeltaRulePrefillSm90.kernel`：`warp_idx % WARPS_PER_WARP_GROUP`。 [delta_rule_cp_sm90.py 第 3254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3254)

<a id="args-0a2745d68bd835"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`cute.arch.warp_idx()`。 [delta_rule_cp_sm90.py 第 286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L286)

<a id="args-cf2807ac550b22"></a> `ChunkDeltaRuleFwdH.kernel`：`cute.arch.warp_idx()`。 [chunk_delta_h_sm100.py 第 662 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L662)

<a id="args-db534d3d790132"></a> `ChunkDeltaRulePreScanFused.kernel`：`cute.arch.warp_idx()`。 [pre_scan.py 第 507 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L507)

<a id="args-6ce8e373e5ad6b"></a> `ChunkGlaFwdO.kernel`：`cute.arch.warp_idx()`。 [fwd_o_sm100.py 第 726 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L726)

<a id="args-a164c628b1ab3c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.arch.warp_idx()`。 [chunk_wy_dqkg_sm100.py 第 1190 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1190)

<a id="args-6a36a7bb028464"></a> `ColVecReduce.end_loop`：`tidx // cute.arch.WARP_SIZE`。 [epi_ops.py 第 947 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L947)

<a id="args-7bb5f25f0cb1e2"></a> `DenseGemmKernel.kernel`：`cute.arch.block_idx_in_cluster()`。 [dense_gemm.py 第 497 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L497)

<a id="args-e8809a9e8ebde2"></a> `DenseGemmKernel.kernel`：`warp_idx`。 [dense_gemm.py 第 477 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L477)

<a id="args-87f6f525f0d753"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dK_slice`：`cute.arch.warp_idx()`。 [_dkdv_d512_sm90.py 第 1666 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1666)

<a id="args-164368ca2927fd"></a> `FFPAAttnBwdDKDVSm90SplitD.epilogue_dV_slice`：`cute.arch.warp_idx()`。 [_dkdv_d512_sm90.py 第 1593 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1593)

<a id="args-02bb0abeb005ae"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`cute.arch.warp_idx()`。 [_dkdv_d512_sm90.py 第 524 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L524)

<a id="args-7d26c6ee60aa62"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`tidx // self.num_threads_per_warp_group`。 [_dkdv_d512_sm90.py 第 640 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L640)

<a id="args-c26462f6909f9d"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg1`：`cute.arch.warp_idx()`。 [_dkdv_d512_sm90.py 第 1142 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1142)

<a id="args-ba6e8cb0db13a3"></a> `FFPAAttnBwdDKDVSm90SplitD.mma_wg2`：`cute.arch.warp_idx()`。 [_dkdv_d512_sm90.py 第 1425 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L1425)

<a id="args-b8c5531f74d118"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_slice`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 2192 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2192)

<a id="args-187728570012d2"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dK_tail_slice`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 2315 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2315)

<a id="args-3b786e86f98c0e"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_slice`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 2129 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2129)

<a id="args-e2c35660e43f82"></a> `FFPAAttnBwdDKDVSm90SplitDD384.epilogue_dV_tail_slice`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 2253 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L2253)

<a id="args-d83f1232313110"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 716 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L716)

<a id="args-8051bc54a5ed04"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`tidx // self.num_threads_per_warp_group`。 [_dkdv_d384_sm90.py 第 845 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L845)

<a id="args-81d0dd8cef60a7"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg1`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 1560 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1560)

<a id="args-e9be67c69a9d03"></a> `FFPAAttnBwdDKDVSm90SplitDD384.mma_wg2`：`cute.arch.warp_idx()`。 [_dkdv_d384_sm90.py 第 1925 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L1925)

<a id="args-43b876a9c2d32c"></a> `FFPAAttnBwdDQSm90SplitD.epilogue_dQ_half_slice`：`cute.arch.warp_idx()`。 [_dq_d512_sm90.py 第 1766 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1766)

<a id="args-092effe35b7877"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`cute.arch.warp_idx()`。 [_dq_d512_sm90.py 第 537 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L537)

<a id="args-04c129eb3516e0"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`tidx // self.num_threads_per_warp_group`。 [_dq_d512_sm90.py 第 650 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L650)

<a id="args-503c7cb3acf282"></a> `FFPAAttnBwdDQSm90SplitD.mma_wg2`：`cute.arch.warp_idx()`。 [_dq_d512_sm90.py 第 1514 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L1514)

<a id="args-d78f3abf51a909"></a> `FFPAAttnBwdDQSm90SplitDD384.epilogue_dQ_half_slice`：`cute.arch.warp_idx()`。 [_dq_d384_sm90.py 第 1999 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1999)

<a id="args-83fa1bb2a8956d"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`cute.arch.warp_idx()`。 [_dq_d384_sm90.py 第 632 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L632)

<a id="args-f79dc09a3372a0"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`tidx // self.num_threads_per_warp_group`。 [_dq_d384_sm90.py 第 752 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L752)

<a id="args-1bb13c0f708b4d"></a> `FFPAAttnBwdDQSm90SplitDD384.mma_wg2`：`cute.arch.warp_idx()`。 [_dq_d384_sm90.py 第 1729 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L1729)

<a id="args-fdca5861c49816"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`cute.arch.warp_idx()`。 [_fwd_d512_sm90.py 第 1787 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1787)

<a id="args-c161556f3811f2"></a> `FFPAAttnFwdSm90SplitD.kernel`：`cute.arch.warp_idx()`。 [_fwd_d512_sm90.py 第 601 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L601)

<a id="args-0fe3e3250e48a2"></a> `FFPAAttnFwdSm90SplitD.kernel`：`tidx // self.num_threads_per_warp_group`。 [_fwd_d512_sm90.py 第 745 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L745)

<a id="args-f4a05f6b8b87cd"></a> `FFPAAttnFwdSm90SplitD.producer`：`cute.arch.warp_idx()`。 [_fwd_d512_sm90.py 第 854 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L854)

[返回cute.arch.make_warp_uniform 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
