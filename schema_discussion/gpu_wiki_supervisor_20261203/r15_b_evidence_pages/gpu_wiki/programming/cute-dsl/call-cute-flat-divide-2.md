# cute.flat_divide · 调用时的参数与作用域（2）

把 tile 内和 tile 间分解后展平 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-751ef0953f2064"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`mat_32x32`，`(16, 16)`。 [gated_delta_net_chunked.py 第 2797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2797)

<a id="args-0df07836eb4699"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`mat_64x64`，`(32, 32)`。 [gated_delta_net_chunked.py 第 2888 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2888)

<a id="args-263f46b6c4f6a9"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sC_full`，`(16, 32)`。 [gated_delta_net_chunked.py 第 2900 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2900)

<a id="args-d1aef2b54fbdc3"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sDinv_full`，`(16, 32)`。 [gated_delta_net_chunked.py 第 2893 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2893)

<a id="args-9b16e001f8583b"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`mat_16x16`，`(8, 8)`。 [gated_delta_net_chunked.py 第 2688 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2688)

<a id="args-2bc6813e4db844"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`mS_init[None, None, head_idx, batch_idx]`，`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`。 [gated_delta_net_chunked.py 第 2979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2979)

<a id="args-6a3d072b002648"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`mS_out[None, None, head_idx, batch_idx]`，`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`。 [gated_delta_net_chunked.py 第 3099 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3099)

<a id="args-26461c9999a13b"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`sA`，`(16, 16)`。 [gated_delta_net_chunked.py 第 2506 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2506)

<a id="args-40a99a8926bfa8"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`sA`，`(32, 32)`。 [gated_delta_net_chunked.py 第 2514 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2514)

<a id="args-be04cf2b33a807"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`sA`，`(64, 64)`。 [gated_delta_net_chunked.py 第 2523 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2523)

<a id="args-8e19a68d31dfbb"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`sA`，`(8, 8)`。 [gated_delta_net_chunked.py 第 2496 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2496)

<a id="args-9e0820ae30bee8"></a> `GatedDeltaNetChunkedKernel.epilogue_warp`：`mO`，`o_tile`。 [gated_delta_net_chunked.py 第 3619 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3619)

<a id="args-c2f4f1350479dc"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`cGate`，`(self.b_t,)`。 [gated_delta_net_chunked.py 第 1836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1836)

<a id="args-d020c07058236b"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`gBeta`，`(self.b_t,)`。 [gated_delta_net_chunked.py 第 1837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1837)

<a id="args-f9da7f1e407503"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`gGate`，`(self.b_t,)`。 [gated_delta_net_chunked.py 第 1835 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1835)

<a id="args-ee456b3e09f5b1"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`mK`，`qk_tile`。 [gated_delta_net_chunked.py 第 1716 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1716)

<a id="args-89a192d95624a2"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`mQ`，`qk_tile`。 [gated_delta_net_chunked.py 第 1747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1747)

<a id="args-4992ed5fa022b4"></a> `GatedDeltaNetChunkedKernel.tma_qkv_warp`：`mV`，`v_tile`。 [gated_delta_net_chunked.py 第 1776 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1776)

<a id="args-5246de1db80926"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rXY_f32x2`，`cute.make_layout(2)`。 [gemm_dact.py 第 160 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L160)

<a id="args-c2e6baec27430c"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rdXY_f32x2`，`cute.make_layout(2)`。 [gemm_dact.py 第 163 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L163)

<a id="args-f81d56286ba2b7"></a> `GemmGatedMixin.epi_visit_subtile`：`tRS_rD`，`cute.make_layout(2)`。 [gemm_act.py 第 259 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L259)

<a id="args-4bc75f13e881f9"></a> `GemmNormGatedMixin.epi_visit_subtile`：`tRS_rD`，`cute.make_layout(2)`。 [gemm_norm_act.py 第 137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L137)

<a id="args-c9baffd781941c"></a> `GemmSm100.epilog_tmem_copy_and_partition`：`cAcc`，`epi_tile`。 [gemm_sm100.py 第 2020 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2020)

