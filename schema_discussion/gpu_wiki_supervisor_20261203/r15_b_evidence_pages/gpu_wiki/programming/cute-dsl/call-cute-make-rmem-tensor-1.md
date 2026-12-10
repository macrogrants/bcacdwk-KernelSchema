# cute.make_rmem_tensor · 调用时的参数与作用域（1）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-6de1dd6caa9b5c"></a> `AlphaProcessor.run`：`num_iters`，`cutlass.Float32`。 [alpha.py 第 32 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L32)

<a id="args-c31089072080e6"></a> `AttentionMask.apply_mask_mod_sm100_vector`：`mask_vals_per_apply`，`dtype=cutlass.Uint32`。 [mask.py 第 528 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L528)

<a id="args-7dd8d55a8be2bd"></a> `AttentionMask.apply_mask_mod_sm100_vector`：`vec_size`，`cutlass.Int32`。 [mask.py 第 560 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L560)

<a id="args-52ff015209ce55"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`acc_shape`，`self.acc_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L636)

<a id="args-7c219c2f1962e2"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_rD_layout.shape`，`self.acc_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L930)

<a id="args-e0456b0d3a892c"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tRS_rD_layout.shape`，`self.c_dtype`。 [dense_gemm_bf16_fp4_blackwell.py 第 1000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L1000)

<a id="args-2c31581add8b8b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tTR_cST.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2532 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2532)

<a id="args-e1467c8c1e856c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`tTR_cdPT.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2539 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2539)

<a id="args-7c69f0dff49270"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdK.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2963 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2963)

<a id="args-4f64f3f36848fd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_cdV.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2991 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2991)

<a id="args-c2e0285633606e"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_rdK.shape`，`dK.element_type`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3073 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3073)

<a id="args-4dc19cb5be7dca"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`tTR_rdV.shape`，`dV.element_type`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 3023 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L3023)

<a id="args-ca085b3a96f3e3"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.quantize`：`input_t.shape`，`element_dtype`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2776 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2776)

<a id="args-6d8f301f144e76"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADcS.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2090 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2090)

<a id="args-ac2a6ef618fb34"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADcdP.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2135 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2135)

<a id="args-2fe14ee58cc095"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADrS.shape`，`self.q_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2109 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2109)

<a id="args-0d403500212bde"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.compute_step`：`tTMEM_LOADrdP.shape`，`self.q_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2139 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2139)

<a id="args-860f56b33b5360"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tTMEM_LOADcdQ[None, 0, i].shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2281 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2281)

<a id="args-1b27ab4aedff08"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tTMEM_LOADcdQ_i_local.shape`，`self.acc_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2246 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2246)

<a id="args-518526dec0b6dc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`tTMrdQ.shape`，`self.q_dtype`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2248 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2248)

<a id="args-d399c729e1b81f"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tTMEM_LOADcO[None, 0, i].shape`，`self.pv_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1835 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1835)

<a id="args-9026e2a3cc6c3c"></a> `BlackwellFusedMultiHeadAttentionForward.correction_epilog`：`tTMrO.shape`，`self.o_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1842 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1842)

<a id="args-89a4927beabb38"></a> `BlackwellFusedMultiHeadAttentionForward.correction_rescale`：`tTMEM_LOADcStats.shape`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1727 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1727)

<a id="args-3eb52744033b6b"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_LOADcS.shape`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1554 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1554)

<a id="args-a2b694f0b159c9"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_LOADrS.shape`，`self.q_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1610 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1610)

<a id="args-5cb1ce305c17a5"></a> `BlackwellFusedMultiHeadAttentionForward.softmax_step`：`tTMEM_STOREcStats.shape`，`self.qk_acc_dtype`。 [sm100_hd256_2cta_fmha_forward.py 第 1593 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1593)

<a id="args-1074935b2c93be"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_qk_one_k_tile`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_decode_fp16.py 第 1880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1880)

<a id="args-604d36f5150560"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma_v_one_k_tile`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_decode_fp16.py 第 1972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1972)

<a id="args-ef5c3fcec34508"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.acc_dtype`。 [mla_decode_fp16.py 第 1475 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1475)

<a id="args-74e7ee3b954454"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.o_dtype`。 [mla_decode_fp16.py 第 1478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1478)

<a id="args-82be18eaec8382"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.reduction_kernel`：`cute.make_layout(lse_per_thread)`，`self.lse_dtype`。 [mla_decode_fp16.py 第 1427 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1427)

<a id="args-7d864cd03528bd"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`cute.make_layout((1, tTR_tS_red.shape[1], tTR_tS_red.shape[2]))`，`self.acc_dtype`。 [mla_decode_fp16.py 第 2732 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2732)

<a id="args-727439be2daa9b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk_one_k_tile`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_decode_fp8.py 第 2039 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2039)

<a id="args-7b8436481b44d4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v_one_k_tile`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_decode_fp8.py 第 2129 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2129)

