# cute.append · 调用时的参数与作用域（1）

在嵌套 layout/shape 的指定层级增加 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-905c6eaff67aa7"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__`：`a_smem_shape`，`self.compute_mma_dS_stage`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 489 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L489)

<a id="args-fb682c26590a6c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`dov_acc_shape`，`self.dov_acc_stage`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 874 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L874)

<a id="args-12ec6c516ea475"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`qk_acc_shape`，`self.qk_acc_stage`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 870 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L870)

<a id="args-a6734d52457d9b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdQtdQ.layout`，`cute.make_layout(self.iterations_dsk, stride=self.dsk_mma_tiler[1] // self.tmem_warp_shape_mn[1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 879 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L879)

<a id="args-b08055128ef0be"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`cute.make_layout(tTMEM_LOADcO[None, 0, 0].shape)`，`cute.make_layout(2, stride=cute.size(tTMEM_LOADcO[None, 0, 0].shape))`。 [sm100_hd256_2cta_fmha_forward.py 第 1755 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1755)

<a id="args-55fb07cf03dcc5"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`qk_acc_shape`，`self.qk_acc_stage`。 [sm100_hd256_2cta_fmha_forward.py 第 767 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L767)

<a id="args-6dc2cac8f7ef1b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tOtO.layout`，`cute.make_layout(self.iterations_pv, stride=self.pv_mma_tiler[1] // self.tmem_warp_shape_mn[1])`。 [sm100_hd256_2cta_fmha_forward.py 第 770 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L770)

<a id="args-d3c98177537777"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`tOtO.layout`，`cute.make_layout(common_params.L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_decode_fp16.py 第 2920 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2920)

<a id="args-256fcd9fffa91f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`tOtO.layout`，`cute.make_layout(common_params.L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_decode_fp16.py 第 2083 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2083)

<a id="args-baacffbd98a7ae"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp16.py 第 2074 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2074)

<a id="args-64bd475a6d409a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp16.py 第 2656 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2656)

<a id="args-4a359543060b6b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`tOtO.layout`，`cute.make_layout(common_params.L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_decode_fp8.py 第 3346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3346)

<a id="args-df7e4ae2cac147"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 2796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2796)

<a id="args-68ef17e52328d2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 2864 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2864)

<a id="args-dd8ee0a519a27a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma`：`tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 2197 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2197)

<a id="args-ed5db539fee250"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv_warp_body`：`tOtO.layout`，`cute.make_layout(common_params.L // self.mma_pv_tiler[1], stride=self.mma_pv_tiler[1] // self.warps_in_n)`。 [mla_decode_fp8.py 第 2270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2270)

<a id="args-6fcc0858483baa"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tStS_shape`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 3004 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3004)

<a id="args-2c1fa6a97b1800"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_shape`，`num_acc_stage_overlapped`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1445 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1445)

<a id="args-c8330d004e8bfb"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_shape`，`self.num_acc_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1463 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1463)

<a id="args-3967d55c4392c8"></a> `BoundMMA.acc`：`acc_shape`，`extra_mode`。 [tensor_spec.py 第 486 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L486)

<a id="args-7f476587e6ef6c"></a> `BoundMMASm100._make_acc_frag`：`shape`，`stages`。 [tensor_spec.py 第 592 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L592)

