# cute.flat_divide · 调用时的参数与作用域（1）

把 tile 内和 tile 间分解后展平 mode。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c7c8c3d647eefc"></a> `AlphaProcessor.run`：`vecs`，`(WARP_SIZE,)`。 [alpha.py 第 30 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/alpha.py#L30)

<a id="args-39f6c3df8c7037"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`LSE`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1930 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1930)

<a id="args-34e07e5eb68c45"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sLSE`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1929 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1929)

<a id="args-59bd610cd6e1d2"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sSum_OdO`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1963 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1963)

<a id="args-18d71f94b40abe"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.load`：`sum_OdO`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1964 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1964)

<a id="args-2d99c026ede2c8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`LSE`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1082 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1082)

<a id="args-670e622459c669"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`cute.make_identity_tensor(mdQ_qdl_eff.shape)`，`cute.select(self.dsk_block_tiler, mode=[0, 1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1992 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1992)

<a id="args-36614f6fabc48d"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mK_dkl_`，`cute.select(self.dsk_mma_tiler, mode=[1, 2])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1050 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1050)

<a id="args-122abd204102ac"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mK_kdl_`，`cute.select(self.qk_mma_tiler, mode=[1, 2])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1010 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1010)

<a id="args-e6accc4a164ec8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mQ_qdl_`，`cute.select(self.qk_mma_tiler, mode=[0, 2])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 998 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L998)

<a id="args-32026f9f4dd30c"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mV_dkl_`，`cute.select(self.dov_mma_tiler, mode=[1, 2])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1037 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1037)

<a id="args-10be065c075ae8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mdO_qdl_`，`cute.select(self.dov_mma_tiler, mode=[0, 2])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1023 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1023)

<a id="args-9b8e3c09ee7967"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mdQ_qdl_eff`，`cute.select(self.dsk_block_tiler, mode=[0, 1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1989 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1989)

<a id="args-c114e30ee105a2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mdQ_tma`，`cute.select(self.dsk_block_tiler, mode=[0, 1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2002 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2002)

<a id="args-b0f986422cb162"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sLSE`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1081 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1081)

<a id="args-b1b8433ff41047"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sSum_OdO`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1107 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1107)

<a id="args-002bd9e5c142db"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`sum_OdO`，`(1,)`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1108)

<a id="args-4d89e93d36e8b5"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`cute.make_identity_tensor(mO_qdl_eff.shape)`，`cute.select(self.pv_block_tiler, mode=[0, 1])`。 [sm100_hd256_2cta_fmha_forward.py 第 1453 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1453)

<a id="args-b49f9bae38d57d"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`mK_kdl_`，`cute.select(self.qk_mma_tiler, mode=[1, 2])`。 [sm100_hd256_2cta_fmha_forward.py 第 875 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L875)

<a id="args-05ca32895bf7f4"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`mO_qdl_eff`，`cute.select(self.pv_block_tiler, mode=[0, 1])`。 [sm100_hd256_2cta_fmha_forward.py 第 1450 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1450)

<a id="args-026cb327aac3af"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`mQ_qdl_`，`cute.select(self.qk_mma_tiler, mode=[0, 2])`。 [sm100_hd256_2cta_fmha_forward.py 第 855 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L855)

<a id="args-cf34ba9c0547c3"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`mV_dkl_`，`cute.select(self.pv_mma_tiler, mode=[1, 2])`。 [sm100_hd256_2cta_fmha_forward.py 第 886 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L886)

<a id="args-cae9fd3d386362"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`：`common_params.sPT`，`(1,)`。 [mla_decode_fp16.py 第 1601 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1601)

<a id="args-a9dd46db8ebd1d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_page_table`：`mPT`，`(1,)`。 [mla_decode_fp16.py 第 1600 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1600)

