# cute.make_tensor · 调用时的参数与作用域（9）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-311c90f21418b9"></a> `KDAChunkwise.make_acc_as_a`：`a_tensor.iterator`，`layout=acc.layout`。 [kda_fully_fused_sm100_wip.py 第 5249 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5249)

<a id="args-ae2e71709d87bb"></a> `KDAChunkwise.mma_partition_a_tmem`：`cute.recast_ptr(tmem_a_ptr, dtype=tCrA_fake.element_type)`，`tCrA_fake.layout`。 [kda_fully_fused_sm100_wip.py 第 5454 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5454)

<a id="args-a770e079777b62"></a> `KDAChunkwise.mma_partition_c`：`tmem_acc_ptr`，`tCtAcc_fake.layout`。 [kda_fully_fused_sm100_wip.py 第 5468 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5468)

<a id="args-4e77f9a6c62c3a"></a> `KDAChunkwise.s2r_compute_subchunk_operand_A`：`sG.iterator`，`layout=layout_g_first`。 [kda_fully_fused_sm100_wip.py 第 5621 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5621)

<a id="args-14db1c7319a7ea"></a> `KDAChunkwise.tmem_load_and_partition_kk`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kk_mma_tiler, (1, 1, None))`。 [kda_fully_fused_sm100_wip.py 第 4387 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4387)

<a id="args-44133f998200d4"></a> `KDAChunkwise.tmem_load_and_partition_qk`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.qk_mma_tiler, (1, 1, None))`。 [kda_fully_fused_sm100_wip.py 第 4427 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4427)

<a id="args-6a06aaca596f11"></a> `KDAChunkwise.tmem_load_kv16`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [kda_fully_fused_sm100_wip.py 第 4210 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4210)

<a id="args-a199c09d5cf285"></a> `KDAChunkwise.tmem_load_partition_kv`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [kda_fully_fused_sm100_wip.py 第 4329 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4329)

<a id="args-86d03cc0548d7c"></a> `LinearAttentionChunkwise.__call__`：`k_iter`，`k_layout`。 [linear_attn_sm100.py 第 320 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L320)

<a id="args-74c6d2426183fc"></a> `LinearAttentionChunkwise.__call__`：`k_iter`，`kt_layout`。 [linear_attn_sm100.py 第 325 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L325)

<a id="args-ed01f898476707"></a> `LinearAttentionChunkwise.__call__`：`o_iter`，`o_layout`。 [linear_attn_sm100.py 第 341 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L341)

<a id="args-49ea3e19681aaf"></a> `LinearAttentionChunkwise.__call__`：`q_iter`，`q_layout`。 [linear_attn_sm100.py 第 314 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L314)

<a id="args-4f6e7730aacd5f"></a> `LinearAttentionChunkwise.__call__`：`v_iter`，`v_layout`。 [linear_attn_sm100.py 第 335 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L335)

<a id="args-6e262ba78b6a88"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`cute.make_ptr(self.acc_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(mma_tiler, (1, 1, None))`。 [linear_attn_sm100.py 第 1821 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1821)

<a id="args-578eca5ca09320"></a> `LinearAttentionChunkwise.mma_partition_a_tmem`：`cute.recast_ptr(tmem_a_ptr, dtype=tCrA_fake.element_type)`，`tCrA_fake.layout`。 [linear_attn_sm100.py 第 1917 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1917)

<a id="args-afa6d8e6662bb9"></a> `LinearAttentionChunkwise.mma_partition_c`：`tmem_acc_ptr`，`tCtAcc_fake.layout`。 [linear_attn_sm100.py 第 1931 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1931)

