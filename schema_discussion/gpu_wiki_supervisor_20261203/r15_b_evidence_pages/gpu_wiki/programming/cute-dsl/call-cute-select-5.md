# cute.select · 调用时的参数与作用域（5）

按 mode 序号选择子结构，顺序影响输出坐标。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-403d2c387c89a4"></a> `GemmSm100.kernel`：`self.mma_tiler_sfb`，`[1, 2]`。 [gemm_sm100.py 第 1121 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm100.py#L1121)

<a id="args-e699d8dba21aad"></a> `GemmSm120.kernel`：`self.cta_tile_shape_mnk`，`[0, 2]`。 [gemm_sm120.py 第 292 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L292)

<a id="args-e25564248d52ce"></a> `GemmSm120.kernel`：`self.cta_tile_shape_mnk`，`[1, 2]`。 [gemm_sm120.py 第 313 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm120.py#L313)

<a id="args-50765b54a58224"></a> `GemmSm90.kernel`：`self.cta_tile_shape_mnk`，`[0, 2]`。 [gemm_sm90.py 第 692 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L692)

<a id="args-6439ffdbaeefb2"></a> `GemmSm90.kernel`：`self.cta_tile_shape_mnk`，`[1, 2]`。 [gemm_sm90.py 第 713 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sm90.py#L713)

<a id="args-570bcc4fa6b228"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_k`，`mma_modes`。 [gqa_decode.py 第 393 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L393)

<a id="args-60086ffddf766d"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_o`，`(0, 1, 2)`。 [gqa_decode.py 第 371 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L371)

<a id="args-d53a6a96518864"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_o`，`mode=[0, 1]`。 [gqa_decode.py 第 407 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L407)

<a id="args-ab94c969d15385"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_q`，`mma_modes`。 [gqa_decode.py 第 386 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L386)

<a id="args-cacd22e3bcd136"></a> `GroupedQueryAttentionDecode.__call__`：`smem_layout_v`，`mma_modes`。 [gqa_decode.py 第 400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L400)

<a id="args-40f64e19087dcb"></a> `GroupedQueryAttentionDecode.gemm_view`：`t_bshd.layout`，`reorder`。 [gqa_decode.py 第 170 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L170)

<a id="args-666a845f614fa8"></a> `GroupedQueryAttentionDecode.launch_reduction.reverse`：`t.layout`，`modes`。 [gqa_decode.py 第 1836 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L1836)

<a id="args-f1cecdd04bab09"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_k_tma`，`[0, 1, 3]`。 [gqa_decode_paged.py 第 346 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L346)

<a id="args-f8dbfcda799bc6"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_o`，`mode=[0, 1]`。 [gqa_decode_paged.py 第 389 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L389)

<a id="args-dcb06ee416fae8"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_q`，`mma_modes`。 [gqa_decode_paged.py 第 376 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L376)

<a id="args-4e4882d43ebfc1"></a> `GroupedQueryAttentionDecodePaged.__call__`：`smem_layout_v_tma`，`[0, 2, 3]`。 [gqa_decode_paged.py 第 352 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L352)

<a id="args-f3a205061c592f"></a> `KDAChunkwise.__call__`：`g_smem_layout_staged`，`mode=[0, 1, 2]`。 [kda_fully_fused_sm100_wip.py 第 712 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L712)

<a id="args-d7a101f809cfb2"></a> `KDAChunkwise.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [kda_fully_fused_sm100_wip.py 第 682 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L682)

<a id="args-050b0a58076d85"></a> `KDAChunkwise.__call__`：`kv_k_smem_layout_staged`，`mode=[0, 1, 2]`。 [kda_fully_fused_sm100_wip.py 第 691 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L691)

<a id="args-dd3859b12928f0"></a> `KDAChunkwise.__call__`：`o_smem_layout_staged`，`mode=[0, 1]`。 [kda_fully_fused_sm100_wip.py 第 724 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L724)

<a id="args-89385d763f51c1"></a> `KDAChunkwise.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [kda_fully_fused_sm100_wip.py 第 671 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L671)

<a id="args-e1d22bb146057d"></a> `KDAChunkwise.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [kda_fully_fused_sm100_wip.py 第 701 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L701)

<a id="args-8c94955595e111"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`sAInv.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5182 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5182)

<a id="args-32b16302694cbb"></a> `KDAChunkwise.compute_diagonal_inverse_16x16_to_32x32`：`sC.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5181 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5181)

<a id="args-aa88ae8195d8bd"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`sAInv.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5323 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5323)

<a id="args-2e873043be2f78"></a> `KDAChunkwise.compute_diagonal_inverse_32x32_to_64x64`：`sC.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5322 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5322)

