# cute.select · 调用时的参数与作用域（2）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0634080000dd9a"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2079 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2079)

<a id="args-ab90a83be60403"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.mma`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2071 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2071)

<a id="args-71800d51f321cc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`cta_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2667)

<a id="args-5f518a1543de71"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp16.py 第 2653 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2653)

<a id="args-a3b9cac07a8c98"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`c_latent.layout`，`mode=[1, 0, 2]`。 [mla_decode_fp8.py 第 517 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L517)

<a id="args-d4637e75539b92"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_latent_smem_layout_for_tma`，`mode=[0]`。 [mla_decode_fp8.py 第 683 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L683)

<a id="args-b58b04756f37c2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp8.py 第 728 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L728)

<a id="args-143dc4cf6e15b7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_rope_smem_layout_for_tma`，`mode=[0]`。 [mla_decode_fp8.py 第 692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L692)

<a id="args-59e30a02dce826"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`kc_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp8.py 第 736 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L736)

<a id="args-e6d5a22ba20ee5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`q_latent_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp8.py 第 663 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L663)

<a id="args-5d213a144fa220"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`q_rope_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp8.py 第 673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L673)

<a id="args-0fec94aeb4889d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`vc_smem_layout_for_tma`，`mode=[0]`。 [mla_decode_fp8.py 第 703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L703)

<a id="args-d2689562ced37f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__`：`vc_smem_layout_staged`，`mode=[0, 1, 2]`。 [mla_decode_fp8.py 第 743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L743)

<a id="args-42a551c2d2cf90"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`cta_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 3377 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3377)

<a id="args-88ea2c326f6556"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 3343 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3343)

<a id="args-a78075c1996605"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 2793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2793)

<a id="args-08da5e00f6d2e7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 2861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2861)

<a id="args-2df259564a6c3c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`self.mma_qk_rope_tiler`，`mode=[0, 2]`。 [mla_decode_fp8.py 第 1827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1827)

<a id="args-51776753b841bb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`self.mma_qk_tiler`，`mode=[0, 2]`。 [mla_decode_fp8.py 第 1825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1825)

<a id="args-03c6731079d388"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0, 2]`。 [mla_decode_fp8.py 第 900 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L900)

<a id="args-5d464541ad2fb1"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`：`cta_v_map`，`mode=[0]`。 [mla_decode_fp8.py 第 910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L910)

<a id="args-38b9dfe339f05f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 2194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2194)

<a id="args-ce7612710332f5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.mma_pv_warp_body`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 2267 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2267)

<a id="args-ff5bba57a34062"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`cta_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 3015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3015)

<a id="args-597b021bbcd9a7"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_decode_fp8.py 第 3001 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3001)

<a id="args-aef43fc9dc4a07"></a> `BlackwellMultiLatentAttentionForward.__call__`：`c_latent.layout`，`mode=[1, 0, 2]`。 [mla_decode.py 第 169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L169)

<a id="args-331c89957c5c39"></a> `BlackwellMultiLatentAttentionForwardFP8.__call__`：`c_latent.layout`，`mode=[1, 0, 2]`。 [mla_decode_fp8.py 第 172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L172)

<a id="args-eb45a0d50c3da1"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`k_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 1198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1198)

<a id="args-7725ed9495c170"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`v_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1205)

<a id="args-f97f70e4dbd7f2"></a> `CPDeltaRuleMNPrecomputeSm90.__call__`：`x_storage_layout_sd`，`[1, 0]`。 [delta_rule_cp_sm90.py 第 1213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1213)

<a id="args-713bbd81ca55f9"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`k_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 1354 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1354)

<a id="args-86a5420495d27b"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`v_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 1360 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1360)

<a id="args-845d619d86eb92"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`x_storage_layout_sd`，`[1, 0]`。 [delta_rule_cp_sm90.py 第 1367 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1367)

<a id="args-9b5ab72484a67e"></a> `CPDeltaRulePrefillSm90.__call__`：`k_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 3064 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3064)

<a id="args-9d372f07d6fc5d"></a> `CPDeltaRulePrefillSm90.__call__`：`v_storage_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 3073 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3073)

<a id="args-1c5fd8fee5a278"></a> `CPDeltaRulePrefillSm90.kernel`：`k_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 3327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3327)

<a id="args-a27bc5039f2327"></a> `CPDeltaRulePrefillSm90.kernel`：`v_layout_sd`，`[1, 0, 2]`。 [delta_rule_cp_sm90.py 第 3339 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3339)

<a id="args-39f28573e6c5a6"></a> `CPDeltaRuleTPrecomputeSm90.__call__`：`k_storage_layout_sd`，`[1, 0]`。 [delta_rule_cp_sm90.py 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L223)

