# cute.recast_ptr · 调用时的参数与作用域（2）

按目标元素及空间重新解释指针。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-ea3ef40a94acc7"></a> `FlashAttentionBackwardSm100.kernel`：`sK.iterator`，`sKt_layout.inner`。 [flash_bwd_sm100.py 第 1307 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1307)

<a id="args-30da8caeda9a8c"></a> `FlashAttentionBackwardSm100.kernel`：`sQ.iterator`，`sQt_layout.inner`，`dtype=self.q_dtype`。 [flash_bwd_sm100.py 第 1301 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1301)

<a id="args-42d390661deb87"></a> `FlashAttentionBackwardSm100.kernel`：`sdO.iterator`，`sdOt_layout.inner`，`dtype=self.do_dtype`。 [flash_bwd_sm100.py 第 1328 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1328)

<a id="args-6b89805c566fe7"></a> `FlashAttentionBackwardSm100.kernel`：`sdSt.iterator`，`sdS_layout.inner`。 [flash_bwd_sm100.py 第 1310 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1310)

<a id="args-51c575a4314f14"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_P_offset`，`dtype=self.do_dtype`。 [flash_bwd_sm100.py 第 1381 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1381)

<a id="args-48ab87e48f67eb"></a> `FlashAttentionBackwardSm100.kernel`：`tmem_ptr + self.tmem_dS_offset`，`dtype=self.ds_dtype`。 [flash_bwd_sm100.py 第 1389 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1389)

<a id="args-f3699583adb84f"></a> `FlashAttentionBackwardSm80.kernel`：`sQ.iterator`，`dtype=self.dtype`。 [flash_bwd.py 第 602 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd.py#L602)

<a id="args-fca24000c308f1"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`sV.iterator`，`dtype=Float32`。 [flash_bwd_sm90.py 第 1719 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1719)

<a id="args-b824d301d6a2ad"></a> `FlashAttentionForwardSm100.kernel`：`sK.iterator`，`sV_layout.inner`。 [flash_fwd_sm100.py 第 1084 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1084)

<a id="args-b61bc1d96ac928"></a> `FlashAttentionForwardSm100.kernel`：`sQ.iterator`，`sO_layout.inner`，`self.o_dtype`。 [flash_fwd_sm100.py 第 1090 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1090)

<a id="args-9ff0b98f3bf964"></a> `FlashAttentionForwardSm100.softmax_step`：`tSrP_r2t_f32.iterator`，`dtype=self.q_dtype`。 [flash_fwd_sm100.py 第 2430 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2430)

<a id="args-ae32e052cd26c4"></a> `FlashAttentionForwardSm100Simple.kernel`：`sK.iterator`，`sV_layout.inner`。 [flash_fwd_sm100_trace.py 第 816 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L816)

<a id="args-facbbf65d38b62"></a> `FlashAttentionForwardSm100Simple.kernel`：`sQ.iterator`，`sO_layout.inner`，`self.o_dtype`。 [flash_fwd_sm100_trace.py 第 822 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L822)

<a id="args-86c94bbd2b9ade"></a> `FlashAttentionForwardSm100Simple.softmax_step`：`tSrP_r2t_f32.iterator`，`dtype=self.q_dtype`。 [flash_fwd_sm100_trace.py 第 1874 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1874)

<a id="args-8273a6d30ca1a7"></a> `FlashAttentionForwardSm80.kernel`：`sQ.iterator`，`dtype=self.dtype`。 [flash_fwd.py 第 842 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd.py#L842)

<a id="args-0967744cb017db"></a> `FlashAttentionMLAForwardSm100.kernel`：`sO_iterator`，`sO_layout.inner`，`self.dtype_O`。 [flash_fwd_mla_sm100.py 第 944 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L944)

<a id="args-14c79139553bd4"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`sdOt.iterator`，`sdV_layout_staged.inner`，`self.dtype_acc`。 [flash_bwd_mla_sm100.py 第 809 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L809)

<a id="args-3ceca5a6326ed6"></a> `GatedDeltaNetChunkedKernel._transform_to_position_independent_layout`：`tensor.iterator`，`swizzle_=None`。 [gated_delta_net_chunked.py 第 3691 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3691)

<a id="args-c304aad8e23ced"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tmem_ptr + self.tmem_shared_inp_offset`，`dtype=self.io_dtype`。 [gated_delta_net_chunked.py 第 3249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3249)

<a id="args-9358db4c6ebd32"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`tmem_ptr + self.tmem_state_inp_offset`，`dtype=self.io_dtype`。 [gated_delta_net_chunked.py 第 3196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3196)

