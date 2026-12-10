# cute.make_tensor · 调用时的参数与作用域（10）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-46e8afde197f92"></a> `MaskedBatchedMatmulCuteDSL.__call__`：`topk_weights_ptr`，`layout=cute.make_ordered_layout((self._l, row_size), order=(1, 0))`。 [grouped_gemm_masked_blackwell.py 第 3024 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L3024)

<a id="args-ab578af0a51c6e"></a> `MatmulSpec._view_smem_as`：`smem.iterator`，`layout.outer if hasattr(layout, 'outer') else layout`。 [tensor_spec.py 第 1019 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1019)

<a id="args-5919a4b0db8f06"></a> `MatmulSpec.frag_A_tmem`：`cute.recast_ptr(tmem_ptr, dtype=fake.element_type)`，`fake.layout`。 [tensor_spec.py 第 1082 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1082)

<a id="args-4ba0de700ef090"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [inv.py 第 391 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L391)

<a id="args-b38c0e407dcfde"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [inv.py 第 390 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L390)

<a id="args-26ab3ce9f65a1b"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [inv.py 第 515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L515)

<a id="args-899eab0e762a51"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [inv.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L514)

<a id="args-0b82ec9293ee46"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sAInv.iterator`，`layout=cute.select(sAInv.layout, mode=[1, 0])`。 [inv.py 第 253 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L253)

<a id="args-1bd6b501629696"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sC.iterator`，`layout=cute.select(sC.layout, mode=[1, 0])`。 [inv.py 第 252 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L252)

<a id="args-baccf65eacf8c5"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sDInv.iterator`，`cute.blocked_product(sDInv.layout, cute.make_layout((2, 1), stride=(0, 0)))`。 [inv.py 第 255 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L255)

<a id="args-9563622cf552ad"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sO.iterator`，`cute.blocked_product(sO.layout, cute.make_layout((2, 1), stride=(0, 0)))`。 [inv.py 第 258 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L258)

<a id="args-f9ad7c2de75ab8"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`tOrO_f16.iterator`，`layout=cute.make_layout(((src_shape[0], 1), src_shape[1], src_shape[2]), stride=((src_stride[0], 0), src_stride[1], src_stride[2]))`。 [inv.py 第 307 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L307)

<a id="args-442fad4f2f8da3"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`tOsO.iterator`，`layout=cute.make_layout(((dst_shape[0], 1), dst_shape[1], dst_shape[2]), stride=((dst_stride[0], 0), dst_stride[1], dst_stride[2]))`。 [inv.py 第 313 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L313)

<a id="args-e24abc26d7770e"></a> `MatrixInverse64x64.kernel`：`cute.recast_ptr(storage.smat.data_ptr(), dtype=self.MATRIX_DTYPE)`，`layout=smat_layout`。 [inv.py 第 736 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L736)

<a id="args-2d56f6a1d3af68"></a> `MatrixInverse64x64.make_acc_as_a`：`a_tensor.iterator`，`layout=acc.layout`。 [inv.py 第 102 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L102)

<a id="args-40e36ea82553a1"></a> `MoEDirectMicroKernel.__call__`：`a1_ptr`，`cute.make_layout(Int32(cfg.weight_E))`。 [moe_direct_micro_kernel.py 第 2479 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2479)

<a id="args-0b8f04ecc2b98b"></a> `MoEDirectMicroKernel.__call__`：`a2_ptr`，`cute.make_layout(Int32(cfg.weight_E))`。 [moe_direct_micro_kernel.py 第 2480 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2480)

<a id="args-90ef9a336c5e49"></a> `MoEDirectMicroKernel.__call__`：`barrier_count_ptr`，`cute.make_layout(barrier_slots)`。 [moe_direct_micro_kernel.py 第 2504 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2504)

<a id="args-e59a0c5f573e46"></a> `MoEDirectMicroKernel.__call__`：`barrier_epoch_ptr`，`cute.make_layout(barrier_slots)`。 [moe_direct_micro_kernel.py 第 2507 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2507)

<a id="args-396244a239b14a"></a> `MoEDirectMicroKernel.__call__`：`inter_ptr`，`cute.make_layout(Int32(m_val * cfg.inter_u32))`。 [moe_direct_micro_kernel.py 第 2483 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2483)

<a id="args-64bf46be1b18e3"></a> `MoEDirectMicroKernel.__call__`：`out_ptr`，`cute.make_layout(Int32(m_val * cfg.k_dim))`。 [moe_direct_micro_kernel.py 第 2500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2500)

<a id="args-752083dd9520d6"></a> `MoEDirectMicroKernel.__call__`：`tid_ptr`，`cute.make_layout(Int32(m_val * cfg.num_topk))`。 [moe_direct_micro_kernel.py 第 2494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2494)

<a id="args-9e95ee1f169a49"></a> `MoEDirectMicroKernel.__call__`：`tw_ptr`，`cute.make_layout(Int32(m_val * cfg.num_topk))`。 [moe_direct_micro_kernel.py 第 2497 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2497)

