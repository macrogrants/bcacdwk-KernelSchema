# BLACKWELL · 内核配置如何取值（1）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-42e7bde134a4a"></a> `moe_w4a16_kernel`。batch 维 `_LARGE_BATCH_TILE_CONFIGS` 取 `((64, 256, 256), (64, 128, 128), (128, 64, 128))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L105)

<a id="rule-77fa98c3a23ad"></a> `moe_w4a16_kernel`。batch 维 `_SMALL_BATCH_TILE_CONFIGS` 取 `((128, 128, 256), (64, 128, 128), (128, 64, 128))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L100)

<a id="rule-1c36ddbf3d986"></a> `moe_micro_kernel`。tile 配置 `_COMPACT_STATIC_TILE_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L131)

<a id="rule-a27daeb77a55d"></a> `moe_static_kernel`。tile 配置 `_COMPACT_STATIC_TILE_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L129)

<a id="rule-eadc78f3c87a9"></a> `moe_dynamic_kernel`。tile 配置 `_FC2_TILE_RECIP_GS_NUM` 取 `6.0 * 448.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L105)

<a id="rule-083f23d8fc6ac"></a> `moe_direct_micro_kernel`。tile 配置 `_FC2_TILE_RECIP_GS_NUM` 取 `6.0 * _FP8_E4M3_MAX`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L57)

<a id="rule-9361e9466e5c0"></a> `moe_dispatch`。tile 配置 `_LEVEL_TILE_M` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L46)

<a id="rule-919c3a45a991f"></a> `moe_dispatch`。tile 配置 `_LEVEL_TILE_N` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L47)

<a id="rule-50bc3fcf3a09c"></a> `moe_direct_micro_kernel`。warp 数 `_NUM_WARPS` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L58)

<a id="rule-2107c73446ad3"></a> `moe_dynamic_kernel`。warp 配置 `_PRODUCER_PAIRS_PER_WARP` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L104)

<a id="rule-712f7d402126e"></a> `moe_direct_micro_kernel`。块配置 `_BLOCK_DIM` 取 `_NUM_WARPS * 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L59)

<a id="rule-eace86627a827"></a> `moe_direct_micro_kernel`。块配置 `_BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L55)

<a id="rule-f81446bf8b993"></a> `moe_w4a16_route_pack`。块配置 `_COUNT_BLOCK_T` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_route_pack.py#L10)

<a id="rule-a1902a865eb1b"></a> `moe_dispatch`。块配置 `_NVFP4_BLOCK_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dispatch.py#L45)

<a id="rule-89e0ae2678379"></a> `moe_w4a16_route_pack`。块配置 `_SORT_BLOCK_T` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_route_pack.py#L11)

<a id="rule-64e64ee4976d7"></a> `moe_w4a16_prepare`。尺寸 `_PACKED_TILE_N_SIZE` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L21)

<a id="rule-e2199bb9748cf"></a> `moe_w4a16_prepare`。尺寸 `_PACKED_TILE_SIZE` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_prepare.py#L20)

<a id="rule-b3733c8dc9c41"></a> `moe_w4a16_kernel`。流水级数 `_STAGES` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L76)

<a id="rule-0ce24414aaf78"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__`。tile 配置 `b_packed_tma_tile` 取 `(self.tile_shape_mnk[2] // _PACK_TILE_K, 2 * self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L367)

<a id="rule-889cb0315b815"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__`。tile 配置 `b_sf_tma_tile` 取 `(self.tile_shape_mnk[2] // self.GROUP_SIZE, self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L381)

<a id="rule-fc08ae4d7dae2"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。cluster 配置 `self.cluster_shape_mnk` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L181)

<a id="rule-a4947bda881f3"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。tile 配置 `self.epi_tile_override` 取 `tuple(epi_tile_override) if epi_tile_override is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L192)

<a id="rule-b4561e5e03c05"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。tile 配置 `self.tiled_mma` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L195)

<a id="rule-ca08298b3e301"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。warp 数 `self.num_dma_warps` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L224)

<a id="rule-8231a2aa4e00e"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。warp 数 `self.num_mma_warps` 取 `self.atom_layout[0] * self.atom_layout[1] * self.atom_layout[2]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L221)

<a id="rule-fbc9e710b8ce0"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。坐标布局 `self.a_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L235)

