# cute.make_layout · 调用时的参数与作用域（16）

从 shape、stride 构造坐标到偏移的映射。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-16db83a61d5e05"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`(4, 32)`，`stride=(32, 1)`。 [gdn_decode_pretranspose.py 第 723 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L723)

<a id="args-8154a8db0acb5e"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`(TILE_V, TILE_K, NUM_STAGES)`，`stride=(TILE_K, 1, TILE_V * TILE_K)`。 [gdn_decode_pretranspose.py 第 739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L739)

<a id="args-eaffbfd86451f6"></a> `run_la_decode_kernel_big_batch_pretranspose`：`(1, 4)`。 [la_decode.py 第 442 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L442)

<a id="args-543c57f80db306"></a> `run_la_decode_kernel_big_batch_pretranspose`：`(NUM_WARPS_BIG, 32)`，`stride=(32, 1)`。 [la_decode.py 第 438 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L438)

<a id="args-7bf4f7990129dc"></a> `run_la_decode_kernel_big_batch_pretranspose`：`(TILE_V_BIG, TILE_K, NUM_STAGES_BIG)`，`stride=(TILE_K, 1, TILE_V_BIG * TILE_K)`。 [la_decode.py 第 451 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L451)

<a id="args-e21152e5833bb5"></a> `run_la_decode_kernel_small_batch_pretranspose`：`(1, 4)`。 [la_decode.py 第 526 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L526)

<a id="args-4be0088a3cba9e"></a> `run_la_decode_kernel_small_batch_pretranspose`：`(NUM_WARPS_SMALL, 32)`，`stride=(32, 1)`。 [la_decode.py 第 522 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L522)

<a id="args-b627a3b7fd9613"></a> `run_la_decode_kernel_small_batch_pretranspose`：`(TILE_V_SMALL, TILE_K, NUM_STAGES_SMALL)`，`stride=(TILE_K, 1, TILE_V_SMALL * TILE_K)`。 [la_decode.py 第 535 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L535)