<a id="args-e228387496ba23"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.acc_dtype`。 [mla_decode_fp8.py 第 1705 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1705)

<a id="args-0ba655956e2d80"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.o_dtype`。 [mla_decode_fp8.py 第 1708 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1708)

<a id="args-d9a985a0da7c03"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(lse_per_thread)`，`self.lse_dtype`。 [mla_decode_fp8.py 第 1657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1657)

<a id="args-8621223b5db22b"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`cute.make_layout((1, tTR_tS_red.shape[1], tTR_tS_red.shape[2]))`，`self.acc_dtype`。 [mla_decode_fp8.py 第 3083 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3083)

<a id="args-e3f94348d28568"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.config.acc_dtype`。 [mla_decode.py 第 689 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L689)

<a id="args-e1b9cd4811d53c"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.o_dtype`。 [mla_decode.py 第 692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L692)

<a id="args-809a6369b60ca9"></a> `BlackwellMultiLatentAttentionForward.reduction_kernel`：`cute.make_layout(lse_per_thread)`，`self.config.lse_dtype`。 [mla_decode.py 第 650 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L650)

<a id="args-3575c42af53931"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.config.acc_dtype`。 [mla_decode_fp8.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L707)

<a id="args-0741c4130bd5a6"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(elements_per_thread)`，`self.o_dtype`。 [mla_decode_fp8.py 第 710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L710)

<a id="args-8af746d685d74b"></a> `BlackwellMultiLatentAttentionForwardFP8.reduction_kernel`：`cute.make_layout(lse_per_thread)`，`self.config.lse_dtype`。 [mla_decode_fp8.py 第 668 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L668)

<a id="args-f35fd224fc785f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_tmem_copy_and_partition`：`tTR_gC[None, None, None, 0, 0, 0, 0, 0].shape`，`self.acc_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2975 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2975)

<a id="args-6437635ea19be6"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(4,)`，`cutlass.Int32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1972)

<a id="args-44c2f825ce7fa3"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`(5,)`，`cutlass.Int32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1671 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1671)

<a id="args-2f4af7e0e1731f"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_vec.shape`，`self.acc_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2618)

<a id="args-05777a1ed5d921"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`acc_vec_gate.shape`，`self.acc_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2645)

<a id="args-22367fe14806e5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.make_layout((1,))`，`cutlass.Boolean`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1649 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1649)

<a id="args-45828d5a367918"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.make_layout((1,))`，`cutlass.Int32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1645 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1645)

<a id="args-64280591fb9832"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.make_layout((8,))`，`cutlass.Boolean`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1641)

<a id="args-dbcee787c3fdba"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`cute.make_layout((8,))`，`cutlass.Int32`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1637)

<a id="args-f1cf06de77377d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tCgSFC_mnl[None, None, None, 0, 0, 0].layout`，`self.sf_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2458 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2458)

<a id="args-c72105ba9688e5"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`tTR_rAcc_up.shape`，`self.c_dtype`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2436 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2436)

<a id="args-41ed78c55a4a1b"></a> `BoundMMA.acc`：`acc_shape`，`dtype`。 [tensor_spec.py 第 487 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L487)

<a id="args-b03166eb659439"></a> `BoundMMA.clone_frag_A`：`self.frag_A.layout`，`self.frag_A.element_type`。 [tensor_spec.py 第 493 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L493)

<a id="args-58bb993b7ffb55"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tiled_mma.partition_shape_B((self.D, self.D))`，`cutlass.Float32`。 [delta_rule_cp_sm90.py 第 1906 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1906)

<a id="args-a865ef3e765811"></a> `CPDeltaRuleFixupSm90.run_fixup_loop`：`tiled_mma.partition_shape_C((16, self.D))`，`cutlass.Float32`。 [delta_rule_cp_sm90.py 第 1903 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1903)

<a id="args-dd66c76551e5ee"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`kk_tiled_mma.partition_shape_C((self.BLK, self.BLK))`，`self.dtype`。 [delta_rule_cp_sm90.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L188)

<a id="args-693f786af8332d"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`kk_tiled_mma.partition_shape_C((self.BLK, self.BLK))`，`self.inverse_dtype`。 [delta_rule_cp_sm90.py 第 175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L175)

<a id="args-f706c05d8fdbb7"></a> `ChunkDeltaRuleFwdH.kernel`：`r2t_state_shape`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1336 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1336)

<a id="args-eb9ab780dc5404"></a> `ChunkDeltaRuleFwdH.kernel`：`r2t_vnew_shape`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1394 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1394)

<a id="args-1dac5f8db439b9"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_rKV.shape`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1335 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1335)

<a id="args-caf2c0bcf327a7"></a> `ChunkDeltaRuleFwdH.kernel`：`tTR_rWH.shape`，`self.io_dtype`。 [chunk_delta_h_sm100.py 第 1390 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1390)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