<a id="args-b07d12d6cc2012"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.qk_mma_tiler, (1, 1, None))`。 [linear_attn_sm100.py 第 1652 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1652)

<a id="args-8d6b22f79d0e96"></a> `LinearAttentionChunkwise.tmem_load_kv16`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [linear_attn_sm100.py 第 1447 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1447)

<a id="args-6199067d7cf8ff"></a> `LinearAttentionChunkwise.tmem_load_partition_kv`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [linear_attn_sm100.py 第 1559 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1559)

<a id="args-beb17da36d5d42"></a> `LinearAttentionChunkwiseDecay.__call__`：`final_state_in.iterator`，`fstate_layout`。 [lightning_attn_sm100.py 第 426 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L426)

<a id="args-c982308c451987"></a> `LinearAttentionChunkwiseDecay.__call__`：`initial_state_in.iterator`，`fstate_layout`。 [lightning_attn_sm100.py 第 419 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L419)

<a id="args-e52be685440019"></a> `LinearAttentionChunkwiseDecay.__call__`：`k_in.iterator`，`k_layout`。 [lightning_attn_sm100.py 第 404 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L404)

<a id="args-33f6b765509693"></a> `LinearAttentionChunkwiseDecay.__call__`：`o_in.iterator`，`o_layout`。 [lightning_attn_sm100.py 第 406 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L406)

<a id="args-108e97e947776a"></a> `LinearAttentionChunkwiseDecay.__call__`：`q_in.iterator`，`q_layout`。 [lightning_attn_sm100.py 第 403 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L403)

<a id="args-8f7b1009ef7262"></a> `LinearAttentionChunkwiseDecay.__call__`：`v_in.iterator`，`v_layout`。 [lightning_attn_sm100.py 第 405 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L405)

<a id="args-2ba755676e071f"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`cute.make_ptr(self.acc_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(mma_tiler, (1, 1, None))`。 [lightning_attn_sm100.py 第 2501 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2501)

<a id="args-9f68f8d0df18a6"></a> `LinearAttentionChunkwiseDecay.kernel`：`decay`，`cute.make_layout(H)`。 [lightning_attn_sm100.py 第 1054 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1054)

<a id="args-1431aafcd1daec"></a> `LinearAttentionChunkwiseDecay.kernel`：`gState_h0.iterator + strip_base + row * _D + col_base`，`cute.make_layout(_VEC)`。 [lightning_attn_sm100.py 第 1736 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1736)

<a id="args-a223814adb145a"></a> `LinearAttentionChunkwiseDecay.kernel`：`gState_ht.iterator + strip_base + row * _D + col_base`，`cute.make_layout(_VEC)`。 [lightning_attn_sm100.py 第 1962 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1962)

<a id="args-4ec4f4f2ba661f"></a> `LinearAttentionChunkwiseDecay.kernel`：`o_chunk_ptr`，`cute.make_layout((D, C), stride=(1, o_stride_c))`。 [lightning_attn_sm100.py 第 2092 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2092)

<a id="args-54cad086c5e5f7"></a> `LinearAttentionChunkwiseDecay.kernel`：`sK_flat_s2r.iterator`，`layout=k_half_outer`。 [lightning_attn_sm100.py 第 1184 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1184)

<a id="args-e4c15fd19810f4"></a> `LinearAttentionChunkwiseDecay.kernel`：`sK_flat_s2r.iterator + HALF_SMEM_ELEMS`，`layout=k_half_outer`。 [lightning_attn_sm100.py 第 1185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1185)

<a id="args-9aa74e358ac814"></a> `LinearAttentionChunkwiseDecay.kernel`：`sK_weighted_flat.iterator`，`layout=k_sml_single.outer`。 [lightning_attn_sm100.py 第 1207 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1207)

<a id="args-f6e08c56540405"></a> `LinearAttentionChunkwiseDecay.kernel`：`sK_weighted_flat.iterator + HALF_SMEM_ELEMS`，`layout=k_sml_single.outer`。 [lightning_attn_sm100.py 第 1208 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1208)

<a id="args-b7ed315a0a42eb"></a> `LinearAttentionChunkwiseDecay.kernel`：`state_buf_ptr + local_v * _SMEM_STRIDE`，`cute.make_layout(_D)`。 [lightning_attn_sm100.py 第 1751 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1751)

<a id="args-cb200c849cedfb"></a> `LinearAttentionChunkwiseDecay.kernel`：`state_buf_ptr + row * _SMEM_STRIDE + col_base`，`cute.make_layout(_VEC)`。 [lightning_attn_sm100.py 第 1740 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1740)

<a id="args-cdeda6bc316e1c"></a> `LinearAttentionChunkwiseDecay.kernel`：`storage.sDecayLUT.data_ptr()`，`cute.make_layout(self.chunk_size)`。 [lightning_attn_sm100.py 第 958 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L958)

<a id="args-4d3462ce6d1507"></a> `LinearAttentionChunkwiseDecay.kernel`：`tTR_rKV.iterator`，`layout=cute.make_layout(_D)`。 [lightning_attn_sm100.py 第 1669 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1669)

<a id="args-5ce2433dbd5501"></a> `LinearAttentionChunkwiseDecay.kernel`：`tTR_rKV.iterator`，`layout=tmem_store_rAccKV_f32.layout`。 [lightning_attn_sm100.py 第 1621 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1621)

<a id="args-3c4908f61548d3"></a> `LinearAttentionChunkwiseDecay.mma_partition_a_tmem`：`cute.recast_ptr(tmem_a_ptr, dtype=tCrA_fake.element_type)`，`tCrA_fake.layout`。 [lightning_attn_sm100.py 第 2670 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2670)

<a id="args-bbe241383c5ab0"></a> `LinearAttentionChunkwiseDecay.mma_partition_c`：`tmem_acc_ptr`，`tCtAcc_fake.layout`。 [lightning_attn_sm100.py 第 2684 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2684)

<a id="args-08a51ec83b08f6"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.qk_mma_tiler, (1, 1, None))`。 [lightning_attn_sm100.py 第 2348 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2348)

<a id="args-9bdffa9fa2c16e"></a> `LinearAttentionChunkwiseDecay.tmem_load_partition_kv`：`cute.make_ptr(self.io_dtype, 0, cute.AddressSpace.smem)`，`cute.dice(self.kv_mma_tiler, (1, 1, None))`。 [lightning_attn_sm100.py 第 2266 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2266)

<a id="args-bd2fa9dbee6c2b"></a> `MLAComputeRole.exchange_p_cor_metadata`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_compute.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L142)

