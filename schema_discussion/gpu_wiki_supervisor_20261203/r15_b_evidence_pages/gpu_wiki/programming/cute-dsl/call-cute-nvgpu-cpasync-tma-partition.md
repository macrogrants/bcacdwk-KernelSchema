# cute.nvgpu.cpasync.tma_partition · 调用时的参数与作用域

按 TMA atom 及参与 CTA 取得 shared/global 两侧对应分片。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-63c9eb2136c9fa"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `a_cta_crd`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 2)`，`cute.group_modes(gA_mkl, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 591 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L591)

<a id="args-441bda5bc90942"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b_packed`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB_packed, 0, 2)`，`cute.group_modes(gB_packed_kn, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 602 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L602)

<a id="args-de895fc90d40d8"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_b_sf`，CTA 布局或分片为 `b_cta_crd`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB_sf, 0, 2)`，`cute.group_modes(gB_sf_kn, 0, 2)`。 [dense_gemm_bf16_fp4_blackwell.py 第 612 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L612)

<a id="args-cf5e48f6543025"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_c`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`sepi_for_tma_partition`，`tcgc_for_tma_partition`。 [dense_gemm_bf16_fp4_blackwell.py 第 935 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L935)

<a id="args-668514566eff57"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_K`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[2]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[2]))`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSTgK, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1862 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1862)

<a id="args-8a165b9f7ed357"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_Q`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[1]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[1]))`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tSTgQ, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1869 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1869)

<a id="args-f4ba80bda6d6fd"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_QT`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[1]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[1]))`，`cute.group_modes(sQT, 0, 3)`，`cute.group_modes(tdKgQT, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1876 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1876)

<a id="args-681414a8ffe6e0"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_V`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[2]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[2]))`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tdPTgV, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1883 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1883)

<a id="args-a2901383723f9a"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_dO`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[1]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[1]))`，`cute.group_modes(sdO, 0, 3)`，`cute.group_modes(tdPTgdO, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1890 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1890)

<a id="args-62a1a0dacba90c"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：TMA 或 CTA 坐标为 `tma_atom_dOT`，CTA 布局或分片为 `cta_in_cluster_coord_vmnk[1]`，其余操作数为 `cute.make_layout(cute.size(cta_layout_vmnk, mode=[1]))`，`cute.group_modes(sdOT, 0, 3)`，`cute.group_modes(tdVgdOT, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1897 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1897)

<a id="args-419e655b19e4b7"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_do`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `do_cta_layout`，`cute.group_modes(sdO, 0, 3)`，`cute.group_modes(tdPgdO_qdl, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1027 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1027)

<a id="args-2add3d12e2d4a5"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `k_cta_layout`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK_kdl, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1012 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1012)

<a id="args-4b710c2e329485"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_kt`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `kt_cta_layout`，`cute.group_modes(sKT, 0, 3)`，`cute.group_modes(tdQgK_dkl, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1052 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1052)

<a id="args-fe914e3fff1dfc"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `q_cta_layout`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tSgQ_qdl, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1000 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1000)

<a id="args-c9471656b62034"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `v_cta_layout`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tSgV_dkl, 0, 3)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1039 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1039)

<a id="args-25475128ca7fb7"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `kv_cta_layout`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK_kdl, 0, 3)`。 [sm100_hd256_2cta_fmha_forward.py 第 879 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L879)

<a id="args-7e123d5d8ed69c"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `q_cta_layout`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tSgQ_qdl, 0, 3)`。 [sm100_hd256_2cta_fmha_forward.py 第 857 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L857)

<a id="args-c37c9088b9f1c8"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `kv_cta_layout`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tSgV_dkl, 0, 3)`。 [sm100_hd256_2cta_fmha_forward.py 第 890 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L890)

<a id="args-3517be49758241"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfb`，CTA 布局或分片为 `block_in_cluster_coord_sfb_vmnk[1]`，其余操作数为 `sfb_cta_layout`，`cute.group_modes(sSFB, 0, 3)`，`cute.group_modes(tCgSFB, 0, 3)`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1422)

<a id="args-abdd5c067260e7"></a> `ChunkDeltaRuleFwdH._tma_partition_B`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [chunk_delta_h_sm100.py 第 1702 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1702)

<a id="args-5dea6227032bc7"></a> `ChunkDeltaRulePreScanFused._tma_partition_B`：TMA 或 CTA 坐标为 `tma_atom`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [pre_scan.py 第 161 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L161)

<a id="args-1aab9427c49cfe"></a> `EpilogueRole.partition_output`：TMA 或 CTA 坐标为 `tma_atom_o`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sO, 0, 2)`，`cute.group_modes(gO, 0, 2)`。 [epilogue.py 第 59 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L59)