<a id="args-64d90b4321d8a5"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tmem_ptr + self.tmem_shared_inp_offset`，`dtype=self.io_dtype`。 [gated_delta_net_chunked.py 第 2015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2015)

<a id="args-ba3899940ec828"></a> `GatedDeltaNetChunkedKernel.mma_warp`：`tmem_ptr + self.tmem_state_inp_offset`，`dtype=self.io_dtype`。 [gated_delta_net_chunked.py 第 2050 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2050)

<a id="args-fba63d37da3de0"></a> `GemmSm100.kernel`：`acc_tmem_ptr + acc_tmem_col_offset`，`dtype=self.sf_dtype`。 [gemm_sm100.py 第 1445 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1445)

<a id="args-987c8efbc68fca"></a> `GemmSm100.kernel`：`cute.recast_ptr(mT.iterator, dtype=Float32) + cute.assume(acc_tmem_col_offset * (acc_producer_state.phase * 2 - 1), divby=acc_tmem_col_offset)`，`dtype=self.sf_dtype`。 [gemm_sm100.py 第 1531 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1531)

<a id="args-9b920dd511ae55"></a> `GemmSm100.kernel`：`mT.iterator`，`dtype=Float32`。 [gemm_sm100.py 第 1533 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1533)

<a id="args-cdb3b4a6c6b83e"></a> `GemmSm100.kernel`：`sfb_tmem_base_ptr`，`dtype=self.sf_dtype`。 [gemm_sm100.py 第 1460 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1460)

<a id="args-f81350a51de1bf"></a> `GemmSm100.kernel`：`sfb_tmem_base_ptr + Int32(tile_coord_mnkl[1] % 2 * 2)`，`dtype=self.sf_dtype`。 [gemm_sm100.py 第 1498 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1498)

<a id="args-cd6074685cac63"></a> `GroupedQueryAttentionDecode.decode`：`tAsK.iterator`，`smem_layout_o.inner`，`dtype=o_dtype`。 [gqa_decode.py 第 801 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L801)

<a id="args-06adb6fcfefd7e"></a> `GroupedQueryAttentionDecode.decode`：`tmem_ptr + tmem_offset`，`dtype=acc_dtype`。 [gqa_decode.py 第 855 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L855)

<a id="args-cedd3719c0892b"></a> `GroupedQueryAttentionDecodePaged.decode`：`sSP_i32.iterator`，`dtype=Int8`。 [gqa_decode_paged.py 第 805 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L805)

<a id="args-360972cfd8b56f"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsK.iterator`，`smem_layout_o.inner`，`dtype=o_dtype`。 [gqa_decode_paged.py 第 858 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L858)

<a id="args-42faf007c6866a"></a> `GroupedQueryAttentionDecodePaged.decode`：`tmem_ptr + tmem_offset`，`dtype=acc_dtype`。 [gqa_decode_paged.py 第 935 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L935)

<a id="args-ba74803dada3c9"></a> `KDAChunkwise.kernel`：`sG_flat_s2r_f32_fake.iterator`，`swizzle_=k_smem_layout_coalesce.inner`，`dtype=self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 1374 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1374)

<a id="args-23d22090fbd9d9"></a> `KDAChunkwise.kernel`：`sK_neg_g_f32.iterator`，`swizzle_=k_smem_layout_staged.inner`，`dtype=self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 1225 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1225)

