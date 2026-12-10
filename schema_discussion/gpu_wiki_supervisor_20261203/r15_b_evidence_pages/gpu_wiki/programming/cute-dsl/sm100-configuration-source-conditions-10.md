# SM100 · 内核配置如何取值（10）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-4a27b09236464"></a> `dQdQvGemmKernel.__init__`。流水级数 `self.num_stages_clc` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L117)

<a id="rule-325ac766193bc"></a> `dQdQvGemmKernel.__init__`。流水级数 `self.num_stages_dS` 取 `2`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L114)

<a id="rule-15ada242e8154"></a> `dQdQvGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, self.sched_warp_id, *self.epilogue_warp_ids, *self.kv_load_warp_ids))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L87)

<a id="rule-5e49a5b2625e2"></a> `dQdQvGemmKernel.kernel`。tile 配置 `mma_v_tile_coord_v` 取 `bidx % cute.size(tiled_mma_v.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L484)

<a id="rule-1f710c41ad5b9"></a> `dQdQvGemmKernel.kernel`。线程数 `num_clc_consumer_threads` 取 `32 * (1 + cute.size(self.cluster_shape_mn) * (1 + len(self.epilogue_warp_ids) + len(self.kv_load_warp_ids) + 1))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L504)

<a id="rule-102ecd835f281"></a> `dQdQvGemmKernel.kernel`。分支 `const_expr(self.compute_dQ)`。tile 配置 `mma_k_tile_coord_v` 取 `bidx % cute.size(tiled_mma_k.thr_id.shape)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L486)

<a id="rule-40fead795e631"></a> `dQdQvGemmKernel.kernel`。分支 `warp_idx >= self.epilogue_warp_ids[0] and warp_idx <= self.epilogue_warp_ids[-1]`。计数 `epi_subtile_counter_v` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1071)

<a id="rule-adea14e5a1553"></a> `dQdQvGemmKernel.kernel`。分支 `warp_idx >= self.epilogue_warp_ids[0] and warp_idx <= self.epilogue_warp_ids[-1]；const_expr(self.compute_dQ)`。计数 `epi_subtile_counter_k` 取 `0`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1082)

<a id="rule-c5fe110bab92b"></a> `dQdQvGemmKernel.kernel`。分支 `warp_idx >= self.kv_load_warp_ids[0] and warp_idx <= self.kv_load_warp_ids[-1]`。warp 配置 `kv_warp_idx` 取 `warp_idx % len(self.kv_load_warp_ids)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L774)

<a id="rule-4b2ef27cf1d3b"></a> `make_smem_desc_base`。分支 `major is Major.MN`。步幅 `(stride_01, stride_11)` 取 `(canonical_layout.stride[0][1], canonical_layout.stride[1][1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L245)

<a id="rule-7ff981dd7852e"></a> `make_smem_desc_base`。分支 `major is Major.MN`。步幅 `(stride_01, stride_11)` 取 `(canonical_layout.stride[0][1], canonical_layout.stride[1][1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L245)

<a id="rule-9e65566bb7a23"></a> `make_smem_desc_base`。分支 `major is Major.MN；layout_type is LayoutType.SWIZZLE_NONE`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_01, stride_11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L247)

<a id="rule-e31427e968986"></a> `make_smem_desc_base`。分支 `major is Major.MN；layout_type is LayoutType.SWIZZLE_NONE`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_01, stride_11)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L247)

<a id="rule-7c0cf0a8b7ccc"></a> `make_smem_desc_base`。分支 `major is Major.MN；非（layout_type is LayoutType.SWIZZLE_NONE）`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_11, stride_01)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L249)

<a id="rule-f8fcd94caa6fb"></a> `make_smem_desc_base`。分支 `major is Major.MN；非（layout_type is LayoutType.SWIZZLE_NONE）`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_11, stride_01)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L249)

<a id="rule-c827bbebfc1c1"></a> `make_smem_desc_base`。分支 `非（major is Major.MN）`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_01, stride_10)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mma_sm100_desc.py#L265)

<a id="rule-825729a63af17"></a> `make_smem_desc_base`。分支 `非（major is Major.MN）`。步幅 `(stride_byte_offset, leading_byte_offset)` 取 `(stride_01, stride_10)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/mma_sm100_desc.py#L265)

<a id="rule-f8d6b4437d530"></a> `make_smem_layout_atom_tma_gather_a`。几何形状 `a_smem_shape_mn_k` 取 `(cute.size(a_smem_shape[0][0], loc=loc, ip=ip) * a_smem_shape[1], cute.size(a_smem_shape[0][1], loc=loc, ip=ip) * a_smem_shape[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L80)

<a id="rule-496dc9df0d2f8"></a> `make_smem_layout_cpasync_a`。几何形状 `a_smem_shape_mn_k` 取 `(cute.size(a_smem_shape[0][0], loc=loc, ip=ip) * a_smem_shape[1], cute.size(a_smem_shape[0][1], loc=loc, ip=ip) * a_smem_shape[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L39)

<a id="rule-e64dd2d0d917e"></a> `make_smem_layout_tma_gather_a`。几何形状 `a_smem_shape_mn_k` 取 `(cute.size(a_smem_shape[0][0], loc=loc, ip=ip) * a_smem_shape[1], cute.size(a_smem_shape[0][1], loc=loc, ip=ip) * a_smem_shape[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sm100_utils.py#L136)

<a id="rule-a1ee2a726711c"></a> `test_dense_blockscaled_gemm_prefetch_sm110a_compile`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L66)

<a id="rule-b511749ac0f70"></a> `test_dense_blockscaled_gemm_prefetch_sm110a_compile`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L65)

<a id="rule-7499a2c0383ee"></a> `test_dense_gemm_prefetch_L0`。tile 配置 `mma_tiler_mn` 取 `(64, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L188)

<a id="rule-f90b23e914fcc"></a> `test_dense_gemm_prefetch_L0`。tile 配置 `mma_tiler_mn` 取 `(64, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L187)

<a id="rule-4efea65c3b33c"></a> `test_dense_gemm_prefetch_L0`。tile 配置 `mma_tiler_mn` 取 `(64, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L188)

<a id="rule-989a5c3bc72d6"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L363)

<a id="rule-3e8dd6006005e"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L309)

