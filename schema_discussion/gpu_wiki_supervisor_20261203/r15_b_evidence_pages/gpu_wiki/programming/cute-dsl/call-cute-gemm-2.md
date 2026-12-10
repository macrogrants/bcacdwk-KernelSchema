# cute.gemm · 调用时的参数与作用域（2）

按所选 MMA atom 对分片的 A/B/C 执行乘加。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-1dfdf219742f25"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_2_2`，`tQKrK_2_j`，`tQKrKt_2_j`，`tKKrKK_2_2`。 [kda_fully_fused_sm100_wip.py 第 3931 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3931)

<a id="args-0e1c204b4415ea"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_3_0`，`tQKrK_3_j`，`tQKrKt_0_j`，`tKKrKK_3_0`。 [kda_fully_fused_sm100_wip.py 第 3627 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3627)

<a id="args-637e3245a840aa"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_3_1`，`tQKrK_3_j`，`tQKrKt_1_j`，`tKKrKK_3_1`。 [kda_fully_fused_sm100_wip.py 第 3644 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3644)

<a id="args-44a490dc3179df"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_3_2`，`tQKrK_3_j`，`tQKrKt_2_j`，`tKKrKK_3_2`。 [kda_fully_fused_sm100_wip.py 第 3661 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3661)

<a id="args-cb4d63a3178e0e"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tKKrKK_3_3`，`tQKrK_3_j`，`tQKrKt_3_j`，`tKKrKK_3_3`。 [kda_fully_fused_sm100_wip.py 第 3678 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3678)

<a id="args-63f4efc3aac433"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_0_0`，`tQKrQ_0_j`，`tQKrKt_0_j`，`tQKrQK_0_0`。 [kda_fully_fused_sm100_wip.py 第 3534 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3534)

<a id="args-6a0dfd56c9daed"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_1_0`，`tQKrQ_1_j`，`tQKrKt_0_j`，`tQKrQK_1_0`。 [kda_fully_fused_sm100_wip.py 第 3785 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3785)

<a id="args-13ccf595aad9cc"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_1_1`，`tQKrQ_1_j`，`tQKrKt_1_j`，`tQKrQK_1_1`。 [kda_fully_fused_sm100_wip.py 第 3802 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3802)

<a id="args-c39f5165053169"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_2_0`，`tQKrQ_2_j`，`tQKrKt_0_j`，`tQKrQK_2_0`。 [kda_fully_fused_sm100_wip.py 第 3896 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3896)

<a id="args-a288e595e3261f"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_2_1`，`tQKrQ_2_j`，`tQKrKt_1_j`，`tQKrQK_2_1`。 [kda_fully_fused_sm100_wip.py 第 3913 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3913)

<a id="args-2f2710fbef3eb0"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_2_2`，`tQKrQ_2_j`，`tQKrKt_2_j`，`tQKrQK_2_2`。 [kda_fully_fused_sm100_wip.py 第 3930 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3930)

<a id="args-8e8bd0e9f7f0be"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_3_0`，`tQKrQ_3_j`，`tQKrKt_0_j`，`tQKrQK_3_0`。 [kda_fully_fused_sm100_wip.py 第 3626 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3626)

<a id="args-56d42f177941ec"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_3_1`，`tQKrQ_3_j`，`tQKrKt_1_j`，`tQKrQK_3_1`。 [kda_fully_fused_sm100_wip.py 第 3643 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3643)

