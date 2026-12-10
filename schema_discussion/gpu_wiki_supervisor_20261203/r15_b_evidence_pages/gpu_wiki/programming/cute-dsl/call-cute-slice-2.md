# cute.slice_ · 调用时的参数与作用域（2）

固定给定 mode 的坐标获得较低秩的视图。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-3999cf7ed55719"></a> `DenseGemmKernel.kernel`：`cta_layout_mnk`，`(0, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 996 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L996)

<a id="args-94f995c8a48483"></a> `DenseGemmKernel.kernel`：`cta_layout_mnk`，`(None, 0, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1008 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1008)

<a id="args-5d11a0dd04dbe1"></a> `DenseGemmKernel.kernel`：`self.mma_tiler`，`(0, None, None)`。 [dense_gemm.py 第 628 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L628)

<a id="args-8988bdfed36ed0"></a> `DenseGemmKernel.kernel`：`self.mma_tiler`，`(None, 0, None)`。 [dense_gemm.py 第 624 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L624)

<a id="args-c57be1a1346916"></a> `DenseGemmKernel.kernel`：`self.mma_tiler`，`(None, None, 0)`。 [dense_gemm.py 第 632 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm.py#L632)

<a id="args-e91a21f38f0bb7"></a> `DenseGemmKernel.kernel`：`self.tile_shape_mnk`，`(0, None, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 951 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L951)

<a id="args-085ec6fe3f486a"></a> `DenseGemmKernel.kernel`：`self.tile_shape_mnk`，`(None, 0, None)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 946 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L946)

<a id="args-fb2d967db2e873"></a> `DenseGemmKernel.kernel`：`self.tile_shape_mnk`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 988 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L988)

<a id="args-b22017d6a80593"></a> `DenseGemmKernel.kernel`：`sfa_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 872 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L872)

<a id="args-f71d988f3af863"></a> `DenseGemmKernel.kernel`：`sfb_smem_layout_staged`，`(None, None, 0)`。 [dense_blockscaled_gemm_sm120_b12x.py 第 873 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L873)

<a id="args-954305d8c8c80b"></a> `DenseGemmKernel.kernel`：`tAcA_cpasync_mkl`，`(None, None, None, tile_coord_mnl[0], k_tile_global, tile_coord_mnl[2])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1926 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1926)

<a id="args-fecb7e28fc3a44"></a> `DenseGemmKernel.kernel`：`tAcSFA_cpasync_mkl`，`(None, None, None, cpasync_sfa_tile_coord_m, k_tile_global, tile_coord_mnl[2])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1979 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1979)

<a id="args-dcee8ef095f084"></a> `DenseGemmKernel.kernel`：`tBcB_cpasync_nkl`，`(None, None, None, tile_coord_mnl[1], k_tile_global, tile_coord_mnl[2])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 1950 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L1950)

<a id="args-f98339c78d9b89"></a> `DenseGemmKernel.kernel`：`tBcSFB_cpasync_nkl`，`(None, None, None, cpasync_sfb_tile_coord_n, k_tile_global, tile_coord_mnl[2])`。 [dense_blockscaled_gemm_sm120_b12x.py 第 2009 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/dense_blockscaled_gemm_sm120_b12x.py#L2009)

<a id="args-7b27460d8a91bf"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`sK_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 325 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L325)

<a id="args-f64ed8d2fbc39c"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`sKt_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 395 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L395)

<a id="args-6683c5cb84e77d"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`sV_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 339 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L339)

<a id="args-a1ff906a44d2f2"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`sdS_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 388 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L388)

<a id="args-740bf3c514692b"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`sdSt_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 367 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L367)

