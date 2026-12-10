# pipeline.make_pipeline_state · 调用时的参数与作用域（1）

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0ae174612b5ceb"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [dense_gemm_bf16_fp4_blackwell.py 第 657 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L657)

<a id="args-7403e89910e2fd"></a> `BlackwellDenseGemmBf16Fp4Kernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [dense_gemm_bf16_fp4_blackwell.py 第 654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/cute_dsl/dense_gemm_bf16_fp4_blackwell.py#L654)

<a id="args-a035056ab99e15"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`pipeline.PipelineUserType.Consumer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1081 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1081)

<a id="args-d3d882f366e10b"></a> `BlackwellFusedMultiHeadAttentionBackwardDKDVKernel.dkdv_bwd`：`pipeline.PipelineUserType.Producer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 1084 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L1084)

<a id="args-43941f6d3f4aa3"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 798 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L798)

<a id="args-b37747a24213d2"></a> `BlackwellFusedMultiHeadAttentionBackwardDQKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_backward_dqkernel.py 第 801 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dqkernel.py#L801)

<a id="args-8d7ce664b18007"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_forward.py 第 722 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L722)

<a id="args-74c9dd52075ff9"></a> `BlackwellFusedMultiHeadAttentionForward.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_clc_stage`。 [sm100_hd256_2cta_fmha_forward.py 第 725 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_forward.py#L725)

<a id="args-3c79fd3143eb9e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_kv_stage`。 [mla_decode_fp16.py 第 1166 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1166)

<a id="args-0042369efc668e"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_pt_stage`。 [mla_decode_fp16.py 第 1079 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1079)

<a id="args-870864aad8aa7b"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_q_stage`。 [mla_decode_fp16.py 第 1163 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1163)

<a id="args-cb122e515b03d7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.mma_o_stage`。 [mla_decode_fp16.py 第 1258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1258)

<a id="args-83ed101612839c"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.mma_s_stage`。 [mla_decode_fp16.py 第 1249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1249)

<a id="args-13fe55def7b043"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.p_cor_stage`。 [mla_decode_fp16.py 第 1319 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1319)

<a id="args-e5654c4e6731e7"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.p_mma_stage`。 [mla_decode_fp16.py 第 1172 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1172)

<a id="args-c5d2a859e9f780"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_kv_stage`。 [mla_decode_fp16.py 第 1076 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1076)

<a id="args-a7b497b2c101f6"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_pt_stage`。 [mla_decode_fp16.py 第 1038 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1038)

<a id="args-1f1f889e5fea00"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_q_stage`。 [mla_decode_fp16.py 第 1073 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1073)

<a id="args-778a0c6dcd4e40"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.mma_o_stage`。 [mla_decode_fp16.py 第 1175 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1175)

<a id="args-d12de13628264f"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.mma_s_stage`。 [mla_decode_fp16.py 第 1169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1169)

<a id="args-47d0daff8bd9d5"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.p_cor_stage`。 [mla_decode_fp16.py 第 1255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1255)

<a id="args-9efbdc96ba844d"></a> `BlackwellMultiHeadLatentAttentionForwardFP16.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.p_mma_stage`。 [mla_decode_fp16.py 第 1252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp16.py#L1252)

<a id="args-3b104e9942befa"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_k_stage`。 [mla_decode_fp8.py 第 1276 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1276)

<a id="args-f92ceec3cf44ba"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_q_stage`。 [mla_decode_fp8.py 第 1273 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1273)

<a id="args-2afd63e9b366ce"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.load_v_stage`。 [mla_decode_fp8.py 第 1338 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1338)

<a id="args-e7c6c0c42ba65e"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.mma_o_stage`。 [mla_decode_fp8.py 第 1412 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1412)

<a id="args-080130cdbda14d"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 1403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1403)

<a id="args-70023a344d0f32"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.p_cor_stage`。 [mla_decode_fp8.py 第 1550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1550)

<a id="args-a0236afe40a0eb"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Consumer`，`self.p_mma_stage`。 [mla_decode_fp8.py 第 1341 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1341)

<a id="args-ac931ca1897849"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_k_stage`。 [mla_decode_fp8.py 第 1165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1165)

<a id="args-db0780795f5d2a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_q_stage`。 [mla_decode_fp8.py 第 1162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1162)

<a id="args-ac6803fc651968"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.load_v_stage`。 [mla_decode_fp8.py 第 1222 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1222)

<a id="args-66e2749f682b80"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.mma_o_stage`。 [mla_decode_fp8.py 第 1344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1344)

<a id="args-376e6ea655855a"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.mma_s_stage`。 [mla_decode_fp8.py 第 1279 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1279)

<a id="args-cbfaa4b700a89f"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.p_cor_stage`。 [mla_decode_fp8.py 第 1409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1409)

<a id="args-6644382d1bfa04"></a> `BlackwellMultiHeadLatentAttentionForwardFP8.split_kv_kernel`：`pipeline.PipelineUserType.Producer`，`self.p_mma_stage`。 [mla_decode_fp8.py 第 1406 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode_fp8.py#L1406)

<a id="args-0dcf50e6027a74"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_ab_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1880 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1880)

<a id="args-5e69bde3b29522"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2471 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2471)