<a id="args-68bcd4ec5a08e7"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_3_2`，`tQKrQ_3_j`，`tQKrKt_2_j`，`tQKrQK_3_2`。 [kda_fully_fused_sm100_wip.py 第 3660 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3660)

<a id="args-0fc47a3d400a45"></a> `KDAChunkwise.kernel`：`tiled_mma_subchunk`，`tQKrQK_3_3`，`tQKrQ_3_j`，`tQKrKt_3_j`，`tQKrQK_3_3`。 [kda_fully_fused_sm100_wip.py 第 3677 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3677)

<a id="args-4d5a22233a47bb"></a> `LinearAttentionChunkwise.exec_mma`：`tiled_mma`，`tCtAcc[None, None, None, acc_stage_idx]`，`tCrA[None, None, kphase_idx, a_stage_idx]`，`tCrB[None, None, kphase_idx, b_stage_idx]`，`tCtAcc[None, None, None, acc_stage_idx]`。 [linear_attn_sm100.py 第 1952 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1952)

<a id="args-23309877227cb2"></a> `LinearAttentionChunkwiseDecay.exec_mma`：`tiled_mma`，`tCtAcc[None, None, None, acc_stage_idx]`，`tCrA[None, None, kphase_idx, a_stage_idx]`，`tCrB[None, None, kphase_idx, b_stage_idx]`，`tCtAcc[None, None, None, acc_stage_idx]`。 [lightning_attn_sm100.py 第 2705 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2705)

<a id="args-e84b80f1c53967"></a> `MLAMmaFP8Role._gemm_pv_one_stage`：`local_mma`，`tOtO`，`pv_params.tOrP[None, None, k_block, (p_stage, p_stage_index)]`，`pv_params.tOrVC[None, None, k_block, ((acc_stage, p_stage), vc_stage_index)]`，`tOtO`。 [mla_mma_fp8.py 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L212)

<a id="args-c87f0866f22d62"></a> `MLAMmaFP8Role._gemm_qk_latent_one_stage`：`local_mma`，`tStS`，`qk_params.tSrQ[None, None, k_block, (q_stage, 0)]`，`qk_params.tSrKC[None, None, k_block, (q_stage, kv_stage_index)]`，`tStS`。 [mla_mma_fp8.py 第 167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L167)

<a id="args-7a20bb1c6e4069"></a> `MLAMmaFP8Role._gemm_qk_rope_one_stage`：`local_mma`，`tStS`，`qk_params.tSrQ_rope[None, None, k_block, q_stage]`，`qk_params.tSrKC_rope[None, None, k_block, kv_stage_index]`，`tStS`。 [mla_mma_fp8.py 第 189 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L189)

<a id="args-d731e0cf739e72"></a> `MLAMmaRole._gemm_pv_one_stage`：`local_mma`，`tOtO`，`pv_params.tOrP[None, None, k_block, (p_stage, p_stage_index)]`，`pv_params.tOrVC[None, None, k_block, kv_stage_index]`，`tOtO`。 [mla_mma.py 第 230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L230)

<a id="args-95480e1916b4e2"></a> `MLAMmaRole._gemm_qk_latent_one_stage`：`local_mma`，`tStS`，`qk_params.tSrQ[None, None, k_block, q_stage]`，`qk_params.tSrKC[None, None, k_block, kv_stage_index]`，`tStS`。 [mla_mma.py 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L185)

<a id="args-6a1c058ec08cc6"></a> `MLAMmaRole._gemm_qk_rope_one_stage`：`local_mma`，`tStS`，`qk_params.tSrQ_rope[None, None, k_block, q_stage]`，`qk_params.tSrKC[None, None, k_block, kv_stage_index]`，`tStS`。 [mla_mma.py 第 207 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L207)

<a id="args-473e0662f9583d"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`tiled_mma`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [inv.py 第 417 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L417)

<a id="args-a8d226712b2788"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`tiled_mma`，`tOrO`，`tOrDC`，`tOrAInv`，`tOrO`。 [inv.py 第 424 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L424)

<a id="args-1b26fed4928f1d"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`tiled_mma1`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [inv.py 第 538 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L538)

<a id="args-8e3047b6edf2c4"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`tiled_mma2`，`tOrO`，`tOrDC`，`tOrAInv`，`tOrO`。 [inv.py 第 546 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L546)

<a id="args-1941b42b4e3494"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`tiled_mma`，`tDCrDC`，`tOrDInv`，`tOrC`，`tDCrDC`。 [inv.py 第 286 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L286)

<a id="args-c9639d4dc4f445"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`tiled_mma`，`tOrO_cv`，`tOrDC`，`tOrAInv`，`tOrO_cv`。 [inv.py 第 296 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L296)

<a id="args-a0723336e5e238"></a> `MmaRole.gemm_pv`：`local_mma`，`tOtO`，`tOrP[coord]`，`tOrV_slice[coord]`，`tOtO`。 [mma.py 第 176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L176)

<a id="args-b136bbc9b7eec6"></a> `MmaRole.gemm_qk`：`local_mma`，`tStS`，`tSrQ_slice[coord]`，`tSrK_slice[coord]`，`tStS`。 [mma.py 第 153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mma.py#L153)

<a id="args-c61b313eda52ac"></a> `MoEDynamicKernel.kernel`：`mma_atom`，`down_acc[None, _mt, _nt]`，`tCrA[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`down_acc[None, _mt, _nt]`。 [moe_dynamic_kernel.py 第 2386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2386)

<a id="args-969e87e8b1c875"></a> `MoEDynamicKernel.kernel`：`mma_atom`，`gate_acc[None, _mt, _nt]`，`tCrA[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`gate_acc[None, _mt, _nt]`。 [moe_dynamic_kernel.py 第 1942 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1942)

<a id="args-69d5fc5d2c9bf9"></a> `MoEDynamicKernel.kernel`：`mma_atom`，`up_acc[None, _mt, _nt]`，`tCrA[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`up_acc[None, _mt, _nt]`。 [moe_dynamic_kernel.py 第 2082 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L2082)

<a id="args-8f88b1c45f0864"></a> `MoEMicroKernel.kernel`：`mma_atom`，`down_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`down_acc[None, _mt, _nt]`。 [moe_micro_kernel.py 第 2073 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L2073)

<a id="args-77a87b10766896"></a> `MoEMicroKernel.kernel`：`mma_atom`，`gate_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`gate_acc[None, _mt, _nt]`。 [moe_micro_kernel.py 第 1617 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1617)

<a id="args-688349143d047f"></a> `MoEMicroKernel.kernel`：`mma_atom`，`up_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`up_acc[None, _mt, _nt]`。 [moe_micro_kernel.py 第 1755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1755)

<a id="args-335aa3630613fd"></a> `MoEStaticKernel.kernel`：`mma_atom`，`down_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`down_acc[None, _mt, _nt]`。 [moe_static_kernel.py 第 1990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1990)

<a id="args-8b6184f71fe4d9"></a> `MoEStaticKernel.kernel`：`mma_atom`，`gate_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`gate_acc[None, _mt, _nt]`。 [moe_static_kernel.py 第 1539 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1539)

<a id="args-55cc3ac59f5ab8"></a> `MoEStaticKernel.kernel`：`mma_atom`，`up_acc[None, _mt, _nt]`，`tCrA_tile[None, _mt, k_block_idx]`，`tCrB[None, _nt, k_block_idx]`，`up_acc[None, _mt, _nt]`。 [moe_static_kernel.py 第 1677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1677)

<a id="args-480c2e53ba9bed"></a> `PersistentDenseGemmKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kblk_crd]`，`tCrB[kblk_crd]`，`tCtAcc`。 [dense_gemm_persistent.py 第 913 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L913)

<a id="args-60786b34bfc143"></a> `PersistentDenseGemmKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kblock_coord]`，`tCrB[kblock_coord]`，`tCtAcc`。 [gemm_allreduce_two_shot.py 第 1062 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1062)

<a id="args-660d882c18f8b6"></a> `SM90.wgmma_gemm`：`tiled_mma`，`C`，`A[None, None, k_block_idx]`，`B[None, None, k_block_idx]`，`C`。 [helpers.py 第 265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L265)

<a id="args-7536c7e67517bf"></a> `SSDKernel.exec_mma`：`tiled_mma`，`tCtAcc[None, None, None, acc_producer_state.index]`，`tCrA[None, None, kphase_idx, a_consumer_state.index]`，`tCrB[None, None, kphase_idx, b_consumer_state.index]`，`tCtAcc[None, None, None, acc_producer_state.index]`。 [ssd_kernel.py 第 3801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3801)

<a id="args-7b0c8abd8dc89c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kblock_coord]`，`tCrB[kblock_coord]`，`tCtAcc`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1815 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1815)