<a id="args-dc22a0236d078b"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`tP_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 353 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L353)

<a id="args-16d08f61470ab8"></a> `FlashAttentionBackwardSm100._setup_smem_layout`：`tdS_layout`，`(None, None, None, 0)`。 [flash_bwd_sm100.py 第 374 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L374)

<a id="args-2d8af0612b8bf5"></a> `FlashAttentionBackwardSm100.compute_loop`：`sdS_epi_layout.outer`，`(None, None, 0)`。 [flash_bwd_sm100.py 第 2938 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L2938)

<a id="args-cf63e90ca07a89"></a> `FlashAttentionBackwardSm100.load`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [flash_bwd_sm100.py 第 1801 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1801)

<a id="args-ad718d99e29adc"></a> `FlashAttentionBackwardSm100.load`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [flash_bwd_sm100.py 第 1811 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_bwd_sm100.py#L1811)

<a id="args-763f44c4f03559"></a> `FlashAttentionForwardCombine.load_O_partial`：`mO_cur_partial_layout`，`(0, None, None, 0)`。 [flash_fwd_combine.py 第 688 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/flash_fwd_combine.py#L688)

<a id="args-6cc6aedb04234c"></a> `GemmSm100.__call__`：`self.a_smem_layout_staged`，`(None, None, None, 0)`。 [gemm_sm100.py 第 609 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L609)

<a id="args-9911a9ff28e893"></a> `GemmSm100.__call__`：`self.b_smem_layout_staged`，`(None, None, None, 0)`。 [gemm_sm100.py 第 610 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L610)

<a id="args-2a09803dbd5249"></a> `GemmSm100.__call__`：`self.epi_c_smem_layout_staged`，`(None, None, 0)`。 [gemm_sm100.py 第 730 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L730)

<a id="args-8092d17e11070e"></a> `GemmSm100.__call__`：`self.sfa_smem_layout_staged`，`(None, None, None, 0)`。 [gemm_sm100.py 第 661 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L661)

<a id="args-3e2ae7e7b36f94"></a> `GemmSm100.__call__`：`self.sfb_smem_layout_staged`，`(None, None, None, 0)`。 [gemm_sm100.py 第 675 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L675)

<a id="args-9227171dedd5d2"></a> `GemmSm100.kernel`：`cluster_layout_sfb_vmnk`，`(0, None, 0, 0)`。 [gemm_sm100.py 第 1207 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1207)

<a id="args-c2958f4181117e"></a> `GemmSm100.kernel`：`cluster_layout_vmnk`，`(0, 0, None, 0)`。 [gemm_sm100.py 第 1137 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1137)

<a id="args-6bd5dd49cc223a"></a> `GemmSm100.kernel`：`cluster_layout_vmnk`，`(0, None, 0, 0)`。 [gemm_sm100.py 第 1187 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1187)

<a id="args-a84ca33dca867c"></a> `GemmSm100.kernel`：`sfa_smem_layout`，`(None, None, None, 0)`。 [gemm_sm100.py 第 1453 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1453)

<a id="args-5440b260b5518e"></a> `GemmSm100.kernel`：`sfb_smem_layout`，`(None, None, None, 0)`。 [gemm_sm100.py 第 1466 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1466)

<a id="args-80ae24873314a7"></a> `GemmSm120.kernel`：`cluster_layout_mnk`，`(0, None, 0)`。 [gemm_sm120.py 第 300 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L300)

<a id="args-9c1b4118fd9f00"></a> `GemmSm120.kernel`：`cluster_layout_mnk`，`(None, 0, 0)`。 [gemm_sm120.py 第 321 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L321)

<a id="args-0688fba7d25fc5"></a> `GemmSm90.__call__`：`self.a_smem_layout_staged`，`(None, None, 0)`。 [gemm_sm90.py 第 426 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L426)

<a id="args-dabd57512dda95"></a> `GemmSm90.__call__`：`self.b_smem_layout_staged`，`(None, None, 0)`。 [gemm_sm90.py 第 427 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L427)

<a id="args-9cff761b0ceeb1"></a> `GemmSm90.__call__`：`self.epi_c_smem_layout_staged`，`(None, None, 0)`。 [gemm_sm90.py 第 450 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L450)

<a id="args-8e687e51dfa738"></a> `GemmSm90._compute_stages`：`cta_tile_shape_mnk`，`(0, None, None)`。 [gemm_sm90.py 第 1287 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1287)

<a id="args-279984082a06a4"></a> `GemmSm90._compute_stages`：`cta_tile_shape_mnk`，`(None, 0, None)`。 [gemm_sm90.py 第 1286 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1286)

<a id="args-67f0d37df161c1"></a> `GemmSm90._make_smem_layouts`：`cta_tile_shape_mnk`，`(0, None, None)`。 [gemm_sm90.py 第 1403 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1403)

<a id="args-fb7c3b2608510c"></a> `GemmSm90._make_smem_layouts`：`cta_tile_shape_mnk`，`(None, 0, None)`。 [gemm_sm90.py 第 1388 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L1388)

<a id="args-894bc39231b1ab"></a> `GemmSm90.kernel`：`cluster_layout_mnk`，`(0, None, 0)`。 [gemm_sm90.py 第 700 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L700)

<a id="args-8fcee3adebd32d"></a> `GemmSm90.kernel`：`cluster_layout_mnk`，`(None, 0, 0)`。 [gemm_sm90.py 第 721 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L721)

<a id="args-8ac81e7970e41d"></a> `GemmTmaBase._make_tma_epi_atoms_and_tensors`：`epi_smem_layout_staged`，`(None, None, 0)`。 [gemm_base.py 第 707 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_base.py#L707)

<a id="args-e9123deb288cff"></a> `KDAChunkwise.local_tile_partition_for_mma_operand`：`tile_shape`，`coord`。 [kda_fully_fused_sm100_wip.py 第 5528 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5528)

<a id="args-8212a1875c1703"></a> `KDAChunkwise.make_s2r_partitions_prologue`：`tXsX_s2r.shape`，`(None, None, None, 0)`。 [kda_fully_fused_sm100_wip.py 第 5836 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5836)

<a id="args-044441124da951"></a> `KDAChunkwise.make_s2r_partitions_v`：`tXsX_s2r.shape`，`(None, None, None, 0)`。 [kda_fully_fused_sm100_wip.py 第 5791 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5791)

<a id="args-665129240fa092"></a> `KDAChunkwise.tmem_store_and_partition_acc`：`tCtAcc_partitioned.shape`，`(None, None, None, None, 0)`。 [kda_fully_fused_sm100_wip.py 第 4367 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4367)

<a id="args-96adb6354fe92f"></a> `LinearAttentionChunkwise.local_tile_partition_for_mma_operand`：`tile_shape`，`coord`。 [linear_attn_sm100.py 第 1988 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1988)

<a id="args-51735beab0df95"></a> `LinearAttentionChunkwise.tmem_store_and_partition_acc`：`tCtAcc_partitioned.shape`，`(None, None, None, None, 0)`。 [linear_attn_sm100.py 第 1623 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1623)

<a id="args-b41530ce619abf"></a> `LinearAttentionChunkwise.tmem_store_and_partition_kv`：`tCtState_partitioned.shape`，`(None, None, None, 0)`。 [linear_attn_sm100.py 第 1601 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1601)

<a id="args-7ab7b6988b4ec9"></a> `LinearAttentionChunkwiseDecay.local_tile_partition_for_mma_operand`：`tile_shape`，`coord`。 [lightning_attn_sm100.py 第 2742 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2742)

<a id="args-5fac5d7d103b13"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_acc`：`tCtAcc_partitioned.shape`，`(None, None, None, None, 0)`。 [lightning_attn_sm100.py 第 2328 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2328)

