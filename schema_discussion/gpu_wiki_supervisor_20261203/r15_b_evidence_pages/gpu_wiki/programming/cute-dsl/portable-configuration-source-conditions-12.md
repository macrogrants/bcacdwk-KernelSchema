# PORTABLE · 内核配置如何取值（12）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fde279a12f5e8"></a> `_for_blackwell_bwd`。线程布局 `bytes_per_thread_frag` 取 `N // cluster_n // threads_per_row * max_bytes`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L224)

<a id="rule-059a4c80923bc"></a> `_for_blackwell_bwd`。分支 `N <= 64`。线程数 `threads_per_row` 取 `8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L178)

<a id="rule-5fe6c06c2814b"></a> `_for_blackwell_bwd`。分支 `row_bytes >= 48 * 1024`。cluster 配置 `cluster_n` 取 `4 if 0 < T_hint <= 1024 and row_bytes <= 64 * 1024 else 8`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L205)

<a id="rule-54be631a042a0"></a> `_for_blackwell_bwd`。分支 `row_bytes >= 48 * 1024`。线程数 `(num_threads, threads_per_row)` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L206)

<a id="rule-537059b21cf5e"></a> `_for_blackwell_bwd`。分支 `非（N <= 64）；N <= 128`。线程数 `threads_per_row` 取 `16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L180)

<a id="rule-058e7dbd1af18"></a> `_for_blackwell_bwd`。分支 `非（N <= 64）；非（N <= 128）；N <= 256`。线程数 `threads_per_row` 取 `32`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L182)

<a id="rule-1819d4de721ed"></a> `_for_blackwell_bwd`。分支 `非（N <= 64）；非（N <= 128）；非（N <= 256）；N <= 512`。线程数 `threads_per_row` 取 `64`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L184)

<a id="rule-e1034f7ad9da2"></a> `_for_blackwell_bwd`。分支 `非（N <= 64）；非（N <= 128）；非（N <= 256）；非（N <= 512）`。线程数 `threads_per_row` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L186)

<a id="rule-7028aadc762ee"></a> `_for_blackwell_bwd`。分支 `非（row_bytes >= 48 * 1024）；row_bytes > 16 * 1024`。cluster 配置 `cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L218)

<a id="rule-dbddf86b045dd"></a> `_for_blackwell_bwd`。分支 `非（row_bytes >= 48 * 1024）；row_bytes > 16 * 1024`。线程数 `(num_threads, threads_per_row)` 取 `(256, 256)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L219)

<a id="rule-c34513d0a717f"></a> `_for_blackwell_bwd`。分支 `非（row_bytes >= 48 * 1024）；非（row_bytes > 16 * 1024）`。cluster 配置 `cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L221)

<a id="rule-5312dbb17be89"></a> `_for_blackwell_bwd`。分支 `非（row_bytes >= 48 * 1024）；非（row_bytes > 16 * 1024）`。线程数 `(num_threads, threads_per_row)` 取 `(128, 128)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L222)

<a id="rule-1c68904530b87"></a> `_for_hopper_bwd`。线程数 `num_threads` 取 `128 if N <= 4096 else 256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L133)

<a id="rule-5563de16f9d3f"></a> `_for_hopper_bwd`。线程数 `threads_per_row` 取 `256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L139)

<a id="rule-01c84b9bbf3ef"></a> `_for_hopper_bwd`。分支 `arch_major < 9`。cluster 配置 `cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L142)

<a id="rule-4860dd1f66439"></a> `_for_hopper_bwd`。分支 `非（arch_major < 9）`。cluster 配置 `max_cluster` 取 `8 if arch_major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L144)

<a id="rule-f607e212b3ef9"></a> `_for_hopper_fwd`。线程数 `num_threads` 取 `128 if N <= 16 * 1024 else 256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L50)

<a id="rule-faf244b753c0d"></a> `_for_hopper_fwd`。线程数 `threads_per_row` 取 `256`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L52)

<a id="rule-bdb1d4048f169"></a> `_for_hopper_fwd`。分支 `arch_major < 9`。cluster 配置 `cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L59)

<a id="rule-604a8620e2236"></a> `_for_hopper_fwd`。分支 `非（arch_major < 9）`。cluster 配置 `max_cluster` 取 `8 if arch_major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L61)

<a id="rule-b664b95f0c39d"></a> `_gemm_rms_tuned`。tile 配置 `n_tiles` 取 `(N + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1996)

<a id="rule-47fe425d6493a"></a> `_gemm_rms_tuned`。缩放项 `scale` 取 `1.0 / N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2026)

<a id="rule-30328af655a9c"></a> `_gemm_rms_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2001)

<a id="rule-e2451f03c98f1"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / page_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_flash_attn.py#L1612)