<a id="args-b5a226c50b55c4"></a> `KDAChunkwise.kernel`：`sK_neg_g_f32.iterator`，`swizzle_=kv_k_smem_layout_staged.inner`，`dtype=self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 1236 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1236)

<a id="args-3f7bac447faa38"></a> `KDAChunkwise.kernel`：`sM.iterator`，`swizzle_=m_smem_layout_staged.inner`，`dtype=cutlass.Float16`。 [kda_fully_fused_sm100_wip.py 第 1271 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1271)

<a id="args-8691971e97bb26"></a> `KDAChunkwise.kernel`：`sM_flat.iterator`，`swizzle_=m_smem_layout_staged.inner`，`dtype=cutlass.Float16`。 [kda_fully_fused_sm100_wip.py 第 1274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1274)

<a id="args-6a98d12b297e41"></a> `KDAChunkwise.mma_partition_a_tmem`：`tmem_a_ptr`，`dtype=tCrA_fake.element_type`。 [kda_fully_fused_sm100_wip.py 第 5455 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5455)

<a id="args-ef5d83eaf3e96a"></a> `LinearAttentionChunkwise.mma_partition_a_tmem`：`tmem_a_ptr`，`dtype=tCrA_fake.element_type`。 [linear_attn_sm100.py 第 1918 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1918)

<a id="args-158d3f0e003f6e"></a> `LinearAttentionChunkwiseDecay.mma_partition_a_tmem`：`tmem_a_ptr`，`dtype=tCrA_fake.element_type`。 [lightning_attn_sm100.py 第 2671 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2671)

<a id="args-60bf86b5e77a2c"></a> `MLAComputeRole.exchange_p_cor_metadata`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_compute.py 第 158 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L158)

<a id="args-03a002a4d359ff"></a> `MLAComputeRole.softmax`：`sP.iterator`，`swizzle_=None`。 [mla_compute.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L397)

<a id="args-2f923855db5b2c"></a> `MLACorrectionRole.get_correction_factor`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_correction.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L258)

<a id="args-d2b6768ecbd91d"></a> `MatmulSpec.frag_A_tmem`：`tmem_ptr`，`dtype=fake.element_type`。 [tensor_spec.py 第 1082 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1082)

<a id="args-84385a7ad21d81"></a> `MatrixInverse64x64.kernel`：`storage.smat.data_ptr()`，`dtype=self.MATRIX_DTYPE`。 [inv.py 第 736 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L736)

<a id="args-79deeab0d55708"></a> `RMSNormBackward.kernel`：`sX.iterator`，`dtype=cute.Float32`。 [rmsnorm.py 第 1071 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1071)

<a id="args-616bcef12005d3"></a> `SSDKernel.mma_partition_a_tmem`：`tmem_a_ptr`，`dtype=tCrA_fake.element_type`。 [ssd_kernel.py 第 3769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3769)

<a id="args-67ba08bcc7b9cd"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1634)

<a id="args-f7b73f5d4b71da"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1649)

<a id="args-0fbb4a3c98b4bb"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols + offset`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1733)

<a id="args-f9065f516a5aef"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols`，`dtype=self.sf_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1094 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1094)

<a id="args-9111de456355d9"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols`，`dtype=self.sf_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1108 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1108)

<a id="args-5dbbcb7787c509"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols + offset`，`dtype=self.sf_dtype`。 [dense_blockscaled_gemm_sm100.py 第 1185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1185)

<a id="args-f3c0c8dd19cc0b"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + tcgen05.find_tmem_tensor_col_offset(tCtAcc_base)`，`dtype=self.sf_dtype`。 [grouped_gemm_masked_blackwell.py 第 1583 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1583)

<a id="args-51d7e927beebce"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + tcgen05.find_tmem_tensor_col_offset(tCtAcc_base) + tcgen05.find_tmem_tensor_col_offset(tCtSFA)`，`dtype=self.sf_dtype`。 [grouped_gemm_masked_blackwell.py 第 1597 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/grouped_gemm_masked_blackwell.py#L1597)

<a id="args-9342dca547c6f7"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mA.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm100.py 第 2153 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2153)

<a id="args-8cbc7616799167"></a> `Sm100BlockScaledPersistentDenseGemmKernel.wrapper`：`mB.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm100.py 第 2154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L2154)

<a id="args-ff552ddbbdef85"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + tcgen05.find_tmem_tensor_col_offset(tCtAcc_base)`，`dtype=self.sf_dtype`。 [dense_blockscaled_gemm_sm103.py 第 1111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1111)

<a id="args-dcf13a07ddc02d"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`acc_tmem_ptr + tcgen05.find_tmem_tensor_col_offset(tCtAcc_base) + tcgen05.find_tmem_tensor_col_offset(tCtSFA)`，`dtype=self.sf_dtype`。 [dense_blockscaled_gemm_sm103.py 第 1147 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1147)

<a id="args-6dfcbd2a6b5011"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mA.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm103.py 第 2518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2518)

<a id="args-4b517ff315df12"></a> `Sm103BlockScaledPersistentDenseGemmKernel.wrapper`：`mB.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm103.py 第 2523 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L2523)

<a id="args-f5313144bf8ecc"></a> `SoftmaxRole.step`：`tTMEM_STORErS_x4.iterator`，`dtype=self.q_dtype`。 [softmax.py 第 258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L258)

<a id="args-111ca3a899f58d"></a> `Tcgen05SmemDescriptor.__add__`：`res.iterator`，`dtype=cute.Int64`。 [ptx_umma_ext.py 第 232 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L232)

<a id="args-28c28a41ed510b"></a> `Tcgen05SmemDescriptor.__init__`：`self.desc.iterator`，`dtype=cute.Int64`。 [ptx_umma_ext.py 第 220 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/ptx_umma_ext.py#L220)

<a id="args-9b55306b610952"></a> `TensorSpec.with_tmem`：`ptr`，`dtype=self.dtype`。 [tensor_spec.py 第 240 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L240)

[返回cute.recast_ptr 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
