# cute.arch.setmaxregister_increase · 调用时的参数与作用域

参与 warpgroup 申请更大寄存器预算，可能因未归还资源而等待。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6ede0858c07500"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`self.mma_register_requirement`。 [dense_gemm_bf16_fp4_blackwell.py 第 663 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L663)

<a id="args-8fb09963df31bb"></a> `CPDeltaRuleFixupSm90.kernel`：`self.registers_per_thread`。 [delta_rule_cp_sm90.py 第 2228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2228)

<a id="args-44d2bd1abc95ae"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`mma_registers`。 [delta_rule_cp_sm90.py 第 1519 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1519)

<a id="args-e9a27ee74a002b"></a> `CPDeltaRulePrefillSm90.kernel`：`state_mma_registers`。 [delta_rule_cp_sm90.py 第 3548 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3548)

<a id="args-a2548ce9f8284c"></a> `ChunkDeltaRuleFwdH.kernel`：`self.num_regs_cuda`。 [chunk_delta_h_sm100.py 第 1184 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1184)

<a id="args-589b4218893d65"></a> `ChunkDeltaRulePreScanFused.kernel`：`self.num_regs_cuda`。 [pre_scan.py 第 781 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L781)

<a id="args-c8eab5c1211100"></a> `ChunkGlaFwdO.kernel`：`self.num_regs_cuda`。 [fwd_o_sm100.py 第 1140 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1140)

<a id="args-b33f680a8deb9e"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`self.num_regs_cuda`。 [chunk_wy_dqkg_sm100.py 第 1636 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1636)

<a id="args-389f5afadd6f05"></a> `DenseGemmKernel.kernel`：`self.mma_register_requirement`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1168)

<a id="args-3cd3465a26206c"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`self.num_mma_regs_wg1`。 [_dkdv_d512_sm90.py 第 674 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L674)