<a id="args-5f6068c712a4b4"></a> `GemmSm100.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [gemm_sm100.py 第 2010 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2010)

<a id="args-76aedc7bfb61be"></a> `GemmSm100.kernel`：`mAIdx_mk`，`(tile_K,)`。 [gemm_sm100.py 第 1326 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1326)

<a id="args-066bf72af1d0b6"></a> `GemmSm90._make_gather_A_copy`：`mAIdx_mk`，`(self.cta_tile_shape_mnk[2],)`。 [gemm_sm90.py 第 1027 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1027)

<a id="args-baf00d6705819c"></a> `GemmSm90.epi_retile_acc`：`acc_reshaped`，`epi_acc_shape`。 [gemm_sm90.py 第 1135 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1135)

<a id="args-d79546e26d7dd5"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_o`，`(mma_tile_m, mma_tile_n)`。 [gqa_decode.py 第 369 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L369)

<a id="args-9c2f172e571a1c"></a> `GroupedQueryAttentionDecode.decode`：`gK`，`(mma_tile_m, mma_tile_k)`。 [gqa_decode.py 第 898 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L898)

<a id="args-7b759b931e5bae"></a> `GroupedQueryAttentionDecode.decode`：`gO`，`(mma_tile_m, mma_tile_n)`。 [gqa_decode.py 第 1023 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1023)

<a id="args-27232e50967ace"></a> `GroupedQueryAttentionDecode.decode`：`gQ`，`(mma_tile_n, mma_tile_k)`。 [gqa_decode.py 第 989 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L989)

<a id="args-722cdd8fc16b39"></a> `GroupedQueryAttentionDecode.decode`：`gV`，`(mma_tile_m, mma_tile_k)`。 [gqa_decode.py 第 901 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L901)

<a id="args-88f74e221f0128"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_o`，`(mma_tile_m, mma_tile_n)`。 [gqa_decode_paged.py 第 361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L361)

<a id="args-e4ae2d9afbef56"></a> `GroupedQueryAttentionDecodePaged.decode`：`gO`，`(mma_tile_m, mma_tile_n)`。 [gqa_decode_paged.py 第 1194 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1194)

<a id="args-c03441b391ec55"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`mat`，`(16, 16)`。 [kda_fully_fused_sm100_wip.py 第 5141 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5141)

<a id="args-05f35dadbe3d38"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`mat`，`(32, 32)`。 [kda_fully_fused_sm100_wip.py 第 5263 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5263)

<a id="args-1f9628bdaddeb1"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`mat`，`(8, 8)`。 [kda_fully_fused_sm100_wip.py 第 5004 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5004)

<a id="args-cdb9a3dbd2cc65"></a> `KDAChunkwise.compute_matrix_inverse_64x64`：`s_mat`，`(16, 16)`。 [kda_fully_fused_sm100_wip.py 第 4751 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4751)

<a id="args-14de81a4176f0f"></a> `KDAChunkwise.compute_matrix_inverse_64x64`：`s_mat`，`(32, 32)`。 [kda_fully_fused_sm100_wip.py 第 4763 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4763)

<a id="args-c81b1bef26c9e7"></a> `KDAChunkwise.compute_matrix_inverse_64x64`：`s_mat`，`(8, 8)`。 [kda_fully_fused_sm100_wip.py 第 4723 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4723)

<a id="args-aba5ee76cd5d62"></a> `KDAChunkwise.compute_matrix_inverse_64x64`：`t8x8mat[None, None, 0, 0]`，`(4, 4)`。 [kda_fully_fused_sm100_wip.py 第 4727 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4727)

<a id="args-271496ee63e595"></a> `KDAChunkwise.epilog_gmem_copy_and_partition`：`gC_mnl`，`epi_tile`。 [kda_fully_fused_sm100_wip.py 第 4286 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4286)

<a id="args-6cd8f279cdd594"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epitile`。 [kda_fully_fused_sm100_wip.py 第 4616 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4616)

<a id="args-06d4ca12ad7a9c"></a> `KDAChunkwise.kernel`：`sBeta_curr`，`tiler_subchunk_beta`。 [kda_fully_fused_sm100_wip.py 第 3449 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3449)

<a id="args-70125c945c5aa2"></a> `KDAChunkwise.kernel`：`sGqkq_curr`，`tiler_subchunk_g`。 [kda_fully_fused_sm100_wip.py 第 3448 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3448)

