# pipeline.make_pipeline_state · 调用时的参数与作用域（2）

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-57c811c08d0074"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Consumer`，`self.v_stage`。 [delta_rule_cp_sm90.py 第 2831 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2831)

<a id="args-46e6784d18fd13"></a> `CPDeltaRulePrefillSm90.run_cp_state_math_role`：`pipeline.PipelineUserType.Producer`，`self.o_stage`。 [delta_rule_cp_sm90.py 第 2834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2834)

<a id="args-d0e62106fe408a"></a> `CPDeltaRulePrefillSm90.run_load_t_role`：`pipeline.PipelineUserType.Producer`，`self.t_stage`。 [delta_rule_cp_sm90.py 第 2467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L2467)

<a id="args-55ec292550ba42"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Consumer`，`1`。 [delta_rule_cp_sm90.py 第 359 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L359)

<a id="args-37a7bce45d9012"></a> `CPDeltaRuleTPrecomputeSm90.kernel`：`pipeline.PipelineUserType.Producer`，`1`。 [delta_rule_cp_sm90.py 第 353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L353)

<a id="args-85e47925da6707"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Consumer`，`1`。 [chunk_wy_dqkg_sm100.py 第 1638 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1638)

<a id="args-38e8df8d3e653b"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Consumer`，`self.a_stage`。 [chunk_wy_dqkg_sm100.py 第 2406 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2406)

<a id="args-38f7d3028880aa"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Consumer`，`self.kloop_stage`。 [chunk_wy_dqkg_sm100.py 第 1639 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1639)

<a id="args-a5766e5839795c"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Consumer`，`self.mma_stage`。 [chunk_wy_dqkg_sm100.py 第 1640 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1640)

<a id="args-f41186b1457520"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Consumer`，`self.vloop_stage`。 [chunk_wy_dqkg_sm100.py 第 2407 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2407)

<a id="args-f22a88e81755c4"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Producer`，`1`。 [chunk_wy_dqkg_sm100.py 第 2714 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2714)

<a id="args-60763ade25c576"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Producer`，`self.a_stage`。 [chunk_wy_dqkg_sm100.py 第 2185 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2185)

<a id="args-8822593025f39e"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Producer`，`self.kloop_stage`。 [chunk_wy_dqkg_sm100.py 第 1645 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1645)

<a id="args-0e4864cfbba694"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Producer`，`self.mma_stage`。 [chunk_wy_dqkg_sm100.py 第 1652 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L1652)

<a id="args-4bc390995ea2e9"></a> `ChunkKdaBwdWyDqkgFused.kernel`：`pipeline.PipelineUserType.Producer`，`self.vloop_stage`。 [chunk_wy_dqkg_sm100.py 第 2186 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L2186)

<a id="args-6754a1d8b704df"></a> `CollectiveStoreTma.run`：`pipeline.PipelineUserType.Consumer`，`o_stage`。 [collective_store_tma.py 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/collective_store_tma.py#L212)

<a id="args-0a62e8eae1f6a4"></a> `DenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1162)

<a id="args-9c208ee3a5cf8f"></a> `DenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_gemm.py 第 560 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L560)

<a id="args-2198a0eb62e1be"></a> `DenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1159 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1159)

<a id="args-517d45359fc637"></a> `DenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [dense_gemm.py 第 557 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L557)

<a id="args-3b96dbb3e74d90"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_k`。 [_fwd_d512_sm90.py 第 1062 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1062)

<a id="args-00220f22682edb"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_q`。 [_fwd_d512_sm90.py 第 1059 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1059)

<a id="args-5d39905fdaf271"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_v`。 [_fwd_d512_sm90.py 第 1065 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1065)

<a id="args-807132fc5c0a80"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`pipeline.PipelineUserType.Producer`，`self.num_stages_p`。 [_fwd_d512_sm90.py 第 1074 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1074)

<a id="args-05cd85dc3e60bd"></a> `FFPAAttnFwdSm90SplitD.mma_wg1`：`pipeline.PipelineUserType.Producer`，`self.num_stages_sP_buf`。 [_fwd_d512_sm90.py 第 1070 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1070)

<a id="args-d1793712161b39"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_p`。 [_fwd_d512_sm90.py 第 1557 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1557)

