# cpasync.prefetch_descriptor · 调用时的参数与作用域（2）

预取 TMA 描述符以减小使用时的等待。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-971f9e58b3656d"></a> `FFPAAttnBwdDQSm90SplitDD384.kernel`：`atom`。 [_dq_d384_sm90.py 第 640 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_d384_sm90.py#L640)

<a id="args-d8a7f877aa4733"></a> `FFPAAttnFwdSm90SplitD.kernel`：`tma_atom`。 [_fwd_d512_sm90.py 第 605 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L605)

<a id="args-b0bd466b8dda26"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_K`。 [flash_bwd_sm100.py 第 1095 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1095)

<a id="args-6f61626a0b0104"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_Kt`。 [flash_bwd_sm100.py 第 1097 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1097)

<a id="args-5c36189cce6afa"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_Q`。 [flash_bwd_sm100.py 第 1092 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1092)

<a id="args-e3f762ef6ac152"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_Qt`。 [flash_bwd_sm100.py 第 1094 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1094)

<a id="args-d77b505f8318c9"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_V`。 [flash_bwd_sm100.py 第 1098 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1098)

<a id="args-23c504e5393bb8"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_dK`。 [flash_bwd_sm100.py 第 1105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1105)

<a id="args-f5f86d451d3e20"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_dO`。 [flash_bwd_sm100.py 第 1101 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1101)

<a id="args-24a0d11f3425d8"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_dOt`。 [flash_bwd_sm100.py 第 1100 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1100)

<a id="args-cb4b91f89a30ad"></a> `FlashAttentionBackwardSm100.kernel`：`tma_atom_dV`。 [flash_bwd_sm100.py 第 1103 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1103)

<a id="args-dccfe2f9dc2fc5"></a> `FlashAttentionBackwardSm90.kernel`：`atom`。 [flash_bwd_sm90.py 第 677 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L677)

<a id="args-937919ad687dc6"></a> `FlashAttentionForwardSm100.kernel`：`tma_atom`。 [flash_fwd_sm100.py 第 907 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L907)

<a id="args-c29090b1a89632"></a> `FlashAttentionForwardSm100Simple.kernel`：`tma_atom`。 [flash_fwd_sm100_trace.py 第 660 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L660)

<a id="args-7e69ae8cd834c6"></a> `FlashAttentionForwardSm90.kernel`：`tma_atom`。 [flash_fwd_sm90.py 第 446 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L446)

<a id="args-422e0eb7740b74"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_K`。 [flash_fwd_mla_sm100.py 第 837 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L837)

<a id="args-a4525f6f33b6d7"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_O`。 [flash_fwd_mla_sm100.py 第 841 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L841)

<a id="args-5e179d00b23c8a"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_Q`。 [flash_fwd_mla_sm100.py 第 833 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L833)

<a id="args-e74790fd9afe4c"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_Qv`。 [flash_fwd_mla_sm100.py 第 834 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L834)

<a id="args-9fbd9484daa4fc"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_V`。 [flash_fwd_mla_sm100.py 第 838 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L838)

<a id="args-6570b757916f40"></a> `FlashAttentionMLAForwardSm100.kernel`：`tma_atom_Vt`。 [flash_fwd_mla_sm100.py 第 839 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L839)

<a id="args-dcd16d4ffc0b86"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tma_atom_P`。 [flash_bwd_mla_sm100.py 第 726 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L726)

<a id="args-b3aaa332db8a91"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tma_atom_Qvt`。 [flash_bwd_mla_sm100.py 第 725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L725)

<a id="args-d6e561928bf681"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tma_atom_dO`。 [flash_bwd_mla_sm100.py 第 723 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L723)