<a id="args-e704956995a7a0"></a> `KDAChunkwise.kernel`：`sKK_inv_curr`，`tiler_acc_qk_kk`。 [kda_fully_fused_sm100_wip.py 第 3458 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3458)

<a id="args-b34567068bfd14"></a> `KDAChunkwise.kernel`：`sKqk_curr`，`tiler_subchunk_qk`。 [kda_fully_fused_sm100_wip.py 第 3446 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3446)

<a id="args-667c8fe9f24a30"></a> `KDAChunkwise.kernel`：`sQK_curr`，`tiler_acc_qk_kk`。 [kda_fully_fused_sm100_wip.py 第 3456 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3456)

<a id="args-91d05a743806e9"></a> `KDAChunkwise.kernel`：`sQqk_curr`，`tiler_subchunk_qk`。 [kda_fully_fused_sm100_wip.py 第 3445 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3445)

<a id="args-d909033ace949a"></a> `KDAChunkwise.kernel`：`tma_tensor_o_v`，`cute.select(self.vp_mma_tiler, mode=[0, 1])`。 [kda_fully_fused_sm100_wip.py 第 4059 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4059)

<a id="args-65ff3ff4987145"></a> `LinearAttentionChunkwise.epilog_gmem_copy_and_partition`：`gC_mnl`，`epi_tile`。 [linear_attn_sm100.py 第 1523 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1523)

<a id="args-7829eff51fd645"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epitile`。 [linear_attn_sm100.py 第 1808 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1808)

<a id="args-7069e11fb3270f"></a> `LinearAttentionChunkwise.kernel`：`tma_tensor_o`，`cute.select(self.vp_mma_tiler, mode=[0, 1])`。 [linear_attn_sm100.py 第 1398 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1398)

<a id="args-5ecbecc02cd10f"></a> `LinearAttentionChunkwiseDecay.epilog_gmem_copy_and_partition`：`gC_mnl`，`epi_tile`。 [lightning_attn_sm100.py 第 2230 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2230)

<a id="args-93cc067f3d28b6"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epitile`。 [lightning_attn_sm100.py 第 2488 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2488)

<a id="args-48cf48d4276d2c"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_tensor_o_use`，`cute.select(self.vp_mma_tiler, mode=[0, 1])`。 [lightning_attn_sm100.py 第 2047 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2047)

<a id="args-e4a17f237b46eb"></a> `LoaderRole.partition_k`：`mK_kdl`，`cute.select(self.qk_mma_tiler, mode=[1, 2])`。 [loader_tma.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L89)

<a id="args-b0b5891e03e4d4"></a> `LoaderRole.partition_q`：`mQ_qdl`，`cute.select(self.qk_mma_tiler, mode=[0, 2])`。 [loader_tma.py 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L67)

<a id="args-d52d8debe35257"></a> `LoaderRole.partition_v`：`mV_dkl`，`cute.select(self.pv_mma_tiler, mode=[1, 2])`。 [loader_tma.py 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L111)

<a id="args-31358040747def"></a> `LoaderRole.run`：`mK_kdl_`，`cute.select(self.qk_mma_tiler, mode=[1, 2])`。 [loader_tma.py 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L233)

<a id="args-dc1acd1eb6ad7e"></a> `LoaderRole.run`：`mQ_qdl_`，`cute.select(self.qk_mma_tiler, mode=[0, 2])`。 [loader_tma.py 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L220)

<a id="args-02fc4c6d73f531"></a> `LoaderRole.run`：`mV_dkl_`，`cute.select(self.pv_mma_tiler, mode=[1, 2])`。 [loader_tma.py 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L246)

<a id="args-fa4cae14209c7b"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.mQL`，`mma_qk_tiler_mk`。 [mla_loader_fp8.py 第 80 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L80)

<a id="args-0918d2426cc9b6"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`qk_params.mQR`，`mma_qk_tiler_mk_rope`。 [mla_loader_fp8.py 第 82 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L82)

<a id="args-6c76ea898df00c"></a> `MLAFP8LoaderVRole._setup_tma_partitions`：`v_params.mCLT`，`(self.mma_pv_tiler[1], page_tile_size)`。 [mla_loader_fp8.py 第 355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L355)

[返回cute.flat_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
