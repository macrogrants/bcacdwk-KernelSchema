# pipeline.make_pipeline_state · 调用时的参数与作用域（3）

创建带 stage 位置与 phase 的 producer/consumer 游标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-dbb7e2ef361f71"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`Consumer`，`stages=self.num_stages_bitmask`。 [flash_fwd_mla_sm100.py 第 2561 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2561)

<a id="args-e2ff3c9dfe0404"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`Producer`，`stages=self.num_stages_P`。 [flash_fwd_mla_sm100.py 第 2557 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2557)

<a id="args-88e44b2b2e958d"></a> `FlashAttentionMLAForwardSm100.softmax_loop`：`Producer`，`stages=self.num_stages_sm_stats`。 [flash_fwd_mla_sm100.py 第 2558 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_mla_sm100.py#L2558)

<a id="args-775e6e6959a147"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Consumer`，`stages=1`。 [flash_bwd_mla_sm100.py 第 1817 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1817)

<a id="args-f972ab880e547d"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Consumer`，`stages=self.num_stages_P`。 [flash_bwd_mla_sm100.py 第 1816 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1816)

<a id="args-039dd5d60344f5"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Consumer`，`stages=self.num_stages_dPsum`。 [flash_bwd_mla_sm100.py 第 1821 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1821)

<a id="args-72cdb5c1e63c45"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Consumer`，`stages=self.num_stages_scaleP`。 [flash_bwd_mla_sm100.py 第 1818 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1818)

<a id="args-b75f2232a677d6"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Producer`，`stages=self.num_stages_Pt`。 [flash_bwd_mla_sm100.py 第 1823 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1823)

<a id="args-15784690402fb8"></a> `FlashAttentionSparseMLABackwardSm100.compute_loop`：`Producer`，`stages=self.num_stages_dSt`。 [flash_bwd_mla_sm100.py 第 1824 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1824)

<a id="args-d3939ac4e73be5"></a> `FlashAttentionSparseMLABackwardSm100.dVacc_store`：`pipeline.PipelineUserType.Consumer`，`stages=self.num_stages_dV`。 [flash_bwd_mla_sm100.py 第 2001 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L2001)

<a id="args-642ee403319d5e"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.sched_stages`。 [flash_bwd_mla_sm100.py 第 874 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L874)

<a id="args-abd660fc3dbbe8"></a> `FlashAttentionSparseMLABackwardSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.sched_stages`。 [flash_bwd_mla_sm100.py 第 877 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L877)

<a id="args-05336792ff7b56"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_P`。 [flash_bwd_mla_sm100.py 第 1325 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1325)

<a id="args-19a87e7cd11bd3"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_dO`。 [flash_bwd_mla_sm100.py 第 1324 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1324)

<a id="args-22989383d67566"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_dOt`。 [flash_bwd_mla_sm100.py 第 1326 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1326)

<a id="args-d36b928866fca9"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_dPsum`。 [flash_bwd_mla_sm100.py 第 1331 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1331)

<a id="args-f8146b70b54a0f"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_dV`。 [flash_bwd_mla_sm100.py 第 1327 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1327)

<a id="args-93f7b1d4a66fe1"></a> `FlashAttentionSparseMLABackwardSm100.load`：`Producer`，`stages=self.num_stages_scaleP`。 [flash_bwd_mla_sm100.py 第 1328 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1328)

<a id="args-d3b1c4e35b2113"></a> `FlashAttentionSparseMLABackwardSm100.load_cpasync`：`pipeline.PipelineUserType.Producer`，`stages=self.num_stages_V`。 [flash_bwd_mla_sm100.py 第 1187 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1187)

<a id="args-630d8545184107"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Consumer`，`stages=self.num_stages_Pt`。 [flash_bwd_mla_sm100.py 第 1616 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1616)

<a id="args-915f8f0c3dabfa"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Consumer`，`stages=self.num_stages_V`。 [flash_bwd_mla_sm100.py 第 1614 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1614)

<a id="args-5a644a57107a67"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Consumer`，`stages=self.num_stages_dO`。 [flash_bwd_mla_sm100.py 第 1615 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1615)

<a id="args-8f33f773184e03"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Consumer`，`stages=self.num_stages_dOt`。 [flash_bwd_mla_sm100.py 第 1617 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1617)

<a id="args-2be7790ad05374"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Consumer`，`stages=self.num_stages_dSt`。 [flash_bwd_mla_sm100.py 第 1618 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1618)

<a id="args-38c57bf3acc527"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Producer`，`stages=self.num_stages_dPt`。 [flash_bwd_mla_sm100.py 第 1619 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1619)

<a id="args-7623aa5ee775bc"></a> `FlashAttentionSparseMLABackwardSm100.mma`：`Producer`，`stages=self.num_stages_dV`。 [flash_bwd_mla_sm100.py 第 1620 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1620)

<a id="args-fe70f943831fcb"></a> `FlashAttentionSparseMLABackwardSm100.relay`：`pipeline.PipelineUserType.Consumer`，`stages=self.num_stages_V`。 [flash_bwd_mla_sm100.py 第 1119 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1119)

<a id="args-26521365dca159"></a> `FlashAttentionSparseMLABackwardSm100.relay`：`pipeline.PipelineUserType.Producer`，`stages=self.num_stages_V`。 [flash_bwd_mla_sm100.py 第 1116 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_mla_sm100.py#L1116)

<a id="args-bed6bfc8760c70"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.a_prefetch_stage`。 [gemm_sm100.py 第 1079 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1079)

<a id="args-3abd33ec51e779"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [gemm_sm100.py 第 1475 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1475)

<a id="args-7c8b3da9e4d512"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.epi_c_stage`。 [gemm_sm100.py 第 1598 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1598)

<a id="args-da4b18ba814c66"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [gemm_sm100.py 第 1594 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1594)

<a id="args-1b53a93ece9927"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.a_prefetch_stage`。 [gemm_sm100.py 第 1299 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1299)

<a id="args-6a3711bc8deab4"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [gemm_sm100.py 第 1076 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1076)

<a id="args-f686fa1897874d"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.epi_c_stage`。 [gemm_sm100.py 第 1366 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1366)

<a id="args-ba469bd6466e26"></a> `GemmSm100.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [gemm_sm100.py 第 1478 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1478)

<a id="args-e3496242383d18"></a> `MoEDynamicKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [moe_dynamic_kernel.py 第 1661 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1661)

<a id="args-22bbb233a98211"></a> `MoEDynamicKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [moe_dynamic_kernel.py 第 1658 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1658)

<a id="args-5012a44a0e0e6b"></a> `MoEMicroKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [moe_micro_kernel.py 第 1306 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1306)

<a id="args-5d2f65e3472cd7"></a> `MoEMicroKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [moe_micro_kernel.py 第 1303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_micro_kernel.py#L1303)

<a id="args-5a6fac4682052c"></a> `MoEStaticKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.ab_stage`。 [moe_static_kernel.py 第 1255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1255)

<a id="args-e29a56273a2e3f"></a> `MoEStaticKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.ab_stage`。 [moe_static_kernel.py 第 1252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1252)

<a id="args-eb79a3320600de"></a> `NVFP4QuantizeTMAKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_stages`。 [nvfp4_quantize.py 第 1178 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1178)

<a id="args-9cea7e7c5501cb"></a> `NVFP4QuantizeTMAKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_stages`。 [nvfp4_quantize.py 第 1152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1152)

<a id="args-f15ce3dc127e45"></a> `PersistentDenseGemmKernel.epilogue`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_gemm_persistent_prefetch.py 第 1277 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1277)

<a id="args-06d1d557be4220"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_gemm_persistent_prefetch.py 第 1140 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1140)