<a id="args-28643eeae071dd"></a> `EpilogueRole.run`：TMA 或 CTA 坐标为 `tma_atom_o`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sO, 0, 2)`，`cute.group_modes(gO, 0, 2)`。 [epilogue.py 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L146)

<a id="args-b1365b53b56c5b"></a> `GroupedQueryAttentionDecode.decode`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(tAsK, 0, 3)`，`gmem_tensor=cute.group_modes(tAgK, 0, 3)`。 [gqa_decode.py 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L922)

<a id="args-2a2de4b9656dda"></a> `GroupedQueryAttentionDecode.decode`：TMA 或 CTA 坐标为 `tma_atom_o`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(sO_mma, 0, 2)`，`gmem_tensor=cute.group_modes(gO_mma, 0, 2)`。 [gqa_decode.py 第 1026 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1026)

<a id="args-787222c4d3e903"></a> `GroupedQueryAttentionDecode.decode`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(tBsQ, 0, 3)`，`gmem_tensor=cute.group_modes(tBgQ, 0, 3)`。 [gqa_decode.py 第 994 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L994)

<a id="args-50dc5201376937"></a> `GroupedQueryAttentionDecode.decode`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(tAsV, 0, 3)`，`gmem_tensor=cute.group_modes(tAgV, 0, 3)`。 [gqa_decode.py 第 930 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L930)

<a id="args-ef942b0b8feccb"></a> `GroupedQueryAttentionDecodePaged.decode`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=sK`，`gmem_tensor=cute.group_modes(gK, 0, 2)`。 [gqa_decode_paged.py 第 1000 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1000)

<a id="args-373c61ba67e6ed"></a> `GroupedQueryAttentionDecodePaged.decode`：TMA 或 CTA 坐标为 `tma_atom_o`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(sO_mma, 0, 2)`，`gmem_tensor=cute.group_modes(gO_mma, 0, 2)`。 [gqa_decode_paged.py 第 1196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1196)

<a id="args-72919212426627"></a> `GroupedQueryAttentionDecodePaged.decode`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=cute.group_modes(tBsQ, 0, 3)`，`gmem_tensor=cute.group_modes(tBgQ, 0, 3)`。 [gqa_decode_paged.py 第 985 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L985)

<a id="args-7faea41da55bae"></a> `GroupedQueryAttentionDecodePaged.decode`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `mcast_coord`，其余操作数为 `mcast_layout`，`smem_tensor=sV`，`gmem_tensor=cute.group_modes(gV, 0, 2)`。 [gqa_decode_paged.py 第 1122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1122)

<a id="args-838a5ad95d53fc"></a> `KDAChunkwise.tma_partition_for_mma_operand`：TMA 或 CTA 坐标为 `tma_atom_x`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem_x, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [kda_fully_fused_sm100_wip.py 第 5577 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5577)

<a id="args-b6a6e3a1a812e8"></a> `LinearAttentionChunkwise.tma_partition_for_mma_operand`：TMA 或 CTA 坐标为 `tma_atom_x`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem_x, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [linear_attn_sm100.py 第 2025 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L2025)

<a id="args-9294765c896eff"></a> `LinearAttentionChunkwiseDecay.tma_partition_for_mma_operand`：TMA 或 CTA 坐标为 `tma_atom_x`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(smem_x, 0, 3)`，`cute.group_modes(tCgX, 0, 3)`。 [lightning_attn_sm100.py 第 2787 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2787)

<a id="args-77badb8d6960e9"></a> `LoaderRole.partition_k`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK_kdl, 0, 3)`。 [loader_tma.py 第 91 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L91)

<a id="args-0410d289631108"></a> `LoaderRole.partition_q`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tSgQ_qdl, 0, 3)`。 [loader_tma.py 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L69)

<a id="args-9c3ad6211b89bd"></a> `LoaderRole.partition_v`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tSgV_dkl, 0, 3)`。 [loader_tma.py 第 113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L113)