<a id="args-62b14b15eb1147"></a> `FFPAAttnBwdDKDVSm90SplitD.kernel`：`self.num_mma_regs_wg2`。 [_dkdv_d512_sm90.py 第 699 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d512_sm90.py#L699)

<a id="args-418c4885a85683"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`self.num_mma_regs_wg1`。 [_dkdv_d384_sm90.py 第 890 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L890)

<a id="args-20ae35e27bf087"></a> `FFPAAttnBwdDKDVSm90SplitDD384.kernel`：`self.num_mma_regs_wg2`。 [_dkdv_d384_sm90.py 第 921 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_d384_sm90.py#L921)

<a id="args-ca6b1433882d4d"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`self.num_mma_regs_wg1`。 [_dq_d512_sm90.py 第 686 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L686)

<a id="args-f044b202819b24"></a> `FFPAAttnBwdDQSm90SplitD.kernel`：`self.num_mma_regs_wg2`。 [_dq_d512_sm90.py 第 713 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d512_sm90.py#L713)

<a id="args-14c78cad12bc65"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`self.num_mma_regs_wg1`。 [_dq_d384_sm90.py 第 798 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L798)

<a id="args-6b2d203fc913e8"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`self.num_mma_regs_wg2`。 [_dq_d384_sm90.py 第 827 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L827)

<a id="args-158ee6695b1ca8"></a> `FFPAAttnFwdSm90SplitD.kernel`：`self.num_mma_regs_wg1`。 [_fwd_d512_sm90.py 第 771 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L771)

<a id="args-25d69f35773097"></a> `FFPAAttnFwdSm90SplitD.kernel`：`self.num_mma_regs_wg2`。 [_fwd_d512_sm90.py 第 804 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L804)

<a id="args-ae4c47464f9cf0"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_compute`。 [flash_bwd_sm100.py 第 1552 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1552)

<a id="args-0e497667fe1a40"></a> `FlashAttentionBackwardSm100.kernel`：`self.num_regs_reduce`。 [flash_bwd_sm100.py 第 1603 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1603)

<a id="args-1538bbb71e4138"></a> `FlashAttentionBackwardSm90.kernel`：`self.num_mma_regs_wg0`。 [flash_bwd_sm90.py 第 835 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L835)

<a id="args-2e48dc02be79c2"></a> `FlashAttentionBackwardSm90.kernel`：`self.num_mma_regs_wg1`。 [flash_bwd_sm90.py 第 844 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L844)

<a id="args-ffd96bc8d8ade7"></a> `FlashAttentionForwardSm100.kernel`：`self.num_regs_softmax`。 [flash_fwd_sm100.py 第 1262 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1262)

<a id="args-6e48d743c43cd5"></a> `FlashAttentionForwardSm100Simple.kernel`：`self.num_regs_softmax`。 [flash_fwd_sm100_trace.py 第 970 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L970)

<a id="args-f361562deb6a41"></a> `FlashAttentionForwardSm90.kernel`：`self.num_mma_regs`。 [flash_fwd_sm90.py 第 604 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L604)

<a id="args-dd82112d951bbd"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_epilogue`。 [flash_fwd_mla_sm100.py 第 1205 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1205)

<a id="args-0ef8dc73528394"></a> `FlashAttentionMLAForwardSm100.kernel`：`self.num_regs_softmax`。 [flash_fwd_mla_sm100.py 第 1168 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1168)

<a id="args-e69426348e062f"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_epilogue`。 [flash_bwd_mla_sm100.py 第 1047 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1047)

<a id="args-66f41394a542da"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`self.num_regs_softmax`。 [flash_bwd_mla_sm100.py 第 1014 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1014)

<a id="args-2a973df7e51fb8"></a> `GatedDeltaNetChunkedKernel.kernel`：`self.num_regs_compute_group_0`。 [gated_delta_net_chunked.py 第 1166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1166)

<a id="args-f6a2ccdc456e07"></a> `GatedDeltaNetChunkedKernel.kernel`：`self.num_regs_compute_group_1`。 [gated_delta_net_chunked.py 第 1221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1221)

<a id="args-12e461bd2dc639"></a> `GemmSm100.kernel`：`self.num_regs_epi`。 [gemm_sm100.py 第 1562 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1562)

<a id="args-27219848c2dd69"></a> `GemmSm120.kernel`：`self.num_regs_mma`。 [gemm_sm120.py 第 360 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L360)

<a id="args-882464443803f7"></a> `GemmSm90.kernel`：`self.num_regs_mma`。 [gemm_sm90.py 第 758 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L758)

<a id="args-1d82f8e4361100"></a> `GroupedQueryAttentionDecode.decode`：`correction_regs`。 [gqa_decode.py 第 1367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1367)

<a id="args-56f949464ee69f"></a> `GroupedQueryAttentionDecodePaged.decode`：`correction_regs`。 [gqa_decode_paged.py 第 1599 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1599)

<a id="args-8196b98e7a1889"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.num_regs_cuda`。 [lightning_attn_sm100.py 第 1498 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1498)

<a id="args-a5d11293a25474"></a> `MoEDynamicKernel.kernel`：`self.mma_register_requirement`。 [moe_dynamic_kernel.py 第 1735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1735)

<a id="args-1382528ee84f8a"></a> `MoEMicroKernel.kernel`：`self.mma_register_requirement`。 [moe_micro_kernel.py 第 1334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1334)

<a id="args-7a68a92d7b357f"></a> `MoEStaticKernel.kernel`：`self.mma_register_requirement`。 [moe_static_kernel.py 第 1283 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1283)

<a id="args-ce99e44af3fb0e"></a> `SSDKernel.kernel`：`self.num_regs_pre_inter_warps`。 [ssd_kernel.py 第 1068 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1068)

<a id="args-6c75882d032aec"></a> `SSDKernel.kernel`：`self.num_regs_pre_intra_warps`。 [ssd_kernel.py 第 1109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1109)

<a id="args-2be9f49792bc84"></a> `_FullyFusedDeltaRuleSm120.kernel`：`mma_registers`。 [delta_rule_sm120.py 第 1902 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1902)

<a id="args-27419648bf2e2d"></a> `_FullyFusedDeltaRuleSm90.kernel`：`state_mma_registers`。 [delta_rule_sm90.py 第 2250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L2250)

<a id="args-162a2c44152d64"></a> `dQdQvGemmKernel.kernel`：`self.num_regs_KV`。 [flash_bwd_mla_dq_dqv_sm100.py 第 761 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L761)

<a id="args-13da84241296ee"></a> `dQdQvGemmKernel.kernel`：`self.num_regs_epi`。 [flash_bwd_mla_dq_dqv_sm100.py 第 956 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L956)

[返回cute.arch.setmaxregister_increase 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
