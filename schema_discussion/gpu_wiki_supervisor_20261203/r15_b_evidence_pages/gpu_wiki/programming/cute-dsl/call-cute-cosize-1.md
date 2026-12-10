# cute.cosize · 调用时的参数与作用域（1）

按布局映射求所需存储跨度，分配时要计入 stride 的空位。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-f8eb335c35c5a8"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__.SharedStorage`：`self.a_smem_layout_staged`。 [dense_gemm_bf16_fp4_blackwell.py 第 413 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L413)

<a id="args-57e283a07dd2fa"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__.SharedStorage`：`self.b_packed_smem_layout_staged`。 [dense_gemm_bf16_fp4_blackwell.py 第 419 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L419)

<a id="args-cd3e3baeacb16c"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__.SharedStorage`：`self.b_sf_smem_layout_staged`。 [dense_gemm_bf16_fp4_blackwell.py 第 425 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L425)

<a id="args-a037ac5001b053"></a> `BlackwellDenseGemmBf16Fp4Kernel.__call__.SharedStorage`：`self.epi_smem_layout_staged`。 [dense_gemm_bf16_fp4_blackwell.py 第 431 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L431)

<a id="args-16632d5eefb623"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`K_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 668 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L668)

<a id="args-e5b46a49630391"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`LSE_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 704 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L704)

<a id="args-110732a6a9e123"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`P_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 695 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L695)

<a id="args-c1c250f9f4c148"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`QT_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 681 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L681)

<a id="args-d0e625c319691a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`Q_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 677 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L677)

<a id="args-c8ea8208b86681"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`V_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 673 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L673)

<a id="args-b18d1c71d530f4"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`dOT_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 689 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L689)

<a id="args-974b4bda58f668"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`dO_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 685 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L685)

<a id="args-57217840cf861a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`dST_smem_layout_staged`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 699 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L699)

<a id="args-be67dfaf55d237"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.__call__.SharedStorage`：`sum_OdO_smem_layout`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 708 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L708)

<a id="args-129aecf8eedae9"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__.SplitKVKernelSharedStorage`：`kc_smem_layout_staged`。 [mla_decode_fp16.py 第 703 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L703)

<a id="args-f3bfb8d7ba3172"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__.SplitKVKernelSharedStorage`：`p_smem_layout_staged`。 [mla_decode_fp16.py 第 707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L707)

<a id="args-4348884ca17d04"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__.SplitKVKernelSharedStorage`：`q_latent_smem_layout_staged`。 [mla_decode_fp16.py 第 692 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L692)

<a id="args-2ee3f7a42eb013"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.__call__.SplitKVKernelSharedStorage`：`q_rope_smem_layout_staged`。 [mla_decode_fp16.py 第 698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L698)

<a id="args-f2157ec8c50e68"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.initialize_workspace`：`acc_o_layout`。 [mla_decode_fp16.py 第 3622 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3622)

<a id="args-32a47986b21006"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`kc_latent_smem_layout_staged`。 [mla_decode_fp8.py 第 780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L780)

<a id="args-baeb0bcb196c19"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`kc_rope_smem_layout_staged`。 [mla_decode_fp8.py 第 787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L787)

<a id="args-b1f0b02f2f0952"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`p_smem_layout_staged`。 [mla_decode_fp8.py 第 775 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L775)

<a id="args-7019dae2c791d9"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`q_latent_smem_layout_staged`。 [mla_decode_fp8.py 第 793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L793)

<a id="args-00adf29d2a45e0"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`q_rope_smem_layout_staged`。 [mla_decode_fp8.py 第 799 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L799)

<a id="args-c7a71b88834701"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.__call__.SplitKVKernelSharedStorage`：`vc_smem_layout_staged`。 [mla_decode_fp8.py 第 804 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L804)

<a id="args-07e0a58809226e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.initialize_workspace`：`acc_o_layout`。 [mla_decode_fp8.py 第 4023 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L4023)

<a id="args-9b255d524dd7a6"></a> `BlackwellMultiLatentAttentionForward.initialize_workspace`：`acc_o_layout`。 [mla_decode.py 第 771 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode.py#L771)

<a id="args-307432c9ed5e59"></a> `BlackwellMultiLatentAttentionForwardFP8.initialize_workspace`：`acc_o_layout`。 [mla_decode_fp8.py 第 789 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mla_decode_fp8.py#L789)

<a id="args-371a24891c255c"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage1cta`：`self.a_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 965 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L965)

<a id="args-37a8d6bc6cd364"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage1cta`：`self.b_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 972 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L972)

<a id="args-e32ab97e61e843"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage1cta`：`self.c_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 958 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L958)

<a id="args-b7c14d9f61fdca"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage1cta`：`self.sfa_smem_layout_staged`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L979)

<a id="args-160b3cbdc020c0"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage1cta`：`self.sfb_smem_layout_staged`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 986 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L986)

<a id="args-88a3d6e7cafc6d"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage2cta`：`self.a_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1021 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1021)

<a id="args-5d249f086b6983"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage2cta`：`self.b_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1028 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1028)

<a id="args-e307cd63303ffe"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage2cta`：`self.c_smem_layout_staged.outer`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1014 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1014)

<a id="args-7e4a94fefdf522"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage2cta`：`self.sfa_smem_layout_staged`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1035 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1035)

