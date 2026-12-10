# cute.make_identity_tensor · 调用时的参数与作用域（1）

生成携带逻辑坐标的 tensor，便于边缘谓词比较。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-e1d7026a565e7d"></a> `AddRMSNormFP4QuantKernel.kernel`：`mX.shape`。 [add_rmsnorm_fp4quant.py 第 443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L443)

<a id="args-b09cd5e26fe061"></a> `AttentionMask.apply_mask`：`acc_shape if not self.swap_AB else acc_shape[::-1]`。 [mask.py 第 195 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L195)

<a id="args-652fff0a9a0503"></a> `AttentionMask.apply_mask_sm100`：`acc_shape if not self.swap_AB else acc_shape[::-1]`。 [mask.py 第 638 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L638)

<a id="args-816d9815644984"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.compute`：`cute.select(self.cta_tiler, mode=[1, 0])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2521 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2521)

<a id="args-8fda373b4aa673"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue`：`(self.cta_tiler[1], self.cta_tiler[2])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2920 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2920)

<a id="args-f4a2a19cd41785"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.epilogue_clear`：`(self.cta_tiler[1], self.cta_tiler[2])`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 2819 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L2819)

<a id="args-7be0440c5fd9ba"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.dQ_epilogue`：`epi_tile`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 2223 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L2223)

<a id="args-d07b09c0944a5a"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(self.dov_mma_tiler[0], self.dov_mma_tiler[1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1886 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1886)

<a id="args-14a3834591df58"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1880 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1880)

<a id="args-45c6d2bfaf2ab8"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`mdQ_qdl_eff.shape`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 1993 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L1993)

<a id="args-f8d2eb739f839f"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [sm100_hd256_2cta_fmha_forward.py 第 1349 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1349)

<a id="args-5c6f00e4e7b744"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`mO_qdl_eff.shape`。 [sm100_hd256_2cta_fmha_forward.py 第 1454 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L1454)

<a id="args-a55db97a4dcd00"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape`。 [mla_decode_fp16.py 第 2966 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2966)

<a id="args-1005a410354630"></a> `BlackwellMultiHeadLatentAttentionForwardFP16._tmem_load_partition`：`common_params.mO.shape`。 [mla_decode_fp16.py 第 2991 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2991)

<a id="args-bb904bf3bb01bc"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape`。 [mla_decode_fp16.py 第 3248 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3248)

<a id="args-a044a456747101"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.epilogue`：`epilogue_params.mLSE.shape`。 [mla_decode_fp16.py 第 3224 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3224)

<a id="args-b6886ee2706eb0"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.exchange_p_cor_metadata`：`tCor.shape`。 [mla_decode_fp16.py 第 2565 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2565)

<a id="args-130ccff2f11b69"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.get_correction_factor`：`tCor.shape`。 [mla_decode_fp16.py 第 3040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L3040)

<a id="args-685a4b2dde03c7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.softmax`：`cute.select(cta_qk_tiler, mode=[0, 1])`。 [mla_decode_fp16.py 第 2667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L2667)

<a id="args-55fbe23ad48569"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape`。 [mla_decode_fp8.py 第 3392 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3392)

<a id="args-a4503ece21bc99"></a> `BlackwellMultiHeadLatentAttentionForwardFP8._tmem_load_partition`：`common_params.mO.shape`。 [mla_decode_fp8.py 第 3417 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3417)

<a id="args-d821168907a3b5"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape`。 [mla_decode_fp8.py 第 3674 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3674)

<a id="args-037bbc0c7925f4"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.epilogue`：`epilogue_params.mLSE.shape`。 [mla_decode_fp8.py 第 3650 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3650)

<a id="args-d4a4d73512a0c2"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.exchange_p_cor_metadata`：`tCor.shape`。 [mla_decode_fp8.py 第 2739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2739)

<a id="args-1c4b04d228ead8"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.get_correction_factor`：`tCor.shape`。 [mla_decode_fp8.py 第 3466 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3466)

<a id="args-97464a34efc853"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.init_p_cor_metadata`：`init_tCor.shape`。 [mla_decode_fp8.py 第 2809 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2809)

<a id="args-402efb131f4e9a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.load_other_group_metadata`：`tCor.shape`。 [mla_decode_fp8.py 第 2876 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2876)

<a id="args-eaf7fb345aa4ce"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.softmax`：`cute.select(cta_qk_tiler, mode=[0, 1])`。 [mla_decode_fp8.py 第 3015 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L3015)

<a id="args-60baf29bc39476"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.store_p_cor_row_sum`：`tCor.shape`。 [mla_decode_fp8.py 第 2918 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L2918)

<a id="args-9ae4484361fcf8"></a> `CPDeltaRuleMNPrecomputeSm90.compute_loop_body`：`(self.D, self.BLK)`。 [delta_rule_cp_sm90.py 第 831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L831)

<a id="args-fcae7ae8b763a0"></a> `CPDeltaRuleMNPrecomputeSm90.run_math_role`：`(self.D, self.D)`。 [delta_rule_cp_sm90.py 第 1077 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1077)

<a id="args-f806d28467a49d"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`(self.BLK_Q, self.BLK_KV)`。 [delta_rule_cp_sm90.py 第 2694 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2694)

<a id="args-19152de9cd582c"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`(self.BLK, self.BLK)`。 [delta_rule_cp_sm90.py 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L418)

<a id="args-60240e438f9d98"></a> `CPDeltaRuleTPrecomputeSm90.store_t_to_gmem`：`(self.BLK, self.BLK)`。 [delta_rule_cp_sm90.py 第 185 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L185)

<a id="args-0d9494e6c1d5a3"></a> `ChunkDeltaRuleFwdH.kernel`：`(self.BV, self.BT)`。 [chunk_delta_h_sm100.py 第 1591 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1591)

