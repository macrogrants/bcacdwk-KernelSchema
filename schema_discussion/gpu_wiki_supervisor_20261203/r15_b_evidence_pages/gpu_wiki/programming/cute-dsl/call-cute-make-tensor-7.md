# cute.make_tensor · 调用时的参数与作用域（7）

把给定指针/引擎和布局组成 view。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-994f515f528afe"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mScaleP.iterator`，`cute.select(mScaleP.layout, mode=ScaleP_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 400 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L400)

<a id="args-377d48689056fc"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.iterator`，`cute.make_layout(mX.shape, stride=new_stride(mX))`。 [flash_bwd_mla_sm100.py 第 375 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L375)

<a id="args-b88522141adff2"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=KV_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 391 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L391)

<a id="args-7fde7c85aca07f"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=QO_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 385 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L385)

<a id="args-72098d97275d06"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mX.iterator`，`cute.select(mX.layout, mode=mma_operand_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 434 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L434)

<a id="args-40e9104932b794"></a> `FlashAttentionSparseMLABackwardSm100.__call__`：`mdPsum.iterator`，`cute.select(mdPsum.layout, mode=dPsum_layout_transpose)`。 [flash_bwd_mla_sm100.py 第 407 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L407)

<a id="args-66e3d3d2f48beb"></a> `FlashAttentionSparseMLABackwardSm100.broadcast_tensor_nm_view`：`sX.iterator`，`cute.make_layout((self.tile_m, self.cluster_tile_n, num_stages), stride=(1, 0, self.tile_m))`。 [flash_bwd_mla_sm100.py 第 1957 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1957)

<a id="args-966670af24c83b"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`tdVrdV_cur.iterator`，`tRS_rdV_cur_shape`。 [flash_bwd_mla_sm100.py 第 2087 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2087)

<a id="args-99d4e2b6352abe"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`cute.recast_ptr(sdOt.iterator, sdV_layout_staged.inner, self.dtype_acc)`，`sdV_layout_staged.outer`。 [flash_bwd_mla_sm100.py 第 808 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L808)

<a id="args-b4ab805ab3c46e"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tmem_ptr + self.tmem_offset_dP`，`tdPtdP_fake.layout`。 [flash_bwd_mla_sm100.py 第 979 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L979)

<a id="args-85c48c59448fb0"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tmem_ptr + self.tmem_offset_dV0`，`tdVtdV0_fake.layout`。 [flash_bwd_mla_sm100.py 第 980 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L980)

<a id="args-b505bb6d414277"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tmem_ptr + self.tmem_offset_dV1`，`tdVtdV1_fake.layout`。 [flash_bwd_mla_sm100.py 第 981 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L981)