<a id="rule-93ad725c05807"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。坐标布局 `self.b_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L236)

<a id="rule-741409dab10f9"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。坐标布局 `self.epi_smem_layout_staged` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L237)

<a id="rule-db4343e525762"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。寄存器项 `self.load_register_requirement` 取 `40`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L244)

<a id="rule-c16178883f3f6"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。寄存器项 `self.mma_register_requirement` 取 `232`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L245)

<a id="rule-5a9024dfb9a9e"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。线程数 `self.num_threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L225)

<a id="rule-72b237c95c72e"></a> `BlackwellDenseGemmBf16Fp4Kernel.__init__`。线程数 `self.threads_per_cta` 取 `(self.num_mma_warps + self.num_dma_warps) * self.num_threads_per_warp`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L226)

<a id="rule-977f8c8c50dad"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1222)

<a id="rule-0bc5d39685af5"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。scale factor 配置 `b_sf_bytes_per_stage` 取 `tile_shape_mnk[2] // group_size * tile_shape_mnk[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1118)

<a id="rule-fd1e1c39d010f"></a> `BlackwellDenseGemmBf16Fp4Kernel._compute_stages`。块配置 `packed_blocks_per_tile` 取 `tile_shape_mnk[2] // _PACK_TILE_K * (tile_shape_mnk[1] // _PACK_TILE_N)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1112)

<a id="rule-8693bc1ab7760"></a> `BlackwellDenseGemmBf16Fp4Kernel._dequant_b_to_register`。tile 配置 `base_n_in_tile` 取 `n_warp_idx * Int32(8) + tc_col`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1342)

<a id="rule-4a8ed3cb13440"></a> `BlackwellDenseGemmBf16Fp4Kernel._dequant_b_to_register`。warp 配置 `n_warp_idx` 取 `warp // Int32(self.atom_layout[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1340)

<a id="rule-32801cec95767"></a> `BlackwellDenseGemmBf16Fp4Kernel._dequant_b_to_register`。warp 配置 `warp` 取 `tidx // Int32(32)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1334)

<a id="rule-c2edaa1bfba70"></a> `BlackwellDenseGemmBf16Fp4Kernel._setup_attributes`。MMA 组织 `self.mma_inst_mnk` 取 `(16, 8, 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L248)

<a id="rule-1ad54c89031a7"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。几何形状 `b_packed_tile_shape` 取 `(self.tile_shape_mnk[2] // _PACK_TILE_K, 2 * self.tile_shape_mnk[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L563)

<a id="rule-b8b11e2fd2ceb"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaMPerEpiM` 取 `epi_tile_m // mma_tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L956)

<a id="rule-5c04344815b3b"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。MMA 组织 `MmaNPerEpiN` 取 `epi_tile_n // mma_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L957)

<a id="rule-5d0725677b1bc"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_m` 取 `self.tile_shape_mnk[0] // cute.size(tRS_rAcc, mode=[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L954)

<a id="rule-125de853279c1"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。tile 配置 `mma_tile_n` 取 `self.tile_shape_mnk[1] // cute.size(tRS_rAcc, mode=[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L955)

<a id="rule-a269392c0a687"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `k_block_next` 取 `0 if k_block_idx + 1 == num_k_blocks else k_block_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L733)

<a id="rule-8e877460148ed"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps`。块配置 `k_block_next` 取 `0 if k_block_idx + 1 == num_k_blocks else k_block_idx + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L833)

<a id="rule-dd988ddc90696"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps；epi_m_global_start < m_actual`。MMA 组织 `mma_m` 取 `epi_m * MmaMPerEpiM + mma_m_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L988)

<a id="rule-29906910b041e"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`。分支 `warp_idx < self.num_mma_warps；epi_m_global_start < m_actual`。MMA 组织 `mma_n` 取 `epi_n * MmaNPerEpiN + mma_n_in_epi`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L987)

<a id="rule-d113f9647818f"></a> `BlackwellDenseGemmBf16Fp4Kernel.wrapper`。tile 配置 `k_tiles` 取 `k // _PACK_TILE_K`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1435)

<a id="rule-62c2939c0c05c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。几何形状 `new_shape` 取 `((tma_tensor_sfb.shape[0][0], ((2, 2), y)), tma_tensor_sfb.shape[1], tma_tensor_sfb.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L894)