<a id="args-f3f5794fcb765d"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_sP_buf`。 [_fwd_d512_sm90.py 第 1553 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1553)

<a id="args-6daf81acca9870"></a> `FFPAAttnFwdSm90SplitD.mma_wg2`：`pipeline.PipelineUserType.Consumer`，`self.num_stages_v`。 [_fwd_d512_sm90.py 第 1548 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L1548)

<a id="args-abd62b75cfca51"></a> `FFPAAttnFwdSm90SplitD.producer`：`pipeline.PipelineUserType.Producer`，`self.num_stages_k`。 [_fwd_d512_sm90.py 第 861 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L861)

<a id="args-8e27a90df99ea9"></a> `FFPAAttnFwdSm90SplitD.producer`：`pipeline.PipelineUserType.Producer`，`self.num_stages_q`。 [_fwd_d512_sm90.py 第 858 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L858)

<a id="args-620c472aa490eb"></a> `FFPAAttnFwdSm90SplitD.producer`：`pipeline.PipelineUserType.Producer`，`self.num_stages_v`。 [_fwd_d512_sm90.py 第 864 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_fwd_d512_sm90.py#L864)

<a id="args-5cbe8d7e6c93bb"></a> `FlashAttentionBackwardSm100.compute_loop`：`cutlass.pipeline.PipelineUserType.Consumer`，`1`。 [flash_bwd_sm100.py 第 2955 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2955)

<a id="args-517edf47e8f821"></a> `FlashAttentionBackwardSm100.compute_loop`：`cutlass.pipeline.PipelineUserType.Consumer`，`self.dO_stage`。 [flash_bwd_sm100.py 第 2968 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2968)

<a id="args-293326f1a8932a"></a> `FlashAttentionBackwardSm100.compute_loop`：`cutlass.pipeline.PipelineUserType.Producer`，`1`。 [flash_bwd_sm100.py 第 2959 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2959)

<a id="args-a53d89e8ce6199"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`cutlass.pipeline.PipelineUserType.Consumer`，`1`。 [flash_bwd_sm100.py 第 3505 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3505)

<a id="args-126bf92255fc3a"></a> `FlashAttentionBackwardSm100.dQacc_reduce`：`pipeline.PipelineUserType.Producer`，`self.sdQaccum_stage`。 [flash_bwd_sm100.py 第 3508 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L3508)

<a id="args-8d415ab5dd8967"></a> `FlashAttentionForwardSm100.load`：`pipeline.PipelineUserType.Producer`，`self.kv_stage`。 [flash_fwd_sm100.py 第 1371 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1371)

<a id="args-0d1a09f59c4720"></a> `FlashAttentionForwardSm100.mma`：`pipeline.PipelineUserType.Consumer`，`self.kv_stage`。 [flash_fwd_sm100.py 第 1703 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100.py#L1703)

<a id="args-cea70e68d7ae27"></a> `FlashAttentionForwardSm100Simple.load`：`pipeline.PipelineUserType.Producer`，`self.kv_stage`。 [flash_fwd_sm100_trace.py 第 1060 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1060)

<a id="args-3d10f22f03dade"></a> `FlashAttentionForwardSm100Simple.mma`：`pipeline.PipelineUserType.Consumer`，`self.kv_stage`。 [flash_fwd_sm100_trace.py 第 1318 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/fa4/flash_attn_local/cute/flash_fwd_sm100_trace.py#L1318)

<a id="args-6b20174d877a34"></a> `FlashAttentionForwardSm90.load`：`pipeline.PipelineUserType.Producer`，`self.num_stages`。 [flash_fwd_sm90.py 第 671 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L671)

<a id="args-96ace82e339d0f"></a> `FlashAttentionForwardSm90.mma`：`pipeline.PipelineUserType.Consumer`，`self.num_stages`。 [flash_fwd_sm90.py 第 997 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_sm90.py#L997)

<a id="args-c91178be85ba07"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`Consumer`，`stages=self.num_stages_Oi`。 [flash_fwd_mla_sm100.py 第 2947 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2947)

<a id="args-329b2721e01c2d"></a> `FlashAttentionMLAForwardSm100.correction_loop`：`Consumer`，`stages=self.num_stages_sm_stats`。 [flash_fwd_mla_sm100.py 第 2949 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2949)

<a id="args-f8c35c26bf461d"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.sched_stages`。 [flash_fwd_mla_sm100.py 第 1010 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1010)