<a id="args-37f0bc95691a68"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sAInv.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5048 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5048)

<a id="args-914e99fb55713d"></a> `KDAChunkwise.compute_diagonal_inverse_8x8_to_16x16`：`sC.layout`，`mode=[1, 0]`。 [kda_fully_fused_sm100_wip.py 第 5047 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L5047)

<a id="args-2ff92c1c89528c"></a> `KDAChunkwise.kernel`：`self.vp_mma_tiler`，`mode=[0, 1]`。 [kda_fully_fused_sm100_wip.py 第 4059 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_fully_fused_sm100_wip.py#L4059)

<a id="args-3747939c2f5860"></a> `LinearAttentionChunkwise.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [linear_attn_sm100.py 第 498 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L498)

<a id="args-53289e29e126bf"></a> `LinearAttentionChunkwise.__call__`：`kv_k_smem_layout_staged`，`mode=[0, 1, 2]`。 [linear_attn_sm100.py 第 507 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L507)

<a id="args-779315f72accf4"></a> `LinearAttentionChunkwise.__call__`：`o_smem_layout_staged`，`mode=[0, 1]`。 [linear_attn_sm100.py 第 526 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L526)

<a id="args-df65d9fd1e9f4a"></a> `LinearAttentionChunkwise.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [linear_attn_sm100.py 第 487 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L487)

<a id="args-445e1771e1c7e2"></a> `LinearAttentionChunkwise.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [linear_attn_sm100.py 第 517 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L517)

<a id="args-10f27058ad2fea"></a> `LinearAttentionChunkwise.kernel`：`self.vp_mma_tiler`，`mode=[0, 1]`。 [linear_attn_sm100.py 第 1398 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/linear_attn_sm100.py#L1398)

<a id="args-123de1f4d62eff"></a> `LinearAttentionChunkwiseDecay.__call__`：`k_smem_layout_staged`，`mode=[0, 1, 2]`。 [lightning_attn_sm100.py 第 591 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L591)

<a id="args-8a488215f78af6"></a> `LinearAttentionChunkwiseDecay.__call__`：`o_smem_layout_staged`，`mode=[0, 1]`。 [lightning_attn_sm100.py 第 610 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L610)

<a id="args-2006896b29cffd"></a> `LinearAttentionChunkwiseDecay.__call__`：`q_smem_layout_staged`，`mode=[0, 1, 2]`。 [lightning_attn_sm100.py 第 580 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L580)

<a id="args-4b7f8f34ab986e"></a> `LinearAttentionChunkwiseDecay.__call__`：`v_smem_layout_staged`，`mode=[0, 1, 2]`。 [lightning_attn_sm100.py 第 601 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L601)

<a id="args-d281106cf97a7a"></a> `LinearAttentionChunkwiseDecay.kernel`：`self.vp_mma_tiler`，`mode=[0, 1]`。 [lightning_attn_sm100.py 第 2047 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/lightning_attn_sm100.py#L2047)

<a id="args-547c7b1a4e2535"></a> `LoaderRole.partition_k`：`self.qk_mma_tiler`，`mode=[1, 2]`。 [loader_tma.py 第 89 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L89)

<a id="args-991335af558dbe"></a> `LoaderRole.partition_q`：`self.qk_mma_tiler`，`mode=[0, 2]`。 [loader_tma.py 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L67)

<a id="args-4c7a2e82ca9dc3"></a> `LoaderRole.partition_v`：`self.pv_mma_tiler`，`mode=[1, 2]`。 [loader_tma.py 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L111)

<a id="args-4422af62a39d65"></a> `LoaderRole.run`：`self.pv_mma_tiler`，`mode=[1, 2]`。 [loader_tma.py 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L247)

<a id="args-62e12d85de38b6"></a> `LoaderRole.run`：`self.qk_mma_tiler`，`mode=[0, 2]`。 [loader_tma.py 第 221 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L221)

<a id="args-c29844eb0c3680"></a> `LoaderRole.run`：`self.qk_mma_tiler`，`mode=[1, 2]`。 [loader_tma.py 第 234 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L234)

<a id="args-381bf86c560cea"></a> `MLAComputeRole.softmax`：`cta_qk_tiler`，`mode=[0, 1]`。 [mla_compute.py 第 228 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L228)

<a id="args-b5b9d0cca3b6e6"></a> `MLAComputeRole.softmax`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_compute.py 第 214 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L214)

<a id="args-fff27b731bae82"></a> `MLACorrectionRole._tmem_load_partition`：`cta_pv_tiler`，`mode=[0, 1]`。 [mla_correction.py 第 162 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L162)

<a id="args-7a4b1043269bf6"></a> `MLACorrectionRole._tmem_load_partition`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_correction.py 第 132 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L132)

<a id="args-bc9add1ef8547c"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`self.mma_qk_rope_tiler`，`mode=[0, 2]`。 [mla_loader_fp8.py 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L81)

<a id="args-06abbcfaac6e0c"></a> `MLAFP8LoaderKRole._setup_tma_partitions`：`self.mma_qk_tiler`，`mode=[0, 2]`。 [mla_loader_fp8.py 第 79 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L79)

<a id="args-05b586a489250f"></a> `MLALoaderRole._setup_tma_partitions`：`self.mma_qk_rope_tiler`，`mode=[0, 2]`。 [mla_loader.py 第 243 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L243)

<a id="args-5c974455153ede"></a> `MLALoaderRole._setup_tma_partitions`：`self.mma_qk_tiler`，`mode=[0, 2]`。 [mla_loader.py 第 241 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L241)

<a id="args-bbd12e04089e25"></a> `MLAMmaFP8Role.run`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_mma_fp8.py 第 272 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L272)

<a id="args-8926d45620156c"></a> `MLAMmaFP8Role.run`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_mma_fp8.py 第 265 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma_fp8.py#L265)

<a id="args-145a2b5a704e53"></a> `MLAMmaRole.run`：`self.mma_pv_tiler`，`mode=[0, 1]`。 [mla_mma.py 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L296)

<a id="args-5d90367bd7c26a"></a> `MLAMmaRole.run`：`self.mma_qk_tiler`，`mode=[0, 1]`。 [mla_mma.py 第 289 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_mma.py#L289)

<a id="args-8dc4a4ca32d3e3"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`sAInv.layout`，`mode=[1, 0]`。 [inv.py 第 391 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L391)

<a id="args-c17424897289fe"></a> `MatrixInverse64x64.compute_diagonal_inverse_16x16_to_32x32`：`sC.layout`，`mode=[1, 0]`。 [inv.py 第 390 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L390)

<a id="args-ae846a9d560f0e"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`sAInv.layout`，`mode=[1, 0]`。 [inv.py 第 515 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L515)

<a id="args-97e5e5d6ad9dc5"></a> `MatrixInverse64x64.compute_diagonal_inverse_32x32_to_64x64`：`sC.layout`，`mode=[1, 0]`。 [inv.py 第 514 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L514)

<a id="args-d58f84fecddfbc"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sAInv.layout`，`mode=[1, 0]`。 [inv.py 第 253 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L253)

<a id="args-28eae2f7837ea1"></a> `MatrixInverse64x64.compute_diagonal_inverse_8x8_to_16x16`：`sC.layout`，`mode=[1, 0]`。 [inv.py 第 252 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L252)

<a id="args-58d2aa7dc4aedf"></a> `PagedKVManager._flatten_smem_sm100`：`sX_pi.layout`，`mode=[1, 0]`。 [paged_kv.py 第 184 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L184)

[返回cute.select 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
