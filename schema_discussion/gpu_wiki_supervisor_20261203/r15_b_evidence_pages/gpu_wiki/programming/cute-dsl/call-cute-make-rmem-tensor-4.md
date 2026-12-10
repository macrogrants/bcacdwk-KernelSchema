# cute.make_rmem_tensor · 调用时的参数与作用域（4）

按 shape 与元素类型申请寄存器 tensor。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-b1dd5db3b6c07f"></a> `GemmNormActMixin.epi_visit_subtile`：`tRS_rD.layout.shape`，`self.acc_dtype`。 [gemm_norm_act.py 第 77 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L77)

<a id="args-15c6303cc5899a"></a> `GemmNormGatedMixin.epi_visit_subtile`：`tRS_rAuxOut_layout.shape`，`self.acc_dtype`。 [gemm_norm_act.py 第 136 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L136)

<a id="args-093aba98ed0c7c"></a> `GemmSm100.epilog_smem_load_and_partition`：`tRS_rD_layout`，`dtype`。 [gemm_sm100.py 第 2097 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2097)

<a id="args-eec1d4895351d0"></a> `GemmSm100.epilog_tmem_copy_and_partition`：`tTR_cAcc[None, None, None, 0, 0].shape`，`self.acc_dtype`。 [gemm_sm100.py 第 2024 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2024)

<a id="args-42babbe6dde597"></a> `GemmSm100.kernel`：`(1, tAsAIdx.shape[1])`，`Boolean`。 [gemm_sm100.py 第 1312 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1312)

<a id="args-a58bb7a35fe35b"></a> `GemmSm100.kernel`：`tTR_rAcc.shape`，`self.acc_dtype`。 [gemm_sm100.py 第 1580 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1580)

<a id="args-c46dd9a584dd97"></a> `GemmSm90.epilog_smem_load_and_partition`：`tRS_rD_layout`，`dtype`。 [gemm_sm90.py 第 1192 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1192)

<a id="args-61fb04d2fed955"></a> `GemmSm90.epilog_smem_store_and_partition`：`tRS_rD_shape`，`self.acc_dtype`。 [gemm_sm90.py 第 1175 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1175)

<a id="args-c1a07a353c9fa0"></a> `GemmSm90.kernel`：`acc.shape`，`self.acc_dtype`。 [gemm_sm90.py 第 782 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L782)

<a id="args-3cfaead0ea211b"></a> `GroupedQueryAttentionDecode.decode`：`(*tOsO.shape, o_stages)`，`acc_dtype`。 [gqa_decode.py 第 1524 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1524)

<a id="args-6d1e3ae795662c"></a> `GroupedQueryAttentionDecode.decode`：`(blk_tile_h, blk_tile_p, tiles_sm)`，`acc_dtype`。 [gqa_decode.py 第 1275 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1275)

<a id="args-a789df3551a9a0"></a> `GroupedQueryAttentionDecode.decode`：`(blk_tile_n, o_stages)`，`Float32`。 [gqa_decode.py 第 1422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1422)

<a id="args-a8e59ebbe32cf0"></a> `GroupedQueryAttentionDecode.decode`：`tOsO.shape`，`acc_dtype`。 [gqa_decode.py 第 1409 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1409)

<a id="args-01000b5206af6a"></a> `GroupedQueryAttentionDecode.decode`：`tOsO.shape[:1]`，`acc_dtype`。 [gqa_decode.py 第 1467 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1467)

<a id="args-18b6490166aa66"></a> `GroupedQueryAttentionDecode.decode`：`tSrL_shape`，`acc_dtype`。 [gqa_decode.py 第 1348 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1348)

<a id="args-a79d127af1e15f"></a> `GroupedQueryAttentionDecode.decode`：`tSsP.shape[:-1]`，`acc_dtype`。 [gqa_decode.py 第 1268 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1268)

<a id="args-1bc932d48859b9"></a> `GroupedQueryAttentionDecode.decode.colsum_load`：`tOrO_shape`，`Float32`。 [gqa_decode.py 第 1402 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1402)

<a id="args-558e1867b282eb"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`colsum.shape`，`acc_dtype`。 [gqa_decode.py 第 1795 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1795)

<a id="args-52fa534cd3c3e6"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`tRrM_shape`，`acc_dtype`。 [gqa_decode.py 第 1727 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1727)

<a id="args-cc4d62226ef42e"></a> `GroupedQueryAttentionDecodePaged.decode`：`(*tOsO.shape, o_stages)`，`acc_dtype`。 [gqa_decode_paged.py 第 1768 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1768)

<a id="args-ba827b623474e6"></a> `GroupedQueryAttentionDecodePaged.decode`：`(blk_tile_h, blk_tile_p, tiles_sm)`，`acc_dtype`。 [gqa_decode_paged.py 第 1477 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1477)