<a id="args-ff151abebd63ec"></a> `LinearAttentionChunkwiseDecay.tmem_store_and_partition_kv`：`tCtState_partitioned.shape`，`(None, None, None, 0)`。 [lightning_attn_sm100.py 第 2306 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2306)

<a id="args-c9160f23fe5997"></a> `MoEDynamicKernel.kernel`：`a_smem_staged`，`(None, None, 0)`。 [moe_dynamic_kernel.py 第 753 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L753)

<a id="args-d5b2875be6c409"></a> `MoEDynamicKernel.kernel`：`b_smem_staged`，`(None, None, 0)`。 [moe_dynamic_kernel.py 第 754 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L754)

<a id="args-49a99b93ceea27"></a> `MoEDynamicKernel.kernel`：`cta_layout_mnk`，`(0, None, 0)`。 [moe_dynamic_kernel.py 第 1533 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1533)

<a id="args-b5ff99e4785f53"></a> `MoEDynamicKernel.kernel`：`cta_layout_mnk`，`(None, 0, 0)`。 [moe_dynamic_kernel.py 第 1535 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1535)

<a id="args-1fbf710148060d"></a> `MoEDynamicKernel.kernel`：`self.tile_shape_mnk`，`(0, None, None)`。 [moe_dynamic_kernel.py 第 1520 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1520)

<a id="args-7b15234740425c"></a> `MoEDynamicKernel.kernel`：`self.tile_shape_mnk`，`(None, 0, None)`。 [moe_dynamic_kernel.py 第 1511 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L1511)

<a id="args-dcaf1017b3c55c"></a> `MoEDynamicKernel.kernel`：`sfa_smem_staged`，`(None, None, 0)`。 [moe_dynamic_kernel.py 第 755 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L755)

<a id="args-0c574e87e28fb8"></a> `MoEDynamicKernel.kernel`：`sfb_smem_staged`，`(None, None, 0)`。 [moe_dynamic_kernel.py 第 756 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell_sm12x/moe_dynamic_kernel.py#L756)

[返回cute.slice_ 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