<a id="rule-4e3470d11b397"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / page_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_flash_attn.py#L1773)

<a id="rule-132518a5eb032"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / page_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L405)

<a id="rule-afe1c1ad1f7d0"></a> `_generate_block_kvcache`。块配置 `num_blocks` 取 `math.ceil(seqlen_k / page_size) * batch_size * 3`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L358)

<a id="rule-e1503da65e949"></a> `_generate_varlen_inputs`。块配置 `cu_block_idx_offsets` 取 `[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L638)

<a id="rule-76b3beecf228e"></a> `_generate_varlen_inputs`。块配置 `cu_total_m_blocks` 取 `[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_block_sparsity.py#L637)

<a id="rule-f43e8d0263ee8"></a> `_get_compiled_decode_kernel`。tile 配置 `blk_tile_n` 取 `grouped_head_tile * prediction_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L197)

<a id="rule-5ac9ebc0e3ee2"></a> `_get_compiled_decode_kernel`。tile 配置 `sequence_tile` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L199)

<a id="rule-9c99659c639bd"></a> `_get_compiled_decode_kernel`。分支 `prediction_tile > 1 and blk_tile_n > 8`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L201)

<a id="rule-568709655e3d5"></a> `_get_compiled_kernel`。数据类型 `cutlass_dtype` 取 `cutlass.Float16 if is_fp16 else cutlass.BFloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L928)

<a id="rule-b4f1d6244b17e"></a> `_get_compiled_kernel`。数据类型 `cutlass_dtype` 取 `cutlass.Float16 if is_fp16 else cutlass.BFloat16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L678)

<a id="rule-84c2b313eabe7"></a> `_get_compiled_mla_kernel`。cluster 配置 `cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L149)

<a id="rule-3fe2cc0d3d6c1"></a> `_get_compiled_mla_kernel`。tile 配置 `mma_pv_tiler_mn` 取 `(128, 256)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L147)

<a id="rule-73456efbe045b"></a> `_get_compiled_mla_kernel`。tile 配置 `mma_qk_tiler_mn` 取 `(128, 128)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L146)

<a id="rule-3b306a3ad7136"></a> `_get_compiled_mla_kernel`。分支 `非（is_var_split_kv）`。块配置 `block_split_kvs_fake` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L282)

<a id="rule-101ea70c639ac"></a> `_get_compiled_paged_decode_kernel`。tile 配置 `blk_tile_n` 取 `grouped_head_tile * prediction_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L328)

<a id="rule-ebe75b87b48ab"></a> `_get_compiled_paged_decode_kernel`。tile 配置 `sequence_tile` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L330)

<a id="rule-10fcf8fdae9a1"></a> `_get_compiled_paged_decode_kernel`。参与组或分组 `softmax_warpgroups` 取 `2 if not use_threshold and (in_dtype.width <= 8 and blk_tile_n > 8 or (in_dtype.width == 16 and blk_tile_n > 16)) else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L336)

<a id="rule-1c3851f8f80bd"></a> `_get_compiled_paged_decode_kernel`。分支 `use_threshold`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L332)

<a id="rule-012806f51e1de"></a> `_get_compiled_paged_decode_kernel`。分支 `非（use_threshold）；prediction_tile > 1 and blk_tile_n > 8`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L334)

<a id="rule-bdcf4e550bbf4"></a> `_get_compiled_prefill_kernel`。数据类型 `_dtype_width_map` 取 `{cutlass.Float16: 16, cutlass.BFloat16: 16, cutlass.Float8E4M3FN: 8}`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_prefill.py#L72)

<a id="rule-f171c34cd6e81"></a> `_get_curr_blocksparse_tensors`。分支 `非（const_expr(full_block_cnt is not None)）`。块配置 `curr_full_block_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L64)

<a id="rule-0ee35fbcd5f77"></a> `_get_curr_blocksparse_tensors_varlen`。块配置 `curr_block_idx_offset` 取 `seqlen_info.block_idx_offset + m_block * seqlen_info.num_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L34)

<a id="rule-8051a9787d217"></a> `_get_curr_blocksparse_tensors_varlen`。块配置 `curr_m_block` 取 `seqlen_info.m_block_offset + m_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L33)

<a id="rule-8838eb0f673bd"></a> `_get_curr_blocksparse_tensors_varlen`。分支 `非（const_expr(full_block_cnt is not None)）`。块配置 `curr_full_block_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L44)

<a id="rule-aa52bad9d04e0"></a> `_get_lane_warp_layouts`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L115)

<a id="rule-f02c819850592"></a> `_get_lane_warp_layouts`。坐标布局 `layout_tv` 取 `tiled_copy.layout_src_tv_tiled if reference_src else tiled_copy.layout_dst_tv_tiled`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L108)

