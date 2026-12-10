# cute.size · 调用时的参数与作用域（8）

读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-7d8d1ae1ea31ed"></a> `GemmDGatedMixin.epi_visit_subtile`：`tDrColVec_mn`，`mode=[1]`。 [gemm_dact.py 第 155 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L155)

<a id="args-2f51444d0b80d7"></a> `GemmDGatedMixin.epi_visit_subtile`：`tRS_rD`。 [gemm_dact.py 第 167 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L167)

<a id="args-dbdbbe16b67ab0"></a> `GemmDefaultEpiMixin.epi_visit_subtile`：`tDrColVec`。 [gemm_default_epi.py 第 86 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_default_epi.py#L86)

<a id="args-c0af18a8daa319"></a> `GemmDefaultEpiMixin.epi_visit_subtile`：`tDrRowVec`。 [gemm_default_epi.py 第 83 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_default_epi.py#L83)

<a id="args-5803526d439286"></a> `GemmGatedMixin.epi_visit_subtile`：`tRS_rAuxOut`。 [gemm_act.py 第 263 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L263)

<a id="args-15c6f83f642871"></a> `GemmGatedSm120Mixin._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[0]`。 [gemm_act.py 第 318 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L318)

<a id="args-fee67cf93ef33e"></a> `GemmGatedSm120Mixin._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[1]`。 [gemm_act.py 第 322 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L322)

<a id="args-30c64544e3d451"></a> `GemmNormActMixin.epi_visit_subtile`：`tRS_rAuxOut`。 [gemm_norm_act.py 第 79 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L79)

<a id="args-5d42dea689024c"></a> `GemmNormGatedMixin.epi_visit_subtile`：`tRS_rAuxOut`。 [gemm_norm_act.py 第 141 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L141)

<a id="args-0b6a5bfd8ef329"></a> `GemmSm100.__call__`：`self.tiled_mma.thr_id.shape`。 [gemm_sm100.py 第 606 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L606)

<a id="args-3904483c8db399"></a> `GemmSm100._compute_stages`：`epi_tile[1]`。 [gemm_sm100.py 第 2284 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2284)

<a id="args-e3fb41662bf234"></a> `GemmSm100._setup_attributes`：`self.cluster_layout_sfb_vmnk.shape[1]`。 [gemm_sm100.py 第 365 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L365)

<a id="args-73bbdc77191c0a"></a> `GemmSm100._setup_attributes`：`self.cluster_layout_vmnk.shape[1]`。 [gemm_sm100.py 第 361 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L361)

<a id="args-da9f39d483c2c6"></a> `GemmSm100._setup_attributes`：`self.cluster_layout_vmnk.shape[2]`。 [gemm_sm100.py 第 358 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L358)

<a id="args-22b77c08b6701f"></a> `GemmSm100._setup_attributes`：`self.epi_tile[1]`。 [gemm_sm100.py 第 394 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L394)

<a id="args-84f90c9ea67b7b"></a> `GemmSm100._setup_attributes`：`self.tiled_mma.thr_id.shape`。 [gemm_sm100.py 第 331 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L331)

<a id="args-150e9cbd539770"></a> `GemmSm100.kernel`：`cute.zipped_divide(cute.make_layout(self.cta_tile_shape_mnk[:2]), epi_tile)`，`mode=[1]`。 [gemm_sm100.py 第 1402 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1402)

<a id="args-bf31a925fc12ac"></a> `GemmSm100.kernel`：`mA_mkl`，`mode=[0]`。 [gemm_sm100.py 第 1018 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1018)

<a id="args-4a2877d233dd2d"></a> `GemmSm100.kernel`：`mA_mkl`，`mode=[1]`。 [gemm_sm100.py 第 1022 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1022)

<a id="args-e034871f5c37b9"></a> `GemmSm100.kernel`：`tiled_mma.thr_id.shape`。 [gemm_sm100.py 第 913 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L913)

<a id="args-48ce9442cf04b9"></a> `GemmSm100.make_sched_pipeline`：`cluster_layout_mnk`。 [gemm_sm100.py 第 2190 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L2190)

<a id="args-745671b68ea82b"></a> `GemmSm100.mma`：`tCrA`，`mode=[2]`。 [gemm_sm100.py 第 1907 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1907)

<a id="args-f686ab5899f396"></a> `GemmSm120._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[0]`。 [gemm_sm120.py 第 667 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L667)

<a id="args-17f63e52eead41"></a> `GemmSm120._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[1]`。 [gemm_sm120.py 第 668 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L668)

<a id="args-97f2111e35e3f3"></a> `GemmSm120.kernel`：`cute.ceil_div(self.cta_tile_shape_mnk[:2], self.epi_tile)`。 [gemm_sm120.py 第 402 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L402)

<a id="args-95dc5655cd65e2"></a> `GemmSm120.kernel`：`mA_mkl`，`mode=[0]`。 [gemm_sm120.py 第 240 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L240)

<a id="args-42872f8fc62148"></a> `GemmSm120.kernel`：`mA_mkl`，`mode=[1]`。 [gemm_sm120.py 第 244 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L244)

<a id="args-13f2359ff81a41"></a> `GemmSm120.mma`：`tCrA`，`mode=[2]`。 [gemm_sm120.py 第 593 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L593)

<a id="args-1dca86dddb8781"></a> `GemmSm90._compute_stages`：`a_shape`。 [gemm_sm90.py 第 1289 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1289)

<a id="args-2921ef542df6de"></a> `GemmSm90._compute_stages`：`cute.shape(epi_tile)`。 [gemm_sm90.py 第 1274 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1274)

<a id="args-4610d2c49e53b9"></a> `GemmSm90._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[0]`。 [gemm_sm90.py 第 1327 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1327)

<a id="args-433c2a570e23e8"></a> `GemmSm90._compute_tile_shape_or_override`：`cta_tile_shape_mnk`，`mode=[1]`。 [gemm_sm90.py 第 1328 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1328)

<a id="args-ed724ead25086e"></a> `GemmSm90._setup_tiled_mma`：`self.tiled_mma.shape_mnk`，`mode=[2]`。 [gemm_sm90.py 第 289 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L289)

<a id="args-a40763f48916e2"></a> `GemmSm90.epi_retile_acc`：`acc_divide`，`mode=[3]`。 [gemm_sm90.py 第 1136 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1136)

<a id="args-fa0b865272208a"></a> `GemmSm90.kernel`：`mA_mkl`，`mode=[0]`。 [gemm_sm90.py 第 637 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L637)

<a id="args-843830f9f58c9f"></a> `GemmSm90.kernel`：`mA_mkl`，`mode=[1]`。 [gemm_sm90.py 第 641 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L641)

<a id="args-f1499cde106242"></a> `GemmSm90.kernel`：`self.epi_tile_shape`。 [gemm_sm90.py 第 794 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L794)

<a id="args-6874182e0d8903"></a> `GemmSm90.make_sched_pipeline`：`cluster_layout_mnk`。 [gemm_sm90.py 第 1216 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1216)

<a id="args-3e867f486a3710"></a> `GemmSymmetricMixin.epilogue`：`epi_tile_shape`。 [gemm_symmetric.py 第 97 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L97)

<a id="args-c48e42fcab4956"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`self.cta_tile_shape_mnk[0]`。 [gemm_base.py 第 554 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L554)

<a id="args-74df40e83c19fe"></a> `GemmTmaBase._make_gmem_tiled_copy_A`：`self.cta_tile_shape_mnk[2]`。 [gemm_base.py 第 546 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L546)

<a id="args-4277b8f8a64f7d"></a> `GroupedQueryAttentionDecode.__call__`：`mQ_nkl.shape[2]`。 [gqa_decode.py 第 439 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L439)

<a id="args-4148f9b5c880a6"></a> `GroupedQueryAttentionDecode.__call__`：`n_tiles`。 [gqa_decode.py 第 438 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L438)

<a id="args-66b39c0a13b980"></a> `GroupedQueryAttentionDecode.decode`：`sL`。 [gqa_decode.py 第 820 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L820)

<a id="args-a8cd644469d778"></a> `GroupedQueryAttentionDecode.decode`：`tAsK.shape[2]`。 [gqa_decode.py 第 1075 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1075)

<a id="args-a54174ab125f00"></a> `GroupedQueryAttentionDecode.decode`：`tAsV.shape[2]`。 [gqa_decode.py 第 1139 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1139)

<a id="args-f1b59f16552b95"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`colsum.shape`。 [gqa_decode.py 第 1796 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1796)

<a id="args-64d9b4debae236"></a> `GroupedQueryAttentionDecode.reduction_cluster`：`tRrM_final`。 [gqa_decode.py 第 1757 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1757)

<a id="args-71ad11c0f00fed"></a> `GroupedQueryAttentionDecodePaged.__call__`：`mQ_nkl.shape[2]`。 [gqa_decode_paged.py 第 429 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L429)

<a id="args-8050ea8b2d4672"></a> `GroupedQueryAttentionDecodePaged.__call__`：`n_tiles`。 [gqa_decode_paged.py 第 428 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L428)

<a id="args-f2c37cd83677e4"></a> `GroupedQueryAttentionDecodePaged.decode`：`sL`。 [gqa_decode_paged.py 第 885 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L885)

<a id="args-64de3b909a8d10"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsK.shape[2]`。 [gqa_decode_paged.py 第 1241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1241)

<a id="args-3bf061d2a117bf"></a> `GroupedQueryAttentionDecodePaged.decode`：`tAsV.shape[2]`。 [gqa_decode_paged.py 第 1332 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1332)

<a id="args-928882b58fffb8"></a> `HadamardTransform.kernel`：`mX.shape[0]`。 [hadamard.py 第 712 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L712)

<a id="args-0ecfa9d469aaa0"></a> `HadamardTransform.kernel`：`tXrO`。 [hadamard.py 第 797 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L797)

<a id="args-3030c3d4cdf1d9"></a> `HadamardTransform.kernel`：`tXrX`。 [hadamard.py 第 754 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L754)

<a id="args-e1fa65095e92c5"></a> `KDAChunkwise._compute_grid`：`o_shape[2][0]`。 [kda_fully_fused_sm100_wip.py 第 353 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L353)

<a id="args-e19549b76778d2"></a> `KDAChunkwise._compute_grid`：`o_shape[2][1]`。 [kda_fully_fused_sm100_wip.py 第 355 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L355)

<a id="args-08479474768b3f"></a> `KDAChunkwise.apply_M_transform`：`kk_mat`。 [kda_fully_fused_sm100_wip.py 第 4678 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4678)

<a id="args-3d333afc9f2f34"></a> `KDAChunkwise.apply_mask`：`acc_qk`。 [kda_fully_fused_sm100_wip.py 第 5396 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5396)

<a id="args-4837fcc1e30385"></a> `KDAChunkwise.apply_qk_kk_mask`：`index_qk`。 [kda_fully_fused_sm100_wip.py 第 5733 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5733)

<a id="args-fd4c395889d993"></a> `KDAChunkwise.convert_layout_c_to_a`：`c_layout.shape[0]`。 [kda_fully_fused_sm100_wip.py 第 5228 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5228)

<a id="args-8a56dfd72b30bc"></a> `KDAChunkwise.convert_layout_c_to_a`：`tiled_mma.tv_layout_A.shape[1]`。 [kda_fully_fused_sm100_wip.py 第 5229 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5229)

<a id="args-89a819a9347ccd"></a> `KDAChunkwise.exec_mma`：`tCrB`，`mode=[2]`。 [kda_fully_fused_sm100_wip.py 第 5483 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5483)

<a id="args-1093531f7beef3"></a> `KDAChunkwise.kernel`：`tQKcMqk_subchunk`。 [kda_fully_fused_sm100_wip.py 第 3548 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L3548)

[返回cute.size 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