<a id="args-399a4f7b868122"></a> `MoEDirectMicroKernel.__call__`：`w1_ptr`，`cute.make_layout(Int64(cfg.weight_E * cfg.two_n * cfg.k_half))`。 [moe_direct_micro_kernel.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2471)

<a id="args-7a93e316fd5d5c"></a> `MoEDirectMicroKernel.__call__`：`w1a_ptr`，`cute.make_layout(Int32(cfg.weight_E))`。 [moe_direct_micro_kernel.py 第 2478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2478)

<a id="args-4b34638940a161"></a> `MoEDirectMicroKernel.__call__`：`w1s_ptr`，`cute.make_layout(Int64(cfg.weight_E * cfg.w1_sf_rows * cfg.w1_sf_cols))`。 [moe_direct_micro_kernel.py 第 2474 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2474)

<a id="args-99390905535b1c"></a> `MoEDirectMicroKernel.__call__`：`w2_ptr`，`cute.make_layout(Int64(cfg.weight_E * cfg.k_dim * cfg.n_half))`。 [moe_direct_micro_kernel.py 第 2486 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2486)

<a id="args-d9615a48376cdc"></a> `MoEDirectMicroKernel.__call__`：`w2a_ptr`，`cute.make_layout(Int32(cfg.weight_E))`。 [moe_direct_micro_kernel.py 第 2493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2493)

<a id="args-b5ea315612f405"></a> `MoEDirectMicroKernel.__call__`：`w2s_ptr`，`cute.make_layout(Int64(cfg.weight_E * cfg.w2_sf_rows * cfg.w2_sf_cols))`。 [moe_direct_micro_kernel.py 第 2489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2489)

<a id="args-368aebfa0d959d"></a> `MoEDirectMicroKernel.__call__`：`x.iterator`，`cute.make_layout(Int32(m_val * cfg.k_dim))`。 [moe_direct_micro_kernel.py 第 2468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L2468)

<a id="args-1e22d7f930be29"></a> `MoEDirectMicroKernel.kernel`：`reduce_scratch_ptr`，`cute.make_layout(_NUM_WARPS)`。 [moe_direct_micro_kernel.py 第 1319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1319)

<a id="args-7ee82158da5c3e"></a> `MoEDirectMicroKernel.kernel`：`smem_int_ptr`，`cute.make_layout(cfg.i_chunk)`。 [moe_direct_micro_kernel.py 第 1317 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1317)

<a id="args-dbd0edd19f46fd"></a> `MoEDirectMicroKernel.kernel`：`smem_xh_ptr`，`cute.make_layout(2 * cfg.smem_xh_size)`。 [moe_direct_micro_kernel.py 第 1310 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1310)

