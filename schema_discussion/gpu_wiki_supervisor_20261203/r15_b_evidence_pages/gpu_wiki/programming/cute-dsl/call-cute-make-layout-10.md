# cute.make_layout · 调用时的参数与作用域（10）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-cab3dce1333c19"></a> `LinearAttentionChunkwise.tma_partition_for_mma_operand`：`1`。 [linear_attn_sm100.py 第 2028 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L2028)

<a id="args-3f5c5626ec3b52"></a> `LinearAttentionChunkwiseDecay.__call__`：`(D, D, (H, B))`，`stride=(D, 1, (D * D, D * D * H))`。 [lightning_attn_sm100.py 第 414 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L414)

<a id="args-cd2e7308e86fde"></a> `LinearAttentionChunkwiseDecay.__call__`：`(D, S, (H, B))`，`stride=(1, D * H, (D, D * H * S))`。 [lightning_attn_sm100.py 第 395 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L395)

<a id="args-49f477af1b75d1"></a> `LinearAttentionChunkwiseDecay.__call__`：`(D, S, H)`，`stride=(1, D * H, D)`。 [lightning_attn_sm100.py 第 384 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L384)

<a id="args-0fb1bfee743a23"></a> `LinearAttentionChunkwiseDecay.__call__`：`(S, D, (H, B))`，`stride=(D * H, 1, (D, D * H * S))`。 [lightning_attn_sm100.py 第 387 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L387)

<a id="args-246b54c3f254fd"></a> `LinearAttentionChunkwiseDecay.__call__`：`(S, D, H)`，`stride=(D * H, 1, D)`。 [lightning_attn_sm100.py 第 382 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L382)

<a id="args-c2246556efcaea"></a> `LinearAttentionChunkwiseDecay.__call__`：`self.cluster_shape_mnk`。 [lightning_attn_sm100.py 第 511 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L511)

<a id="args-90502926ecbba5"></a> `LinearAttentionChunkwiseDecay.epilog_gmem_copy_and_partition`：`1`。 [lightning_attn_sm100.py 第 2247 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2247)

<a id="args-2f41abed8b2f10"></a> `LinearAttentionChunkwiseDecay.kernel`：`(2,)`。 [lightning_attn_sm100.py 第 1222 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1222)

<a id="args-1ce1db3c0fc84f"></a> `LinearAttentionChunkwiseDecay.kernel`：`(D, C)`，`stride=(1, o_stride_c)`。 [lightning_attn_sm100.py 第 2094 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2094)

<a id="args-08770694366844"></a> `LinearAttentionChunkwiseDecay.kernel`：`(async_copy_elems, 1)`。 [lightning_attn_sm100.py 第 2012 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2012)

<a id="args-4eb589db38a767"></a> `LinearAttentionChunkwiseDecay.kernel`：`H`。 [lightning_attn_sm100.py 第 1054 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1054)

<a id="args-62596ae56df364"></a> `LinearAttentionChunkwiseDecay.kernel`：`_D`。 [lightning_attn_sm100.py 第 1669 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1669)

<a id="args-1926080810617f"></a> `LinearAttentionChunkwiseDecay.kernel`：`_VEC`。 [lightning_attn_sm100.py 第 1738 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1738)

<a id="args-ea71e22079d65b"></a> `LinearAttentionChunkwiseDecay.kernel`：`k_sml_half.outer.shape`，`stride=(*k_sml_half.outer.stride[:-1], k_sml_half.outer.stride[-1] * 2)`。 [lightning_attn_sm100.py 第 1181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1181)

<a id="args-41ed0ff9bac885"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.chunk_size`。 [lightning_attn_sm100.py 第 958 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L958)

<a id="args-afa4b3a6eaeb53"></a> `LinearAttentionChunkwiseDecay.tma_partition_for_mma_operand`：`1`。 [lightning_attn_sm100.py 第 2790 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2790)

<a id="args-7462a7a050ebab"></a> `LoaderRole.partition_k`：`1`。 [loader_tma.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L94)

<a id="args-193edabc392024"></a> `LoaderRole.partition_q`：`1`。 [loader_tma.py 第 72 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L72)

<a id="args-9a78b2eb9e3710"></a> `LoaderRole.partition_v`：`1`。 [loader_tma.py 第 116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L116)

<a id="args-d43bd8b343492e"></a> `LoaderRole.run`：`1`。 [loader_tma.py 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L227)

<a id="args-5dec425720d86b"></a> `MLAComputeRole.exchange_p_cor_metadata`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.mma_s_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_compute.py 第 138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L138)

<a id="args-7519d01b12b4ea"></a> `MLAComputeRole.softmax`：`((sP.shape[0][0], sP.shape[1]), (sP.shape[0][1], sP.shape[2], sP.shape[3]))`，`stride=((sP.stride[0][0], sP.stride[1]), (sP.stride[0][1], sP.stride[2], sP.stride[3]))`。 [mla_compute.py 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L386)

<a id="args-d0bf827e2ca8b9"></a> `MLAComputeRole.softmax`：`(1, tTR_tS_red.shape[1], tTR_tS_red.shape[2])`。 [mla_compute.py 第 285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L285)

<a id="args-495ca2842b9362"></a> `MLACorrectionRole._tmem_load_partition`：`common_params.L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_correction.py 第 137 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L137)