<a id="args-133a434bf874fa"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.mQL`，`mma_qk_tiler_mk`。 [mla_decode_fp16.py 第 1671 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1671)

<a id="args-a1da351fa1af55"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`qk_params.mQR`，`mma_qk_tiler_mk_rope`。 [mla_decode_fp16.py 第 1673 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1673)

<a id="args-778151cb685a60"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.load_tma`：`v_params.mCLT`，`(self.mma_pv_tiler[1], page_tile_size)`。 [mla_decode_fp16.py 第 1754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1754)

<a id="args-278da05bdc9a9b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.make_paged_tiled_tma_atom`：`g_tile`，`(cta_mn,)`。 [mla_decode_fp16.py 第 788 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L788)

<a id="args-5919e9f2cfe745"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.mQL`，`mma_qk_tiler_mk`。 [mla_decode_fp8.py 第 1826 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1826)

<a id="args-466dee44b8f194"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_qk`：`qk_params.mQR`，`mma_qk_tiler_mk_rope`。 [mla_decode_fp8.py 第 1828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1828)

<a id="args-2474813c0de896"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_tma_v`：`v_params.mCLT`，`(self.mma_pv_tiler[1], page_tile_size)`。 [mla_decode_fp8.py 第 1968 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1968)

<a id="args-2bf2711c259b7d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.make_paged_tiled_tma_atom`：`g_tile`，`(cta_mn,)`。 [mla_decode_fp8.py 第 899 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L899)

<a id="args-265987be69fe84"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_gmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 3053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L3053)

<a id="args-eb793801641149"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2967 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2967)

<a id="args-ebbe043999e078"></a> `BlockScaledContiguousGatherGroupedGemmKernel.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0, None]`，`epi_tile`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2953 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2953)

<a id="args-7926c39a22ee4e"></a> `BoundMMASm100.t2r_C`：`tAcc`，`epi_tile`。 [tensor_spec.py 第 654 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L654)

<a id="args-717487d8c9e95f"></a> `ChunkDeltaRuleFwdH._epilog_partition`：`gC_mnl`，`epi_tile`。 [chunk_delta_h_sm100.py 第 1714 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1714)

<a id="args-ca6082154165dd"></a> `ChunkDeltaRulePreScanFused._epilog_partition`：`gC_mnl`，`epi_tile`。 [pre_scan.py 第 173 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L173)

<a id="args-404d5fbd0405a9"></a> `ChunkGlaFwdO._epilog_partition`：`gC_mnl`，`epi_tile`。 [fwd_o_sm100.py 第 1402 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1402)

<a id="args-fcb021088ac952"></a> `CollectiveInverse.blockwise_16x16_to_32x32`：`mat`，`(16, 16)`。 [collective_inverse_hmma.py 第 187 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L187)

<a id="args-022e77075df58f"></a> `CollectiveInverse.blockwise_32x32_to_64x64`：`sT`，`(32, 32)`。 [collective_inverse_hmma.py 第 276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L276)

<a id="args-7c219ae75bef40"></a> `CollectiveInverse.blockwise_8x8_to_16x16`：`mat`，`(8, 8)`。 [collective_inverse_hmma.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L89)

<a id="args-a605af35e5a476"></a> `CollectiveInverse.run`：`sT`，`(16, 16)`。 [collective_inverse_hmma.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L389)

<a id="args-dda3eec1782913"></a> `CollectiveInverse.run`：`sT`，`(32, 32)`。 [collective_inverse_hmma.py 第 396 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L396)

