# pipeline.make_pipeline_state · 调用时的参数与作用域（4）

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-94492fe4a068a9"></a> `SSDKernel._warp_pre_intra`：`pipeline.PipelineUserType.Consumer`，`self.input_stages`。 [ssd_kernel.py 第 2282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2282)

<a id="args-ffd5ea71672279"></a> `SSDKernel._warp_pre_intra`：`pipeline.PipelineUserType.Consumer`，`self.intra1_acc_stages`。 [ssd_kernel.py 第 2285 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2285)

<a id="args-19792b7ba40a34"></a> `SSDKernel._warp_pre_intra`：`pipeline.PipelineUserType.Producer`，`self.internal_stages`。 [ssd_kernel.py 第 2289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2289)

<a id="args-214f0c5acec3ea"></a> `SSDKernel._warp_tma_b_c`：`pipeline.PipelineUserType.Producer`，`self.input_stages`。 [ssd_kernel.py 第 2990 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2990)

<a id="args-1351f716569818"></a> `SSDKernel._warp_tma_x_deltas`：`pipeline.PipelineUserType.Producer`，`self.initial_state_load_stages`。 [ssd_kernel.py 第 2780 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2780)

<a id="args-9db127f82f194c"></a> `SSDKernel._warp_tma_x_deltas`：`pipeline.PipelineUserType.Producer`，`self.input_stages`。 [ssd_kernel.py 第 2767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2767)

<a id="args-bb8a0c7030b56d"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_ab_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1675 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1675)

<a id="args-e9d75934b057f6"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1974 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1974)

<a id="args-2f28bc5579645c"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_meta_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1981 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1981)

<a id="args-ce425f281e6331"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_tile_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1486 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1486)

<a id="args-f5c99562a6677e"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_ab_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1482 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1482)

<a id="args-17ab5e47316665"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1678 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1678)

<a id="args-08c70ba003e6bb"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_meta_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1875 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1875)

<a id="args-88a6a49bb697a0"></a> `Sm100BlockScaledContiguousGroupedGemmFinalizeFusionKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_tile_stage`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 1381 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L1381)

<a id="args-721f079a6e8981"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_ab_stage`。 [dense_blockscaled_gemm_sm100.py 第 1138 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1138)

<a id="args-72eba5c4c135f3"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm100.py 第 1364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1364)

<a id="args-5d194d4bacf018"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_ab_stage`。 [dense_blockscaled_gemm_sm100.py 第 922 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L922)

<a id="args-a96453ef5e07b4"></a> `Sm100BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm100.py 第 1141 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm100.py#L1141)

<a id="args-e7bc642d7154b3"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm103.py 第 1563 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1563)

<a id="args-a4f343861c04b0"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [dense_blockscaled_gemm_sm103.py 第 1182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L1182)

<a id="args-2f765f3981a572"></a> `_FullyFusedDeltaRuleSm120.run_load_alpha_role`：`pipeline.PipelineUserType.Producer`，`self.alpha_beta_stage`。 [delta_rule_sm120.py 第 1109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1109)

<a id="args-e6f9b7b684c946"></a> `_FullyFusedDeltaRuleSm120.run_load_beta_role`：`pipeline.PipelineUserType.Producer`，`self.alpha_beta_stage`。 [delta_rule_sm120.py 第 1145 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1145)

<a id="args-6cb19e4d27bbf2"></a> `_FullyFusedDeltaRuleSm120.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.k_stage`。 [delta_rule_sm120.py 第 1062 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1062)

<a id="args-7c6d5a293e2ec7"></a> `_FullyFusedDeltaRuleSm120.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.q_stage`。 [delta_rule_sm120.py 第 1059 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1059)

<a id="args-ddeaace0585c61"></a> `_FullyFusedDeltaRuleSm120.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.v_stage`。 [delta_rule_sm120.py 第 1065 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1065)

<a id="args-d4716cac374909"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`pipeline.PipelineUserType.Consumer`，`self.alpha_beta_stage`。 [delta_rule_sm120.py 第 1214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1214)

<a id="args-ce31ca906c48ff"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_sm120.py 第 1205 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1205)

<a id="args-715dbc36d85282"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`pipeline.PipelineUserType.Consumer`，`self.q_stage`。 [delta_rule_sm120.py 第 1202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1202)

<a id="args-a9f001af8e871c"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`pipeline.PipelineUserType.Consumer`，`self.v_stage`。 [delta_rule_sm120.py 第 1208 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1208)

<a id="args-35d9d308525ebe"></a> `_FullyFusedDeltaRuleSm120.run_math_role`：`pipeline.PipelineUserType.Producer`，`self.o_stage`。 [delta_rule_sm120.py 第 1211 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L1211)

<a id="args-c4dafcbaa4311f"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.alpha_beta_stage`。 [delta_rule_sm90.py 第 1641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1641)

<a id="args-478a02c1f0198d"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_sm90.py 第 1632 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1632)

<a id="args-68959992de5dde"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`pipeline.PipelineUserType.Consumer`，`self.q_stage`。 [delta_rule_sm90.py 第 1629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1629)

<a id="args-ac39c2ac901156"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`pipeline.PipelineUserType.Producer`，`self.kk_stage`。 [delta_rule_sm90.py 第 1638 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1638)