<a id="args-130d24c74c0a70"></a> `GroupedQueryAttentionDecodePaged.decode`：`(blk_tile_n, o_stages)`，`Float32`。 [gqa_decode_paged.py 第 1654 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1654)

<a id="args-51e51e6f97fd1b"></a> `GroupedQueryAttentionDecodePaged.decode`：`tOsO.shape`，`acc_dtype`。 [gqa_decode_paged.py 第 1641 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1641)

<a id="args-d97123f9a4d967"></a> `GroupedQueryAttentionDecodePaged.decode`：`tOsO.shape[:1]`，`acc_dtype`。 [gqa_decode_paged.py 第 1712 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1712)

<a id="args-5b69619453d96b"></a> `GroupedQueryAttentionDecodePaged.decode`：`tSrL_shape`，`acc_dtype`。 [gqa_decode_paged.py 第 1577 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1577)

<a id="args-54e57de76e4cb0"></a> `GroupedQueryAttentionDecodePaged.decode`：`tSsP.shape[:-1]`，`acc_dtype`。 [gqa_decode_paged.py 第 1470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1470)

<a id="args-46fd283d8e317d"></a> `GroupedQueryAttentionDecodePaged.decode.colsum_load`：`tOrO_shape`，`Float32`。 [gqa_decode_paged.py 第 1634 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1634)

<a id="args-cab46308e32c2f"></a> `KDAChunkwise.epilog_tmem_copy_and_partition`：`tTR_sAcc.shape`，`tAcc.element_type`。 [kda_fully_fused_sm100_wip.py 第 4636 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4636)

<a id="args-0c0e5d20ea15c7"></a> `KDAChunkwise.kernel`：`tTR_rAcc_pv.shape`，`self.io_dtype`。 [kda_fully_fused_sm100_wip.py 第 1979 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L1979)

<a id="args-03c7341ce14e05"></a> `KDAChunkwise.load_row_mat8x8`：`cute.make_layout(8)`，`mat.element_type`。 [kda_fully_fused_sm100_wip.py 第 4956 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4956)

<a id="args-6197a0d373f3df"></a> `KDAChunkwise.make_acc_as_a`：`a_layout`，`dtype=dtype`。 [kda_fully_fused_sm100_wip.py 第 5248 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5248)

<a id="args-c643f814ba87af"></a> `KDAChunkwise.make_s2r_partitions_prologue`：`cute.slice_(tXsX_s2r.shape, (None, None, None, 0))`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 5835 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5835)

<a id="args-e8cc42fa9ac9b7"></a> `KDAChunkwise.make_s2r_partitions_v`：`cute.slice_(tXsX_s2r.shape, (None, None, None, 0))`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 5790 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5790)

<a id="args-3b726d1ec4e5bb"></a> `KDAChunkwise.make_tmem_load_and_partition`：`tTR_s.shape`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 4347 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4347)

<a id="args-78416473c2fda9"></a> `KDAChunkwise.make_tmem_load_and_partition_acc`：`tTR_s.shape`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 4571 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4571)

<a id="args-308ddbeb553843"></a> `KDAChunkwise.scale_M_inverse_with_beta`：`tXsX_s2r.shape`，`sM_f16.element_type`。 [kda_fully_fused_sm100_wip.py 第 4856 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4856)

<a id="args-46d4c691ae00b9"></a> `KDAChunkwise.tmem_load_and_partition_kk`：`tTR_s.shape`，`tKK.element_type`。 [kda_fully_fused_sm100_wip.py 第 4400 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4400)

<a id="args-918084e38df724"></a> `KDAChunkwise.tmem_load_and_partition_qk`：`tTR_s.shape`，`tQK.element_type`。 [kda_fully_fused_sm100_wip.py 第 4440 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4440)

<a id="args-4f28a6bd486e90"></a> `KDAChunkwise.tmem_store_and_partition_acc`：`cute.slice_(tCtAcc_partitioned.shape, (None, None, None, None, 0))`，`dtype`。 [kda_fully_fused_sm100_wip.py 第 4366 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4366)

<a id="args-295292cabedc2c"></a> `LayerNormKernel.kernel`：`diff_sq.shape`，`Float32`。 [layernorm.py 第 204 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L204)

<a id="args-4e9f11ae8a369d"></a> `LayerNormKernel.kernel`：`tXgX.shape`，`mX.element_type`。 [layernorm.py 第 184 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L184)

<a id="args-51253e61948e54"></a> `LayerNormKernel.kernel`：`tXgY.shape`，`mY.element_type`。 [layernorm.py 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L249)

<a id="args-02bc9d4a8a0c3e"></a> `LayerNormKernel.kernel`：`x.shape`，`Float32`。 [layernorm.py 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L228)