<a id="rule-82ab1b8e08cbd"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L309)

<a id="rule-3bd4c615e03ea"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L315)

<a id="rule-ccaacd7ede382"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L362)

<a id="rule-60f0d7305a206"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L308)

<a id="rule-0d6ab046af69c"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L308)

<a id="rule-85b0f49a1efbe"></a> `test_invalid_dtypes_and_scale_factor_vec_size`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L314)

<a id="rule-33b35ead3e3fe"></a> `test_invalid_layouts`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L400)

<a id="rule-a40ebf08659c9"></a> `test_invalid_layouts`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L346)

<a id="rule-0632e5458a494"></a> `test_invalid_layouts`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L346)

<a id="rule-f2091a793a187"></a> `test_invalid_layouts`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L352)

<a id="rule-b46d9cc681098"></a> `test_invalid_layouts`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L399)

<a id="rule-cbda2efe95a6d"></a> `test_invalid_layouts`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L345)

<a id="rule-deb3c867fb39c"></a> `test_invalid_layouts`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L345)

<a id="rule-f936a2450318d"></a> `test_invalid_layouts`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L351)

<a id="rule-527627d24ea1b"></a> `test_invalid_tensor_alignment`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L492)

<a id="rule-642a0a859549f"></a> `test_invalid_tensor_alignment`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L438)

<a id="rule-a9f6da5b681b6"></a> `test_invalid_tensor_alignment`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L438)

<a id="rule-fca35b954b110"></a> `test_invalid_tensor_alignment`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L444)

<a id="rule-3ccdbc27283a2"></a> `test_invalid_tensor_alignment`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L491)

<a id="rule-f85bd7aad89f9"></a> `test_invalid_tensor_alignment`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L437)

<a id="rule-10976f888ee6c"></a> `test_invalid_tensor_alignment`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L437)

<a id="rule-a555bab1c47cd"></a> `test_invalid_tensor_alignment`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L443)

<a id="rule-a3644fdc54765"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L307)

<a id="rule-e7af0da07cd24"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L253)

<a id="rule-2981df1ef331e"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L253)

<a id="rule-e1d4018ffd334"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L259)

<a id="rule-ef9d68dd33656"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L239)

<a id="rule-9a816153f3ae2"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L238)

<a id="rule-41d21290310b3"></a> `test_prefetch_dist_configurations`。cluster 配置 `cluster_shape_mn` 取 `(1, 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L239)

<a id="rule-3550dfba8452e"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L306)

<a id="rule-16539d0ac3940"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L252)

<a id="rule-4db9368db91ce"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L252)

<a id="rule-a9cd7f88f477c"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/39b352fa9341cd39e5e0fa90721e6f09c751c8ff/test/examples/CuTeDSL/sm_100a/test_dense_blockscaled_gemm_persistent_prefetch.py#L258)

<a id="rule-ce1f09b5a1a8a"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L238)

<a id="rule-ae01109504a16"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L237)

<a id="rule-6968134562eff"></a> `test_prefetch_dist_configurations`。tile 配置 `mma_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/test/examples/CuTeDSL/sm_100a/test_dense_gemm_persistent_prefetch.py#L238)

[返回SM100 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-d9935fe34)