<a id="args-b838e9ab2e7e12"></a> `MLACorrectionRole.get_correction_factor`：`(tAcc.shape[0], (4, tAcc.shape[1][1]), self.p_cor_stage)`，`stride=(tAcc.stride[0], (1, tAcc.stride[1][1]), 4)`。 [mla_correction.py 第 239 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L239)

<a id="args-61d1407b3dae08"></a> `MLAFP8LoaderKRole._read_page_indices`：`page_per_tile`。 [mla_loader_fp8.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L196)

<a id="args-45b2cf7ec46103"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`1`。 [mla_loader_fp8.py 第 124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L124)

<a id="args-0285ad3eb3ac2e"></a> `MLAFP8LoaderVRole._load_v_one_tile`：`page_per_tile`。 [mla_loader_fp8.py 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L387)

<a id="args-a31a86ab356d2b"></a> `MLAFP8LoaderVRole._setup_tma_partitions`：`1`。 [mla_loader_fp8.py 第 366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L366)

<a id="args-f71bbf2262760b"></a> `MLALoaderRole._read_qk_page_indices`：`page_per_tile`。 [mla_loader.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L99)

<a id="args-7cd5396a0caedb"></a> `MLALoaderRole._read_v_page_indices`：`page_per_tile`。 [mla_loader.py 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L180)

<a id="args-ce77fc49208434"></a> `MLALoaderRole._setup_tma_partitions`：`1`。 [mla_loader.py 第 287 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L287)

<a id="args-56b3c043ee1276"></a> `MLAMmaFP8Role.run`：`L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_mma_fp8.py 第 277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L277)

<a id="args-c673340c5f3ea9"></a> `MLAMmaRole.run`：`L // self.mma_pv_tiler[1]`，`stride=self.mma_pv_tiler[1] // self.warps_in_n`。 [mla_mma.py 第 301 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L301)

<a id="args-c9cc7bc0842ef1"></a> `MLAStaticTileScheduler.__init__`：`(params.cluster_shape_mnk[0], params.problem_shape_s, params.problem_shape_b, params.split_kv)`，`loc=loc`，`ip=ip`。 [mla_helpers.py 第 190 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L190)

<a id="args-4c604792c1085c"></a> `MaskedSchedulerParams.__init__`：`cute.ceil_div(self.problem_shape_ntile_mnl, cluster_shape_mnk[:2], loc=loc, ip=ip)`，`loc=loc`，`ip=ip`。 [grouped_gemm_masked_blackwell.py 第 134 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L134)

<a id="args-4f0ab8c59ebc51"></a> `MatrixInverse64x64._jit_call`：`(self.MATRIX_SIZE, self.MATRIX_SIZE)`，`stride=(self.MATRIX_SIZE, 1)`。 [inv.py 第 669 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L669)

<a id="args-7c845a719a5308"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`((dst_shape[0], 1), dst_shape[1], dst_shape[2])`，`stride=((dst_stride[0], 0), dst_stride[1], dst_stride[2])`。 [inv.py 第 315 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L315)

<a id="args-07160b2ea9e696"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`((src_shape[0], 1), src_shape[1], src_shape[2])`，`stride=((src_stride[0], 0), src_stride[1], src_stride[2])`。 [inv.py 第 309 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L309)

<a id="args-ddb1a7cfa0cab5"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`(2, 1)`，`stride=(0, 0)`。 [inv.py 第 256 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L256)

<a id="args-e4813fda82fcbb"></a> `MatrixInverse64x64.convert_layout_c_to_a`：`(cute.flatten((divided.shape[0], divided.shape[2][0])), divided.shape[1], divided.shape[2][1])`。 [inv.py 第 92 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L92)

<a id="args-098f917b83096c"></a> `MatrixInverse64x64.load_row_mat8x8`：`8`。 [inv.py 第 180 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L180)