<a id="args-d2b540adcc1b46"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tiled_mma`，`tCtAcc`，`tCrA[kphase_coord]`，`tCrB[kphase_coord]`，`tCtAcc`。 [dense_blockscaled_gemm_sm100.py 第 1262 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1262)

<a id="args-b3cf3c1aadd5bc"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kk_tiled_mma`，`tKKrKK`，`tKKrA`，`tKKrB`，`tKKrKK`。 [delta_rule_sm120.py 第 908 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L908)

<a id="args-52691542e46147"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kv_tiled_mma`，`tKVrKV`，`tOrNewV`，`tKVrK`，`tKVrKV`。 [delta_rule_sm120.py 第 1019 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1019)

<a id="args-d4556eea7ea76a"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`newv_tiled_mma`，`tNewVrC`，`tNewVrA`，`tNewVrB`，`tNewVrC`。 [delta_rule_sm120.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L982)

<a id="args-60054fefc0753d"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o1_tiled_mma`，`tOrO`，`tOrKV`，`tOrQ`，`tOrO`。 [delta_rule_sm120.py 第 949 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L949)

<a id="args-a5a4b7d715ad69"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o2_tiled_mma`，`tOrO`，`tOrNewV`，`tOrQK`，`tOrO`。 [delta_rule_sm120.py 第 991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L991)

<a id="args-09af79a62208f7"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`qk_tiled_mma`，`tQKrQK`，`tQKrQ`，`tQKrK`，`tQKrQK`。 [delta_rule_sm120.py 第 936 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L936)

<a id="args-83ff60fc1d955f"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`sk_tiled_mma`，`tSKrSK`，`tSKrS`，`tSKrK`，`tSKrSK`。 [delta_rule_sm120.py 第 962 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L962)

<a id="args-2765232efad0b6"></a> `dKGemmKernel.kernel`：`tiled_mma_dK`，`tCtdK`，`tCrdS[None, None, kblk_idx, dS_handle.index]`，`tCrQ[None, None, kblk_idx, n_tile]`，`tCtdK`。 [flash_bwd_mla_dk_sm100.py 第 831 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L831)

<a id="args-a433832c487253"></a> `dQdQvGemmKernel.kernel`：`tiled_mma_k`，`tdQtAcc`，`tdQvrdS[None, None, kblk_idx, dS_stage]`，`tdQrK[None, None, kblk_idx, KV_stage]`，`tdQtAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 926 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L926)

