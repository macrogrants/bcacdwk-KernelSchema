# tcgen05.make_tmem_copy · 调用时的参数与作用域（1）

构造匹配 TMEM 访问模式和 fragment 映射的拷贝。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c8c3c8b7bdbb5e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tmem_load_atom`，`tSTtST`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2527 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2527)

<a id="args-d9ede2c43d912e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`load_op`，`tdKtdK`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2954 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2954)

<a id="args-d7a43bb29b71d8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`load_op`，`tdVtdV`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2982 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2982)

<a id="args-8c0e5ce666b765"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tmem_load_atom`，`tStS_slice`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2086 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2086)

<a id="args-c5d0b61594306b"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tmem_store_atom`，`tdPtdP_dS`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2181 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2181)

<a id="args-1338706c4ac06d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tmem_copy_atom`，`tdQtdQ_epi`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2230 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2230)

<a id="args-f65553f37c7489"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tmem_copy_atom`，`tOtO_epi`。 [sm100_hd256_2cta_fmha_forward.py 第 1826 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1826)

<a id="args-3d98a74da179c6"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_load_atom`，`tOtO_epi`。 [sm100_hd256_2cta_fmha_forward.py 第 1743 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1743)

<a id="args-7fc735be151509"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_load_stats_atom`，`tOtStats`。 [sm100_hd256_2cta_fmha_forward.py 第 1723 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1723)

<a id="args-a85c735dec506e"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tmem_store_atom`，`tOtO_epi`。 [sm100_hd256_2cta_fmha_forward.py 第 1749 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1749)

<a id="args-ab2a8eb380555d"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tmem_load_atom`，`tStS_slice`。 [sm100_hd256_2cta_fmha_forward.py 第 1550 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1550)

<a id="args-4eefa2f0fe54c0"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tmem_store_atom`，`tStS_P`。 [sm100_hd256_2cta_fmha_forward.py 第 1653 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1653)

<a id="args-6f305f62058eac"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tmem_store_stats_atom`，`tOtStats`。 [sm100_hd256_2cta_fmha_forward.py 第 1590 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1590)

<a id="args-7c196b9a680d5a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`tmem_load_atom`，`tAcc`。 [mla_decode_fp16.py 第 2937 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2937)

<a id="args-c8d661cea0f2dd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`corr_tmem_store_atom`，`tCor`。 [mla_decode_fp16.py 第 2569 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2569)

<a id="args-7a3bd33d426f79"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`corr_tmem_load_atom`，`tCor`。 [mla_decode_fp16.py 第 3044 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3044)

<a id="args-e4461fc1413fb1"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.rescale`：`tmem_store_atom`，`tAcc`。 [mla_decode_fp16.py 第 3105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3105)

<a id="args-db6af69f07392c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tmem_load_atom`，`tAcc`。 [mla_decode_fp16.py 第 2672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2672)

<a id="args-9d18a60a2c9799"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`tmem_load_red_atom`，`tAcc`。 [mla_decode_fp16.py 第 2727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2727)

<a id="args-955fb4068e20cd"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`tmem_load_atom`，`tAcc`。 [mla_decode_fp8.py 第 3363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3363)

<a id="args-02f0f7bc827596"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`corr_tmem_store_atom`，`tCor`。 [mla_decode_fp8.py 第 2743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2743)

<a id="args-cd47adfa71d027"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`corr_tmem_load_atom`，`tCor`。 [mla_decode_fp8.py 第 3470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3470)

<a id="args-d171afc4cc5c53"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_store_atom`，`init_tCor`。 [mla_decode_fp8.py 第 2813 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2813)

<a id="args-094632cf1377a1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`load_atom`，`tCor`。 [mla_decode_fp8.py 第 2880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2880)

<a id="args-89a5f0820597ff"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.rescale`：`tmem_store_atom`，`tAcc`。 [mla_decode_fp8.py 第 3531 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3531)

<a id="args-ea6f815843b75d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tmem_load_atom`，`tAcc`。 [mla_decode_fp8.py 第 3020 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3020)