<a id="args-b20dd171f23419"></a> `_FullyFusedDeltaRuleSm90.run_aux_math_role`：`pipeline.PipelineUserType.Producer`，`self.qk_stage`。 [delta_rule_sm90.py 第 1635 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1635)

<a id="args-95df5ce1d5306c"></a> `_FullyFusedDeltaRuleSm90.run_load_alpha_role`：`pipeline.PipelineUserType.Producer`，`self.alpha_beta_stage`。 [delta_rule_sm90.py 第 1063 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1063)

<a id="args-53fadd82738cb8"></a> `_FullyFusedDeltaRuleSm90.run_load_beta_role`：`pipeline.PipelineUserType.Producer`，`self.alpha_beta_stage`。 [delta_rule_sm90.py 第 1099 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1099)

<a id="args-208118b1d059f8"></a> `_FullyFusedDeltaRuleSm90.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.k_stage`。 [delta_rule_sm90.py 第 1016 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1016)

<a id="args-b1064a5276dbff"></a> `_FullyFusedDeltaRuleSm90.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.q_stage`。 [delta_rule_sm90.py 第 1013 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1013)

<a id="args-a7a59bba33ed0c"></a> `_FullyFusedDeltaRuleSm90.run_load_qkv_role`：`pipeline.PipelineUserType.Producer`，`self.v_stage`。 [delta_rule_sm90.py 第 1019 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1019)

<a id="args-1ed01aa48ac96a"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.alpha_beta_stage`。 [delta_rule_sm90.py 第 1174 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1174)

<a id="args-e3738183df389a"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.k_stage`。 [delta_rule_sm90.py 第 1159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1159)

<a id="args-733da6be58b600"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.kk_stage`。 [delta_rule_sm90.py 第 1171 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1171)

<a id="args-5f792aa7b77c49"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.q_stage`。 [delta_rule_sm90.py 第 1156 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1156)

<a id="args-011dbf7704b8c6"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.qk_stage`。 [delta_rule_sm90.py 第 1168 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1168)

<a id="args-fe794b426111a3"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.v_stage`。 [delta_rule_sm90.py 第 1162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1162)

<a id="args-72cc4f097d8161"></a> `_FullyFusedDeltaRuleSm90.run_state_math_role`：`pipeline.PipelineUserType.Producer`，`self.o_stage`。 [delta_rule_sm90.py 第 1165 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1165)

<a id="args-b13ff065c7feb9"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_Q_stage`。 [flash_bwd_mla_dk_sm100.py 第 797 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L797)

<a id="args-9612cda7a4a46f"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [flash_bwd_mla_dk_sm100.py 第 885 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L885)

<a id="args-a528ab2aad0337"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_clc_stage`。 [flash_bwd_mla_dk_sm100.py 第 545 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L545)

<a id="args-4f4675d7b2c552"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_Q_stage`。 [flash_bwd_mla_dk_sm100.py 第 684 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L684)

<a id="args-83c7e6d243b246"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [flash_bwd_mla_dk_sm100.py 第 794 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L794)

<a id="args-a39fc2575254ba"></a> `dKGemmKernel.kernel`：`pipeline.PipelineUserType.ProducerConsumer`，`self.num_clc_stage`。 [flash_bwd_mla_dk_sm100.py 第 760 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dk_sm100.py#L760)

<a id="args-aa53cdf8c01800"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`1`。 [flash_bwd_mla_dq_dqv_sm100.py 第 766 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L766)

<a id="args-13cf692b07ce4b"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_acc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1040 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1040)

<a id="args-ca13ce411d945a"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_clc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 585 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L585)

<a id="args-40d62fbfa359b0"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`stages=self.num_stages_KV`。 [flash_bwd_mla_dq_dqv_sm100.py 第 878 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L878)

<a id="args-d2f019313bf5b5"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`stages=self.num_stages_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 875 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L875)

<a id="args-5337f8b5ce6f32"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`1`。 [flash_bwd_mla_dq_dqv_sm100.py 第 1043 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L1043)

<a id="args-c95494bd7d1790"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_stages_acc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 881 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L881)

<a id="args-9e07e815274a9b"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`stages=self.num_stages_KV`。 [flash_bwd_mla_dq_dqv_sm100.py 第 769 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L769)

<a id="args-6458fb74efeeaf"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`stages=self.num_stages_dS`。 [flash_bwd_mla_dq_dqv_sm100.py 第 699 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L699)

<a id="args-fda7e0ad355163"></a> `dQdQvGemmKernel.kernel`：`pipeline.PipelineUserType.ProducerConsumer`，`self.num_stages_clc`。 [flash_bwd_mla_dq_dqv_sm100.py 第 740 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_dq_dqv_sm100.py#L740)

<a id="args-8164d3dac9a744"></a> `kernel`：`pipeline.PipelineUserType.Consumer`，`ab_stages`。 [dense_gemm_7min.py 第 222 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_7min.py#L222)

<a id="args-3b91838361b7f8"></a> `kernel`：`pipeline.PipelineUserType.Consumer`，`acc_stage`。 [dense_gemm_6.py 第 259 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_6.py#L259)

[返回pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
