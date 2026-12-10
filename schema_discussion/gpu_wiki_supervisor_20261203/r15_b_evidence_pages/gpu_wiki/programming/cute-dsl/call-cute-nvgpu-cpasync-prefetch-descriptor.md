# cute.nvgpu.cpasync.prefetch_descriptor · 调用时的参数与作用域

预取 TMA 描述符以减小使用时的等待。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-fa4a7b7736f9d1"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_a`。 [dense_gemm_bf16_fp4_blackwell.py 第 492 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L492)

<a id="args-013b3b5495be4a"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_b_packed`。 [dense_gemm_bf16_fp4_blackwell.py 第 493 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L493)

<a id="args-6bab6b6507ee94"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_b_sf`。 [dense_gemm_bf16_fp4_blackwell.py 第 494 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L494)

<a id="args-05d436fa1ab0b0"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`tma_atom_c`。 [dense_gemm_bf16_fp4_blackwell.py 第 495 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L495)

<a id="args-da51ddd17ed90a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_dQ`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 636 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L636)

<a id="args-8c173811c768d9"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_do`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 634 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L634)

<a id="args-9490e153683d10"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_k`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 632 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L632)

<a id="args-173954f58c8a85"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_kt`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 635 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L635)

<a id="args-2acefac911fd82"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_q`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 631 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L631)

<a id="args-64c6f7723be249"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`tma_atom_v`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 633 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L633)

<a id="args-690c2a4b57f154"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_k`。 [prefill.py 第 388 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L388)

<a id="args-948d45883903f9"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_o`。 [prefill.py 第 390 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L390)

<a id="args-cf8a2152867449"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_q`。 [prefill.py 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L387)

<a id="args-6e58b1a24272de"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`tma_atom_v`。 [prefill.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/prefill.py#L389)

<a id="args-30556b9a233df0"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_gk`。 [chunk_delta_h_sm100.py 第 669 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L669)

<a id="args-7f64bf72f4fc3b"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_h0`。 [chunk_delta_h_sm100.py 第 899 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L899)

<a id="args-095e525ac80e49"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_h_out`。 [chunk_delta_h_sm100.py 第 1486 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1486)

<a id="args-48a4eb718099e1"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_kt`。 [chunk_delta_h_sm100.py 第 667 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L667)

<a id="args-320c57c0b83902"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_u`。 [chunk_delta_h_sm100.py 第 668 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L668)

<a id="args-9e5ae74ccecb90"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_vnew_st`。 [chunk_delta_h_sm100.py 第 1487 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1487)

<a id="args-5e533deeb334b2"></a> `ChunkDeltaRuleFwdH.kernel`：`tma_atom_w`。 [chunk_delta_h_sm100.py 第 666 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L666)

<a id="args-6ad8af5f734cbe"></a> `ChunkDeltaRulePreScanFused.kernel`：`tma_atom_gk`。 [pre_scan.py 第 515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L515)

<a id="args-96ae7dca9e8272"></a> `ChunkDeltaRulePreScanFused.kernel`：`tma_atom_kt`。 [pre_scan.py 第 513 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L513)

<a id="args-ce159153bea775"></a> `ChunkDeltaRulePreScanFused.kernel`：`tma_atom_u`。 [pre_scan.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L514)

<a id="args-7be87dae3a9aef"></a> `ChunkDeltaRulePreScanFused.kernel`：`tma_atom_w`。 [pre_scan.py 第 512 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L512)

<a id="args-5eb1722c0c3850"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_k`。 [gqa_decode.py 第 637 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L637)

<a id="args-7a13db2a91097a"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_o`。 [gqa_decode.py 第 639 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L639)

<a id="args-57cdea971de444"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_q`。 [gqa_decode.py 第 636 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L636)

<a id="args-e8df54618a590b"></a> `GroupedQueryAttentionDecode.decode`：`tma_atom_v`。 [gqa_decode.py 第 638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L638)

<a id="args-161247755076f7"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_k`。 [gqa_decode_paged.py 第 665 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L665)

<a id="args-11b5b0baf45237"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_o`。 [gqa_decode_paged.py 第 667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L667)

<a id="args-8c62d25e55c248"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_q`。 [gqa_decode_paged.py 第 664 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L664)

<a id="args-7ec55f2b5326a2"></a> `GroupedQueryAttentionDecodePaged.decode`：`tma_atom_v`。 [gqa_decode_paged.py 第 666 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L666)

<a id="args-ef2683767c49da"></a> `KDAChunkwise.kernel`：`tma_atom_g`。 [kda_fully_fused_sm100_wip.py 第 950 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L950)

<a id="args-5d75230a532e6a"></a> `KDAChunkwise.kernel`：`tma_atom_k`。 [kda_fully_fused_sm100_wip.py 第 948 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L948)

<a id="args-56a4e7a2f88a55"></a> `KDAChunkwise.kernel`：`tma_atom_o`。 [kda_fully_fused_sm100_wip.py 第 951 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L951)

<a id="args-6904877fb34b72"></a> `KDAChunkwise.kernel`：`tma_atom_q`。 [kda_fully_fused_sm100_wip.py 第 947 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L947)

<a id="args-a76b3ac3feb144"></a> `KDAChunkwise.kernel`：`tma_atom_v`。 [kda_fully_fused_sm100_wip.py 第 949 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L949)

<a id="args-0ae66ac537ade0"></a> `LinearAttentionChunkwise.kernel`：`tma_atom_k`。 [linear_attn_sm100.py 第 727 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L727)

<a id="args-e434b29826ab97"></a> `LinearAttentionChunkwise.kernel`：`tma_atom_o`。 [linear_attn_sm100.py 第 729 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L729)

<a id="args-f07df9977d61bf"></a> `LinearAttentionChunkwise.kernel`：`tma_atom_q`。 [linear_attn_sm100.py 第 726 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L726)

<a id="args-823f1dda5cd0b3"></a> `LinearAttentionChunkwise.kernel`：`tma_atom_v`。 [linear_attn_sm100.py 第 728 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L728)

<a id="args-c8a9ebad1a943f"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_atom_k`。 [lightning_attn_sm100.py 第 834 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L834)

<a id="args-ac518218ca4cc4"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_atom_o`。 [lightning_attn_sm100.py 第 836 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L836)

<a id="args-7124e5e9ac41d7"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_atom_q`。 [lightning_attn_sm100.py 第 833 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L833)

<a id="args-fdc9e4a40a05c3"></a> `LinearAttentionChunkwiseDecay.kernel`：`tma_atom_v`。 [lightning_attn_sm100.py 第 835 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L835)

[返回cute.nvgpu.cpasync.prefetch_descriptor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
