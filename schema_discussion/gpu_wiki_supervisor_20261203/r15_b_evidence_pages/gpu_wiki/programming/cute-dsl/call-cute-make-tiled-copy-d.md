# cute.make_tiled_copy_D · 调用时的参数与作用域

按 D 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-db44c2540bc302"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tmem_tiled_copy`。 [mla_decode_fp16.py 第 2845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2845)

<a id="args-bd66adc2bdce2c"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tmem_tiled_copy`。 [mla_decode_fp8.py 第 3246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3246)

<a id="args-eb547c1b968f60"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_smem_copy_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3014 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3014)

<a id="args-95362086efdf9e"></a> `ChunkDeltaRuleFwdH.kernel`：copy atom为 `r2s_atom_h`，目标分片/映射为 `tiled_t2r_kv`。 [chunk_delta_h_sm100.py 第 1241 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1241)

<a id="args-208b4693fd174c"></a> `ChunkDeltaRuleFwdH.kernel`：copy atom为 `r2s_atom_vnew`，目标分片/映射为 `tiled_t2r_wh`。 [chunk_delta_h_sm100.py 第 1252 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1252)

<a id="args-7253f256a98d0b"></a> `ChunkGlaFwdO.kernel`：copy atom为 `r2s_atom_o`，目标分片/映射为 `tiled_t2r_acc`。 [fwd_o_sm100.py 第 1209 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1209)

<a id="args-e61ae40ab56a61"></a> `CorrectionRole.epilog`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tiled_tmem_load`。 [correction.py 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L223)

<a id="args-33a6e9968c2ac8"></a> `DenseGemmKernel.epilog_smem_copy_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [dense_gemm.py 第 933 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L933)

<a id="args-c072d62a057bfc"></a> `FlashAttentionBackwardSm100.compute_loop`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `thr_copy_t2r`。 [flash_bwd_sm100.py 第 2932 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2932)

<a id="args-aea6b55b20f49c"></a> `FlashAttentionForwardSm100.correction_epilogue`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tiled_tmem_load`。 [flash_fwd_sm100.py 第 2951 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2951)

<a id="args-ea15e6e85a2c78"></a> `FlashAttentionForwardSm100Simple.correction_epilogue`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tiled_tmem_load`。 [flash_fwd_sm100_trace.py 第 2290 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2290)

<a id="args-6acb21902d7f85"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：copy atom为 `smem_store_atom`，目标分片/映射为 `tmem_load_tiled`。 [flash_fwd_mla_sm100.py 第 2546 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2546)

<a id="args-b6d8f7af58a589"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：copy atom为 `smem_load_atom`，目标分片/映射为 `tiled_copy_t2r`。 [flash_bwd_mla_sm100.py 第 1794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1794)

<a id="args-c27712c3f1d0b1"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：copy atom为 `smem_store_atom`，目标分片/映射为 `tiled_copy_t2r`。 [flash_bwd_mla_sm100.py 第 1793 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1793)

<a id="args-cd196a239606d8"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：copy atom为 `atom_ainv_r2s`，目标分片/映射为 `tiled_shared_t2r`。 [gated_delta_net_chunked.py 第 2324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2324)

<a id="args-4fd8eaeaa91f58"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：copy atom为 `atom_ainv_s2r`，目标分片/映射为 `tiled_shared_t2r`。 [gated_delta_net_chunked.py 第 2333 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2333)

<a id="args-fa7e91e15e71b8"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：copy atom为 `atom_qk_r2s`，目标分片/映射为 `tiled_shared_t2r`。 [gated_delta_net_chunked.py 第 2340 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2340)

<a id="args-c56cfb073ade2e"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：copy atom为 `atom_o_r2s`，目标分片/映射为 `tiled_o_t2r`。 [gated_delta_net_chunked.py 第 3331 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3331)

<a id="args-d4b9ad96ef9ba0"></a> `GemmSm100.epilog_smem_load_and_partition`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_copy_t2r`。 [gemm_sm100.py 第 2093 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2093)