<a id="args-c94dc3c4e3fd24"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`：`kv_shape`，`1`。 [chunk_delta_h_sm100.py 第 188 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L188)

<a id="args-8b4a75d48c7458"></a> `ChunkDeltaRuleFwdH._plan_tmem_offsets`：`wh_shape`，`acc_stages`。 [chunk_delta_h_sm100.py 第 178 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L178)

<a id="args-576a7ed14004a4"></a> `ChunkDeltaRuleFwdH.kernel`：`kv_shape`，`1`。 [chunk_delta_h_sm100.py 第 829 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L829)

<a id="args-746042b14e92e2"></a> `ChunkDeltaRuleFwdH.kernel`：`wh_shape`，`self.acc_stage`。 [chunk_delta_h_sm100.py 第 817 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L817)

<a id="args-34452877ba96d6"></a> `ChunkDeltaRulePreScanFused._plan_tmem_offsets`：`kv_shape`，`1`。 [pre_scan.py 第 135 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L135)

<a id="args-e15318ddc46444"></a> `ChunkDeltaRulePreScanFused._plan_tmem_offsets`：`wh_shape`，`acc_stages`。 [pre_scan.py 第 125 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L125)

<a id="args-6bf9fdde6a4b50"></a> `ChunkDeltaRulePreScanFused.kernel`：`kv_shape`，`1`。 [pre_scan.py 第 627 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L627)

<a id="args-81ea1c2b2ef5b2"></a> `ChunkDeltaRulePreScanFused.kernel`：`wh_shape`，`self.acc_stage`。 [pre_scan.py 第 616 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L616)

<a id="args-b31e369165d2f8"></a> `ChunkGlaFwdO._plan_tmem_offsets`：`acc_shape`，`acc_stages`。 [fwd_o_sm100.py 第 235 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L235)

<a id="args-4ddd99ba568896"></a> `ChunkGlaFwdO.kernel`：`acc_shape`，`self.acc_stage`。 [fwd_o_sm100.py 第 754 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L754)

<a id="args-0051857527d6aa"></a> `DenseGemmKernel._make_smem_layouts`：`a_smem_shape`，`ab_stage`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2241)

<a id="args-807c69b1fa968e"></a> `DenseGemmKernel._make_smem_layouts`：`b_smem_shape`，`ab_stage`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2257)

<a id="args-524cffd85d17e1"></a> `DenseGemmKernel._make_smem_layouts`：`c_smem_shape`，`epi_stage`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2286 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2286)

<a id="args-baa5ddad389a55"></a> `FFPAAttnFwdSm80SplitD.store_O_and_lse`：`gLSE.layout`，`cute.make_layout((self.tile_hdimv,), stride=(0,))`。 [_fwd_generic_sm80.py 第 934 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L934)

<a id="args-0129f638725a1f"></a> `FFPAAttnFwdSm90SplitD.epilogue_wg`：`gLSE.layout`，`cute.make_layout((self.tile_hdimv_half,), stride=(0,))`。 [_fwd_d512_sm90.py 第 1795 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1795)

<a id="args-55fe44506d3e36"></a> `FFPAAttnSm80SplitDPersistQ.store_O_and_lse`：`gLSE.layout`，`cute.make_layout((self.tile_hdimv,), stride=(0,))`。 [_fwd_generic_sm80.py 第 1805 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L1805)

<a id="args-b0c55f2ce94c5c"></a> `FlashAttentionForwardBase.epilogue`：`gLSE.layout`，`cute.make_layout((self.tile_hdimv,), stride=(0,))`。 [flash_fwd.py 第 372 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L372)

<a id="args-dc6498da21abaf"></a> `FlashAttentionForwardSm100.kernel`：`pv_acc_shape`，`self.q_stage`。 [flash_fwd_sm100.py 第 1106 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1106)

<a id="args-a68bb8aee50416"></a> `FlashAttentionForwardSm100.kernel`：`qk_acc_shape`，`self.s_stage`。 [flash_fwd_sm100.py 第 1104 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1104)

<a id="args-cd9268cc981510"></a> `FlashAttentionForwardSm100.kernel`：`tOrP.layout`，`cute.make_layout((self.s_stage,), stride=(tP_stage_stride,))`。 [flash_fwd_sm100.py 第 1118 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1118)

<a id="args-fd9ce899ca0006"></a> `FlashAttentionForwardSm100Simple.kernel`：`pv_acc_shape`，`self.q_stage`。 [flash_fwd_sm100_trace.py 第 838 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L838)

<a id="args-e27b8f29f1408c"></a> `FlashAttentionForwardSm100Simple.kernel`：`qk_acc_shape`，`self.s_stage`。 [flash_fwd_sm100_trace.py 第 836 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L836)

<a id="args-ad9e8777e40ad1"></a> `FlashAttentionForwardSm100Simple.kernel`：`tOrP.layout`，`cute.make_layout((self.s_stage,), stride=(tP_stage_stride,))`。 [flash_fwd_sm100_trace.py 第 850 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L850)

<a id="args-e3271353e4977b"></a> `FlashAttentionMLAForwardSm100.kernel`：`acc_shape_S`，`self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 953 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L953)