<a id="args-eb1ded7f4e12eb"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_ab_stage`。 [gemm_allreduce_two_shot.py 第 1003 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1003)

<a id="args-e39fe6b8e2aa9d"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Consumer`，`self.num_acc_stage`。 [dense_gemm_persistent.py 第 979 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L979)

<a id="args-e39cfe2cbc31fd"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_ab_stage`。 [gemm_allreduce_two_shot.py 第 895 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L895)

<a id="args-471b11294174dd"></a> `PersistentDenseGemmKernel.kernel`：`pipeline.PipelineUserType.Producer`，`self.num_acc_stage`。 [dense_gemm_persistent.py 第 866 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L866)

<a id="args-3bb5971d86161e"></a> `RMSNormBackward.kernel`：`pipeline.PipelineUserType.Consumer`，`NUM_PIPE_STAGES`。 [rmsnorm.py 第 831 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L831)

<a id="args-a6df19aeee6f8b"></a> `RMSNormBackward.kernel`：`pipeline.PipelineUserType.Producer`，`NUM_PIPE_STAGES`。 [rmsnorm.py 第 828 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L828)

<a id="args-eaf9e52c33b402"></a> `SSDKernel._warp_epilog`：`pipeline.PipelineUserType.Consumer`，`self.input_stages`。 [ssd_kernel.py 第 1860 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1860)

<a id="args-3a95c9efc8aec2"></a> `SSDKernel._warp_epilog`：`pipeline.PipelineUserType.Consumer`，`self.internal_stages`。 [ssd_kernel.py 第 1863 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1863)

<a id="args-b69b3d3ef970af"></a> `SSDKernel._warp_mma_inter`：`pipeline.PipelineUserType.Consumer`，`self.input_stages`。 [ssd_kernel.py 第 3119 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3119)

<a id="args-d496ccd97d0049"></a> `SSDKernel._warp_mma_inter`：`pipeline.PipelineUserType.Consumer`，`self.internal_stages`。 [ssd_kernel.py 第 3125 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3125)

<a id="args-283fff3f2d04d4"></a> `SSDKernel._warp_mma_inter`：`pipeline.PipelineUserType.Producer`，`self.internal_stages`。 [ssd_kernel.py 第 3133 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3133)

<a id="args-e52978ae01680e"></a> `SSDKernel._warp_mma_intra`：`pipeline.PipelineUserType.Consumer`，`self.input_stages`。 [ssd_kernel.py 第 2461 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2461)

<a id="args-e47eb41c5d82e9"></a> `SSDKernel._warp_mma_intra`：`pipeline.PipelineUserType.Consumer`，`self.internal_stages`。 [ssd_kernel.py 第 2470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2470)

<a id="args-4dd267032c8a7c"></a> `SSDKernel._warp_mma_intra`：`pipeline.PipelineUserType.Producer`，`self.internal_stages`。 [ssd_kernel.py 第 2478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2478)

<a id="args-36227206ce611c"></a> `SSDKernel._warp_mma_intra`：`pipeline.PipelineUserType.Producer`，`self.intra1_acc_stages`。 [ssd_kernel.py 第 2475 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2475)

<a id="args-cbe15cc53a1cda"></a> `SSDKernel._warp_pre_inter`：`pipeline.PipelineUserType.Consumer`，`self.initial_state_load_stages`。 [ssd_kernel.py 第 1363 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1363)

<a id="args-81a60951991eb7"></a> `SSDKernel._warp_pre_inter`：`pipeline.PipelineUserType.Consumer`，`self.input_stages`。 [ssd_kernel.py 第 1344 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1344)

<a id="args-be0ba21bdfc7aa"></a> `SSDKernel._warp_pre_inter`：`pipeline.PipelineUserType.Consumer`，`self.internal_stages`。 [ssd_kernel.py 第 1350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1350)

<a id="args-c3cfcff4d7a4ce"></a> `SSDKernel._warp_pre_inter`：`pipeline.PipelineUserType.Producer`，`self.internal_stages`。 [ssd_kernel.py 第 1355 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1355)

[返回pipeline.make_pipeline_state 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