<a id="args-3c8541e468f7c1"></a> `MLAComputeRole.exchange_p_cor_metadata`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_compute.py 第 157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L157)

<a id="args-f3f3803783c818"></a> `MLAComputeRole.softmax`：`common_params.tmem_ptr`，`tStS_staged_fake.layout`。 [mla_compute.py 第 219 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L219)

<a id="args-79b7080c20ea88"></a> `MLAComputeRole.softmax`：`sP_wo_swizzle_iter`，`cute.make_composed_layout(sP_swizzle, 0, sP_mk_view.layout)`。 [mla_compute.py 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L403)

<a id="args-862af20cb70c72"></a> `MLAComputeRole.softmax`：`tTR_rAcc_red.iterator`，`tTR_rAcc.layout`。 [mla_compute.py 第 293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L293)

<a id="args-426d03318d5602"></a> `MLACorrectionRole._tmem_load_partition`：`common_params.tmem_ptr + self.tmem_o_offset`，`tOtO_layout`。 [mla_correction.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L142)

<a id="args-688a0c06eb0b16"></a> `MLACorrectionRole.get_correction_factor`：`common_params.tmem_ptr + self.correction_factor_offset`，`corr_layout`。 [mla_correction.py 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L243)

<a id="args-02a9fc7eb0e321"></a> `MLACorrectionRole.get_correction_factor`：`cute.recast_ptr(rCor.iterator, dtype=cutlass.Int32)`，`rCor.layout`。 [mla_correction.py 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L257)

<a id="args-eeb97f5b81605b"></a> `MLAMmaFP8Role.run`：`tStS_staged.iterator + self.tmem_o_offset`，`tOtO_layout`。 [mla_mma_fp8.py 第 282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L282)

<a id="args-4e02fa8ae90675"></a> `MLAMmaFP8Role.run`：`tmem_ptr`，`tStS_staged_fake.layout`。 [mla_mma_fp8.py 第 270 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L270)

<a id="args-c42121eb8b75cc"></a> `MLAMmaRole.run`：`tStS_staged.iterator + self.tmem_o_offset`，`tOtO_layout`。 [mla_mma.py 第 306 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L306)

<a id="args-d3a12a64457a31"></a> `MLAMmaRole.run`：`tmem_ptr`，`tStS_staged_fake.layout`。 [mla_mma.py 第 294 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L294)

<a id="args-8b475928f78588"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`alpha_ptr`，`layout=cute.make_ordered_layout((self._l,), order=(0,))`。 [grouped_gemm_masked_blackwell.py 第 3120 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3120)

<a id="args-ee95cf2a7a4298"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`barrier_flag_local_ptr`，`layout=cute.make_ordered_layout((self._num_sms,), order=(0,))`。 [grouped_gemm_masked_blackwell.py 第 3054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3054)

<a id="args-a9fb25dc8c8f39"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`barrier_flag_multicast_ptr`，`layout=cute.make_ordered_layout((self._num_sms,), order=(0,))`。 [grouped_gemm_masked_blackwell.py 第 3058 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3058)

<a id="args-79a90979c39e8d"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`idx_src_info_ptr`，`layout=cute.make_ordered_layout((self._l, row_size), order=(1, 0))`。 [grouped_gemm_masked_blackwell.py 第 3029 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3029)

<a id="args-cd0ac54530cc46"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`masked_m_ptr`，`layout=cute.make_ordered_layout((self._l,), order=(0,))`。 [grouped_gemm_masked_blackwell.py 第 3113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3113)

<a id="args-8ddd9b3bb6e096"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`out_ptrs_ptr`，`layout=cute.make_ordered_layout((self._l, row_size), order=(1, 0))`。 [grouped_gemm_masked_blackwell.py 第 3050 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3050)

<a id="args-21471a0c7242f0"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`out_ptrs_ptr`，`layout=cute.make_ordered_layout((self._num_ranks,), order=(0,))`。 [grouped_gemm_masked_blackwell.py 第 3045 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3045)

<a id="args-edbc136eb96d76"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`rank_src_info_ptr`，`layout=cute.make_ordered_layout((self._l, row_size), order=(1, 0))`。 [grouped_gemm_masked_blackwell.py 第 3037 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3037)

<a id="args-a15acbf0cff413"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`sfa_ptr`，`layout=cute.make_ordered_layout(mma_shape_a, order=mma_permute_order)`。 [grouped_gemm_masked_blackwell.py 第 3096 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3096)

<a id="args-bc8f06bf8b1a32"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`sfb_ptr`，`layout=cute.make_ordered_layout(mma_shape_b, order=mma_permute_order)`。 [grouped_gemm_masked_blackwell.py 第 3103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3103)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
