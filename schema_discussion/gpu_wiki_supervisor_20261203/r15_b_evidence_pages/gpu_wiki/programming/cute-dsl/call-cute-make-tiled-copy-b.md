# cute.make_tiled_copy_B · 调用时的参数与作用域

按 B 操作数或线程映射构造 tiled copy。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-9a2ec75c985c40"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：copy atom为 `b_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L215)

<a id="args-ccba851efe91e7"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：copy atom为 `ainv_atom`，目标分片/映射为 `tiled_mma2`。 [collective_inverse_hmma.py 第 317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L317)

<a id="args-b00b040a9ee678"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：copy atom为 `c_atom`，目标分片/映射为 `tiled_mma1`。 [collective_inverse_hmma.py 第 316 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L316)

<a id="args-efb8fe246774ee"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：copy atom为 `b_atom`，目标分片/映射为 `tiled_mma`。 [collective_inverse_hmma.py 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L134)

<a id="args-873738a40ce5aa"></a> `DenseGemmKernel.kernel`：copy atom为 `atom_copy_ldmatrix_B`，目标分片/映射为 `tiled_mma`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1192 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1192)

<a id="args-69450d4d538bfd"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=True), mat_32x32.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2770)

<a id="args-8284a7d02ccbfa"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=4, transpose=True), mat_64x64.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2861 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2861)

<a id="args-2ec0f117c48356"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：copy atom为 `cute.make_copy_atom(cute.nvgpu.warp.LdMatrix8x8x16bOp(num_matrices=1, transpose=True), mat_16x16.element_type)`，目标分片/映射为 `tiled_mma`。 [gated_delta_net_chunked.py 第 2661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2661)

<a id="args-fa109833f53b23"></a> `GemmSm120.kernel`：copy atom为 `atom_copy_ldmatrix_B`，目标分片/映射为 `tiled_mma`。 [gemm_sm120.py 第 381 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L381)

<a id="args-f73ece3a1a0d0b"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5168 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5168)

<a id="args-e8d24fb3f01f82"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma1`。 [kda_fully_fused_sm100_wip.py 第 5305 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5305)

<a id="args-baed0ceed9b841"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma2`。 [kda_fully_fused_sm100_wip.py 第 5306 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5306)

<a id="args-20fdff4fb822e9"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma`。 [kda_fully_fused_sm100_wip.py 第 5033 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5033)

<a id="args-4a568ec2a2fa4c"></a> `KDAChunkwise.kernel`：copy atom为 `copy_g_atom`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3377 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3377)

<a id="args-a68fbd0f5bf0bf"></a> `KDAChunkwise.kernel`：copy atom为 `cute.make_copy_atom(copy_op_B_s2r, self.k_dtype)`，目标分片/映射为 `tiled_mma_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3379 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3379)

<a id="args-39ac9ff9e6a761"></a> `MatmulSpec.bind_mma`：copy atom为 `copy_utils.get_smem_load_atom(phys.B.dtype, transpose=b_transpose)`，目标分片/映射为 `tiled_mma`。 [tensor_spec.py 第 943 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L943)

<a id="args-9d95efe5af00b6"></a> `MatmulSpec.bind_mma`：copy atom为 `copy_utils.get_smem_store_atom(phys.B.dtype, transpose=b_transpose)`，目标分片/映射为 `tiled_mma`。 [tensor_spec.py 第 949 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L949)

<a id="args-3e5f0b7b5da0b4"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma`。 [inv.py 第 374 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L374)

<a id="args-f104901fe73807"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma1`。 [inv.py 第 496 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L496)

<a id="args-81a8c6c3d54c76"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma2`。 [inv.py 第 497 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L497)

<a id="args-7e2081e4ea8544"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：copy atom为 `copy_atom_s2r_t`，目标分片/映射为 `tiled_mma`。 [inv.py 第 238 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L238)

<a id="args-d8a6e045d27cb9"></a> `MoEDynamicKernel.kernel`：copy atom为 `atom_ld_B`，目标分片/映射为 `tiled_mma`。 [moe_dynamic_kernel.py 第 1696 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1696)

<a id="args-bfec3d13fad09e"></a> `MoEMicroKernel.kernel`：copy atom为 `atom_ld_B`，目标分片/映射为 `tiled_mma`。 [moe_micro_kernel.py 第 1346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1346)

<a id="args-f1482576d4438b"></a> `MoEStaticKernel.kernel`：copy atom为 `atom_ld_B`，目标分片/映射为 `tiled_mma`。 [moe_static_kernel.py 第 1295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1295)

<a id="args-58b5712bf13032"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `kk_tiled_mma`。 [delta_rule_sm120.py 第 810 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L810)

<a id="args-eafa41aa7eaad2"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `newv_tiled_mma`。 [delta_rule_sm120.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L838)

<a id="args-4d81fcca30bddc"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `o1_tiled_mma`。 [delta_rule_sm120.py 第 852 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L852)

<a id="args-e52b6536d297fa"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `o2_tiled_mma`。 [delta_rule_sm120.py 第 853 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L853)

<a id="args-af604ea1ac7c95"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `qk_tiled_mma`。 [delta_rule_sm120.py 第 797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L797)

<a id="args-88c385474ae90b"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_n4`，目标分片/映射为 `sk_tiled_mma`。 [delta_rule_sm120.py 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L824)

<a id="args-77693197735491"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：copy atom为 `ldsm_t4`，目标分片/映射为 `kv_tiled_mma`。 [delta_rule_sm120.py 第 845 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L845)

<a id="args-129dd1c45cc79c"></a> `make_tiled_copy_A`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [utils.py 第 270 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L270)

<a id="args-268ab86e0d7944"></a> `make_tiled_copy_B`：copy atom为 `copy_atom`，目标分片/映射为 `tiled_mma`。 [utils.py 第 281 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L281)

[返回cute.make_tiled_copy_B 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