<a id="args-2e5fa65b50ccc8"></a> `LinearAttentionChunkwise.epilog_tmem_copy_and_partition`：`tTR_sAcc.shape`，`tAcc.element_type`。 [linear_attn_sm100.py 第 1828 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1828)

<a id="args-b97257812cf6d1"></a> `LinearAttentionChunkwise.kernel`：`tTR_rAcc_pv.shape`，`self.io_dtype`。 [linear_attn_sm100.py 第 1160 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1160)

<a id="args-56abe167f9513f"></a> `LinearAttentionChunkwise.make_tmem_load_and_partition`：`tTR_s.shape`，`dtype`。 [linear_attn_sm100.py 第 1577 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1577)

<a id="args-e04e6434aa4b59"></a> `LinearAttentionChunkwise.make_tmem_load_and_partition_acc`：`tTR_s.shape`，`dtype`。 [linear_attn_sm100.py 第 1763 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1763)

<a id="args-e9afdaeb2488cb"></a> `LinearAttentionChunkwise.tmem_load_and_partition_qk`：`tTR_s.shape`，`tQK.element_type`。 [linear_attn_sm100.py 第 1665 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1665)

<a id="args-ec0399461598b2"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`：`cute.slice_(tCtAcc_partitioned.shape, (None, None, None, None, 0))`，`dtype`。 [linear_attn_sm100.py 第 1622 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1622)

<a id="args-bb6c22c6ac99da"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`：`cute.slice_(tCtState_partitioned.shape, (None, None, None, 0))`，`dtype`。 [linear_attn_sm100.py 第 1600 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1600)

<a id="args-f58ca04f11411a"></a> `LinearAttentionChunkwiseDecay.epilog_tmem_copy_and_partition`：`tTR_sAcc.shape`，`tAcc.element_type`。 [lightning_attn_sm100.py 第 2508 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2508)

<a id="args-a2a97474db72be"></a> `LinearAttentionChunkwiseDecay.kernel`：`tTR_rAcc_pv.shape`，`self.io_dtype`。 [lightning_attn_sm100.py 第 1515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L1515)

<a id="args-ea0d4a21985c88"></a> `LinearAttentionChunkwiseDecay.make_tmem_load_and_partition`：`tTR_s.shape`，`dtype`。 [lightning_attn_sm100.py 第 2284 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2284)

<a id="args-448119af659357"></a> `LinearAttentionChunkwiseDecay.make_tmem_load_and_partition_acc`：`tTR_s.shape`，`dtype`。 [lightning_attn_sm100.py 第 2454 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2454)

<a id="args-83efa145892126"></a> `LinearAttentionChunkwiseDecay.tmem_load_and_partition_qk`：`tTR_s.shape`，`tQK.element_type`。 [lightning_attn_sm100.py 第 2361 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2361)

<a id="args-6ee896a2e34528"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`：`cute.slice_(tCtAcc_partitioned.shape, (None, None, None, None, 0))`，`dtype`。 [lightning_attn_sm100.py 第 2327 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2327)

<a id="args-d0c375787f038d"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`：`cute.slice_(tCtState_partitioned.shape, (None, None, None, 0))`，`dtype`。 [lightning_attn_sm100.py 第 2305 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2305)

<a id="args-fb26ad370a4bd3"></a> `MLAComputeRole.softmax`：`cute.make_layout((1, tTR_tS_red.shape[1], tTR_tS_red.shape[2]))`，`self.acc_dtype`。 [mla_compute.py 第 284 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L284)

<a id="args-414fd4a88e0fa3"></a> `MLAFP8LoaderKRole._read_page_indices`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_loader_fp8.py 第 196 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L196)

<a id="args-c7855d2735f39a"></a> `MLAFP8LoaderVRole._load_v_one_tile`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_loader_fp8.py 第 387 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L387)

<a id="args-b86f760220ab76"></a> `MLALoaderRole._read_qk_page_indices`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_loader.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L99)

<a id="args-6e36005a7f1b12"></a> `MLALoaderRole._read_v_page_indices`：`cute.make_layout(page_per_tile)`，`cutlass.Int32`。 [mla_loader.py 第 180 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L180)

<a id="args-71d2648439a37c"></a> `MatmulSpec.bind_mma`：`tiled_mma.partition_shape_A((phys.M, phys.K))`，`phys.A.dtype`。 [tensor_spec.py 第 915 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L915)

<a id="args-8cef89b5f5dee6"></a> `MatrixInverse64x64.load_row_mat8x8`：`cute.make_layout(8)`，`mat.element_type`。 [inv.py 第 180 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L180)

<a id="args-c0a247b6eee5aa"></a> `MatrixInverse64x64.make_acc_as_a`：`a_layout`，`dtype=dtype`。 [inv.py 第 101 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L101)

[返回cute.make_rmem_tensor 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