<a id="args-7dd71829285a7d"></a> `LoaderRole.run`：TMA 或 CTA 坐标为 `tma_atom_k`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sK, 0, 3)`，`cute.group_modes(tSgK_kdl, 0, 3)`。 [loader_tma.py 第 237 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L237)

<a id="args-4e522f2653a999"></a> `LoaderRole.run`：TMA 或 CTA 坐标为 `tma_atom_q`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sQ, 0, 3)`，`cute.group_modes(tSgQ_qdl, 0, 3)`。 [loader_tma.py 第 224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L224)

<a id="args-162bb623ce4854"></a> `LoaderRole.run`：TMA 或 CTA 坐标为 `tma_atom_v`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sV, 0, 3)`，`cute.group_modes(tSgV_dkl, 0, 3)`。 [loader_tma.py 第 250 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L250)

<a id="args-b138487f8f3387"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfa`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `sfa_cta_layout`，`cute.group_modes(sSFA, 0, 3)`，`cute.group_modes(tCgSFA, 0, 3)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1290 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1290)

<a id="args-10a5e1048b5c97"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfb`，CTA 布局或分片为 `block_in_cluster_coord_sfb_vmnk[1]`，其余操作数为 `sfb_cta_layout`，`cute.group_modes(sSFB, 0, 3)`，`cute.group_modes(tCgSFB, 0, 3)`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1307 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1307)

<a id="args-520f7953b76ae4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfa`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `sfa_cta_layout`，`cute.group_modes(sSFA, 0, 3)`，`cute.group_modes(tCgSFA, 0, 3)`。 [dense_blockscaled_gemm_sm100.py 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L834)

<a id="args-92ce6cbf855f5c"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfb`，CTA 布局或分片为 `block_in_cluster_coord_sfb_vmnk[1]`，其余操作数为 `sfb_cta_layout`，`cute.group_modes(sSFB, 0, 3)`，`cute.group_modes(tCgSFB, 0, 3)`。 [dense_blockscaled_gemm_sm100.py 第 850 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L850)

<a id="args-1e983d2d22f455"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfa`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `sfa_cta_layout`，`cute.group_modes(sSFA, 0, 3)`，`cute.group_modes(tCgSFA, 0, 3)`。 [dense_blockscaled_gemm_sm103.py 第 868 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L868)

<a id="args-89b037128a2921"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：TMA 或 CTA 坐标为 `tma_atom_sfb`，CTA 布局或分片为 `block_in_cluster_coord_sfb_vmnk[1]`，其余操作数为 `sfb_cta_layout`，`cute.group_modes(sSFB, 0, 3)`，`cute.group_modes(tCgSFB, 0, 3)`。 [dense_blockscaled_gemm_sm103.py 第 881 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L881)

<a id="args-dc677430dd76c7"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(gA, 0, 2)`。 [dense_gemm_1.py 第 239 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L239)

<a id="args-407ba61c8fc749"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [dense_gemm_2.py 第 192 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L192)

<a id="args-1eb96df40a4134"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_a`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[2]`，其余操作数为 `a_cta_layout`，`cute.group_modes(sA, 0, 3)`，`cute.group_modes(tCgA, 0, 3)`。 [dense_gemm_3.py 第 229 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L229)

<a id="args-e2b7f742142933"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [dense_gemm_2.py 第 199 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L199)

<a id="args-a9714c13e3db57"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `0`，其余操作数为 `cute.make_layout(1)`，`cute.group_modes(sB[(None, None), None, None, None], 0, 4)`，`cute.group_modes(tCgB[(None, None), None, None, None, None], 0, 4)`。 [dense_gemm_1.py 第 251 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_1.py#L251)

<a id="args-4044aa6cd406c8"></a> `kernel`：TMA 或 CTA 坐标为 `tma_atom_b`，CTA 布局或分片为 `block_in_cluster_coord_vmnk[1]`，其余操作数为 `b_cta_layout`，`cute.group_modes(sB, 0, 3)`，`cute.group_modes(tCgB, 0, 3)`。 [dense_gemm_3.py 第 236 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_3.py#L236)

[返回cute.nvgpu.cpasync.tma_partition 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
