# cute.make_tiled_copy_A · 调用时的参数与作用域

按 A 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-aafaf339bd0870"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：copy atom为 `atom_copy_ldmatrix_A`，目标分片/映射为 `tiled_mma`。 [dense_gemm_bf16_fp4_blackwell.py 第 680 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L680)

<a id="args-ea0087c99c8223"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：copy atom为 `dinv_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L214)

<a id="args-ce30d20a354e54"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：copy atom为 `dinv_atom`，目标分片/映射为 `tiled_mma1`。 [collective_inverse_hmma.py 第 315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L315)

<a id="args-365dd57a34b5b6"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：copy atom为 `dinv_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L133)

<a id="args-5bf48dc07e6845"></a> `DenseGemmKernel.kernel`：copy atom为 `atom_copy_ldmatrix_A`，目标分片/映射为 `tiled_mma`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1191 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1191)

<a id="args-9a9a8eaedd1240"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=False), mat_32x32.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2763 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2763)

<a id="args-7033be626f05a3"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=False), mat_64x64.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2854)

<a id="args-6c01f7fd88f7cf"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=1, transpose=False), mat_16x16.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2654)

<a id="args-6710de3bf42f83"></a> `GemmSm120.kernel`：copy atom为 `atom_copy_ldmatrix_A`，目标分片/映射为 `tiled_mma`。 [gemm_sm120.py 第 380 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L380)

<a id="args-2a3d4ceaf666b6"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5167 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5167)

<a id="args-f7a2613158bbb8"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma1`。 [kda_fully_fused_sm100_wip.py 第 5304 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5304)

<a id="args-2c62b7922f7022"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5032 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5032)

<a id="args-b6ca8681e2b006"></a> `KDAChunkwise.kernel`：copy atom为 `copy_atom_g`，目标分片/映射为 `tiled_mma_epi_half`。 [kda_fully_fused_sm100_wip.py 第 2272 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2272)

<a id="args-db34475301e684"></a> `KDAChunkwise.kernel`：copy atom为 `copy_g_atom`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3376 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3376)

<a id="args-0f47d62decfbeb"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_A_s2r, self.q_dtype)`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3378 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3378)

<a id="args-13f462ecc36264"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_qk_r2s, self.io_dtype)`，目标分片/映射为 `tiled_mma_epi_half`。 [kda_fully_fused_sm100_wip.py 第 2276 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2276)

<a id="args-29961610a3ec94"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_qk_s2r, self.io_dtype)`，目标分片/映射为 `tiled_mma_epi_half`。 [kda_fully_fused_sm100_wip.py 第 2274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2274)

<a id="args-18f11f9acfa122"></a> `LinearAttentionChunkwiseDecay.kernel`：copy atom为 `cute.make_copy_atom(copy_op_k_r2s, self.io_dtype)`，目标分片/映射为 `tiled_mma_k_half`。 [lightning_attn_sm100.py 第 1167 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1167)

<a id="args-0cda261085435c"></a> `LinearAttentionChunkwiseDecay.kernel`：copy atom为 `cute.make_copy_atom(copy_op_k_s2r, self.io_dtype)`，目标分片/映射为 `tiled_mma_k_half`。 [lightning_attn_sm100.py 第 1163 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1163)

<a id="args-c001db0eaa31bf"></a> `MatmulSpec.bind_mma`：copy atom为 `copy_utils.get_smem_load_atom(phys.A.dtype, transpose=a_transpose)`，目标分片/映射为 `tiled_mma`。 [tensor_spec.py 第 940 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L940)

<a id="args-6c6569d43f2254"></a> `MatmulSpec.bind_mma`：copy atom为 `copy_utils.get_smem_store_atom(phys.A.dtype, transpose=a_transpose)`，目标分片/映射为 `tiled_mma`。 [tensor_spec.py 第 946 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L946)

<a id="args-1fe83f6c4ffc3f"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma`。 [inv.py 第 373 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L373)

<a id="args-f024c145fe1a73"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma1`。 [inv.py 第 495 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L495)

<a id="args-748c1ef63d9b9e"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_s2r`，目标分片/映射为 `tiled_mma`。 [inv.py 第 237 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L237)

<a id="args-70d7e43c4dbd7b"></a> `MoEDynamicKernel.kernel`：copy atom为 `atom_ld_A`，目标分片/映射为 `tiled_mma`。 [moe_dynamic_kernel.py 第 1695 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1695)

<a id="args-60ee0e169799b9"></a> `MoEMicroKernel.kernel`：copy atom为 `atom_ld_A`，目标分片/映射为 `tiled_mma`。 [moe_micro_kernel.py 第 1345 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1345)

<a id="args-11791e72a7123d"></a> `MoEStaticKernel.kernel`：copy atom为 `atom_ld_A`，目标分片/映射为 `tiled_mma`。 [moe_static_kernel.py 第 1294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1294)

<a id="args-1e1fb811d4c1f0"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm120.py 第 809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L809)

<a id="args-9d27a171e7f5fc"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `qk_tiled_mma`。 [delta_rule_sm120.py 第 796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L796)

<a id="args-0547861a48fc5e"></a> `get_smem_load_A`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 663 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L663)

<a id="args-da8607beed081d"></a> `get_smem_store_A`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [copy_utils.py 第 640 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L640)

<a id="args-3ee675bfde1594"></a> `load_tensor_as_a`：copy atom为 `ldsm_atom`，目标分片/映射为 `tiled_mma`。 [helpers.py 第 198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L198)

<a id="args-357ccf726aafb3"></a> `make_tiled_copy_A`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [utils.py 第 272 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L272)

<a id="args-236939fc331b61"></a> `make_tiled_copy_B`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [utils.py 第 279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L279)

[返回cute.make_tiled_copy_A 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