<a id="args-65727608f7b677"></a> `select_tensor_10`：`(t.layout.shape[1], t.layout.shape[0]) + t.layout.shape[2:]`，`stride=(t.layout.stride[1], t.layout.stride[0]) + t.layout.stride[2:]`。 [helpers.py 第 105 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/helpers.py#L105)

<a id="args-4b6fcbe6a8cbc0"></a> `sgemm_host`：`(1, 1)`。 [mma_atom.py 第 136 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L136)

<a id="args-4025b4ae30cea4"></a> `sgemm_host`：`(mma_m, mma_n, 1)`，`stride=(mma_n, 1, 0)`。 [mma_atom.py 第 155 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L155)

<a id="args-eed69e391ce3b4"></a> `sgemm_host`：`(tile_m, tile_k, num_stages)`，`stride=(1, tile_m, tile_k * tile_m)`。 [pipelining.py 第 195 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L195)

<a id="args-133f67a9461683"></a> `sgemm_host`：`(tile_n, tile_k, num_stages)`，`stride=(1, tile_n, tile_k * tile_n)`。 [pipelining.py 第 198 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/pipelining.py#L198)

<a id="args-f69c70b3ebcbeb"></a> `sgemm_host`：`shape=(tile_m, tile_k)`，`stride=(1, tile_m + 4)`。 [mma_atom.py 第 125 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L125)

<a id="args-cd32f52aeb7a66"></a> `sgemm_host`：`shape=(tile_n, tile_k)`，`stride=(1, tile_n + 4)`。 [mma_atom.py 第 128 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L128)

<a id="args-9f1daa75134dd1"></a> `shuffle_sync`：`(1,)`，`stride=(1,)`。 [utils.py 第 540 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L540)

<a id="args-c80e24b257d87d"></a> `sm100_4x4x1_kernel_builder.kernel`：`CLUSTER_SHAPE`。 [dense_gemm_2sm.py 第 164 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2sm.py#L164)

<a id="args-1a88c3f5590962"></a> `sm120_make_smem_layout_sfa`：`num_stages`，`stride=cute.cosize(cute.filter_zeros(smem_layout))`。 [utils.py 第 565 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L565)

<a id="args-a6d055f16e860c"></a> `sm120_make_smem_layout_sfa`：`sSFA_shape`，`stride=sSFA_stride`。 [utils.py 第 561 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L561)

<a id="args-da7bed80792725"></a> `sm120_make_smem_layout_sfb`：`num_stages`，`stride=cute.cosize(cute.filter_zeros(smem_layout))`。 [utils.py 第 651 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L651)

<a id="args-caad5ccf5966be"></a> `sm120_make_smem_layout_sfb`：`sSFB_shape`，`stride=sSFB_stride`。 [utils.py 第 647 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/utils.py#L647)

<a id="args-d09b85d074f6e6"></a> `smem_load_bf16x8_sw128`：`(8,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 138 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L138)

<a id="args-a0e64a7be95bac"></a> `smem_load_f32x4_sw128`：`(4,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 205 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L205)

<a id="args-f6b16746a0f0e6"></a> `smem_store_bf16x8_sw128`：`(8,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 170 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L170)

<a id="args-e96c2015dde935"></a> `smem_store_f32x4_sw128`：`(4,)`，`stride=(1,)`。 [chunk_wy_dqkg_sm100.py 第 230 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/chunk_wy_dqkg_sm100.py#L230)

<a id="args-4fb0359b988883"></a> `split_wg`：`(t.shape[0], t.shape[1], (num_warp_groups, cute.size(t, mode=[2]) // num_warp_groups))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 52 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L52)

<a id="args-caf01c3a9be40d"></a> `split_wg`：`(t.shape[0], t.shape[1], t.shape[2], (num_warp_groups, cute.size(t, mode=[3]) // num_warp_groups))`。 [sm100_hd256_2cta_fmha_backward_dkdvkernel.py 第 64 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/sm100_hd256_2cta_fmha_backward_dkdvkernel.py#L64)

<a id="args-f9296e3cd0e03d"></a> `store_h_smem_to_gmem`：`(1, copy_elems)`。 [recurrent_kda.py 第 95 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L95)

<a id="args-4a2f7961f3c444"></a> `store_h_smem_to_gmem`：`(16, 8)`，`stride=(8, 1)`。 [recurrent_kda.py 第 111 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L111)

<a id="args-1a406da878f4ee"></a> `store_h_smem_to_gmem`：`(8, 8)`，`stride=(8, 1)`。 [recurrent_kda.py 第 94 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L94)

<a id="args-3e03bd9a6de707"></a> `sum_swap_shuffle`：`elem_per_lane`。 [reduce.py 第 314 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L314)

<a id="args-800155d20b56a6"></a> `tile_atom_to_shape_SF_strided`：`(rmn, rk)`，`stride=(sf_strides[1] // 512, sf_strides[2] // 512)`。 [layout_utils.py 第 381 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L381)

<a id="args-f536ddfe56cfc3"></a> `tile_atom_to_shape_SF_strided`：`shape[2]`，`stride=sf_strides[0]`。 [layout_utils.py 第 384 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L384)

<a id="args-a91c171e0b8227"></a> `tiled_copy_1d`：`num_copy_elems`。 [copy_utils.py 第 244 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L244)

<a id="args-6b196602f7c70b"></a> `tiled_copy_1d`：`num_threads`。 [copy_utils.py 第 243 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L243)

<a id="args-883ae1ede4e4ae"></a> `tiled_copy_2d`：`(1, copy_elems)`。 [copy_utils.py 第 105 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L105)

<a id="args-efffb4cdb8d020"></a> `tiled_copy_2d`：`(1, num_copy_elems)`。 [copy_utils.py 第 263 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L263)

<a id="args-4d2182e0b294c4"></a> `unpack_gqa_layout`：`shape_unpacked`，`stride=stride_unpacked`。 [pack_gqa.py 第 112 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L112)

[返回cute.make_layout 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