<a id="args-7a3ee9bd5976bb"></a> `FusedAddRMSNormKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [fused_add_rmsnorm.py 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L298)

<a id="args-c11ae423b9a504"></a> `FusedAddRMSNormQuantKernel.kernel`：`mW.iterator`，`mW_expanded_layout`。 [fused_add_rmsnorm.py 第 620 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L620)

<a id="args-a1502f119907e1"></a> `GatedDeltaNetChunkedKernel.__call__`：`beta.iterator`，`cute.make_layout((beta.shape[0], (h_r, h_qv)), stride=(beta.stride[0], (beta.stride[1], h_r * beta.stride[1])))`。 [gated_delta_net_chunked.py 第 461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L461)

<a id="args-72d3b720f305ba"></a> `GatedDeltaNetChunkedKernel.__call__`：`gate.iterator`，`cute.make_layout((gate.shape[0], (h_r, h_qv)), stride=(gate.stride[0], (gate.stride[1], h_r * gate.stride[1])))`。 [gated_delta_net_chunked.py 第 454 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L454)

<a id="args-25c733f27dd8db"></a> `GatedDeltaNetChunkedKernel.__call__`：`k.iterator`，`cute.make_layout((k.shape[0], k.shape[2], (h_r, h_q)), stride=(k.stride[0], k.stride[2], (0, k.stride[1])))`。 [gated_delta_net_chunked.py 第 439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L439)

<a id="args-eea0c3a24313e3"></a> `GatedDeltaNetChunkedKernel.__call__`：`k.iterator`，`cute.make_layout((k.shape[0], k.shape[2], (h_r, h_v)), stride=(k.stride[0], k.stride[2], (0, k.stride[1])))`。 [gated_delta_net_chunked.py 第 415 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L415)

<a id="args-5ccebc0f91dc4c"></a> `GatedDeltaNetChunkedKernel.__call__`：`o.iterator`，`cute.make_layout((o.shape[2], o.shape[0], (h_r, h_qv)), stride=(o.stride[2], o.stride[0], (o.stride[1], h_r * o.stride[1])))`。 [gated_delta_net_chunked.py 第 468 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L468)

<a id="args-145742a8b8644c"></a> `GatedDeltaNetChunkedKernel.__call__`：`q.iterator`，`cute.make_layout((q.shape[0], q.shape[2], (h_r, h_q)), stride=(q.stride[0], q.stride[2], (0, q.stride[1])))`。 [gated_delta_net_chunked.py 第 432 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L432)

<a id="args-69d96e3871eff4"></a> `GatedDeltaNetChunkedKernel.__call__`：`q.iterator`，`cute.make_layout((q.shape[0], q.shape[2], (h_r, h_v)), stride=(q.stride[0], q.stride[2], (q.stride[1], h_r * q.stride[1])))`。 [gated_delta_net_chunked.py 第 408 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L408)

<a id="args-0fb1343a357d7e"></a> `GatedDeltaNetChunkedKernel.__call__`：`v.iterator`，`cute.make_layout((v.shape[2], v.shape[0], (h_r, h_q)), stride=(v.stride[2], v.stride[0], (v.stride[1], h_r * v.stride[1])))`。 [gated_delta_net_chunked.py 第 446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L446)

<a id="args-c1fb03a2714849"></a> `GatedDeltaNetChunkedKernel.__call__`：`v.iterator`，`cute.make_layout((v.shape[2], v.shape[0], (h_r, h_v)), stride=(v.stride[2], v.stride[0], (0, v.stride[1])))`。 [gated_delta_net_chunked.py 第 422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L422)

<a id="args-eda9c8e50b05b6"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`sAinv.iterator`，`cute.select(sAinv.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2802 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2802)

<a id="args-0bc1189e521d38"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_16x16_to_32x32`：`sC.iterator`，`cute.select(sC.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2800 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2800)

<a id="args-75823856c8e513"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sAinv_full.iterator`，`cute.select(sAinv_full.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2897 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2897)

<a id="args-a7a4473921d0a1"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_32x32_to_64x64`：`sC_full.iterator`，`cute.select(sC_full.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2894 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2894)

<a id="args-369e412710a209"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sAinv.iterator`，`cute.select(sAinv.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2693 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2693)

<a id="args-afd0bffa344005"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sC.iterator`，`cute.select(sC.layout, mode=[1, 0])`。 [gated_delta_net_chunked.py 第 2691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2691)

<a id="args-b2f4868fabf7d3"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sDinv.iterator`，`cute.logical_product(sDinv.layout, (cute.make_layout((2,), stride=(0,)),))`。 [gated_delta_net_chunked.py 第 2696 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2696)

<a id="args-a55344c5843a8d"></a> `GatedDeltaNetChunkedKernel._blockwise_diagonal_8x8_to_16x16`：`sO.iterator`，`cute.logical_product(sO.layout, (cute.make_layout((2,), stride=(0,)),))`。 [gated_delta_net_chunked.py 第 2700 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2700)

<a id="args-0c716582920d20"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`tmem_ptr + self.tmem_state_offset`，`tCtState_fake.layout`。 [gated_delta_net_chunked.py 第 2963 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2963)

<a id="args-b78bcf91870354"></a> `GatedDeltaNetChunkedKernel._make_acc_tensor_into_a_view`：`acc.iterator`，`acc_layout_a`。 [gated_delta_net_chunked.py 第 2609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2609)