<a id="args-4ab84c2ba15737"></a> `dQdQvGemmKernel.kernel`：`tiled_mma_v`，`tdQvtAcc`，`tdQvrdS[None, None, kblk_idx, dS_stage]`，`tdQvrV[None, None, kblk_idx, KV_stage]`，`tdQvtAcc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 913 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L913)

<a id="args-0054299638fa61"></a> `gemm`：`mma_atom`，`acc`，`tCrA[None, None, k]`，`tCrB[None, None, k]`，`acc`。 [sm90_utils.py 第 117 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm90_utils.py#L117)

<a id="args-11f4e4caec1fbd"></a> `gemm`：`tiled_mma`，`acc`，`tCrA[None, None, k]`，`tCrB[None, None, k]`，`acc`。 [ampere_helpers.py 第 81 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L81)

<a id="args-f80528f3d9d0ef"></a> `gemm_rs`：`tiled_mma`，`acc`，`tCrA[None, None, k]`，`tCrB[None, None, k]`，`acc`。 [ampere_helpers.py 第 101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L101)

<a id="args-0546f8154596b1"></a> `gemm_sm100`：`mma_atom`，`acc`，`frag_A[None, None, k_blk, stage]`，`frag_B[None, None, k_blk, stage_B]`，`acc`。 [mma.py 第 35 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L35)

<a id="args-f7b604108b5ede"></a> `gemm_w_idx`：`mma_atom`，`acc`，`rA[None, None, k]`，`rB[None, None, k]`，`acc`。 [blackwell_helpers.py 第 58 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/blackwell_helpers.py#L58)

<a id="args-705af2fd1eeedb"></a> `kernel`：`tiled_mma`，`tCtAcc`，`tCrA[k_block_coord]`，`tCrB[k_block_coord]`，`tCtAcc`。 [dense_gemm_2.py 第 270 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L270)

<a id="args-3c1ef08ced8c4a"></a> `sgemm_kernel`：`tiled_mma`，`tCrC`，`tCrA[None, None, mma_k_idx]`，`tCrB[None, None, mma_k_idx]`，`tCrC`。 [mma_atom.py 第 96 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L96)

[返回cute.gemm 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
