# cute.make_identity_tensor · 调用时的参数与作用域（3）

生成携带逻辑坐标的 tensor，便于边缘谓词比较。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-23efc2ebe7203c"></a> `GatedDeltaNetChunkedKernel._load_initial_state`：`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`。 [gated_delta_net_chunked.py 第 2970 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2970)

<a id="args-f8ad27839c3f32"></a> `GatedDeltaNetChunkedKernel._store_final_state`：`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`。 [gated_delta_net_chunked.py 第 3050 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3050)

<a id="args-a59fc282767148"></a> `GatedDeltaNetChunkedKernel.compute_group_0`：`(self.mma_tiler_qk[0], self.mma_tiler_qk[1])`。 [gated_delta_net_chunked.py 第 2300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L2300)

<a id="args-c1c5b0022fc390"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_kv[0], self.mma_tiler_kv[1])`。 [gated_delta_net_chunked.py 第 3169 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3169)

<a id="args-8f9786eb9267bd"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_qkv[0], self.mma_tiler_qkv[1])`。 [gated_delta_net_chunked.py 第 3230 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3230)

<a id="args-ad9a1940924ba4"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_qkv[0], self.mma_tiler_qkv[2])`。 [gated_delta_net_chunked.py 第 3255 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3255)

<a id="args-7953cbc65d939d"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_qs[0], self.mma_tiler_qs[1])`。 [gated_delta_net_chunked.py 第 3282 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3282)

<a id="args-ebc655dff5dd52"></a> `GatedDeltaNetChunkedKernel.compute_group_1`：`(self.mma_tiler_qs[0], self.mma_tiler_qs[2])`。 [gated_delta_net_chunked.py 第 3200 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L3200)