<a id="args-503ffd40e673f0"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`k_storage_layout_sd`，`[1, 0]`。 [delta_rule_cp_sm90.py 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L317)

<a id="args-8656c1ab86f49c"></a> `ChunkDeltaRuleFwdH.__call__`：`h_out_epi_staged`，`mode=[0, 1]`。 [chunk_delta_h_sm100.py 第 427 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L427)

<a id="args-f79d35e51d2d12"></a> `ChunkDeltaRuleFwdH.__call__`：`kt_smem_staged`，`mode=[0, 1, 2]`。 [chunk_delta_h_sm100.py 第 417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L417)

<a id="args-fd788b682ff8c9"></a> `ChunkDeltaRuleFwdH.__call__`：`u_epi_staged`，`mode=[0, 1]`。 [chunk_delta_h_sm100.py 第 436 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L436)

<a id="args-41a7a3bc4afd01"></a> `ChunkDeltaRuleFwdH.__call__`：`vnew_store_epi_staged`，`mode=[0, 1]`。 [chunk_delta_h_sm100.py 第 456 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L456)

<a id="args-25b82c66188d0a"></a> `ChunkDeltaRuleFwdH.__call__`：`w_smem_staged`，`mode=[0, 1, 2]`。 [chunk_delta_h_sm100.py 第 407 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L407)

<a id="args-f69ca6cca9e188"></a> `ChunkDeltaRulePreScanFused.__call__`：`kt_smem_staged`，`mode=[0, 1, 2]`。 [pre_scan.py 第 355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L355)

<a id="args-5e3c8ead24170a"></a> `ChunkDeltaRulePreScanFused.__call__`：`u_epi_staged`，`mode=[0, 1]`。 [pre_scan.py 第 364 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L364)

<a id="args-8571dfdd6dc062"></a> `ChunkDeltaRulePreScanFused.__call__`：`w_smem_staged`，`mode=[0, 1, 2]`。 [pre_scan.py 第 346 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L346)

<a id="args-cea76c03407976"></a> `ChunkGlaFwdO.__call__`：`a_epi_staged`，`mode=[0, 1]`。 [fwd_o_sm100.py 第 473 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L473)

<a id="args-0e263a68ea8ace"></a> `ChunkGlaFwdO.__call__`：`g_epi_staged`，`mode=[0, 1]`。 [fwd_o_sm100.py 第 466 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L466)

<a id="args-375f00ff5fa058"></a> `ChunkGlaFwdO.__call__`：`h_smem_staged`，`mode=[0, 1, 2]`。 [fwd_o_sm100.py 第 482 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L482)

<a id="args-95abcdcf288556"></a> `ChunkGlaFwdO.__call__`：`o_epi_staged`，`mode=[0, 1]`。 [fwd_o_sm100.py 第 504 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L504)

<a id="args-8133410794daee"></a> `ChunkGlaFwdO.__call__`：`q_epi_staged`，`mode=[0, 1]`。 [fwd_o_sm100.py 第 459 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L459)

<a id="args-3fd9213d75f995"></a> `ChunkGlaFwdO.__call__`：`v_smem_staged`，`mode=[0, 1, 2]`。 [fwd_o_sm100.py 第 493 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L493)

<a id="args-548aa4a8716a34"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`A_mn_opA_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 816 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L816)

<a id="args-e46e46a40a2a9d"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`dg_epi_smem_layout`，`mode=[0, 1]`。 [chunk_wy_dqkg_sm100.py 第 905 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L905)

<a id="args-64f3e743f188ab"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`g_epi_smem_layout`，`mode=[0, 1]`。 [chunk_wy_dqkg_sm100.py 第 881 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L881)

<a id="args-f20c5e324a02b7"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`k_epi_smem_layout`，`mode=[0, 1]`。 [chunk_wy_dqkg_sm100.py 第 889 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L889)

<a id="args-5d0f35b25309bb"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`q_epi_smem_layout`，`mode=[0, 1]`。 [chunk_wy_dqkg_sm100.py 第 897 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L897)

<a id="args-193b178228cbb3"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`v_opB_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 815 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L815)

<a id="args-e518ae7560508d"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`vloop_opA_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 813 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L813)

<a id="args-2435449e02a539"></a> `ChunkKdaBwdWyDqkgFused.__call__`：`vloop_opB_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 814 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L814)

<a id="args-98ef9d36670221"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`A_mn_opA_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 1379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1379)

<a id="args-832eeef75a3b90"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`v_opB_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 1380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1380)

<a id="args-b827080820d2bf"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`vloop_opA_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 1377 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1377)

<a id="args-7ecf5dcc92136f"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`vloop_opB_smem`，`mode=[0, 1, 2]`。 [chunk_wy_dqkg_sm100.py 第 1378 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1378)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