<a id="args-7c7f4392683cda"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`state_acc_shape`，`self.tmem_kv_acc_stages`。 [gated_delta_net_chunked.py 第 2961 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2961)

<a id="args-06a4a095d0904f"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`state_acc_shape`，`self.tmem_kv_acc_stages`。 [gated_delta_net_chunked.py 第 3044 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3044)

<a id="args-e862653d136808"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`qkv_inp_shape`，`self.tmem_shared_inp_stages`。 [gated_delta_net_chunked.py 第 3246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3246)

<a id="args-9c51b0a2e65709"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`qs_acc_shape`，`self.tmem_q_state_acc_stages`。 [gated_delta_net_chunked.py 第 3276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3276)

<a id="args-a370a3da1718a3"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`state_acc_shape`，`self.tmem_kv_acc_stages`。 [gated_delta_net_chunked.py 第 3163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3163)

<a id="args-1be597b24988f7"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`state_inp_shape`，`self.tmem_state_inp_stages`。 [gated_delta_net_chunked.py 第 3193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3193)

<a id="args-bbd99831036c68"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`acc_shape`，`self.tmem_shared_acc_stages`。 [gated_delta_net_chunked.py 第 2002 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2002)

<a id="args-4c556498c35fe7"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`qs_acc_shape`，`self.tmem_q_state_acc_stages`。 [gated_delta_net_chunked.py 第 2026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2026)

<a id="args-f2ef491ab64d33"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`shared_inp_shape`，`self.tmem_shared_inp_stages`。 [gated_delta_net_chunked.py 第 2012 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2012)

<a id="args-0f2318e6ea6853"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`state_acc_shape`，`self.tmem_kv_acc_stages`。 [gated_delta_net_chunked.py 第 2037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2037)

<a id="args-efafa8b5f8435d"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`state_inp_shape`，`self.tmem_state_inp_stages`。 [gated_delta_net_chunked.py 第 2047 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2047)

<a id="args-5cc8ff90324c84"></a> `GemmSm100._compute_num_tmem_alloc_cols`：`acc_shape`，`num_acc_stage`。 [gemm_sm100.py 第 2389 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2389)

<a id="args-b0dd6bb87a9f16"></a> `GemmSm100.kernel`：`acc_shape`，`self.num_acc_stage if not self.overlap_accum_sf else 2`。 [gemm_sm100.py 第 1011 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1011)

<a id="args-0657556e4d297c"></a> `GemmSm90._make_smem_layouts`：`a_smem_shape`，`ab_stage`。 [gemm_sm90.py 第 1399 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1399)

<a id="args-972afc004dc163"></a> `GemmSm90._make_smem_layouts`：`b_smem_shape`，`ab_stage`。 [gemm_sm90.py 第 1412 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1412)

<a id="args-b99534296fe228"></a> `KDAChunkwise._plan_tmem_offsets`：`acc_shape_kv`，`1`。 [kda_fully_fused_sm100_wip.py 第 287 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L287)

<a id="args-a010006903d9c1"></a> `KDAChunkwise._plan_tmem_offsets`：`acc_shape_pv`，`acc_stages`。 [kda_fully_fused_sm100_wip.py 第 283 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L283)

<a id="args-e53be1f097dbcb"></a> `KDAChunkwise._plan_tmem_offsets`：`acc_shape_qk`，`acc_stages`。 [kda_fully_fused_sm100_wip.py 第 278 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L278)

<a id="args-6806acb3c04c64"></a> `KDAChunkwise._plan_tmem_offsets`：`acc_shape_sq`，`1`。 [kda_fully_fused_sm100_wip.py 第 295 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L295)

<a id="args-ccc1e52c53474c"></a> `KDAChunkwise.mma_partition_c`：`acc_shape`，`acc_stages`。 [kda_fully_fused_sm100_wip.py 第 5466 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5466)

[返回cute.append 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
