# cute.recast_ptr · 调用时的参数与作用域（1）

按目标元素及空间重新解释指针。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b4a57976e43a8d"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`sB_packed.iterator`，`dtype=self.b_compute_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 626 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L626)

<a id="args-088fef6f9d7ef0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`sP.iterator`，`sdK_epi_layout.inner`，`dK.element_type`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2932 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2932)

<a id="args-242d5476052b62"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`sdOT.iterator`，`sdV_epi_layout.inner`，`dV.element_type`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2936 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2936)

<a id="args-ea8b6835b65cc8"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`scaled_lse_iter`，`dtype=self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3136 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3136)

<a id="args-6af2ff9aa1a411"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.get_workspace_tensor`：`sum_OdO_iter`，`dtype=self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3135)

<a id="args-1f5a8f05376888"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_STORErdP.iterator`，`dtype=self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2187 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2187)

<a id="args-91331f40504954"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sdO.iterator`，`sdQ_epi_layout.inner`，`self.dq_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 858 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L858)

<a id="args-993f7ba54a2bee"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tdStdS_slice.iterator`，`dtype=self.q_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1397 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1397)

<a id="args-dacca1ac8e388b"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`sK.iterator`，`v_smem_layout_staged.inner`。 [prefill.py 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L435)

<a id="args-161aea37ba125c"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tStS_slice.iterator`，`dtype=self.q_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1147 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1147)

<a id="args-df33e14d306344"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_STORErP.iterator`，`dtype=self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1658 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1658)

<a id="args-5cb159fac9a157"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_decode_fp16.py 第 2577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2577)

<a id="args-4b40426e88016f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_decode_fp16.py 第 3052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3052)

<a id="args-515e8bea37b253"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`workspace.iterator`，`dtype=acc_dtype`。 [mla_decode_fp16.py 第 3610 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3610)

<a id="args-4324698237dec4"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`workspace.iterator + cute.cosize(acc_o_layout) * acc_dtype.width // 8`，`dtype=acc_dtype`。 [mla_decode_fp16.py 第 3621 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3621)

<a id="args-a4a7dd4c154534"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`storage`，`dtype=self.acc_dtype`。 [mla_decode_fp16.py 第 1416 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1416)

<a id="args-b1a58b82d4a066"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`sP.iterator`，`swizzle_=None`。 [mla_decode_fp16.py 第 2829 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2829)

<a id="args-dd4280282ca074"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`sKC.iterator`，`vc_smem_layout_staged.inner`。 [mla_decode_fp16.py 第 1004 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1004)

<a id="args-df3b70ac909f81"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_decode_fp8.py 第 2751 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2751)

<a id="args-d60a084c4bbf52"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`rCor.iterator`，`dtype=cutlass.Int32`。 [mla_decode_fp8.py 第 3478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3478)

<a id="args-53ccedf9476abe"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_rCor.iterator`，`dtype=cutlass.Int32`。 [mla_decode_fp8.py 第 2821 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2821)

<a id="args-907cf09954b33b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`workspace.iterator`，`dtype=acc_dtype`。 [mla_decode_fp8.py 第 4011 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4011)

<a id="args-7d69e97a2981a9"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`workspace.iterator + cute.cosize(acc_o_layout) * acc_dtype.width // 8`，`dtype=acc_dtype`。 [mla_decode_fp8.py 第 4022 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4022)

<a id="args-32b0f2d382c75b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`storage`，`dtype=self.acc_dtype`。 [mla_decode_fp8.py 第 1646 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1646)

<a id="args-57499257655d5a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`sP.iterator`，`swizzle_=None`。 [mla_decode_fp8.py 第 3230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3230)

<a id="args-18ff8a661f8056"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`workspace.iterator`，`dtype=acc_dtype`。 [mla_decode.py 第 759 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L759)

<a id="args-dd34d7d58612a7"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`workspace.iterator + cute.cosize(acc_o_layout) * acc_dtype.width // 8`，`dtype=acc_dtype`。 [mla_decode.py 第 770 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L770)

<a id="args-9030ab12145d63"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`storage`，`dtype=self.config.acc_dtype`。 [mla_decode.py 第 640 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L640)

<a id="args-f1fe6cc5918182"></a> `BlackwellMultiLatentAttentionForward.split_kv_kernel`：`sKC.iterator`，`vc_smem_layout_staged.inner`。 [mla_decode.py 第 410 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L410)

<a id="args-466b29175d647b"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`workspace.iterator`，`dtype=acc_dtype`。 [mla_decode_fp8.py 第 777 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L777)

<a id="args-3c3d8b212cf814"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`workspace.iterator + cute.cosize(acc_o_layout) * acc_dtype.width // 8`，`dtype=acc_dtype`。 [mla_decode_fp8.py 第 788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L788)

<a id="args-25bf8fb2bafd05"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`storage`，`dtype=self.config.acc_dtype`。 [mla_decode_fp8.py 第 659 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L659)

<a id="args-3cf6f05526d2dc"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2092 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2092)

<a id="args-f20ab064ae6964"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2106)

<a id="args-27e8be8daffe5f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_tmem_ptr + self.num_accumulator_tmem_cols + self.num_sfa_tmem_cols + offset`，`dtype=self.sf_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2228)