<a id="args-b11ea7a5fcfeab"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`mS_checkpoints[None, None, head_idx, checkpoint_offset].iterator`，`cute.make_ordered_layout((self.mma_tiler_kv[0], self.mma_tiler_kv[1]), order=(1, 0))`。 [gated_delta_net_chunked.py 第 3084 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3084)

<a id="args-ee2f745c908e22"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`tmem_ptr + self.tmem_state_offset`，`tCtState_fake.layout`。 [gated_delta_net_chunked.py 第 3046 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3046)

<a id="args-4676710d70706a"></a> `GatedDeltaNetChunkedKernel._transform_to_position_independent_layout`：`wo_swizzle_iter`，`tensor_pisl`。 [gated_delta_net_chunked.py 第 3697 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3697)

<a id="args-7894d473df0781"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`rBeta.iterator`，`cute.flat_product(cute.make_layout((2,), stride=(0,)), rBeta.layout)`。 [gated_delta_net_chunked.py 第 2538 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2538)

<a id="args-a5c3350ca9de31"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`rBeta.iterator`，`cute.flat_product(rBeta.layout, cute.make_layout((16,), stride=(0,)))`。 [gated_delta_net_chunked.py 第 2378 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2378)

<a id="args-33f738371efc36"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tAcc_wo_stages.iterator`，`cute.flat_product(tAcc_wo_stages.layout, cute.make_layout((self.tmem_shared_acc_stages,), stride=(1,)))`。 [gated_delta_net_chunked.py 第 2289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2289)

<a id="args-7357512099ca2d"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`tmem_ptr + self.tmem_shared_acc_offset`，`tAcc.layout`。 [gated_delta_net_chunked.py 第 2296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2296)

<a id="args-66b5f224083a46"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`cute.recast_ptr(tmem_ptr + self.tmem_shared_inp_offset, dtype=self.io_dtype)`，`tCtShared_inp_fake.layout`。 [gated_delta_net_chunked.py 第 3248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3248)

<a id="args-77ad8511555e0b"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`cute.recast_ptr(tmem_ptr + self.tmem_state_inp_offset, dtype=self.io_dtype)`，`tCtState_inp_fake.layout`。 [gated_delta_net_chunked.py 第 3195 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3195)

<a id="args-8fb18dacfe4deb"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`mS_checkpoints[None, None, head_idx, checkpoint_offset].iterator`，`cute.make_ordered_layout((self.mma_tiler_kv[0], self.mma_tiler_kv[1]), order=(1, 0))`。 [gated_delta_net_chunked.py 第 3358 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3358)

<a id="args-929110534c1b0b"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tmem_ptr + self.tmem_q_state_offset`，`tCtQState_fake.layout`。 [gated_delta_net_chunked.py 第 3278 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3278)

<a id="args-340bc0fdbff580"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tmem_ptr + self.tmem_shared_acc_offset`，`cute.flat_product(tCtShared_fake.layout, cute.make_layout((self.tmem_shared_acc_stages,)))`。 [gated_delta_net_chunked.py 第 3222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3222)

<a id="args-011d7c62176249"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tmem_ptr + self.tmem_state_offset`，`tCtState_fake.layout`。 [gated_delta_net_chunked.py 第 3165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3165)

<a id="args-a6ad83bc0fa2df"></a> `GatedDeltaNetChunkedKernel.kernel`：`mK.iterator`，`cute.make_layout((batch_end, mK.shape[1], mK.shape[2]), stride=(mK.stride[0], mK.stride[1], mK.stride[2]))`。 [gated_delta_net_chunked.py 第 1505 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1505)

<a id="args-ea94be98ad80b3"></a> `GatedDeltaNetChunkedKernel.kernel`：`mO.iterator`，`cute.make_layout((mO.shape[0], batch_end, mO.shape[2]), stride=(mO.stride[0], mO.stride[1], mO.stride[2]))`。 [gated_delta_net_chunked.py 第 1622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1622)

