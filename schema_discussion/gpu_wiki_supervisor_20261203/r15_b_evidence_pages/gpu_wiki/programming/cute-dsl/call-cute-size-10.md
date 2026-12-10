# cute.size · 调用时的参数与作用域（10）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-973873f1d51627"></a> `MoEStaticKernel.kernel`：`tRS_rGate`，`mode=[2]`。 [moe_static_kernel.py 第 1478 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1478)

<a id="args-6fd93146e7ed63"></a> `MoEStaticKernel.kernel`：`tRS_sD`，`mode=[3]`。 [moe_static_kernel.py 第 1769 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1769)

<a id="args-4e80e84c5a2c1a"></a> `MoEStaticKernel.kernel`：`tiled_mma.permutation_mnk[0]`。 [moe_static_kernel.py 第 1303 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1303)

<a id="args-9138d70a49e3a1"></a> `MoEStaticKernel.kernel`：`tiled_mma.permutation_mnk[1]`。 [moe_static_kernel.py 第 1311 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1311)

<a id="args-1b104c9ea2e974"></a> `MoEStaticKernel.kernel`：`tiled_mma.permutation_mnk[2]`。 [moe_static_kernel.py 第 1304 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_static_kernel.py#L1304)

<a id="args-3ba06e76251513"></a> `PackGQA.compute_ptr`：`cRows`。 [pack_gqa.py 第 132 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L132)

<a id="args-08f014e145b9d5"></a> `PackGQA.load_Q`：`tQsQ.shape[0][0]`。 [pack_gqa.py 第 175 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L175)

<a id="args-1286ee0b2ca49e"></a> `PackGQA.load_Q`：`tQsQ.shape[1]`。 [pack_gqa.py 第 163 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L163)

<a id="args-4a0d00c450adaf"></a> `PackGQA.load_Q`：`tQsQ.shape[2]`。 [pack_gqa.py 第 177 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L177)

<a id="args-edd893587e4fff"></a> `PackGQA.store_LSE`：`tLSErLSE`。 [pack_gqa.py 第 201 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L201)

<a id="args-b9a407d4efc3fc"></a> `PackGQA.store_O`：`tOrO.shape[0][0]`。 [pack_gqa.py 第 254 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L254)

<a id="args-9dc5dbcd4c0424"></a> `PackGQA.store_O`：`tOrO.shape[1]`。 [pack_gqa.py 第 242 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L242)

<a id="args-ce6ff18e217e96"></a> `PackGQA.store_O`：`tOrO.shape[2]`。 [pack_gqa.py 第 256 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L256)

<a id="args-e38ede19e6eaba"></a> `PagedKVManager._copy_row_async`：`tXsX`，`mode=[2]`。 [paged_kv.py 第 197 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L197)

<a id="args-4fb218c0cc225a"></a> `PagedKVManager.create`：`mV_paged.shape[0 if v_gmem_transposed else 1]`。 [paged_kv.py 第 108 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L108)

<a id="args-91577eb4cddced"></a> `PagedKVManager.load_KV`：`tXsX`，`mode=[1]`。 [paged_kv.py 第 232 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L232)

<a id="args-64ca3ad7d469b5"></a> `PagedKVManager.load_KV`：`tXsX`，`mode=[2]`。 [paged_kv.py 第 222 行](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L222)

<a id="args-9569d0fd2eeeb2"></a> `PersistentDenseGemmKernel.__call__`：`tiled_mma.thr_id.shape`。 [dense_gemm_persistent.py 第 458 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L458)

<a id="args-a8d86a43efb2e8"></a> `PersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [dense_gemm_persistent.py 第 354 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L354)

<a id="args-936325aaede57a"></a> `PersistentDenseGemmKernel._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [dense_gemm_persistent.py 第 353 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L353)

<a id="args-dc262f1e40c65a"></a> `PersistentDenseGemmKernel._setup_attributes`：`tiled_mma.shape_mnk`，`mode=[2]`。 [dense_gemm_persistent.py 第 333 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L333)

<a id="args-b54c14dde3e0d7"></a> `PersistentDenseGemmKernel._setup_attributes`：`tiled_mma.thr_id.shape`。 [dense_gemm_persistent.py 第 341 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L341)

<a id="args-e4fcf350c6ec15"></a> `PersistentDenseGemmKernel.epilogue`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_gemm_persistent_prefetch.py 第 1316 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1316)