<a id="args-05f0f4b9d9ba6d"></a> `GemmSm100.epilog_smem_store_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [gemm_sm100.py 第 2061 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2061)

<a id="args-b3a4680cdecec1"></a> `KDAChunkwise.epilog_smem_copy_and_partition_o`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [kda_fully_fused_sm100_wip.py 第 4248 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4248)

<a id="args-483a1b9702fd4b"></a> `KDAChunkwise.smem_store_acc_as_ab_and_partition_x`：copy atom为 `copy_atom_r2s_x`，目标分片/映射为 `tiled_t2r_x`。 [kda_fully_fused_sm100_wip.py 第 4532 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4532)

<a id="args-76172e385deb24"></a> `KDAChunkwise.smem_store_and_partition_qk`：copy atom为 `copy_atom_r2s_qk`，目标分片/映射为 `tiled_t2r_qk`。 [kda_fully_fused_sm100_wip.py 第 4499 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4499)

<a id="args-f5ba0ec174ee90"></a> `KDAChunkwise.smem_store_and_partition_x`：copy atom为 `copy_atom_r2s_x`，目标分片/映射为 `tiled_t2r_x`。 [kda_fully_fused_sm100_wip.py 第 4465 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4465)

<a id="args-df7a2c6a42b468"></a> `LinearAttentionChunkwise.epilog_smem_copy_and_partition_o`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [linear_attn_sm100.py 第 1485 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1485)

<a id="args-d89f4a587f7c91"></a> `LinearAttentionChunkwise.smem_store_acc_as_ab_and_partition_x`：copy atom为 `copy_atom_r2s_x`，目标分片/映射为 `tiled_t2r_x`。 [linear_attn_sm100.py 第 1715 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1715)

<a id="args-46476bf27626c9"></a> `LinearAttentionChunkwise.smem_store_and_partition_qk`：copy atom为 `copy_atom_r2s_qk`，目标分片/映射为 `tiled_t2r_qk`。 [linear_attn_sm100.py 第 1684 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1684)

<a id="args-06faf91a24dd8d"></a> `LinearAttentionChunkwiseDecay.epilog_smem_copy_and_partition_o`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [lightning_attn_sm100.py 第 2192 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2192)

<a id="args-c51a43aae8675b"></a> `LinearAttentionChunkwiseDecay.smem_store_acc_as_ab_and_partition_x`：copy atom为 `copy_atom_r2s_x`，目标分片/映射为 `tiled_t2r_x`。 [lightning_attn_sm100.py 第 2411 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2411)

<a id="args-0620f569dc8257"></a> `LinearAttentionChunkwiseDecay.smem_store_and_partition_qk`：copy atom为 `copy_atom_r2s_qk`，目标分片/映射为 `tiled_t2r_qk`。 [lightning_attn_sm100.py 第 2380 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2380)

<a id="args-ff10fc3c1d7f4a"></a> `MLAComputeRole.softmax`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tmem_tiled_copy`。 [mla_compute.py 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L413)

<a id="args-a67a5db8c6ecbe"></a> `PersistentDenseGemmKernel.epilog_smem_copy_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [dense_gemm_persistent_prefetch.py 第 1439 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1439)

<a id="args-a276f8e6c2fd9a"></a> `SSDKernel.epilog_smem_load_and_partition_x`：copy atom为 `copy_atom_s2r_x`，目标分片/映射为 `tiled_t2r_inter2_intra2`。 [ssd_kernel.py 第 4280 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4280)

<a id="args-b39d2a56eed584"></a> `SSDKernel.smem_load_and_partition_istate`：copy atom为 `copy_atom_s2r_p`，目标分片/映射为 `tiled_t2r_inter1`。 [ssd_kernel.py 第 4108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4108)

<a id="args-b68d8c8657758f"></a> `SSDKernel.smem_load_and_partition_istate_state`：copy atom为 `copy_atom_s2r_p_state`，目标分片/映射为 `tiled_t2r_inter1`。 [ssd_kernel.py 第 4125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4125)

<a id="args-63dba9bee7493d"></a> `SSDKernel.smem_store_and_partition_p_state`：copy atom为 `copy_atom_r2s_p_state`，目标分片/映射为 `tiled_t2r_inter1`。 [ssd_kernel.py 第 4158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4158)

<a id="args-7b638196cb3819"></a> `SSDKernel.smem_store_and_partition_p_y`：copy atom为 `copy_atom_r2s_p`，目标分片/映射为 `tiled_t2r_inter1`。 [ssd_kernel.py 第 4141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4141)

<a id="args-87a5207fb9dce8"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.epilog_smem_copy_and_partition`：copy atom为 `atom`，目标分片/映射为 `tiled_copy_t2r`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 2227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L2227)

<a id="args-8d993be68a80a5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.epilog_smem_copy_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [dense_blockscaled_gemm_sm100.py 第 1667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1667)

<a id="args-211b31b3cf463d"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：copy atom为 `topk_s2r_atom`，目标分片/映射为 `tiled_copy_t2r`。 [grouped_gemm_masked_blackwell.py 第 1821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1821)

<a id="args-91af1a3f5181cd"></a> `SoftmaxRole.softmax_epilog`：copy atom为 `smem_copy_atom`，目标分片/映射为 `tiled_tmem_load`。 [softmax.py 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L424)

<a id="args-8cb773119023fd"></a> `dQdQvGemmKernel.epilogue_smem_copy_and_partition`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tiled_copy_t2r`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1236 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1236)

<a id="args-bff3b822b0bb74"></a> `get_smem_store_C`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy_t2r`。 [copy_utils.py 第 540 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L540)

<a id="args-08fb4fb65547ed"></a> `kernel`：copy atom为 `copy_atom_r2s`，目标分片/映射为 `tmem_tiled_copy`。 [dense_gemm_5.py 第 343 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_5.py#L343)

<a id="args-8105d2cc83b769"></a> `r2s_partition_from_t2r`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy_t2r`。 [copy_utils.py 第 1131 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1131)

<a id="args-536cd1c39809e9"></a> `s2r_partition_from_t2r`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_copy_t2r`。 [copy_utils.py 第 1172 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1172)

<a id="args-6eea05ec08284f"></a> `sm100_4x4x1_kernel_builder.kernel`：copy atom为 `cute.make_copy_atom(cute.nvgpu.CopyUniversalOp(), d_dtype)`，目标分片/映射为 `tiled_copy_t2r`。 [dense_gemm_2sm.py 第 446 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L446)

[返回cute.make_tiled_copy_D 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
