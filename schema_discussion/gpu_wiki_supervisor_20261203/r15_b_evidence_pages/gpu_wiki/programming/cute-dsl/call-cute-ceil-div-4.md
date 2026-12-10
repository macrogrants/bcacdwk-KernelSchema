# cute.ceil_div · 调用时的参数与作用域（4）

向上取整的商计算 tile/block 数，最后一块可能不满。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-8f528a91ac2e28"></a> `cluster_reduce`：`num_total`，`32`。 [fp4_common.py 第 1245 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1245)

<a id="args-fda45f24be9742"></a> `cluster_reduce`：`warps_per_row * cluster_n`，`cute.arch.WARP_SIZE`。 [reduce.py 第 101 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L101)

<a id="args-1d429c71b42446"></a> `cluster_reduce_multirow`：`num_total`，`32`。 [utils.py 第 528 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L528)

<a id="args-a73446f17acb38"></a> `compute_sm100_fmha_grid`：`cute.size(o_shape[0])`，`cta_tiler[0]`。 [tile_scheduler.py 第 1387 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1387)

<a id="args-80fc6cd3c3530d"></a> `compute_sm100_fmha_grid_clc`：`cute.size(o_shape[0])`，`cta_tiler[0]`。 [tile_scheduler.py 第 1632 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1632)

<a id="args-4b74abce6cbb4f"></a> `get_trip_count`：`(blk_coord[0] + 1) * tile_shape[0] + causal_offset`，`tile_shape[1]`。 [mask.py 第 41 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/mask.py#L41)

<a id="args-87019d5c5f7b50"></a> `get_trip_count`：`max_kv + 1`，`tile_shape[1]`。 [mask.py 第 52 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/mask.py#L52)

<a id="args-fd61ea6b382494"></a> `get_trip_count`：`seqlen_k`，`tile_shape[1]`。 [mask.py 第 37 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/mask.py#L37)

<a id="args-feb5af40d559c0"></a> `hooked_PersistentTileSchedulerParams_init`：`self.problem_shape_ntile_mnl`，`cluster_shape_mnk[:2]`，`loc=loc`，`ip=ip`。 [blockscaled_contiguous_grouped_gemm_finalize_fusion.py 第 223 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blackwell/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L223)

<a id="args-7b1f4643ad22ac"></a> `host_function`：`(*c.layout.shape, 1)`，`(mma_tiler_mnk[0] // cute.size(tiled_mma.thr_id.shape), mma_tiler_mnk[1])`。 [dense_gemm_4.py 第 513 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_4.py#L513)

<a id="args-b21036ca1088d7"></a> `host_function`：`(*c.layout.shape, 1)`，`mma_tiler_mnk[:2]`。 [dense_gemm_2.py 第 366 行](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/modal/blackwell/dense_gemm_2.py#L366)

<a id="args-1ea9b2e2cba05a"></a> `mask_r2p_lambda`：`ncol`，`CHUNK_SIZE`。 [mask.py 第 90 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/mask.py#L90)

<a id="args-05509eb090b625"></a> `online_softmax_reduce`：`warps_per_row * cluster_n`，`cute.arch.WARP_SIZE`。 [reduce.py 第 261 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L261)

<a id="args-c0da31498b259e"></a> `run_gdn_decode_bf16state_mtp_ilp4`：`v_dim`，`tile_v`。 [gdn_decode_bf16_state.py 第 2470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2470)

<a id="args-03007641a9ceb4"></a> `run_gdn_decode_kernel_big_batch_nontranspose`：`v_dim`，`TILE_V_NT`。 [gdn_decode_nontranspose.py 第 630 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L630)

<a id="args-a941efd1800fc2"></a> `run_gdn_decode_kernel_big_batch_pretranspose`：`v_dim`，`TILE_V`。 [gdn_decode_pretranspose.py 第 838 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L838)

<a id="args-0306d690b819a1"></a> `run_gdn_decode_kernel_small_batch_nontranspose`：`v_dim`，`TILE_V_SMALL_NT`。 [gdn_decode_nontranspose.py 第 550 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L550)

<a id="args-642f0a2ecb20e2"></a> `run_gdn_decode_kernel_small_batch_pretranspose`：`v_dim`，`TILE_V`。 [gdn_decode_pretranspose.py 第 731 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L731)

<a id="args-51021f6bb397cc"></a> `run_gdn_verify_kernel_mtp`：`v_dim`，`tile_v`。 [gdn_decode_mtp.py 第 1557 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1557)

<a id="args-091e22de71a78a"></a> `run_gdn_verify_kernel_mtp_inline`：`v_dim`，`tile_v`。 [gdn_decode_mtp.py 第 2441 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2441)

<a id="args-4a0a469b56e150"></a> `run_la_decode_kernel_big_batch_pretranspose`：`v_dim`，`TILE_V_BIG`。 [la_decode.py 第 446 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L446)

<a id="args-40cc9ef8eb50d2"></a> `run_la_decode_kernel_small_batch_pretranspose`：`v_dim`，`TILE_V_SMALL`。 [la_decode.py 第 530 行](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/la_decode.py#L530)

<a id="args-2b855c10ff611c"></a> `sgemm_host`：`c.shape`，`(tile_m, tile_n)`。 [mma_atom.py 第 161 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/mma_atom.py#L161)

<a id="args-56ae50f1b12691"></a> `split_block_range`：`block_count`，`num_splits`。 [block_sparse_utils.py 第 557 行](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L557)

<a id="args-d047b3ed31dba8"></a> `tile_atom_to_shape_SF_strided`：`shape[0]`，`128`。 [layout_utils.py 第 379 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L379)

<a id="args-d9aa47cc80b5ad"></a> `tile_atom_to_shape_SF_strided`：`shape[1]`，`sf_vec_size * 4`。 [layout_utils.py 第 380 行](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L380)

[返回cute.ceil_div 专题](layout-and-pipelines.md#layout) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-layout-guide.md#category-6317310cf)