<a id="args-53f3d1c6b592b3"></a> `MoEDirectMicroKernel.__call__`：`Int32(cfg.weight_E)`。 [moe_direct_micro_kernel.py 第 2478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2478)

<a id="args-d1c6b2b2c37bca"></a> `MoEDirectMicroKernel.__call__`：`Int32(m_val * cfg.inter_u32)`。 [moe_direct_micro_kernel.py 第 2484 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2484)

<a id="args-ca355620a1045d"></a> `MoEDirectMicroKernel.__call__`：`Int32(m_val * cfg.k_dim)`。 [moe_direct_micro_kernel.py 第 2469 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2469)

<a id="args-dda16a5d40e4b2"></a> `MoEDirectMicroKernel.__call__`：`Int32(m_val * cfg.num_topk)`。 [moe_direct_micro_kernel.py 第 2495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2495)

<a id="args-22c9a9002791e0"></a> `MoEDirectMicroKernel.__call__`：`Int64(cfg.weight_E * cfg.k_dim * cfg.n_half)`。 [moe_direct_micro_kernel.py 第 2487 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2487)

<a id="args-bf0d649693cfab"></a> `MoEDirectMicroKernel.__call__`：`Int64(cfg.weight_E * cfg.two_n * cfg.k_half)`。 [moe_direct_micro_kernel.py 第 2472 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2472)

<a id="args-3db3bdb217fb17"></a> `MoEDirectMicroKernel.__call__`：`Int64(cfg.weight_E * cfg.w1_sf_rows * cfg.w1_sf_cols)`。 [moe_direct_micro_kernel.py 第 2476 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2476)

<a id="args-a56583dbf48bcd"></a> `MoEDirectMicroKernel.__call__`：`Int64(cfg.weight_E * cfg.w2_sf_rows * cfg.w2_sf_cols)`。 [moe_direct_micro_kernel.py 第 2491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2491)

<a id="args-27c40b41da0188"></a> `MoEDirectMicroKernel.__call__`：`barrier_slots`。 [moe_direct_micro_kernel.py 第 2505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2505)

<a id="args-14ac1a0f2833a7"></a> `MoEDirectMicroKernel.kernel`：`2 * cfg.smem_xh_size`。 [moe_direct_micro_kernel.py 第 1311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1311)

<a id="args-3ecf019da6f81b"></a> `MoEDirectMicroKernel.kernel`：`_NUM_WARPS`。 [moe_direct_micro_kernel.py 第 1320 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1320)

<a id="args-50b79f0347599a"></a> `MoEDirectMicroKernel.kernel`：`cfg.i_chunk`。 [moe_direct_micro_kernel.py 第 1317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1317)

<a id="args-6283796f7c5748"></a> `MoEDirectMicroKernel.kernel`：`cfg.smem_xh_size`。 [moe_direct_micro_kernel.py 第 1315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1315)

<a id="args-c7343faa6c311d"></a> `MoEDynamicKernel._setup_attributes`：`(2, 2, 1)`。 [moe_dynamic_kernel.py 第 341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L341)

<a id="args-d7adb08c38b26f"></a> `MoEDynamicKernel._setup_attributes`：`self.cluster_shape_mnk`。 [moe_dynamic_kernel.py 第 353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L353)

<a id="args-12482ee4237768"></a> `MoEDynamicKernel.kernel`：`(1, *cta_layout_mnk.shape)`。 [moe_dynamic_kernel.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L872)

<a id="args-3d8fe40674cf2f"></a> `MoEDynamicKernel.kernel`：`cute.slice_(cta_layout_mnk, (0, None, 0)).shape`。 [moe_dynamic_kernel.py 第 1533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1533)

<a id="args-f34e78c4b15832"></a> `MoEDynamicKernel.kernel`：`cute.slice_(cta_layout_mnk, (None, 0, 0)).shape`。 [moe_dynamic_kernel.py 第 1535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1535)

<a id="args-48718d918443e6"></a> `MoEDynamicKernel.kernel`：`rD_shape[:3]`。 [moe_dynamic_kernel.py 第 1862 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1862)

<a id="args-bf858829f4b197"></a> `MoEMicroKernel._setup_attributes`：`(2, 2, 1)`。 [moe_micro_kernel.py 第 526 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L526)

<a id="args-1b3206463a02b3"></a> `MoEMicroKernel._setup_attributes`：`self.cluster_shape_mnk`。 [moe_micro_kernel.py 第 538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L538)

<a id="args-647b9e41b0703d"></a> `MoEMicroKernel.kernel`：`(1, *cta_layout_mnk.shape)`。 [moe_micro_kernel.py 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L932)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