<a id="args-d6d1033fd276a3"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tma_atom_dOt`。 [flash_bwd_mla_sm100.py 第 724 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L724)

<a id="args-e782b2046bc042"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`tma_atom_dS`。 [flash_bwd_mla_sm100.py 第 727 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L727)

<a id="args-1a3019200e2f66"></a> `GatedDeltaNetChunkedKernel.kernel`：`tma_k.atom`。 [gated_delta_net_chunked.py 第 983 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L983)

<a id="args-96f4170f6016a8"></a> `GatedDeltaNetChunkedKernel.kernel`：`tma_o.atom`。 [gated_delta_net_chunked.py 第 985 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L985)

<a id="args-21f95c3d541ef8"></a> `GatedDeltaNetChunkedKernel.kernel`：`tma_q.atom`。 [gated_delta_net_chunked.py 第 982 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L982)

<a id="args-c23b63f21c6a21"></a> `GatedDeltaNetChunkedKernel.kernel`：`tma_v.atom`。 [gated_delta_net_chunked.py 第 984 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L984)

<a id="args-e07c4d53c779c5"></a> `GemmSm100.kernel`：`tma_atom`。 [gemm_sm100.py 第 911 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L911)

<a id="args-e892b065238844"></a> `GemmSm120.kernel`：`tma_atom`。 [gemm_sm120.py 第 195 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L195)

<a id="args-8264ba8dcddfdb"></a> `GemmSm90.kernel`：`tma_atom`。 [gemm_sm90.py 第 592 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L592)

<a id="args-e2e65b8f7e2a65"></a> `MoEDynamicKernel.kernel`：`tma_a`。 [moe_dynamic_kernel.py 第 743 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L743)

<a id="args-6149d241624e20"></a> `MoEDynamicKernel.kernel`：`tma_b_down`。 [moe_dynamic_kernel.py 第 747 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L747)

<a id="args-61331d669dd473"></a> `MoEDynamicKernel.kernel`：`tma_b_w13`。 [moe_dynamic_kernel.py 第 745 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L745)

<a id="args-1089749727dd30"></a> `MoEDynamicKernel.kernel`：`tma_sfa`。 [moe_dynamic_kernel.py 第 744 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L744)

<a id="args-539ecd5ab3b750"></a> `MoEDynamicKernel.kernel`：`tma_sfb_down`。 [moe_dynamic_kernel.py 第 748 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L748)

<a id="args-2e1d6027f03f52"></a> `MoEDynamicKernel.kernel`：`tma_sfb_w13`。 [moe_dynamic_kernel.py 第 746 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L746)

<a id="args-b2e526b6ab7233"></a> `MoEMicroKernel.kernel`：`tma_a`。 [moe_micro_kernel.py 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L823)

<a id="args-a9988c578141b2"></a> `MoEMicroKernel.kernel`：`tma_b_down`。 [moe_micro_kernel.py 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L827)

<a id="args-b1513780e6133d"></a> `MoEMicroKernel.kernel`：`tma_b_w13`。 [moe_micro_kernel.py 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L825)

<a id="args-1c0786cd3a8240"></a> `MoEMicroKernel.kernel`：`tma_sfa`。 [moe_micro_kernel.py 第 824 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L824)

<a id="args-7c81623150077e"></a> `MoEMicroKernel.kernel`：`tma_sfb_down`。 [moe_micro_kernel.py 第 828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L828)

<a id="args-be07adeb8c0159"></a> `MoEMicroKernel.kernel`：`tma_sfb_w13`。 [moe_micro_kernel.py 第 826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L826)

<a id="args-09e9ea91b701ce"></a> `MoEStaticKernel.kernel`：`tma_a`。 [moe_static_kernel.py 第 793 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L793)

<a id="args-6e49b0ebf4ed45"></a> `MoEStaticKernel.kernel`：`tma_b_down`。 [moe_static_kernel.py 第 797 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L797)

<a id="args-c97d5267513567"></a> `MoEStaticKernel.kernel`：`tma_b_w13`。 [moe_static_kernel.py 第 795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L795)

<a id="args-9baec50179c557"></a> `MoEStaticKernel.kernel`：`tma_sfa`。 [moe_static_kernel.py 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L794)

<a id="args-1eba13cca73712"></a> `MoEStaticKernel.kernel`：`tma_sfb_down`。 [moe_static_kernel.py 第 798 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L798)

<a id="args-a006f7e69e9315"></a> `MoEStaticKernel.kernel`：`tma_sfb_w13`。 [moe_static_kernel.py 第 796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L796)

<a id="args-0d361a6d5436e0"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_a`。 [dense_gemm_persistent.py 第 565 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L565)

<a id="args-ee72f3db2ab066"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_b`。 [dense_gemm_persistent.py 第 566 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L566)

<a id="args-f213c69f12fdf0"></a> `PersistentDenseGemmKernel.kernel`：`tma_atom_c`。 [dense_gemm_persistent.py 第 568 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L568)

<a id="args-cc25c8599d78a1"></a> `SSDKernel.kernel`：`tma_atom`。 [ssd_kernel.py 第 787 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L787)

<a id="args-a768ffa755db21"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_a`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1052 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1052)

<a id="args-e84e84a2c58e26"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_b`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1053)

<a id="args-5f6a85cae64059"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_sfa`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1054 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1054)

<a id="args-e7f227bc317473"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`tma_atom_sfb`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1055 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1055)

<a id="args-11d5f81e588bf6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_a`。 [dense_blockscaled_gemm_sm100.py 第 635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L635)

<a id="args-2fbb362ac77ba1"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_b`。 [dense_blockscaled_gemm_sm100.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L636)

<a id="args-39fdb2024bd5a6"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_c`。 [dense_blockscaled_gemm_sm100.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L639)

<a id="args-cc7d60d89a07a5"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfa`。 [dense_blockscaled_gemm_sm100.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L637)

<a id="args-08f89b89f03fec"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_sfb`。 [dense_blockscaled_gemm_sm100.py 第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L638)

<a id="args-12a708155d93cc"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`tma_atom_a`。 [dense_blockscaled_gemm_sm103.py 第 618 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L618)

[返回cpasync.prefetch_descriptor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