<a id="args-ee291bf00e244f"></a> `PersistentDenseGemmKernel.epilogue`：`tiled_mma.thr_id.shape`。 [dense_gemm_persistent_prefetch.py 第 1286 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1286)

<a id="args-bf8e25c6ad26b9"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tTR_tAcc.shape`，`mode=[3]`。 [dense_gemm_persistent_prefetch.py 第 1191 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1191)

<a id="args-7e1fee5f29f01d"></a> `PersistentDenseGemmKernel.epilogue_tma_store`：`tiled_mma.thr_id.shape`。 [dense_gemm_persistent_prefetch.py 第 1163 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent_prefetch.py#L1163)

<a id="args-7f4765db067f5b"></a> `PersistentDenseGemmKernel.kernel`：`cluster_layout_vmnk.shape[0]`。 [dense_gemm_cute_pipeline.py 第 555 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L555)

<a id="args-166ac022033b5e"></a> `PersistentDenseGemmKernel.kernel`：`gA`，`mode=[1, 1]`。 [dense_gemm_cute_pipeline.py 第 688 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_cute_pipeline.py#L688)

<a id="args-7d656a618724c8"></a> `PersistentDenseGemmKernel.kernel`：`gA_mkl`，`mode=[3]`。 [dense_gemm_persistent.py 第 705 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L705)

<a id="args-2283893c1faa5c"></a> `PersistentDenseGemmKernel.kernel`：`self.cluster_shape_mn`。 [gemm_allreduce_two_shot.py 第 1337 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1337)

<a id="args-afb33cb9955c26"></a> `PersistentDenseGemmKernel.kernel`：`tCrA`，`mode=[2]`。 [dense_gemm_persistent.py 第 909 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L909)

<a id="args-e5e8b085fd9b40"></a> `PersistentDenseGemmKernel.kernel`：`tTR_tAcc.shape`，`mode=[3]`。 [gemm_allreduce_two_shot.py 第 1258 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1258)

<a id="args-9dd839b0839e50"></a> `PersistentDenseGemmKernel.kernel`：`tile_sched.params.problem_layout_ncluster_mnl`。 [gemm_allreduce_two_shot.py 第 1502 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1502)

<a id="args-9122825a021b19"></a> `PersistentDenseGemmKernel.kernel`：`tiled_mma.thr_id.shape`。 [dense_gemm_persistent.py 第 570 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_persistent.py#L570)

<a id="args-b823c0931e241a"></a> `PipelineCpAsyncUmma._compute_is_leader_cta`：`cta_layout_vmnk`，`mode=[0]`。 [custom_pipeline.py 第 437 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L437)

<a id="args-a082ce15a8b8d1"></a> `PipelineCpAsyncUmma.create`：`cta_layout_vmnk`，`mode=[0]`。 [custom_pipeline.py 第 518 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L518)

<a id="args-2824d2020a1a15"></a> `PipelineTmaCpAsyncUmma.create`：`cta_layout_vmnk`，`mode=[0]`，`loc=loc`，`ip=ip`。 [pipeline.py 第 678 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/pipeline.py#L678)

<a id="args-98ca481b19b9f3"></a> `PipelineTmaUmma._compute_is_leader_cta`：`cta_layout_vmnk`，`mode=[0]`。 [custom_pipeline.py 第 152 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L152)

<a id="args-7ea79eb913b07d"></a> `PipelineTmaUmma.create`：`cta_layout_vmnk`，`mode=[0]`。 [custom_pipeline.py 第 220 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L220)

<a id="args-328e0416c36cb7"></a> `PipelineUmmaAsync.create`：`cta_layout_vmnk`，`mode=[0]`。 [custom_pipeline.py 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/custom_pipeline.py#L370)

<a id="args-0a0c8b363b4b0b"></a> `RMSNorm.kernel`：`mX`，`mode=[0]`。 [rmsnorm.py 第 184 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L184)

<a id="args-98b26459aa9fd5"></a> `RMSNorm.kernel`：`tiled_copy`。 [rmsnorm.py 第 219 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L219)

<a id="args-b2c64d969d3bc6"></a> `RMSNormBackward.kernel`：`tiled_copy`。 [rmsnorm.py 第 806 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L806)

<a id="args-971963e40f0c79"></a> `RMSNormBackward.kernel`：`tiler_mn`。 [rmsnorm.py 第 838 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L838)

<a id="args-18a62239b4f3eb"></a> `ReductionBase._get_reduction_buffer_layout`：`tv_layout`，`mode=[0]`。 [reduction_base.py 第 53 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduction_base.py#L53)

<a id="args-66f6d96978b6df"></a> `RotaryKernel.kernel`：`tCSgCos`，`mode=[1]`。 [rotary.py 第 217 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L217)

<a id="args-2aab5557cb91ab"></a> `RotaryKernel.kernel`：`tCrX0`，`mode=[2]`。 [rotary.py 第 262 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L262)

<a id="args-6cbd583d0494f7"></a> `RotaryKernel.kernel`：`tCrX_f32.shape`。 [rotary.py 第 270 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L270)

<a id="args-713b29dbf97169"></a> `RotaryKernel.kernel`：`tXgO`，`mode=[1]`。 [rotary.py 第 283 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L283)

<a id="args-cdf4e551c6ca6f"></a> `RotaryKernel.kernel`：`tXgX`，`mode=[1]`。 [rotary.py 第 228 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L228)

<a id="args-704a19d9a1c0f3"></a> `RowVecReduce.end_loop`：`lane_layout_MN`，`mode=[0]`。 [epi_ops.py 第 1023 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1023)

<a id="args-2f2193c5278b87"></a> `RowVecReduce.end_loop`：`lane_layout_MN`，`mode=[1]`。 [epi_ops.py 第 1024 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1024)

<a id="args-0ef11544ea7178"></a> `RowVecReduce.end_loop`：`mRowVec`，`mode=[0]`。 [epi_ops.py 第 1089 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1089)

<a id="args-de3a40672550b2"></a> `RowVecReduce.end_loop`：`tDcD_n`，`mode=[0]`。 [epi_ops.py 第 1070 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1070)

<a id="args-e62c403a65939c"></a> `RowVecReduce.end_loop`：`tDrReduce_n`。 [epi_ops.py 第 1040 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1040)

<a id="args-55c21ada8f292d"></a> `RowVecReduce.end_loop`：`warp_M`。 [epi_ops.py 第 1050 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1050)

<a id="args-e573b0fd898c79"></a> `SM80.convert_c_layout_to_a_layout`：`c_layout`，`mode=[0]`。 [helpers.py 第 216 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L216)

<a id="args-8158e798b86b89"></a> `SM80.convert_c_layout_to_a_layout`：`tiled_mma.tv_layout_A`，`mode=[1]`。 [helpers.py 第 217 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L217)

<a id="args-e0002a61d1aab3"></a> `SM90.convert_c_layout_to_a_layout`：`c_layout`，`mode=[0]`。 [helpers.py 第 334 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L334)

<a id="args-6f58bc34e007a2"></a> `SM90.convert_c_layout_to_a_layout`：`operand_layout`，`mode=[2]`。 [helpers.py 第 342 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L342)

<a id="args-071a2fa069c237"></a> `SM90.warpgroup_fence_operand`：`f32_frg`。 [helpers.py 第 318 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L318)

<a id="args-45007fe642e971"></a> `SM90.warpgroup_fence_operand`：`u32_frg`。 [helpers.py 第 322 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L322)

<a id="args-d90b95ed168006"></a> `SM90.wgmma_gemm`：`A`，`mode=[2]`。 [helpers.py 第 260 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L260)

<a id="args-75b4880b4a4cc9"></a> `SSDKernel._compute_grid`：`b`，`mode=[3]`。 [ssd_kernel.py 第 3254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3254)

<a id="args-bc4a3be21af18d"></a> `SSDKernel._compute_grid`：`y`，`mode=[3]`。 [ssd_kernel.py 第 3253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L3253)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