<a id="args-c80e6fddfd5140"></a> `FlashAttentionMLAForwardSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.sched_stages`。 [flash_fwd_mla_sm100.py 第 1013 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1013)

<a id="args-2f4fde70550a54"></a> `FlashAttentionMLAForwardSm100.load`：`Producer`，`stages=self.num_stages_K`。 [flash_fwd_mla_sm100.py 第 1878 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1878)

<a id="args-09689c18ec52ed"></a> `FlashAttentionMLAForwardSm100.load`：`Producer`，`stages=self.num_stages_Q`。 [flash_fwd_mla_sm100.py 第 1874 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1874)

<a id="args-6fde947bddd0c3"></a> `FlashAttentionMLAForwardSm100.load`：`Producer`，`stages=self.num_stages_Qv`。 [flash_fwd_mla_sm100.py 第 1875 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1875)

<a id="args-55ddaf6febc538"></a> `FlashAttentionMLAForwardSm100.load`：`Producer`，`stages=self.num_stages_V`。 [flash_fwd_mla_sm100.py 第 1879 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1879)

<a id="args-79837bd46627b5"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`Producer`，`stages=self.num_stages_K`。 [flash_fwd_mla_sm100.py 第 1403 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1403)

<a id="args-22eb869274848a"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`Producer`，`stages=self.num_stages_V`。 [flash_fwd_mla_sm100.py 第 1404 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1404)

<a id="args-18fca6489eb2d2"></a> `FlashAttentionMLAForwardSm100.load_cpasync`：`Producer`，`stages=self.num_stages_bitmask`。 [flash_fwd_mla_sm100.py 第 1406 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1406)

<a id="args-cce16fde91cdc9"></a> `FlashAttentionMLAForwardSm100.mma`：`Consumer`，`stages=self.num_stages_K`。 [flash_fwd_mla_sm100.py 第 2274 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2274)

<a id="args-65492f53e09ec0"></a> `FlashAttentionMLAForwardSm100.mma`：`Consumer`，`stages=self.num_stages_P`。 [flash_fwd_mla_sm100.py 第 2278 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2278)

<a id="args-0de2de654a63c5"></a> `FlashAttentionMLAForwardSm100.mma`：`Consumer`，`stages=self.num_stages_Q`。 [flash_fwd_mla_sm100.py 第 2273 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2273)

<a id="args-e25415b786dbdd"></a> `FlashAttentionMLAForwardSm100.mma`：`Consumer`，`stages=self.num_stages_Qv`。 [flash_fwd_mla_sm100.py 第 2275 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2275)

<a id="args-1957435fff8ac7"></a> `FlashAttentionMLAForwardSm100.mma`：`Consumer`，`stages=self.num_stages_V`。 [flash_fwd_mla_sm100.py 第 2276 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2276)

<a id="args-8c718b37bffe04"></a> `FlashAttentionMLAForwardSm100.mma`：`Producer`，`stages=self.num_stages_Oi`。 [flash_fwd_mla_sm100.py 第 2279 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2279)

<a id="args-accb4b969ad71f"></a> `FlashAttentionMLAForwardSm100.mma`：`Producer`，`stages=self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 2277 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2277)

<a id="args-8a970dfb0a11bf"></a> `FlashAttentionMLAForwardSm100.relay`：`Consumer`，`stages=self.num_stages_K`。 [flash_fwd_mla_sm100.py 第 1289 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1289)

<a id="args-5681cfac1ab453"></a> `FlashAttentionMLAForwardSm100.relay`：`Consumer`，`stages=self.num_stages_V`。 [flash_fwd_mla_sm100.py 第 1293 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1293)

<a id="args-cd875f44e79143"></a> `FlashAttentionMLAForwardSm100.relay`：`Producer`，`stages=self.num_stages_K`。 [flash_fwd_mla_sm100.py 第 1288 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1288)

<a id="args-ae6360d482a874"></a> `FlashAttentionMLAForwardSm100.relay`：`Producer`，`stages=self.num_stages_V`。 [flash_fwd_mla_sm100.py 第 1292 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L1292)

<a id="args-440bfda82e116a"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`Consumer`，`stages=self.num_stages_S`。 [flash_fwd_mla_sm100.py 第 2556 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2556)

[返回pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