<a id="args-c26ce358a5184f"></a> `GatedDeltaNetChunkedKernel.load_gate_beta_warp`：`gate[None, head_idx].shape`。 [gated_delta_net_chunked.py 第 1832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/blackwell/gated_delta_net_chunked.py#L1832)

<a id="args-6241ca5f871ff7"></a> `GemmSm100.epilog_tmem_copy_and_partition`：`(self.cta_tile_shape_mnk[0], self.cta_tile_shape_mnk[1])`。 [gemm_sm100.py 第 2018 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2018)

<a id="args-11adee4b0fbbec"></a> `GemmSm100.kernel`：`tile_M if varlen_m else tile_K`。 [gemm_sm100.py 第 1294 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1294)

<a id="args-1c768c0a2e22f0"></a> `GemmSm90.epilog_smem_store_and_partition`：`sD_shape`。 [gemm_sm90.py 第 1174 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1174)

<a id="args-447f78f358b59c"></a> `GroupedQueryAttentionDecode.reduction_epilogue`：`mM.shape[0]`。 [gqa_decode.py 第 1667 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1667)

<a id="args-10dd584c3aeda6"></a> `GroupedQueryAttentionDecodePaged.decode`：`page_count`。 [gqa_decode_paged.py 第 1010 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1010)

<a id="args-f481900b154d25"></a> `HadamardTransform.kernel`：`tail_store_layout.shape`。 [hadamard.py 第 792 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L792)

<a id="args-96194ab1b66ee3"></a> `HadamardTransform.kernel`：`tiler_mn`。 [hadamard.py 第 701 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L701)

<a id="args-61fda574ed159e"></a> `KDAChunkwise.kernel`：`q_shape_half`。 [kda_fully_fused_sm100_wip.py 第 2364 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L2364)

<a id="args-9ff8f7f8c2a5bf"></a> `KDAChunkwise.kernel`：`self.qk_kk_subchunk_mma_tiler[:2]`。 [kda_fully_fused_sm100_wip.py 第 3392 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3392)

<a id="args-0c37c0bfcd12f9"></a> `KDAChunkwise.kernel`：`self.qk_mma_tiler[:2]`。 [kda_fully_fused_sm100_wip.py 第 1968 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1968)

<a id="args-7b32eba703ec86"></a> `LayerNormKernel.kernel`：`mX.shape`。 [layernorm.py 第 161 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L161)

<a id="args-0f787cae42c044"></a> `LinearAttentionChunkwise.kernel`：`self.qk_mma_tiler[:2]`。 [linear_attn_sm100.py 第 1149 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1149)

<a id="args-d2656a1ff52969"></a> `LinearAttentionChunkwiseDecay.kernel`：`(D, C)`。 [lightning_attn_sm100.py 第 2078 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2078)

<a id="args-947b412d9a0fd3"></a> `LinearAttentionChunkwiseDecay.kernel`：`k_shape_half`。 [lightning_attn_sm100.py 第 1213 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1213)

<a id="args-627f48d9283c7c"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.qk_mma_tiler[:2]`。 [lightning_attn_sm100.py 第 1504 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1504)

<a id="args-f16ba884521d8f"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.sq_mma_tiler[:2]`。 [lightning_attn_sm100.py 第 1537 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1537)

<a id="args-a67a7aecc5612c"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.vp_mma_tiler[:2]`。 [lightning_attn_sm100.py 第 1674 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1674)

<a id="args-04a1a9d18705ac"></a> `MLAComputeRole.exchange_p_cor_metadata`：`tCor.shape`。 [mla_compute.py 第 146 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L146)

<a id="args-c5897308110fba"></a> `MLAComputeRole.softmax`：`cute.select(cta_qk_tiler, mode=[0, 1])`。 [mla_compute.py 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L228)

<a id="args-72658a920691d1"></a> `MLACorrectionRole._epilogue_one_iter`：`epilogue_params.mAccLSE[None, common_params.blk_coord[3], None, None].shape`。 [mla_correction.py 第 430 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L430)

<a id="args-ec9effbc1b09cd"></a> `MLACorrectionRole._epilogue_one_iter`：`epilogue_params.mLSE.shape`。 [mla_correction.py 第 409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L409)

<a id="args-bca9bd4bd74f39"></a> `MLACorrectionRole._tmem_load_partition`：`common_params.mAccO[None, common_params.blk_coord[3], None, None, None].shape`。 [mla_correction.py 第 177 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L177)

<a id="args-86790ccef1fa8e"></a> `MLACorrectionRole._tmem_load_partition`：`common_params.mO.shape`。 [mla_correction.py 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L202)

<a id="args-99cf28e586a432"></a> `MLACorrectionRole.get_correction_factor`：`tCor.shape`。 [mla_correction.py 第 246 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L246)

<a id="args-c0eb7f5120fd92"></a> `PackGQA.load_Q`：`(self.m_block_size, self.head_dim_padded)`。 [pack_gqa.py 第 153 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L153)

<a id="args-2c02c435833a21"></a> `PackGQA.store_LSE`：`(self.m_block_size, self.head_dim_padded)`。 [pack_gqa.py 第 198 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L198)

<a id="args-826c7836f774ca"></a> `PackGQA.store_O`：`(self.m_block_size, self.head_dim_padded)`。 [pack_gqa.py 第 233 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L233)

<a id="args-ec15868528d397"></a> `PagedKVManager.create`：`(n_block_size, head_dim_padded)`。 [paged_kv.py 第 98 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L98)

<a id="args-37e4b7c7d57bf1"></a> `PagedKVManager.create`：`(n_block_size, head_dim_v_padded)`。 [paged_kv.py 第 105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L105)

<a id="args-59046199fbe355"></a> `PagedKVManager.load_KV`：`(self.n_block_size, head_dim)`。 [paged_kv.py 第 224 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L224)

<a id="args-263b793b7625fe"></a> `QKRMSNormKernel.kernel`：`tiler_1d`。 [rmsnorm.py 第 625 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L625)

<a id="args-52193f40c59e8e"></a> `RMSNorm.kernel`：`shape`。 [rmsnorm.py 第 185 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L185)

<a id="args-29e3c8f33520f0"></a> `RMSNormBackward.kernel`：`shape`。 [rmsnorm.py 第 732 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L732)

<a id="args-42e9a9393e4b56"></a> `RMSNormFP4QuantKernel.kernel`：`mX.shape`。 [rmsnorm_fp4quant.py 第 397 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L397)

<a id="args-3a652ddabd77c6"></a> `RMSNormKernel.kernel`：`mX.shape`。 [rmsnorm.py 第 300 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L300)

<a id="args-7c8402a6c452ed"></a> `RMSNormQuantKernel.kernel`：`mX.shape`。 [rmsnorm.py 第 859 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L859)

<a id="args-721414e50b4d4c"></a> `RmsFinalReduce.kernel`：`shape`。 [rms_final_reduce.py 第 85 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rms_final_reduce.py#L85)

<a id="args-8356ce3db26d4c"></a> `RotaryKernel.kernel`：`(max_seqlen_or_x, mCos.shape[1])`。 [rotary.py 第 189 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L189)

<a id="args-167e395cb3ab9f"></a> `RotaryKernel.kernel`：`cX_shape`。 [rotary.py 第 187 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L187)

<a id="args-3c06c3e3620e39"></a> `RowVecReduce.end_loop`：`(tile_M, tile_N)`。 [epi_ops.py 第 1059 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L1059)

<a id="args-daa42e0e35a1fb"></a> `SSDKernel._warp_epilog`：`epi_tile`。 [ssd_kernel.py 第 1822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1822)

<a id="args-1f821c6af946eb"></a> `SSDKernel._warp_pre_inter`：`bt_coord_shape`。 [ssd_kernel.py 第 1265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L1265)

<a id="args-5e2a03cf15001c"></a> `SSDKernel._warp_pre_intra`：`cute.dice(self.tile_shape_mnk_intra1, (1, 1, None))`。 [ssd_kernel.py 第 2259 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mamba/ssd_kernel.py#L2259)

<a id="args-9d558e4c13d904"></a> `Sm103BlockScaledPersistentDenseGemmKernel.kernel`：`mC_mnl.shape`。 [dense_blockscaled_gemm_sm103.py 第 832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm103.py#L832)

<a id="args-da0229f78e4e4b"></a> `Softmax.kernel`：`shape`。 [softmax.py 第 103 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L103)

<a id="args-c6f1bc3e83305b"></a> `SoftmaxBackward.kernel`：`shape`。 [softmax.py 第 291 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/softmax.py#L291)

<a id="args-ca54bcdc8f3fae"></a> `SoftmaxRole.run`：`(self.qk_mma_tiler[0], self.qk_mma_tiler[1])`。 [softmax.py 第 491 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L491)

<a id="args-08c0f746a6743f"></a> `SoftmaxRole.softmax_epilog`：`pv_tiled_mma_shape`。 [softmax.py 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax.py#L387)

<a id="args-7f1ee234be2820"></a> `TopK.kernel`：`shape`。 [topk.py 第 92 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L92)

<a id="args-5f7d3a4bbda72a"></a> `TopKBackward.kernel`：`mdValues.shape`。 [topk.py 第 355 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L355)

<a id="args-e8c94db6249a2e"></a> `TopKBackward.kernel`：`shape`。 [topk.py 第 354 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L354)

<a id="args-49da76337d0abc"></a> `VecLoad.begin`：`tile_dim`。 [epi_ops.py 第 357 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L357)

<a id="args-460263fe574ad0"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`(blk_q, blk_kv)`。 [delta_rule_sm120.py 第 878 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L878)

<a id="args-9f9b091e10d1f8"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`(d, blk_kv)`。 [delta_rule_sm120.py 第 884 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L884)

<a id="args-744ac114a0bb82"></a> `_FullyFusedDeltaRuleSm120.compute_loop_body`：`(d, blk_q)`。 [delta_rule_sm120.py 第 882 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L882)

<a id="args-b17f0fd40554b9"></a> `_FullyFusedDeltaRuleSm120.kv_load`：`(self.D, self.D)`。 [delta_rule_sm120.py 第 628 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm120.py#L628)

[返回cute.make_identity_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