<a id="args-9d2dc65dbd4043"></a> `BlockScaledContiguousGatherGroupedGemmKernel.__call__.SharedStorage2cta`：`self.sfb_smem_layout_staged`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1042 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1042)

<a id="args-59f8245fbca869"></a> `CPDeltaRuleFixupSm90.__call__.SharedStorage`：`state_layout`。 [delta_rule_cp_sm90.py 第 2056 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2056)

<a id="args-817044a4c7f5b5"></a> `CPDeltaRuleFixupSm90.__call__.SharedStorage`：`transfer_layout`。 [delta_rule_cp_sm90.py 第 2053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2053)

<a id="args-666c0604ccb053"></a> `CPDeltaRuleMNPrecomputeSm90.__call__.SharedStorage`：`k_storage_layout_sd`。 [delta_rule_cp_sm90.py 第 1245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1245)

<a id="args-e221c69a62f133"></a> `CPDeltaRuleMNPrecomputeSm90.__call__.SharedStorage`：`t_storage_layout`。 [delta_rule_cp_sm90.py 第 1251 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1251)

<a id="args-635bd6657668f6"></a> `CPDeltaRuleMNPrecomputeSm90.__call__.SharedStorage`：`v_storage_layout_sd`。 [delta_rule_cp_sm90.py 第 1242 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1242)

<a id="args-8ea8a819a786f6"></a> `CPDeltaRuleMNPrecomputeSm90.__call__.SharedStorage`：`x_storage_layout_ds`。 [delta_rule_cp_sm90.py 第 1248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1248)

<a id="args-acd792e74a88b1"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`alpha_storage_layout`。 [delta_rule_cp_sm90.py 第 3164 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3164)

<a id="args-736bbc591943f3"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`k_storage_layout_sd`。 [delta_rule_cp_sm90.py 第 3145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3145)

<a id="args-fd93f87f47424e"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`kk_storage_layout`。 [delta_rule_cp_sm90.py 第 3157 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3157)

<a id="args-ca0b8e5d09f999"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`o_storage_layout`。 [delta_rule_cp_sm90.py 第 3160 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3160)

<a id="args-0864782e5c9acd"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`q_storage_layout`。 [delta_rule_cp_sm90.py 第 3142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3142)

<a id="args-4f039c1f7d1259"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`qk_storage_layout`。 [delta_rule_cp_sm90.py 第 3154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3154)

<a id="args-78bc905dfa1490"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`t_storage_layout`。 [delta_rule_cp_sm90.py 第 3151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3151)

<a id="args-b213f90e065814"></a> `CPDeltaRulePrefillSm90.__call__.SharedStorage`：`v_storage_layout_sd`。 [delta_rule_cp_sm90.py 第 3148 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3148)

<a id="args-f049f67466f1bf"></a> `CPDeltaRuleTPrecomputeSm90.__call__.SharedStorage`：`beta_layout`。 [delta_rule_cp_sm90.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L250)

<a id="args-f7c501691bc8e5"></a> `CPDeltaRuleTPrecomputeSm90.__call__.SharedStorage`：`k_storage_layout_sd`。 [delta_rule_cp_sm90.py 第 244 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L244)

<a id="args-cc8882b952f69c"></a> `CPDeltaRuleTPrecomputeSm90.__call__.SharedStorage`：`kk_layout`。 [delta_rule_cp_sm90.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L247)

<a id="args-5055896f2c8bfe"></a> `ChunkDeltaRuleFwdH.__call__.SharedStorage`：`h_out_epi_staged`。 [chunk_delta_h_sm100.py 第 544 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L544)

<a id="args-088e4de8f1a068"></a> `ChunkDeltaRuleFwdH.__call__.SharedStorage`：`kt_smem_staged`。 [chunk_delta_h_sm100.py 第 538 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L538)

<a id="args-4a476967df6652"></a> `ChunkDeltaRuleFwdH.__call__.SharedStorage`：`u_epi_staged`。 [chunk_delta_h_sm100.py 第 548 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L548)

<a id="args-d0baaf77e2ccfe"></a> `ChunkDeltaRuleFwdH.__call__.SharedStorage`：`vnew_store_epi_staged`。 [chunk_delta_h_sm100.py 第 552 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L552)

<a id="args-67e4c1a0a73c04"></a> `ChunkDeltaRuleFwdH.__call__.SharedStorage`：`w_smem_staged`。 [chunk_delta_h_sm100.py 第 534 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L534)

<a id="args-42baed27ba6176"></a> `ChunkDeltaRuleMerge.__call__.SharedStorage`：`sH_layout`。 [merge.py 第 174 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L174)

<a id="args-4cd37b5575219a"></a> `ChunkDeltaRuleMerge.__call__.SharedStorage`：`sHe_layout`。 [merge.py 第 170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L170)

<a id="args-522ed1d1cac6af"></a> `ChunkDeltaRuleMerge.__call__.SharedStorage`：`sM_layout`。 [merge.py 第 166 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/merge.py#L166)

<a id="args-d27ed3d5a436f4"></a> `ChunkDeltaRulePreScanFused.__call__.SharedStorage`：`kt_smem_staged`。 [pre_scan.py 第 406 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L406)

<a id="args-e13f420d3d3a8d"></a> `ChunkDeltaRulePreScanFused.__call__.SharedStorage`：`u_epi_staged`。 [pre_scan.py 第 410 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L410)

[返回cute.cosize 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