<a id="args-caf2489eda10c4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`tmem_load_red_atom`，`tAcc`。 [mla_decode_fp8.py 第 3078 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3078)

<a id="args-142cb5f5abb4bc"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`store_atom`，`tCor`。 [mla_decode_fp8.py 第 2922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2922)

<a id="args-8c0161a30070b9"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2958 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2958)

<a id="args-89647ec5e5c367"></a> `BoundMMASm100.t2r_C`：`copy_atom_t2r`，`tAcc[None, None, 0]`。 [tensor_spec.py 第 650 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L650)

<a id="args-74e894b89e26e5"></a> `BoundMMASm100.t2r_C`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0, 0]`。 [tensor_spec.py 第 655 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L655)

<a id="args-9e4e435844bb9c"></a> `ChunkDeltaRuleFwdH.kernel`：`copy_atom_r2t_state`，`tCrState`。 [chunk_delta_h_sm100.py 第 1229 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1229)

<a id="args-71ed4dfa849c99"></a> `ChunkDeltaRuleFwdH.kernel`：`copy_atom_r2t_vnew`，`tCrVnew`。 [chunk_delta_h_sm100.py 第 1262 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1262)

<a id="args-8d360d7f6e484b"></a> `ChunkDeltaRuleFwdH.kernel`：`t2r_atom_kv`，`tCtAccKV_flat[None, None, 0]`。 [chunk_delta_h_sm100.py 第 1200 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1200)

<a id="args-c8553fa6e2b14c"></a> `ChunkDeltaRuleFwdH.kernel`：`t2r_atom_wh`，`tCtAccWH_flat[None, None, 0]`。 [chunk_delta_h_sm100.py 第 1218 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1218)

<a id="args-ce2b67d0143343"></a> `ChunkDeltaRulePreScanFused.kernel`：`copy_atom_r2t_state`，`tCrState`。 [pre_scan.py 第 821 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L821)

<a id="args-cbce936cd3b207"></a> `ChunkDeltaRulePreScanFused.kernel`：`copy_atom_r2t_vnew`，`tCrVnew`。 [pre_scan.py 第 831 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L831)

<a id="args-dbc583bc3e44ab"></a> `ChunkDeltaRulePreScanFused.kernel`：`t2r_atom_kv`，`tCtAccKV_flat[None, None, 0]`。 [pre_scan.py 第 794 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L794)

<a id="args-f7fa2b5d1bcb50"></a> `ChunkDeltaRulePreScanFused.kernel`：`t2r_atom_wh`，`tCtAccWH_flat[None, None, 0]`。 [pre_scan.py 第 811 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L811)

<a id="args-1ab05226419ad9"></a> `ChunkGlaFwdO.kernel`：`r2t_atom_am`，`tCrAM_tmem`。 [fwd_o_sm100.py 第 1191 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1191)

<a id="args-2ebec5c07e2fa3"></a> `ChunkGlaFwdO.kernel`：`r2t_atom_qg`，`tCrQG_tmem`。 [fwd_o_sm100.py 第 1174 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1174)

<a id="args-47d2e3a0cad8b9"></a> `ChunkGlaFwdO.kernel`：`t2r_atom_acc`，`tCtAcc_qh_flat[None, None, 0]`。 [fwd_o_sm100.py 第 1161 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1161)

<a id="args-d4e73b601eca17"></a> `CorrectionRole.epilog`：`tmem_copy_atom`，`tOtO_i[(None, None), 0]`。 [correction.py 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L215)

<a id="args-3514fccd14f41d"></a> `CorrectionRole.rescale`：`tmem_load_atom`，`tOtO_i`。 [correction.py 第 123 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L123)

<a id="args-99fef56fa6c27d"></a> `CorrectionRole.rescale`：`tmem_store_atom`，`tOtO_i`。 [correction.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L124)

<a id="args-0cb983ad2e5c8b"></a> `CorrectionRole.run`：`tmem_load_v_atom`，`tStS_vec0`。 [correction.py 第 319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L319)

<a id="args-548f98bf27f648"></a> `DenseGemmKernel.epilog_tmem_copy_and_partition`：`copy_atom_t2r`，`tAcc_epi[None, None, 0, 0]`。 [dense_gemm.py 第 884 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L884)

<a id="args-d9ad3e967ddc2a"></a> `FlashAttentionBackwardPostprocess.kernel`：`tmem_load_atom`，`tdQtdQ`。 [flash_bwd_postprocess.py 第 387 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L387)

<a id="args-0e888cc0aa11cc"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`tmem_load_atom`，`tdQtdQ`。 [flash_bwd_sm100.py 第 3481 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3481)

<a id="args-4ca64fdc4f1120"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tmem_load_atom`，`tdKtdK`。 [flash_bwd_sm100.py 第 3801 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3801)