<a id="args-e50676d194b1e1"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_tile_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1666 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1666)

<a id="args-20fc8091cf51ea"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_ab_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1662 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1662)

<a id="args-bde4c5433ec1bb"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 2151 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L2151)

<a id="args-fe6c7fe6e30738"></a> `BlockScaledContiguousGatherGroupedGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_tile_stage`。 [blockscaled_contiguous_gather_grouped_gemm_act_fusion.py 第 1489 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L1489)

<a id="args-3699b84f9daf10"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.m_stage`。 [delta_rule_cp_sm90.py 第 2173 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2173)

<a id="args-53fb68946149fe"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.n_stage`。 [delta_rule_cp_sm90.py 第 2176 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2176)

<a id="args-ce8d4d82bbfb5d"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.m_stage`。 [delta_rule_cp_sm90.py 第 2167 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2167)

<a id="args-b49b283a492499"></a> `CPDeltaRuleFixupSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.n_stage`。 [delta_rule_cp_sm90.py 第 2170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2170)

<a id="args-73c3d5aac6abce"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.alpha_stage`。 [delta_rule_cp_sm90.py 第 1455 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1455)

<a id="args-fda14386e87e54"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_cp_sm90.py 第 1446 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1446)

<a id="args-02e8660106181a"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.t_stage`。 [delta_rule_cp_sm90.py 第 1452 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1452)

<a id="args-ea234ec4ce3009"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`self.v_stage`。 [delta_rule_cp_sm90.py 第 1449 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1449)

<a id="args-4057f36a512b00"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.alpha_stage`。 [delta_rule_cp_sm90.py 第 1443 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1443)

<a id="args-b6c50dd26eed77"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.k_stage`。 [delta_rule_cp_sm90.py 第 1434 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1434)

<a id="args-977e7929ce0d90"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.t_stage`。 [delta_rule_cp_sm90.py 第 1440 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1440)

<a id="args-0b8128a791c305"></a> `CPDeltaRuleMNPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Producer`，`self.v_stage`。 [delta_rule_cp_sm90.py 第 1437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L1437)

<a id="args-6856c5d677508e"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.alpha_beta_stage`。 [delta_rule_cp_sm90.py 第 2713 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2713)

<a id="args-10a8410f4419c7"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_cp_sm90.py 第 2701 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2701)

<a id="args-f6369dbfbb7fee"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.q_stage`。 [delta_rule_cp_sm90.py 第 2698 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2698)

<a id="args-084b11196585a5"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.t_stage`。 [delta_rule_cp_sm90.py 第 2704 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2704)

<a id="args-af79998e85ee33"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Producer`，`self.kk_stage`。 [delta_rule_cp_sm90.py 第 2710 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2710)

<a id="args-e123b3a12e2adc"></a> `CPDeltaRulePrefillSm90.run_aux_math_role`：`pipeline.PipelineUserType.Producer`，`self.qk_stage`。 [delta_rule_cp_sm90.py 第 2707 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2707)

<a id="args-a1e4f6332db15f"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.alpha_beta_stage`。 [delta_rule_cp_sm90.py 第 2843 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2843)

<a id="args-6ea991c8de1b11"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_cp_sm90.py 第 2828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2828)

<a id="args-a9b5102f043d26"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.kk_stage`。 [delta_rule_cp_sm90.py 第 2840 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2840)

<a id="args-b31d318124681a"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.q_stage`。 [delta_rule_cp_sm90.py 第 2825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2825)

<a id="args-21e50ddcd07a7f"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.qk_stage`。 [delta_rule_cp_sm90.py 第 2837 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2837)

[返回pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