<a id="args-58a35ebe1b97c9"></a> `CollectiveInverse.run`：`sT`，`(8, 8)`。 [collective_inverse_hmma.py 第 379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_inverse_hmma.py#L379)

<a id="args-7ab7d5e7fef470"></a> `DenseGemmKernel.epilog_tmem_copy_and_partition`：`gC_mnl[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm.py 第 893 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L893)

<a id="args-99f4ac70d34549"></a> `DenseGemmKernel.epilog_tmem_copy_and_partition`：`tAcc[(None, None), 0, 0]`，`epi_tile`。 [dense_gemm.py 第 882 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L882)

<a id="args-d23cd8d6cda739"></a> `DenseGemmKernel.epilogue`：`tCgC[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm.py 第 1083 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L1083)

<a id="args-f0c635323bc645"></a> `DenseGemmKernel.epilogue_tma_store`：`tCgC[(None, None), 0, 0, None, None, None]`，`epi_tile`。 [dense_gemm.py 第 986 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L986)

<a id="args-b105dbb2017454"></a> `EpilogueRole.partition_output`：`mO_qdl`，`cute.select(self.pv_mma_tiler, mode=[0, 1])`。 [epilogue.py 第 57 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L57)

<a id="args-c1c185678793e6"></a> `EpilogueRole.run`：`mO_qdl_`，`cute.select(self.pv_mma_tiler, mode=[0, 1])`。 [epilogue.py 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/epilogue.py#L142)

<a id="args-62af4a92253280"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`gdQaccum_`，`(self.tile_m * self.tile_hdim // self.dQaccum_reduce_stage,)`。 [flash_bwd_sm100.py 第 3524 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3524)

<a id="args-aa8884a8b2419c"></a> `FlashAttentionBackwardSm100.epilogue_dK_or_dV_tma`：`gdKV`，`(flat_epi_tile,)`。 [flash_bwd_sm100.py 第 3920 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3920)

<a id="args-9c664fd8681132"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`gdKaccum_`，`(sdKaccum_shape0,)`。 [flash_bwd_sm90.py 第 1715 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1715)

<a id="args-d2828257397e43"></a> `FlashAttentionBackwardSm90.epilogue_dKV`：`gdVaccum_`，`(sdVaccum_shape0,)`。 [flash_bwd_sm90.py 第 1717 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm90.py#L1717)

<a id="args-54974698aefa41"></a> `FlashAttentionForwardSm100.correction_loop`：`gO`，`(self.mma_tiler_pv[0] // self.cta_group_size,)`。 [flash_fwd_sm100.py 第 2563 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2563)

<a id="args-a790fb786fb1bd"></a> `FlashAttentionForwardSm100.correction_loop`：`gO`，`(self.mma_tiler_pv[0],)`。 [flash_fwd_sm100.py 第 2561 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L2561)

<a id="args-76be7310061076"></a> `FlashAttentionForwardSm100.epilogue_s2g`：`gO`，`(self.mma_tiler_pv[0] // self.cta_group_size,)`。 [flash_fwd_sm100.py 第 3079 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3079)

<a id="args-9e352196c144ff"></a> `FlashAttentionForwardSm100.epilogue_s2g`：`gO`，`(self.mma_tiler_pv[0],)`。 [flash_fwd_sm100.py 第 3077 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L3077)

<a id="args-42d2440d46cc43"></a> `FlashAttentionForwardSm100.load`：`gQ`，`(self.mma_tiler_qk[0],)`。 [flash_fwd_sm100.py 第 1383 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1383)

<a id="args-fe2f7849865058"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`gO`，`(self.mma_tiler_pv[0] // self.cta_group_size,)`。 [flash_fwd_sm100_trace.py 第 1999 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1999)

<a id="args-88ec6047fb7f05"></a> `FlashAttentionForwardSm100Simple.correction_loop`：`gO`，`(self.mma_tiler_pv[0],)`。 [flash_fwd_sm100_trace.py 第 1997 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1997)

<a id="args-715f538ea38c99"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`：`gO`，`(self.mma_tiler_pv[0] // self.cta_group_size,)`。 [flash_fwd_sm100_trace.py 第 2384 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2384)

<a id="args-d05b82efe09c03"></a> `FlashAttentionForwardSm100Simple.epilogue_s2g`：`gO`，`(self.mma_tiler_pv[0],)`。 [flash_fwd_sm100_trace.py 第 2382 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L2382)

<a id="args-7820ccfb5e8168"></a> `FlashAttentionForwardSm100Simple.load`：`gQ`，`(self.mma_tiler_qk[0],)`。 [flash_fwd_sm100_trace.py 第 1072 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1072)

[返回cute.flat_divide 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
