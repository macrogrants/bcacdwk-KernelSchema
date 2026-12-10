# cute.arch.cp_async_wait_group · 调用时的参数与作用域

等待普通 cp.async 的未完成组降到指定上限。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-41a52b0415afd1"></a> `AddRMSNormFP4QuantKernel.kernel`：`0`。 [add_rmsnorm_fp4quant.py 第 512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L512)

<a id="args-69968c0b988bbc"></a> `ChunkDeltaRuleMerge.kernel`：`0`。 [merge.py 第 267 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L267)

<a id="args-d5bb5370f51746"></a> `ComposableEpiMixin.epi_begin`：`0`。 [epi_composable.py 第 209 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_composable.py#L209)

<a id="args-b2829036424317"></a> `CrossEntropy.kernel`：`0`。 [cross_entropy.py 第 176 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L176)

<a id="args-8b1298eb89822e"></a> `CrossEntropyBackward.kernel`：`0`。 [cross_entropy.py 第 520 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L520)

<a id="args-57010752038c50"></a> `DenseGemmKernel.kernel`：`0`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2152)

<a id="args-8775f72afd02e0"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`0`。 [_dkdv_generic_sm80.py 第 566 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L566)

<a id="args-79484e3baf5f08"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`wait_count_do_active`。 [_dkdv_generic_sm80.py 第 546 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L546)

