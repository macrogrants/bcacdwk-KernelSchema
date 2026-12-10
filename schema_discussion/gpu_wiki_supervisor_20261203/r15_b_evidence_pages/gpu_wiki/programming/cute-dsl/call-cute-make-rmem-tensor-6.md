# cute.make_rmem_tensor · 调用时的参数与作用域（6）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-24d88a2bcfc8a3"></a> `W4A16GemmKernel._run_mma_pipeline`：`(2, 2)`，`Uint32`。 [moe_w4a16_kernel.py 第 1366 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1366)

<a id="args-1443a3e74cdb9e"></a> `W4A16GemmKernel._run_tile_large_m`：`(2, 4)`，`Uint32`。 [moe_w4a16_kernel.py 第 1268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1268)

<a id="args-949d7e6d25b6a9"></a> `W4A16GemmKernel._run_tile_large_m`：`(self.cta_m_blocks, 4)`，`Uint32`。 [moe_w4a16_kernel.py 第 1279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1279)

<a id="args-d7e18f3b440249"></a> `W4A16GemmKernel._run_tile_large_m`：`(self.cta_m_blocks, 4, 2, 4)`，`cutlass.Float32`。 [moe_w4a16_kernel.py 第 1243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1243)

<a id="args-bb6bf5b5957796"></a> `W4A16GemmKernel._run_tile_m8`：`(2, 4)`，`Uint32`。 [moe_w4a16_kernel.py 第 1127 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1127)

<a id="args-6bf7a84be0c1d1"></a> `W4A16GemmKernel._run_tile_m8`：`(2,)`，`Uint32`。 [moe_w4a16_kernel.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1138)

<a id="args-7cfb11c50eb386"></a> `W4A16GemmKernel._run_tile_m8`：`(4, 4)`，`cutlass.Float32`。 [moe_w4a16_kernel.py 第 1102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_w4a16_kernel.py#L1102)

<a id="args-65003c1e322825"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`kk_thr_mma.partition_shape_C((blk_kv, blk_kv))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 904 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L904)

<a id="args-12556bd3691551"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`newv_thr_mma.partition_shape_C((d, blk_kv))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 976 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L976)

<a id="args-5974510cae69be"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o1_thr_mma.partition_shape_B(cute.slice_(tile_shape_o1, (0, None, None)))`，`self.dtype`。 [delta_rule_sm120.py 第 859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L859)

<a id="args-49b9d5904a891e"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`o1_thr_mma.partition_shape_C((d, blk_q))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 942 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L942)

<a id="args-c7a9aff11f31b9"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`qk_thr_mma.partition_shape_C((blk_q, blk_kv))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L932)

<a id="args-002658f37723ea"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`sk_thr_mma.partition_shape_B(cute.slice_(tile_shape_sk, (0, None, None)))`，`self.dtype`。 [delta_rule_sm120.py 第 830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L830)

<a id="args-4f67a678cd4eb1"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`sk_thr_mma.partition_shape_C((d, blk_kv))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 955 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L955)

<a id="args-4802257ea00614"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`kv_thr_mma.partition_shape_C((self.D, self.D))`，`self.acc_dtype`。 [delta_rule_sm120.py 第 1227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1227)

<a id="args-2bb68ec391eb89"></a> `_Kernel.kernel`：`tTR_sDummy.shape`，`Float32`。 [test_ptx_umma_masked.py 第 219 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L219)

<a id="args-8c94757514e756"></a> `_SmemRoundTrip.kernel`：`_SMEM_ELEMS_PER_THREAD`，`Complex64`。 [test_complex.py 第 133 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L133)