<a id="args-aceb7203049605"></a> `ChunkDeltaRuleFwdH.kernel`：`tmem_ptr + self.tmem_state_off`，`dtype=tCrState_fake.element_type`。 [chunk_delta_h_sm100.py 第 812 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L812)

<a id="args-d6763187f369f4"></a> `ChunkDeltaRuleFwdH.kernel`：`tmem_ptr + self.tmem_vnew_off`，`dtype=tCrVnew_fake.element_type`。 [chunk_delta_h_sm100.py 第 824 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L824)

<a id="args-7a2f55469f0c31"></a> `ChunkDeltaRulePreScanFused.kernel`：`tmem_ptr + self.tmem_state_off`，`dtype=tCrState_fake.element_type`。 [pre_scan.py 第 611 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L611)

<a id="args-82735c3aa22e26"></a> `ChunkDeltaRulePreScanFused.kernel`：`tmem_ptr + self.tmem_vnew_off`，`dtype=tCrVnew_fake.element_type`。 [pre_scan.py 第 622 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L622)

<a id="args-b3016ba0069106"></a> `ChunkGlaFwdO.kernel`：`tmem_ptr + self.tmem_am_off`，`dtype=self.io_dtype`。 [fwd_o_sm100.py 第 773 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L773)

<a id="args-7f3ae24e15784b"></a> `ChunkGlaFwdO.kernel`：`tmem_ptr + self.tmem_qg_off`，`dtype=self.io_dtype`。 [fwd_o_sm100.py 第 766 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L766)

<a id="args-03cc0ca5fca8e8"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.g_dtype, storage.buf_g.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=g_epi_smem_layout.inner`，`dtype=self.g_dtype`。 [chunk_wy_dqkg_sm100.py 第 1561 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1561)

<a id="args-178a5742cf5bdd"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_A.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=A_k_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1527 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1527)

<a id="args-261ef8ef065693"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_A.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=A_mn_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1474 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1474)

<a id="args-874e2e17036f6c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_dh.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=vloop_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1511 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1511)

<a id="args-9c19e145250543"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_do.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=vloop_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1487 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1487)

<a id="args-66296748a4389f"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_dv.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=dv_mn_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1409 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1409)

<a id="args-ba9aab19ed3377"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_dv.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=vloop_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1448 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1448)

<a id="args-1c431cd4aad1b5"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_dw.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=dw_k_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1435 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1435)

<a id="args-ed11d292ad09f2"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_dw.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=dw_mn_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1422 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1422)

<a id="args-e0b9100ec35405"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_h.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=vloop_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1503 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1503)

<a id="args-d15d9eb7e1ecd3"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_k.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=k_epi_smem_layout.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1575 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1575)

<a id="args-a3f5addc994069"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_k.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=kg_k_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1519 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1519)

<a id="args-b5d9070db3bc8a"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=dA_k_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1548 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1548)

<a id="args-73afbbc0199243"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=dA_mn_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1540 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1540)

<a id="args-a46f8b07ec40a0"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_q.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=q_epi_smem_layout.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1590 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1590)

<a id="args-31d4f364aa3eab"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_v.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=v_opB_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1461 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1461)

<a id="args-1d09ea0a40ba72"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`cute.make_ptr(self.io_dtype, storage.buf_vnew.data_ptr().toint(), cute.AddressSpace.smem, assumed_align=128)`，`swizzle_=vloop_opA_smem.inner`，`dtype=self.io_dtype`。 [chunk_wy_dqkg_sm100.py 第 1495 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1495)

<a id="args-f00a00cd18df62"></a> `DenseGemmKernel.wrapper`：`mA.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2449)

<a id="args-e3d5d68f385593"></a> `DenseGemmKernel.wrapper`：`mB.iterator`，`dtype=cutlass.Float4E2M1FN`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2450 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2450)

<a id="args-258e2eee431dd7"></a> `FFPAAttnFwdSm80SplitD.kernel`：`sQ.iterator`，`dtype=self.dtype`。 [_fwd_generic_sm80.py 第 474 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_generic_sm80.py#L474)

<a id="args-6a0e046237b838"></a> `FlashAttentionBackwardPostprocess.kernel`：`sdQaccum.iterator`，`dtype=self.dtype`。 [flash_bwd_postprocess.py 第 314 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L314)

<a id="args-dfe65f11c62930"></a> `FlashAttentionBackwardPostprocess.kernel`：`sdQaccum.iterator`，`sdQ_layout.inner`，`dtype=self.dtype`。 [flash_bwd_postprocess.py 第 318 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L318)

<a id="args-876ec64aaeb819"></a> `FlashAttentionBackwardPostprocess.kernel`：`tdQrdQ_r2s_cpy.iterator`。 [flash_bwd_postprocess.py 第 475 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_postprocess.py#L475)

<a id="args-4852c5c3c81468"></a> `FlashAttentionBackwardSm100.compute_loop`：`sdS_xchg.iterator`，`sdS_epi_layout.inner`。 [flash_bwd_sm100.py 第 2946 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2946)

[返回cute.recast_ptr 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