<a id="rule-afc4c6437094f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__`。分支 `cutlass.const_expr(self.cta_tile_shape_mnk[1] == 192)`。步幅 `new_stride` 取 `((tma_tensor_sfb.stride[0][0], ((x, x), x_times_3)), tma_tensor_sfb.stride[1], tma_tensor_sfb.stride[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L901)

<a id="rule-ea9a226ed6125"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L454)

<a id="rule-773686e864d14"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L462)

<a id="rule-e0d40d5bc3eac"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.ldgsts_a_warp_id` 取 `(4, 5, 6, 7)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L463)

<a id="rule-caced54fe020e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L469)

<a id="rule-76c4d9618462e"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.sched_warp_id` 取 `10`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L471)

<a id="rule-659a7cb4f83af"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.sync_transform_warp_id` 取 `11`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L472)

<a id="rule-43e6c60e37769"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。warp 配置 `self.tma_b_warp_id` 取 `9`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L470)

<a id="rule-3e72068e1ffef"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L473)

<a id="rule-92b7c9dc057fb"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__init__`。线程数 `self.threads_wo_sched` 取 `self.threads_per_warp * self.warps_wo_sched`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L504)

<a id="rule-692fd321c73be"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3213)

<a id="rule-de17b0d3a45bc"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`。tile 配置 `num_tile_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3120)

<a id="rule-8cafad51fca6a"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(num_smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3172)

<a id="rule-71c6198482e54"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `1 if mma_tiler_mnk[1] == 256 else 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3114)

<a id="rule-9b86741345558"></a> `BlockScaledContiguousGatherGroupedGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3117)

<a id="rule-bc1173ffe272e"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L578)

<a id="rule-5878aebccb8fb"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.epi_tile_cnt` 取 `(self.cta_tile_shape_mnk_c[0] // self.epi_tile[0], self.cta_tile_shape_mnk_c[1] // self.epi_tile[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L644)

<a id="rule-034c0dfe0fac8"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.epi_tile_n_required` 取 `self.out_n_factor * cute.size(self.epi_tile[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L720)

<a id="rule-d890c167f72f3"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.epi_tile` 取 `(128, 64)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L643)

<a id="rule-679046488ddf0"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler_c` 取 `(self.mma_inst_shape_mn[0], self.mma_inst_shape_mn[1] // self.out_n_factor, mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L597)

<a id="rule-8327a0d18bbe5"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler_sfa` 取 `(self.mma_inst_shape_mn[0], self.mma_inst_shape_mn[1], mma_inst_shape_k * mma_inst_tile_k // 16)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L585)

<a id="rule-39793b7af3c71"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler_sfb` 取 `(self.mma_inst_shape_mn_sfb[0], self.mma_inst_shape_mn_sfb[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L591)

<a id="rule-3d5db50c080f8"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L579)

<a id="rule-de84085d500bd"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk_c` 取 `(self.mma_tiler_c[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler_c[1], self.mma_tiler_c[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L621)

<a id="rule-cbd314c9b6a30"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk_sfa` 取 `(self.mma_tiler_sfa[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler_sfa[1], self.mma_tiler_sfa[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L609)

<a id="rule-c5212f23f5b3b"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk_sfb` 取 `(self.mma_tiler_sfb[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler_sfb[1], self.mma_tiler_sfb[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L615)

<a id="rule-6bfe4f3719073"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L603)

<a id="rule-bf06561c60a74"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn_sfb` 取 `(self.mma_inst_shape_mn[0] // (2 if self.use_2cta_instrs else 1), cute.round_up(self.mma_inst_shape_mn[1], 128))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L550)

<a id="rule-e8ddae7ca746c"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。几何形状 `self.mma_inst_shape_mn` 取 `(self.mma_tiler[0], self.mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L545)

<a id="rule-7eca1e6eaf7b7"></a> `BlockScaledContiguousGatherGroupedGemmKernel._setup_attributes`。数量 `self.num_accumulator_tmem_cols` 取 `self.cta_tile_shape_mnk[1] * self.num_acc_stage if not self.overlapping_accum else self.cta_tile_shape_mnk[1] * 2 - self.num_sf_tmem_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L714)

<a id="rule-d85bfadc05bda"></a> `BlockScaledContiguousGatherGroupedGemmKernel.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3457)