<a id="args-52e5194443ce2c"></a> `_make_contiguous._contiguous`：`self.shape`，`self.element_type`，`loc=loc`，`ip=ip`。 [cute_tensor.py 第 49 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor.py#L49)

<a id="args-058e4c8a79da23"></a> `_tail_store_pred`：`pred_shape`，`Boolean`。 [hadamard.py 第 510 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L510)

<a id="args-770b423c860636"></a> `apply_score_mod_bwd_inner`：`vec_size`，`cutlass.Int32`。 [softmax.py 第 631 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L631)

<a id="args-2035ee9b18a457"></a> `apply_score_mod_bwd_inner`：`vec_size`，`qk_acc_dtype`。 [softmax.py 第 629 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L629)

<a id="args-3381ea348368a8"></a> `apply_score_mod_inner`：`vec_size`，`cutlass.Int32`。 [softmax.py 第 503 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L503)

<a id="args-03d8f651f663bf"></a> `apply_score_mod_inner`：`vec_size`，`qk_acc_dtype`。 [softmax.py 第 502 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/softmax.py#L502)

<a id="args-2d38147250d2a5"></a> `bfloat2_max_abs_8`：`(8,)`，`Uint32`。 [fp4_common.py 第 1389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1389)

<a id="args-aca019d5a42a00"></a> `bfloat2_mul_8`：`(8,)`，`Uint32`。 [fp4_common.py 第 1361 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1361)

<a id="args-336bd16b345564"></a> `bfloat2_to_float16`：`(16,)`，`Float32`。 [fp4_common.py 第 1415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1415)

<a id="args-6320f745049a31"></a> `bitonic_topk`：`k`，`arr.element_type`。 [bitonic_sort.py 第 110 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/sort/bitonic_sort.py#L110)

<a id="args-e51cde56f92bf4"></a> `compute_y_and_max_abs_f32`：`(16,)`，`Float32`。 [fp4_common.py 第 1456 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1456)

<a id="args-4c8d4a79375720"></a> `contiguous`：`src.shape`，`src.element_type`，`loc=loc`，`ip=ip`。 [copy_utils.py 第 171 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L171)

<a id="args-53af3bc37aad08"></a> `cute_block_diagonal_mask_vec`：`1`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 573 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L573)

<a id="args-710ebc6fa080e4"></a> `cute_causal_mask_vec`：`1`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 522 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L522)

<a id="args-37adb477708202"></a> `cute_global_causal_window_mask`：`1`，`cutlass.Int32`。 [mask_mod_definitions.py 第 268 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L268)

<a id="args-ab38527c6ee5a9"></a> `cute_global_ima_mask`：`1`，`cutlass.Int32`。 [mask_mod_definitions.py 第 240 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L240)

<a id="args-beaaf6c38220a1"></a> `cute_global_packed_doc_mask`：`1`，`cutlass.Int32`。 [mask_mod_definitions.py 第 204 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L204)

<a id="args-0353c861938984"></a> `cute_packed_mask_aux`：`n_idx.shape`，`dtype=cutlass.Boolean`。 [mask_mod_definitions.py 第 623 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L623)

<a id="args-58a5df702bf945"></a> `cute_prefix_lm_mask_vec`：`1`，`dtype=cutlass.Uint32`。 [mask_mod_definitions.py 第 598 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L598)

<a id="args-cef43e3287d27f"></a> `cvt_f16`：`src.shape`，`dtype`。 [utils.py 第 661 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L661)

<a id="args-885704efcb1003"></a> `dKGemmKernel.epilogue_scatter_reduce`：`tTR_rAcc.shape`，`self.c_dtype`。 [flash_bwd_mla_dk_sm100.py 第 1041 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L1041)

<a id="args-72788c252a835b"></a> `dQdQvGemmKernel.epilogue_tmem_copy_and_partition`：`rAcc_shape`，`self.acc_dtype`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1220 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1220)

<a id="args-26db44b1dcf2e0"></a> `dQdQvGemmKernel.kernel`：`tTR_dQrAcc.shape`，`self.dq_dtype`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1020 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1020)

<a id="args-2e3e661fbebd5e"></a> `dQdQvGemmKernel.kernel`：`tTR_dQvrAcc.shape`，`self.dq_dtype`。 [flash_bwd_mla_dq_dqv_sm100.py 第 988 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L988)

