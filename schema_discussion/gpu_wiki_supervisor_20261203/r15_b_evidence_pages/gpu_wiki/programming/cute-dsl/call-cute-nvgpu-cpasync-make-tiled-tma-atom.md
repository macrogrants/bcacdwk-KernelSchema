# cute.nvgpu.cpasync.make_tiled_tma_atom · 调用时的参数与作用域

按 global、shared、tile 和多播条件构造描述符与 TMA atom。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1f1d1cde52ea74"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_tma_atoms_and_tensors`：`op`，`tensor`，`smem_layout`，`smem_tile`，`num_multicast=mcast_dim`。 [dense_gemm_bf16_fp4_blackwell.py 第 1262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1262)

<a id="args-8628ef79b867f4"></a> `BlackwellDenseGemmBf16Fp4Kernel._make_tma_store_atoms_and_tensors`：`cute.nvgpu.cpasync.CopyBulkTensorTileS2GOp()`，`tensor_c`，`epi_smem_layout`，`epi_tile`。 [dense_gemm_bf16_fp4_blackwell.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1241)

<a id="args-c0cf9f399f8cdf"></a> `ChunkDeltaRuleFwdH.__call__`：`tma_load_op`，`gk_K`，`gk_smem_2d`，`(self.BK, 1)`。 [chunk_delta_h_sm100.py 第 492 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L492)

<a id="args-69ff21f0eb320c"></a> `ChunkDeltaRuleFwdH.__call__`：`tma_load_op`，`h0`，`h0_smem_layout`，`(self.BK, self.BV)`。 [chunk_delta_h_sm100.py 第 506 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L506)

<a id="args-395000e5d34dc9"></a> `ChunkDeltaRuleFwdH.__call__`：`tma_load_op`，`u_T`，`u_smem`，`(self.BV, self.BT)`。 [chunk_delta_h_sm100.py 第 437 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L437)

<a id="args-c79707bbea92eb"></a> `ChunkDeltaRuleFwdH.__call__`：`tma_store_op`，`h_out_T`，`h_epi_smem`，`(self.BV, self.BK)`。 [chunk_delta_h_sm100.py 第 428 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L428)

<a id="args-21e3c8cafc8890"></a> `ChunkDeltaRuleFwdH.__call__`：`tma_store_op`，`v_new_T`，`vnew_store_smem`，`(self.BV, self.BT)`。 [chunk_delta_h_sm100.py 第 457 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L457)

<a id="args-364b7e49ab3f8f"></a> `ChunkDeltaRulePreScanFused.__call__`：`tma_load_op`，`gk_K`，`gk_smem_2d`，`(self.BK, 1)`。 [pre_scan.py 第 372 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L372)

<a id="args-2393f5e7265a73"></a> `ChunkDeltaRulePreScanFused.__call__`：`tma_load_op`，`u_T`，`u_smem`，`(self.BV, self.BT)`。 [pre_scan.py 第 365 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L365)

<a id="args-640d55a96b010b"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`cpasync.CopyBulkTensorTileG2SOp()`，`mP`，`self.sP_layout`，`self.tile_P`。 [flash_bwd_mla_sm100.py 第 527 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L527)

<a id="args-1711decbe67d5d"></a> `GroupedQueryAttentionDecode.__call__`：`tma_store_op`，`mO_mnl`，`cute.select(smem_layout_o, mode=[0, 1])`，`tma_tile_mnk[:2]`。 [gqa_decode.py 第 404 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L404)

<a id="args-1a9b9989f9590d"></a> `GroupedQueryAttentionDecodePaged.__call__`：`tma_load_op`，`mK_mkl`，`smem_layout_k_tma[0]`，`(self.page_size, mma_tile_k)`。 [gqa_decode_paged.py 第 380 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L380)

<a id="args-ea2acb558baf35"></a> `GroupedQueryAttentionDecodePaged.__call__`：`tma_load_op`，`mV_mkl`，`smem_layout_v_tma[0]`，`(mma_tile_m, self.page_size)`。 [gqa_decode_paged.py 第 383 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L383)

<a id="args-176e296a56a5c0"></a> `GroupedQueryAttentionDecodePaged.__call__`：`tma_store_op`，`mO_mnl`，`cute.select(smem_layout_o, mode=[0, 1])`，`tma_tile_mnk[:2]`。 [gqa_decode_paged.py 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L386)

<a id="args-6d6094b584b270"></a> `KDAChunkwise.__call__`：`tma_store_op`，`o`，`o_smem_layout`，`self.epi_tile`。 [kda_fully_fused_sm100_wip.py 第 725 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L725)

<a id="args-2e89cd4100e34c"></a> `LinearAttentionChunkwise.__call__`：`tma_store_op`，`o`，`o_smem_layout`，`self.epi_tile`。 [linear_attn_sm100.py 第 527 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L527)

<a id="args-19514d2ba1fb93"></a> `LinearAttentionChunkwiseDecay.__call__`：`tma_store_op`，`o`，`o_smem_layout`，`self.epi_tile`。 [lightning_attn_sm100.py 第 611 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L611)

<a id="args-e01d12cb02c5c4"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`a_op`，`a_tensor_uint8`，`a_smem_layout_tma_ready`，`(cute.size(tiled_mma.tv_layout_A[1][0]), 384)`，`self.cluster_shape_mn[1]`，`internal_type=cutlass.Uint8`。 [dense_blockscaled_gemm_sm103.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L397)

<a id="args-17444b9ae1c098"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`b_op`，`b_tensor_uint8`，`b_smem_layout_tma_ready`，`(cute.size(tiled_mma.tv_layout_B[1][0]), 384)`，`self.cluster_shape_mn[0] // cute.size(tiled_mma.thr_id.shape)`，`internal_type=cutlass.Uint8`。 [dense_blockscaled_gemm_sm103.py 第 416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L416)

<a id="args-d68236996e6d28"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`sfa_op`，`sfa_tensor`，`sfa_smem_layout_tma_ready`，`(self.mma_sf_tiler[0], self.mma_sf_tiler[2])`，`self.cluster_shape_mn[1]`，`internal_type=cutlass.Uint8`。 [dense_blockscaled_gemm_sm103.py 第 433 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L433)

<a id="args-1320b15a33dad5"></a> `Sm103BlockScaledPersistentDenseGemmKernel.__call__`：`sfb_op`，`sfb_tensor`，`sfb_smem_layout_tma_ready`，`(self.mma_sf_tiler[1], self.mma_sf_tiler[2])`，`self.cluster_shape_mn[0] // cute.size(dummy_tiled_mma_sfb.thr_id)`，`internal_type=cutlass.Uint8`。 [dense_blockscaled_gemm_sm103.py 第 450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L450)

<a id="args-905022d4d9c453"></a> `build_fmha_launch_params`：`tma_store_op`，`o`，`o_smem_layout`，`epi_tile`。 [collective_builder.py 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L157)

[返回cute.nvgpu.cpasync.make_tiled_tma_atom 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