<a id="args-b72103c3c85984"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.kernel`：`wait_count_q_active`。 [_dkdv_generic_sm80.py 第 505 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L505)

<a id="args-4c3c8abeb04128"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`0`。 [_dq_generic_sm80.py 第 444 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L444)

<a id="args-bcdc94a2ce2ff2"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`wait_count_do`。 [_dq_generic_sm80.py 第 494 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L494)

<a id="args-e33b1f4f587614"></a> `FFPAAttnBwdDQSm80SplitDGeneric.kernel`：`wait_count_q`。 [_dq_generic_sm80.py 第 426 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L426)

<a id="args-0ad15eaeff2dff"></a> `FFPAAttnFwdSm80SplitD.kernel`：`0`。 [_fwd_generic_sm80.py 第 547 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L547)

<a id="args-94b463cca72f02"></a> `FFPAAttnSm80SplitDPersistQ.kernel`：`0`。 [_fwd_generic_sm80.py 第 1421 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1421)

<a id="args-f779c004475de6"></a> `FlashAttentionBackwardPostprocess.kernel`：`0`。 [flash_bwd_postprocess.py 第 498 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L498)

<a id="args-4920377c62fcaf"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`1 if cutlass.const_expr(self.num_stages_Q > 1) else 0`。 [flash_bwd.py 第 896 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L896)

<a id="args-e2141e590d1370"></a> `FlashAttentionBackwardSm80.compute_one_m_block`：`1 if cutlass.const_expr(self.num_stages_dO > 1) else 0`。 [flash_bwd.py 第 940 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L940)

<a id="args-0a8f9b7a15550b"></a> `FlashAttentionBackwardSm80.kernel`：`1`。 [flash_bwd.py 第 802 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L802)

<a id="args-4bab5982ccab13"></a> `FlashAttentionForwardCombine.kernel`：`self.stages - 1`。 [flash_fwd_combine.py 第 499 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L499)

<a id="args-cacbeac28f085e"></a> `FlashAttentionForwardSm80.compute_one_n_block.sync`：`self.num_stages * 2 - 2`。 [flash_fwd.py 第 1113 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L1113)

<a id="args-8753c82216b353"></a> `FlashAttentionForwardSm80.kernel.preprocess_Q`：`self.num_stages * 2 - 1`。 [flash_fwd.py 第 964 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L964)

<a id="args-d26f8f606f4cb5"></a> `FusedAddRMSNormKernel.kernel`：`0`。 [fused_add_rmsnorm.py 第 368 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L368)

<a id="args-f78c19dd9786d6"></a> `FusedAddRMSNormQuantKernel.kernel`：`0`。 [fused_add_rmsnorm.py 第 690 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L690)

<a id="args-7210e5cbff5439"></a> `GroupedQueryAttentionDecode.reduction_kernel`：`0`。 [gqa_decode.py 第 1947 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1947)

<a id="args-980bd3e26534e2"></a> `GroupedQueryAttentionDecodePaged.decode`：`0`。 [gqa_decode_paged.py 第 657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L657)

<a id="args-9bc4899dde3de5"></a> `GroupedQueryAttentionDecodePaged.decode`：`1`。 [gqa_decode_paged.py 第 1060 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1060)

<a id="args-93f3a5e813c9d1"></a> `HadamardTransform.kernel`：`0`。 [hadamard.py 第 742 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L742)

<a id="args-fecca1e31b869d"></a> `QKRMSNormKernel.kernel`：`0`。 [rmsnorm.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L637)

<a id="args-32188cca499ec1"></a> `RMSNorm.kernel`：`0`。 [rmsnorm.py 第 244 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L244)

<a id="args-b4528782f54a46"></a> `RMSNormBackward.kernel`：`const_expr(NUM_PIPE_STAGES - 1)`。 [rmsnorm.py 第 992 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L992)

<a id="args-9b2b1aaeff1c89"></a> `RMSNormFP4QuantKernel.kernel`：`0`。 [rmsnorm_fp4quant.py 第 449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L449)

<a id="args-9e5f52a2839c31"></a> `RMSNormKernel.kernel`：`0`。 [rmsnorm.py 第 372 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L372)

<a id="args-cc1e71678dfe48"></a> `RMSNormQuantKernel.kernel`：`0`。 [rmsnorm.py 第 919 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L919)

<a id="args-c616a6a70ed97d"></a> `RotaryKernel.kernel`：`self.tile_h - h - 1`。 [rotary.py 第 251 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L251)

<a id="args-67936708561bd8"></a> `Softmax.kernel`：`0`。 [softmax.py 第 136 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L136)

<a id="args-b0d45a5ca3c0b7"></a> `SoftmaxBackward.kernel`：`0`。 [softmax.py 第 330 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L330)

<a id="args-347cbb8abfa989"></a> `W4A16GemmKernel._prefetch_initial_tiles`：`_STAGES - 2`。 [moe_w4a16_kernel.py 第 2214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2214)

<a id="args-e1190e35b0b4e1"></a> `W4A16GemmKernel._prefetch_lookahead_tile`：`_STAGES - 2`。 [moe_w4a16_kernel.py 第 2265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L2265)

<a id="args-c0e821f849846a"></a> `W4A16GemmKernel._read_moe_block_data`：`0`。 [moe_w4a16_kernel.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L827)

<a id="args-983e6811b372de"></a> `dKGemmKernel.kernel`：`0`。 [flash_bwd_mla_dk_sm100.py 第 984 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L984)

<a id="args-213fb382a1e6c0"></a> `dKGemmKernel.kernel`：`self.num_I_stage - 1`。 [flash_bwd_mla_dk_sm100.py 第 951 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L951)

<a id="args-2138d48b5bbb67"></a> `dQdQvGemmKernel.kernel`：`0`。 [flash_bwd_mla_dq_dqv_sm100.py 第 834 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L834)

<a id="args-adcc8cdcff24fd"></a> `gdn_decode_kernel_big_batch_nontranspose`：`0`。 [gdn_decode_nontranspose.py 第 448 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L448)

<a id="args-68b10546d19135"></a> `gdn_decode_kernel_big_batch_pretranspose`：`0`。 [gdn_decode_pretranspose.py 第 590 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L590)

<a id="args-259493e9b988db"></a> `gdn_decode_kernel_small_batch_nontranspose`：`0`。 [gdn_decode_nontranspose.py 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L219)

<a id="args-ad53129f96e23f"></a> `gdn_decode_kernel_small_batch_pretranspose`：`0`。 [gdn_decode_pretranspose.py 第 279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L279)

<a id="args-dc04ff68022ed1"></a> `la_decode_kernel_big_batch_pretranspose`：`0`。 [la_decode.py 第 342 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L342)

<a id="args-7c6be84ca83dea"></a> `la_decode_kernel_small_batch_pretranspose`：`0`。 [la_decode.py 第 176 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L176)

<a id="args-38824086490c36"></a> `sgemm_kernel`：`0`。 [pipelining.py 第 175 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L175)

<a id="args-5ceb63e67bb9ad"></a> `sgemm_kernel`：`smem_pipe_depth - 2`。 [pipelining.py 第 112 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L112)

[返回cute.arch.cp_async_wait_group 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