<a id="rule-bc9ba44fc84f1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1190)

<a id="rule-c152dc96c007d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * self.threads_per_warp * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1266)

<a id="rule-b1e8adf9ab923"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `cutlass.const_expr(self.overlapping_accum)`。数量 `num_acc_stage_overlapped` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1443)

<a id="rule-937c9bafda1bd"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_info[0] // cute.size(tiled_mma.thr_id.shape), tile_info[1], tile_info[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2508)

<a id="rule-90b9c4b2d3e30"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]`。tile 配置 `num_prev_subtiles` 取 `num_prev_subtiles + 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2849)

<a id="rule-3c94e8bba120d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]`。tile 配置 `tiled_copy_r2s` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2431)

<a id="rule-ff3bf26417fec"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.gated)`。tile 配置 `real_subtile_idx` 取 `subtile_idx // 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2580)

<a id="rule-f13ff011ae185"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.generate_sfc)`。tile 配置 `sfc_subtile_idx_mn` 取 `(tile_info[0] * self.epi_tile_cnt[0], tile_info[1] * self.epi_tile_cnt[1] + real_subtile_idx)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2722)

<a id="rule-595c5f083b4c4"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.generate_sfc)；非（cutlass.const_expr(self.vectorized_f32)）`。缩放项 `acc_scale` 取 `norm_const * cute.arch.rcp_approx(tCrSFC_qpvscale_up[vi])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2827)

<a id="rule-aeacdd4f87b81"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.generate_sfc)；非（cutlass.const_expr(self.vectorized_f32)）`。缩放项 `tCrSFC_pvscale[vi]` 取 `abs_acc_frg[None, vi].reduce(cute.ReductionOp.MAX, cutlass.Float32(0.0), 0) * self.get_dtype_rcp_limits(self.c_dtype) * norm_const`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2777)

<a id="rule-1e50de5735956"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.overlapping_accum)`。tile 配置 `reverse_subtile` 取 `cutlass.Boolean(True) if acc_stage_index == 0 else cutlass.Boolean(False)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2539)

<a id="rule-63e3d2ec1e82a"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.epilog_warp_id[-1]；cutlass.const_expr(self.overlapping_accum)；reverse_subtile`。tile 配置 `real_subtile_idx` 取 `self.cta_tile_shape_mnk[1] // self.epi_tile_n_required - 1 - real_subtile_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2585)

<a id="rule-283fd1934da37"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.ldgsts_a_warp_id[-1] and warp_idx >= self.ldgsts_a_warp_id[0]`。scale factor 配置 `sfa_predicate_tensor[0]` 取 `cutlass.Boolean(1) if tile_info[0] * self.cta_tile_shape_mnk[0] + token_ml_tile_offset < tile_info[4] else cutlass.Boolean(0)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1715)

<a id="rule-1458e4e0378d8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.ldgsts_a_warp_id[-1] and warp_idx >= self.ldgsts_a_warp_id[0]`。scale factor 配置 `sfa_token_offset_tensor[0]` 取 `gToken_ml_tile[token_ml_tile_offset] // self.topk`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1712)

<a id="rule-250a8a200668a"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.ldgsts_a_warp_id[-1] and warp_idx >= self.ldgsts_a_warp_id[0]`。tile 配置 `token_ml_tile_offset` 取 `8 * (tidx_in_warpgroup // 32) + 32 * (tidx_in_warpgroup % 32 // 8) + tidx_in_warpgroup % 8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1707)

<a id="rule-589a1dc9f8d25"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.ldgsts_a_warp_id[-1] and warp_idx >= self.ldgsts_a_warp_id[0]`。tile 配置 `token_ml_tile_offset` 取 `tidx_in_warpgroup // 8 + i * 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1690)

<a id="rule-5e33228d855be"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx <= self.ldgsts_a_warp_id[-1] and warp_idx >= self.ldgsts_a_warp_id[0]`。参与组或分组 `tidx_in_warpgroup` 取 `tidx % 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1617)

<a id="rule-2d4619127fef8"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(tile_info[0] // cute.size(tiled_mma.thr_id.shape), tile_info[1], tile_info[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2202)

<a id="rule-00fd1bd166d9d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `kblock_coord` 取 `(None, None, kblock_idx, b_consumer_state.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2303)

[返回BLACKWELL 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-2797aa103)