<a id="args-72f6db7e341e0d"></a> `fadd_reduce`：`x.shape`，`Float32`。 [utils.py 第 438 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L438)

<a id="args-5782946d9fc827"></a> `fmax_reduce`：`x.shape`，`Float32`。 [utils.py 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L374)

<a id="args-fad3543039559b"></a> `gather_k_get_copy_fn`：`rows_per_thread`，`Boolean`。 [copy_utils.py 第 1311 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1311)

<a id="args-69d72ca7255bdb"></a> `gather_k_get_copy_fn.prefetch_from_gmem_fn`：`cols_per_thread`，`Boolean`。 [copy_utils.py 第 1327 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1327)

<a id="args-061ea2210c9603"></a> `gather_k_get_copy_fn.prefetch_from_gmem_fn`：`cols_per_thread`，`Int32`。 [copy_utils.py 第 1332 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1332)

<a id="args-73d68fc361ea2c"></a> `gather_k_get_copy_fn.prefetch_from_smem_fn`：`cols_per_thread`，`Boolean`。 [copy_utils.py 第 1349 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1349)

<a id="args-0facd7d9d028d0"></a> `gather_k_get_copy_fn.prefetch_from_smem_fn`：`cols_per_thread`，`Int32`。 [copy_utils.py 第 1355 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1355)

<a id="args-e28ff3ca1233ec"></a> `gather_m_get_copy_fn`：`rows_per_thread`，`Boolean`。 [copy_utils.py 第 1237 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1237)

<a id="args-856e1badbc9387"></a> `gather_m_get_copy_fn`：`rows_per_thread`，`Int32`。 [copy_utils.py 第 1240 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1240)

<a id="args-ff79d806bfdfe4"></a> `gather_m_get_copy_fn.copy_fn`：`cols_per_thread`，`Boolean`。 [copy_utils.py 第 1253 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1253)

<a id="args-3539aafc5337a3"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`cute.make_layout((ILP4, vec_size), stride=(vec_size, 1))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L243)

<a id="args-2420d40cd03880"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`cute.make_layout((ILP4,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_bf16_state.py 第 265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L265)

<a id="args-b929bd3ae5c3f3"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_bf16_state.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L247)

<a id="args-d6480d84e8d594"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_bf16_state.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L237)

<a id="args-27002deea0d0c6"></a> `gdn_decode_kernel_big_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_pretranspose.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L435)

<a id="args-55130090a2cf95"></a> `gdn_decode_kernel_big_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_pretranspose.py 第 424 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L424)

<a id="args-7705fbd627ec14"></a> `gdn_decode_kernel_small_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_pretranspose.py 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L113)

<a id="args-20c0263d6b7d8b"></a> `gdn_decode_kernel_small_batch_pretranspose`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_pretranspose.py 第 102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L102)

<a id="args-ed4e2f30cdb200"></a> `gdn_verify_kernel_mtp`：`cute.make_layout((8, vec_size), stride=(vec_size, 1))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L310)

<a id="args-9bdb32fcd90409"></a> `gdn_verify_kernel_mtp`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.BFloat16`。 [gdn_decode_mtp.py 第 314 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L314)

<a id="args-e3a2466d85445f"></a> `gdn_verify_kernel_mtp`：`cute.make_layout((vec_size,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 302 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L302)

<a id="args-e6f1af066d78a1"></a> `gdn_verify_kernel_mtp_inline`：`cute.make_layout((8, vec_size), stride=(vec_size, 1))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 1723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1723)

<a id="args-3131b88d70c818"></a> `gdn_verify_kernel_mtp_inline`：`cute.make_layout((T, vec_size), stride=(vec_size, 1))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 2163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2163)

<a id="args-e1d0354d38dbd0"></a> `gdn_verify_kernel_mtp_inline`：`cute.make_layout((T,), stride=(1,))`，`cutlass.Float32`。 [gdn_decode_mtp.py 第 1783 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1783)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