<a id="rule-f232c7f3cd201"></a> `_get_lane_warp_layouts`。尺寸 `(tile_M_size, tile_N_size)` 取 `(cute.size(tiled_copy.tiler_mn[0]), cute.size(tiled_copy.tiler_mn[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L110)

<a id="rule-70c9dad07de2b"></a> `_get_sm100_configs`。tile 配置 `tile_n_vals` 取 `[64, 128, 160, 192, 224, 256]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L112)

<a id="rule-d7f6814948fa1"></a> `_get_sm120_configs`。tile 配置 `tile_mn_vals_coop` 取 `[(128, 128), (128, 64), (64, 128), (128, 160), (128, 192)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L151)

<a id="rule-5280e5b68353e"></a> `_get_sm120_configs`。tile 配置 `tile_mn_vals_pingpong` 取 `[(128, 128), (128, 64), (64, 128), (128, 160)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L152)

<a id="rule-4955c7f4042f0"></a> `_get_sm120_configs`。tile 配置 `tile_mn_vals` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L153)

<a id="rule-18270260c9e50"></a> `_get_sm80_configs`。warp 数 `tile_mn_warps_vals` 取 `[(128, 128, 4), (128, 128, 8), (128, 160, 4), (128, 192, 4), (128, 192, 8), (128, 256, 8), (128, 64, 4), (64, 128, 4)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L77)

<a id="rule-b4c204f0593eb"></a> `_get_sm90_configs`。cluster 配置 `cluster` 取 `[(1, 2), (2, 1)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L48)

<a id="rule-e9a08d142d4b6"></a> `_get_sm90_configs`。tile 配置 `tile_mn_vals_coop` 取 `[(256, tile_n) for tile_n in tile_n_vals] + [(128, 224), (128, 256)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L33)

<a id="rule-e27e5e21f50ab"></a> `_get_sm90_configs`。tile 配置 `tile_mn_vals_pingpong` 取 `[(128, tile_n) for tile_n in tile_n_vals] + [(192, 128)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L38)

<a id="rule-33c421dd50309"></a> `_get_sm90_configs`。tile 配置 `tile_mn_vals` 取 `[]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L44)

<a id="rule-92c1f6517b51c"></a> `_get_sm90_configs`。tile 配置 `tile_n_vals` 取 `[128, 160, 192, 208]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L32)

<a id="rule-80d8b663e8aed"></a> `_get_sm90_configs`。分支 `epilogue in ['lse']`。cluster 配置 `cluster` 取 `[(1, 2), (2, 1)]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_config.py#L51)

<a id="rule-db5ede0831368"></a> `_get_split_kv_and_workspace_size`。tile 配置 `mma_qk_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L55)

<a id="rule-f0b807810fd8a"></a> `_get_variant_name`。数据类型 `dtype_str` 取 `f'{in_str}_{out_str}' if in_dtype != out_dtype else in_str`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L138)

<a id="rule-65d1829515a85"></a> `_hadamard_thread_col`。步幅 `stride` 取 `1 << step`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L529)

<a id="rule-2559d1eabeabf"></a> `_hadamard_thread_col`。步幅 `vals[idx + stride, col]` 取 `a - b`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L536)

<a id="rule-977497ffe7e35"></a> `_launch_rotary`。数据类型 `cu_seqlens_dtype` 取 `Int32 if cu_seqlens is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L364)

<a id="rule-c6a58d75a31a6"></a> `_launch_rotary`。数据类型 `seqlen_offsets_dtype` 取 `torch2cute_dtype_map[seqlen_offsets.dtype] if seqlen_offsets is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rotary.py#L361)

<a id="rule-708217fe71f09"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None`。块配置 `cu_block_idx_offsets` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L800)

<a id="rule-357acf52f6360"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None`。块配置 `cu_total_m_blocks_list` 取 `[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L792)

<a id="rule-0ebede8e70afa"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None`。块配置 `num_m_blocks` 取 `(seqlens_q[batch_idx] + tile_m - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L794)

<a id="rule-90c1b8ecb7663"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None；cu_seqlens_k is not None or seqused_k is not None`。块配置 `cu_block_idx_offsets_list` 取 `[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L802)

<a id="rule-df87c9944b477"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None；cu_seqlens_k is not None or seqused_k is not None`。块配置 `num_m_blocks` 取 `(seqlens_q[batch_idx] + tile_m - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L804)

<a id="rule-d022299269824"></a> `_make_block_sparse_tensors`。分支 `cu_seqlens_q is not None；cu_seqlens_k is not None or seqused_k is not None`。块配置 `num_n_blocks` 取 `(seqlens_k[batch_idx] + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L805)

<a id="rule-f51fcc10ff227"></a> `_make_block_sparse_tensors`。分支 `非（cu_seqlens_q is not None）`。块配置 `cu_block_idx_offsets` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L814)