<a id="args-4f437ea3657153"></a> `ChunkDeltaRuleFwdH.kernel`：`h_tile`。 [chunk_delta_h_sm100.py 第 1274 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1274)

<a id="args-4276b109c79de6"></a> `ChunkDeltaRuleFwdH.kernel`：`vnew_tile`。 [chunk_delta_h_sm100.py 第 1269 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_delta_h_sm100.py#L1269)

<a id="args-86588099cc8450"></a> `ChunkDeltaRulePreScanFused.kernel`：`h_tile`。 [pre_scan.py 第 842 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L842)

<a id="args-7d7d09228e2b21"></a> `ChunkDeltaRulePreScanFused.kernel`：`vnew_tile`。 [pre_scan.py 第 838 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/cp/pre_scan.py#L838)

<a id="args-0bfc1a54f87b4e"></a> `ChunkGlaFwdO.kernel`：`(self.BT, self.BV)`。 [fwd_o_sm100.py 第 986 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L986)

<a id="args-6b1e6a19e6f9af"></a> `ChunkGlaFwdO.kernel`：`qg_tile`。 [fwd_o_sm100.py 第 1166 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1166)

<a id="args-c0da9c520376e5"></a> `ChunkGlaFwdO.kernel`：`tCrAM_tmem.layout.shape`。 [fwd_o_sm100.py 第 1198 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/fwd_o_sm100.py#L1198)

<a id="args-bf0a2fc7baaaaf"></a> `ColVecLoad.begin`：`tile_dim`。 [epi_ops.py 第 434 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L434)

<a id="args-79b1e3ad6dd190"></a> `ColVecReduce.end_loop`：`(tile_M, tile_N)`。 [epi_ops.py 第 937 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L937)

<a id="args-79b64aa836db02"></a> `CorrectionRole.epilog`：`pv_tiled_mma_shape`。 [correction.py 第 188 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L188)

<a id="args-b4cafb77e89349"></a> `CorrectionRole.rescale`：`pv_tiled_mma_shape`。 [correction.py 第 100 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L100)

<a id="args-4f05f1a0777ecd"></a> `CorrectionRole.run`：`(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [correction.py 第 299 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/correction.py#L299)

<a id="args-97b7a7c38ddbda"></a> `CpasyncGatherKVManager.load_X`：`(cta_tile_n, head_dim)`。 [topk_gather_kv.py 第 237 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/topk_gather_kv.py#L237)

<a id="args-606a6057d9b614"></a> `CrossEntropy.kernel`：`shape`。 [cross_entropy.py 第 134 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L134)

<a id="args-fbe7986fbdf4ba"></a> `CrossEntropyBackward.kernel`：`shape`。 [cross_entropy.py 第 486 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L486)

<a id="args-ccfeb5654a1713"></a> `DenseGemmKernel.kernel`：`(self.tile_shape_mnk[1], self.tile_shape_mnk[0])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1113 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1113)

<a id="args-056c691004f043"></a> `DenseGemmKernel.kernel`：`cute.shape(directA_mkl)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1053 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1053)

<a id="args-97336bd0f8d4e1"></a> `DenseGemmKernel.kernel`：`cute.shape(directB_nkl)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1059 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1059)

<a id="args-8a11f3fccb1316"></a> `DenseGemmKernel.kernel`：`cute.shape(directSFA_mkl)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1065 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1065)

<a id="args-bad7c712046562"></a> `DenseGemmKernel.kernel`：`cute.shape(directSFB_nkl)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1071 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1071)

<a id="args-f35f6815ff79ea"></a> `DenseGemmKernel.kernel`：`cute.slice_(self.tile_shape_mnk, (None, None, 0))`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1652 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1652)

<a id="args-0d4aa873c6c97f"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_m_tile`：`(self.tile_m, self.d_chunk)`。 [_dkdv_generic_sm80.py 第 798 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L798)

<a id="args-2961c17e61f9b9"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.load_n_tile`：`(self.tile_n, self.d_chunk)`。 [_dkdv_generic_sm80.py 第 816 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L816)

<a id="args-7dd2006158d493"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.make_p_and_ds`：`(self.tile_n, self.tile_m)`。 [_dkdv_generic_sm80.py 第 723 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L723)

<a id="args-7487e3cf03b214"></a> `FFPAAttnBwdDKDVSm80SplitDGeneric.store_dkdv_tile`：`(self.tile_n, self.d_chunk)`。 [_dkdv_generic_sm80.py 第 886 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dkdv_generic_sm80.py#L886)

<a id="args-b34ec5d2496f1b"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_m_tile`：`(self.tile_m, self.d_chunk)`。 [_dq_generic_sm80.py 第 680 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L680)

<a id="args-7a3d23929d2bb7"></a> `FFPAAttnBwdDQSm80SplitDGeneric.load_n_tile`：`(self.tile_n, self.d_chunk)`。 [_dq_generic_sm80.py 第 698 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L698)

<a id="args-cd0fc144b63c90"></a> `FFPAAttnBwdDQSm80SplitDGeneric.make_ds`：`(self.tile_m, self.tile_n)`。 [_dq_generic_sm80.py 第 612 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L612)

<a id="args-4dfc54a125d1fe"></a> `FFPAAttnBwdDQSm80SplitDGeneric.store_dq_tile`：`(self.tile_m, self.d_chunk)`。 [_dq_generic_sm80.py 第 759 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_dq_generic_sm80.py#L759)

<a id="args-eab6727088e014"></a> `FFPAAttnBwdPreprocess.kernel`：`blk_shape`。 [_bwd_preprocess.py 第 284 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_bwd_preprocess.py#L284)

[返回cute.make_identity_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