<a id="args-9cd50f54b7c401"></a> `FlashAttentionBackwardSm100.epilogue_dKV`：`tmem_load_atom`，`tdVtdV`。 [flash_bwd_sm100.py 第 3749 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3749)

<a id="args-fed22c6fc9955f"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`tmem_load_atom`，`tdKVtdKV`。 [flash_bwd_sm100.py 第 3966 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3966)

<a id="args-f551a38b397ba9"></a> `FlashAttentionForwardSm100.correction_epilogue`：`tmem_copy_atom`，`tOtO_i[(None, None), 0]`。 [flash_fwd_sm100.py 第 2944 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2944)

<a id="args-c1928be7de062e"></a> `FlashAttentionForwardSm100.correction_loop`：`tmem_load_v_atom`，`tStScales[0]`。 [flash_fwd_sm100.py 第 2522 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2522)

<a id="args-192d086d24119e"></a> `FlashAttentionForwardSm100.correction_rescale`：`tmem_load_atom`，`tOtO_i`。 [flash_fwd_sm100.py 第 2858 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2858)

<a id="args-8e24821f20da1f"></a> `FlashAttentionForwardSm100.correction_rescale`：`tmem_store_atom`，`tOtO_i`。 [flash_fwd_sm100.py 第 2859 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2859)

<a id="args-ff9717be4f227b"></a> `FlashAttentionForwardSm100.softmax_loop`：`tmem_load_atom`，`tSAcc`。 [flash_fwd_sm100.py 第 1983 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1983)

<a id="args-7ba743ce967ed9"></a> `FlashAttentionForwardSm100.softmax_loop`：`tmem_store_atom`，`tStP`。 [flash_fwd_sm100.py 第 1996 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1996)

<a id="args-7e6dcb4bb7bd53"></a> `FlashAttentionForwardSm100.softmax_loop`：`tmem_store_scale_atom`，`tStScale`。 [flash_fwd_sm100.py 第 1989 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1989)

<a id="args-3277dd01742957"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：`tmem_copy_atom`，`tOtO_i[(None, None), 0]`。 [flash_fwd_sm100_trace.py 第 2283 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2283)

<a id="args-6044a85f1475f0"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`tmem_load_v_atom`，`tStScales[0]`。 [flash_fwd_sm100_trace.py 第 1965 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1965)

<a id="args-293aeffcd6902e"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tmem_load_atom`，`tOtO_i`。 [flash_fwd_sm100_trace.py 第 2197 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2197)

<a id="args-885627ac509382"></a> `FlashAttentionForwardSm100Simple.correction_rescale`：`tmem_store_atom`，`tOtO_i`。 [flash_fwd_sm100_trace.py 第 2198 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2198)

<a id="args-1d2a53384dd69e"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tmem_load_atom`，`tSAcc`。 [flash_fwd_sm100_trace.py 第 1620 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1620)

<a id="args-02c38c57f365d7"></a> `FlashAttentionForwardSm100Simple.softmax_loop`：`tmem_store_atom`，`tStP`。 [flash_fwd_sm100_trace.py 第 1635 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1635)

[返回tcgen05.make_tmem_copy 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