<a id="args-a8fed5af36ac83"></a> `MoEDirectMicroKernel.kernel`：`smem_xh_ptr`，`cute.make_layout(cfg.smem_xh_size)`。 [moe_direct_micro_kernel.py 第 1315 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_direct_micro_kernel.py#L1315)

<a id="args-4b901a0608b75f"></a> `MoEDynamicKernel.__call__`：`sfa_ptr`，`sfa_layout`。 [moe_dynamic_kernel.py 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L561)

<a id="args-8bd117a3598c29"></a> `MoEDynamicKernel.__call__`：`sfb_down_ptr`，`sfb_down_layout`。 [moe_dynamic_kernel.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L602)

<a id="args-8c17e63201e0fa"></a> `MoEDynamicKernel.__call__`：`sfb_w13_ptr`，`sfb_w13_layout`。 [moe_dynamic_kernel.py 第 567 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L567)

<a id="args-ab8a647c58f00a"></a> `MoEMicroKernel.__call__`：`sfa_ptr`，`sfa_layout`。 [moe_micro_kernel.py 第 666 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L666)

<a id="args-3b559bfd51bf6f"></a> `MoEMicroKernel.__call__`：`sfb_down_ptr`，`sfb_down_layout`。 [moe_micro_kernel.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L707)

<a id="args-57fad8e2cfc919"></a> `MoEMicroKernel.__call__`：`sfb_w13_ptr`，`sfb_w13_layout`。 [moe_micro_kernel.py 第 672 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L672)

<a id="args-5792114ca8e986"></a> `MoEStaticKernel.__call__`：`sfa_ptr`，`sfa_layout`。 [moe_static_kernel.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L636)

<a id="args-b0c7fa35c45fdb"></a> `MoEStaticKernel.__call__`：`sfb_down_ptr`，`sfb_down_layout`。 [moe_static_kernel.py 第 677 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L677)

<a id="args-7356ff01c40b17"></a> `MoEStaticKernel.__call__`：`sfb_w13_ptr`，`sfb_w13_layout`。 [moe_static_kernel.py 第 642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L642)

<a id="args-37025c050543ca"></a> `NVFP4QuantizeTMAKernel.__call__`：`mInput.iterator`，`cute.make_layout((padded_M, self.K // _TMA_COL_TILE, _TMA_COL_TILE), stride=(self.K, _TMA_COL_TILE, 1))`。 [nvfp4_quantize.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L982)

<a id="args-5a627d2949d2c7"></a> `PackGQA.load_Q`：`q_gmem_ptr`，`(self.head_dim_padded,)`。 [pack_gqa.py 第 174 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L174)

<a id="args-41c6bb53c6214a"></a> `PackGQA.store_LSE`：`lse_gmem_ptr`，`(1,)`。 [pack_gqa.py 第 219 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L219)

<a id="args-092236b03ccdec"></a> `PackGQA.store_O`：`o_gmem_ptr`，`(self.head_dim_padded,)`。 [pack_gqa.py 第 253 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L253)

<a id="args-17a5c59f28dabd"></a> `PagedKVManager._copy_row_async`：`mX_paged_cur_copy_ki.iterator`，`tXsX_k.layout`。 [paged_kv.py 第 201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L201)

<a id="args-d6fae12b33fb6e"></a> `PagedKVManager._flatten_smem_sm100`：`sX.iterator`，`cute.make_layout((sX.shape[0][0], (sX.shape[0][1], sX.shape[2])), stride=(sX.stride[0][0], (sX.stride[0][1], sX.stride[2])))`。 [paged_kv.py 第 176 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L176)

<a id="args-0060cafcc0bbb4"></a> `PagedKVManager._flatten_smem_sm100`：`sX_pi.iterator`，`cute.select(sX_pi.layout, mode=[1, 0])`。 [paged_kv.py 第 184 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L184)

<a id="args-efc4aa78716c7d"></a> `PagedKVManager.load_KV`：`mX_paged_cur_copy_ki.iterator`，`tXsX_k.layout`。 [paged_kv.py 第 226 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L226)

<a id="args-5b857e181dc138"></a> `PagedKVManager.load_KV`：`sX.iterator`，`cute.make_layout((sX.shape[0][0], (sX.shape[0][1], sX.shape[2])), stride=(sX.stride[0][0], (sX.stride[0][1], sX.stride[2])))`。 [paged_kv.py 第 185 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L185)

<a id="args-7a46045c23cd0d"></a> `PagedKVManager.load_KV`：`sX_pi.iterator`，`cute.select(sX_pi.layout, mode=[1, 0])`。 [paged_kv.py 第 195 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L195)

<a id="args-923dfb1913a5a8"></a> `PagedKVManager.load_KV`：`x_gmem_ptr`，`cute.make_layout((head_dim,))`。 [paged_kv.py 第 245 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L245)

<a id="args-ce8930e45de92c"></a> `PersistentDenseGemmKernel.kernel`：`tmem_ptr`，`tCtAcc_fake.layout`。 [dense_gemm_persistent.py 第 860 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L860)

<a id="args-394a3ee80b6d6d"></a> `RMSNormBackward.kernel`：`cute.recast_ptr(sX.iterator, dtype=cute.Float32)`，`cute.make_ordered_layout(tiler_mn, order=(1, 0))`。 [rmsnorm.py 第 1070 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1070)

<a id="args-321af24ad05051"></a> `RMSNormBackward.kernel`：`tXsdB.iterator + i * sdB.stride[0]`，`tXsdB.layout`。 [rmsnorm.py 第 1104 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1104)

<a id="args-eed436de3d0d84"></a> `RMSNormBackward.kernel`：`tXsdW.iterator + i * sdW.stride[0]`，`tXsdW.layout`。 [rmsnorm.py 第 1083 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1083)

<a id="args-ce13d90afbecd7"></a> `RMSNormFP4QuantKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [rmsnorm_fp4quant.py 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L407)

<a id="args-7a4cecac962ef4"></a> `RMSNormKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [rmsnorm.py 第 309 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L309)

<a id="args-8617520c5ca439"></a> `RMSNormQuantKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [rmsnorm.py 第 867 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L867)

<a id="args-4cc58f28283870"></a> `RotaryKernel.__call__`：`t.iterator`，`cute.select(t.layout, mode=x_layout_transpose)`。 [rotary.py 第 98 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L98)

<a id="args-31da7d256acfa9"></a> `SM80.make_acc_into_op`：`operand.iterator`，`acc.layout`。 [helpers.py 第 245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L245)

<a id="args-892309867e2fc5"></a> `SM90.make_acc_into_op`：`operand.iterator`，`acc.layout`。 [helpers.py 第 357 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L357)

<a id="args-8063be13a891db"></a> `SSDKernel.epilog_make_d`：`smem_d.iterator`，`cute.make_layout((*self.tile_shape_mnk_inter2[:2], self.input_stages), stride=(0, 1, smem_d.layout.shape[0]))`。 [ssd_kernel.py 第 4242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L4242)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