<a id="rule-b65d78b3e1b7f"></a> `_make_block_sparse_tensors`。分支 `非（cu_seqlens_q is not None）`。块配置 `cu_total_m_blocks` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L813)

<a id="rule-0d7dce0384550"></a> `_make_fp8_mla_inputs`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L1394)

<a id="rule-5d8d481e4b7d5"></a> `_make_getitem._getitem`。几何形状 `tensor_shape` 取 `self.shape if _index_uses_ellipsis(idx) else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L98)

<a id="rule-3b33008b93207"></a> `_make_mla_config`。cluster 配置 `cluster_shape_mnk` 取 `(2, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L219)

<a id="rule-f3e8fd3524d49"></a> `_make_mla_fake_tensors`。分支 `非（is_var_split_kv）`。块配置 `block_split_kvs_fake` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L191)

<a id="rule-b99eaed765511"></a> `_make_mla_test_data`。块配置 `block_tables[b, p]` 取 `b * num_pages_per_batch + p`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_cute_dsl_mla_decode.py#L866)

<a id="rule-fddfb5f65989f"></a> `_make_setitem._setitem`。几何形状 `tensor_shape` 取 `self.shape if _index_uses_ellipsis(idx) else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/dsl/cute_tensor_indexing.py#L108)

<a id="rule-0ac72735e3b87"></a> `_normalize_varlen_custom_op_inputs`。分支 `softmax_scale is None`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(q.shape[-1])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/__init__.py#L984)

<a id="rule-078006d6f8220"></a> `_nvfp4_4over6_quant_from_values`。分支 `block_max != Float32(0.0)；非（cutlass.const_expr(disable_fp4_quant_fast_math)）`。scale factor 配置 `sf4_high_precision` 取 `sf6_high_precision * Float32(1.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1648)

<a id="rule-ca13e3fd3ae14"></a> `_nvfp4_4over6_quant_from_values`。分支 `block_max != Float32(0.0)；非（cutlass.const_expr(disable_fp4_quant_fast_math)）`。scale factor 配置 `sf6_high_precision` 取 `global_scale * (block_max * rcp_approx_ftz(Float32(6.0)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1645)

<a id="rule-fb032edc19c55"></a> `_nvfp4_standard_quant_from_amax`。分支 `非（cutlass.const_expr(disable_fp4_quant_fast_math)）`。缩放项 `scale_float` 取 `global_scale * (block_max * fp4_max_rcp)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1605)

<a id="rule-ec4f00dd03794"></a> `_pack_fp4_e2m1fn_codes`。几何形状 `packed_shape` 取 `(codes.shape[0], ceil_div(codes.shape[1], 2), codes.shape[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L123)

<a id="rule-fe627293b0e65"></a> `_pick_tile_shape`。分支 `grouped_head_tile == prediction_tile == 1 and qkv_dtype_width == 8`。参与组或分组 `grouped_head_tile` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_decode.py#L75)

<a id="rule-65b60bd3232b0"></a> `_run_mask_test`。块配置 `block_mask_nheads` 取 `1 if pack_gqa else nheads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L255)

<a id="rule-8ddf6cba3cfc8"></a> `_run_mask_test`。块配置 `block_mask_nheads` 取 `1 if pack_gqa else nheads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L349)

<a id="rule-e3d5dbd870bf5"></a> `_run_mask_test`。块配置 `block_size` 取 `(tile_m, tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L369)

<a id="rule-6849e15bdba11"></a> `_run_mask_test`。块配置 `block_size` 取 `(tile_m, tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L483)

<a id="rule-dc46beb9cb091"></a> `_run_mask_test`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L308)

<a id="rule-306394f1959d0"></a> `_run_mask_test`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L402)

<a id="rule-a0d49f8901c9d"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 10`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L251)

<a id="rule-fd99666cbf749"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 10`。tile 配置 `sparse_tile_m` 取 `2 * tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L345)

<a id="rule-c6e1d4ff6acab"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 9 and use_block_sparsity and ((sparse_tile_m, tile_n) != (128, 128))`。tile 配置 `sparse_tile_m_bwd` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L305)

<a id="rule-450ada915ff29"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 9 and use_block_sparsity and ((sparse_tile_m, tile_n) != (128, 128))`。tile 配置 `sparse_tile_m_bwd` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L399)

<a id="rule-402810f3b2ec1"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 9 and use_block_sparsity and ((sparse_tile_m, tile_n) != (128, 128))`。tile 配置 `tile_n_bwd` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L306)

<a id="rule-c441f417e5026"></a> `_run_mask_test`。分支 `COMPUTE_CAPABILITY == 9 and use_block_sparsity and ((sparse_tile_m, tile_n) != (128, 128))`。tile 配置 `tile_n_bwd` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L400)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