<a id="args-71c30ad1ee589f"></a> `GatedDeltaNetChunkedKernel.kernel`：`mQ.iterator`，`cute.make_layout((batch_end, mQ.shape[1], mQ.shape[2]), stride=(mQ.stride[0], mQ.stride[1], mQ.stride[2]))`。 [gated_delta_net_chunked.py 第 1498 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1498)

<a id="args-f1ec7ca1e0ecf0"></a> `GatedDeltaNetChunkedKernel.kernel`：`mV.iterator`，`cute.make_layout((mV.shape[0], batch_end, mV.shape[2]), stride=(mV.stride[0], mV.stride[1], mV.stride[2]))`。 [gated_delta_net_chunked.py 第 1512 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1512)

<a id="args-2a7a8260b5a474"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`cute.recast_ptr(tmem_ptr + self.tmem_shared_inp_offset, dtype=self.io_dtype)`，`tCtShared_inp_fake.layout`。 [gated_delta_net_chunked.py 第 2014 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2014)

<a id="args-b0f0988a7a452d"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`cute.recast_ptr(tmem_ptr + self.tmem_state_inp_offset, dtype=self.io_dtype)`，`tCtState_inp_fake.layout`。 [gated_delta_net_chunked.py 第 2049 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2049)

<a id="args-3f25ea3642b2b2"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tmem_ptr + self.tmem_q_state_offset`，`tCtQState_fake.layout`。 [gated_delta_net_chunked.py 第 2028 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2028)

<a id="args-73ae740edc31c5"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tmem_ptr + self.tmem_shared_acc_offset`，`tCtAcc_fake.layout`。 [gated_delta_net_chunked.py 第 2004 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2004)

<a id="args-edc4483022805d"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tmem_ptr + self.tmem_state_offset`，`tCtState_fake.layout`。 [gated_delta_net_chunked.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2039)

<a id="args-d0e1813c5fa6c4"></a> `GatedDeltaNetChunkedKernel.transform_partitioned_tensor_layout`：`tensor.iterator`，`new_layout`。 [gated_delta_net_chunked.py 第 3685 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3685)

<a id="args-f7269834fb681e"></a> `GemmSm100.__call__`：`mSFA.iterator`，`sfa_layout`。 [gemm_sm100.py 第 598 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L598)

<a id="args-cf7b353a6aa68b"></a> `GemmSm100.__call__`：`mSFB.iterator`，`sfb_layout`。 [gemm_sm100.py 第 604 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L604)

<a id="args-1815b1cd217f6b"></a> `GemmSm100.kernel`：`acc_tmem_ptr`，`tCtAcc_fake.layout`。 [gemm_sm100.py 第 1434 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1434)

<a id="args-dcf0b347cb63f5"></a> `GemmSm100.kernel`：`cute.recast_ptr(sfb_tmem_base_ptr + Int32(tile_coord_mnkl[1] % 2 * 2), dtype=self.sf_dtype)`，`tCtSFB.layout`。 [gemm_sm100.py 第 1497 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1497)

<a id="args-4182fee5a596f2"></a> `GemmSm100.kernel`：`sfa_tmem_ptr`，`tCtSFA_layout`。 [gemm_sm100.py 第 1455 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1455)

<a id="args-3af11a896ddad3"></a> `GemmSm100.kernel`：`sfb_tmem_ptr`，`tCtSFB_layout`。 [gemm_sm100.py 第 1468 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1468)

<a id="args-562498a6c7921a"></a> `GroupedQueryAttentionDecode.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtL.layout`。 [gqa_decode.py 第 859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L859)

<a id="args-40c1b0f576d5d2"></a> `GroupedQueryAttentionDecode.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtO.layout`。 [gqa_decode.py 第 864 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L864)

<a id="args-7bbdc21ec37f22"></a> `GroupedQueryAttentionDecode.decode`：`cute.recast_ptr(tmem_ptr + tmem_offset, dtype=acc_dtype)`，`tCtS.layout`。 [gqa_decode.py 第 854 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L854)

[返回cute.make_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
