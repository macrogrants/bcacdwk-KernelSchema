# PORTABLE · 内核配置如何取值（16）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-b88e5553e782a"></a> `make_mla_fp8_topology`。MMA 组织 `mma` 取 `(s.mma_warp_id,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/pipeline_topology.py#L486)

<a id="rule-669765b214fbf"></a> `make_mla_topology`。MMA 组织 `mma` 取 `(s.mma_warp_id,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/pipeline_topology.py#L393)

<a id="rule-e0bc0815fc39f"></a> `make_packgqa_tiled_tma_atom`。步幅 `stride_packed` 取 `(*[T.stride[i] for i in range(head_idx)], T.stride[0][0] * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L77)

<a id="rule-bbd8ba71f3fec"></a> `make_packgqa_tiled_tma_atom`。步幅 `stride_packed` 取 `(*[T.stride[i] for i in range(head_idx)], T.stride[0][0] * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L77)

<a id="rule-23a280635ef82"></a> `make_packgqa_tiled_tma_atom`。步幅 `stride_packed` 取 `(*[T.stride[i] for i in range(head_idx)], T.stride[0][0] * qhead_per_kvhead, *[T.stride[i] for i in range(head_idx, len(T.shape))])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L81)

<a id="rule-f2bf272f2b9e0"></a> `make_paged_tiled_tma_atom`。尺寸 `page_tile_size` 取 `min(page_size, cta_mn) if is_k_load else min(page_size, mma_tiler[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L268)

<a id="rule-ae65af22a5af1"></a> `make_prefill_topology`。MMA 组织 `mma` 取 `(s.mma_warp_id,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/pipeline_topology.py#L203)

<a id="rule-5307f31c0aefe"></a> `make_prefill_topology_transform`。MMA 组织 `mma` 取 `(s.mma_warp_id,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/pipeline_topology.py#L306)

<a id="rule-ff812eb387567"></a> `make_tiled_mma_for_arch`。分支 `非（arch.major == 9）；arch.major in [8, 12]`。MMA 组织 `mma_inst_mnk` 取 `(16, 8, 16)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/mma.py#L110)

<a id="rule-ec100a98e19c5"></a> `make_tmem_copy`。tile 配置 `tiler_mn` 取 `(cute.make_layout((128 * num_rep * num_wg // 32, 32), stride=(32, 1)),)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/copy_utils.py#L58)

<a id="rule-397ba47116853"></a> `make_tmem_layout`。步幅 `stage_stride` 取 `(cols + elems_per_col - 1) // elems_per_col * elems_per_col`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L73)

<a id="rule-d70a2b77c9754"></a> `make_tmem_layout`。分支 `rows == 64；interleaved；stage == 1`。几何形状 `stage_shape` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L79)

<a id="rule-44d20f572ba91"></a> `make_tmem_layout`。分支 `rows == 64；interleaved；stage == 1`。步幅 `stage_stride` 取 `0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L80)

<a id="rule-591d215d93d7d"></a> `make_tmem_layout`。分支 `rows == 64；interleaved；非（stage == 1）；stage == 2`。几何形状 `stage_shape` 取 `2`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L82)

<a id="rule-693312c9ce0ec"></a> `make_tmem_layout`。分支 `rows == 64；interleaved；非（stage == 1）；非（stage == 2）`。几何形状 `stage_shape` 取 `(2, 2)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L85)

<a id="rule-f165bde4c80f4"></a> `make_tmem_layout`。分支 `rows == 64；interleaved；非（stage == 1）；非（stage == 2）`。步幅 `stage_stride` 取 `(half_partition_stride, stage_stride)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L86)

<a id="rule-02db870a03dcd"></a> `mma_partition_A_vec`。几何形状 `shape` 取 `(sVec.shape[0], expand_shape, stage) if const_expr(is_colvec) else (expand_shape, sVec.shape[0], stage)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L303)

<a id="rule-80713b3784f80"></a> `mma_partition_A_vec`。步幅 `stride` 取 `(1, 0, sVec.stride[1]) if const_expr(is_colvec) else (0, 1, sVec.stride[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L308)

<a id="rule-0cd163e07339b"></a> `mma_partition_C_vec`。几何形状 `shape` 取 `(sVec.shape[0], expand_shape, stage) if const_expr(is_colvec) else (expand_shape, sVec.shape[0], stage)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L286)

<a id="rule-ac799585cb6a6"></a> `mma_partition_C_vec`。步幅 `stride` 取 `(1, 0, sVec.stride[1]) if const_expr(is_colvec) else (0, 1, sVec.stride[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L291)

<a id="rule-7ea5408fd2d17"></a> `mxfp8_gemm`。分支 `out is None；A.dim() == 2`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_blockscaled_interface.py#L230)

<a id="rule-1cf56e11791fa"></a> `mxfp8_gemm`。分支 `out is None；非（A.dim() == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[1], B.shape[2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_blockscaled_interface.py#L232)

<a id="rule-a6d9bc5b4203a"></a> `mxfp8_gemm_out`。几何形状 `expected_out_shape` 取 `(m, n) if was_2d else (l, m, n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_blockscaled_interface.py#L170)

<a id="rule-7ed1c0a058a0d"></a> `normalize_block_sparse_config`。分支 `tensors.block_size is None`。块配置 `(sparse_block_size_q, sparse_block_size_kv)` 取 `(None, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L538)

<a id="rule-1ebd0aa93caf7"></a> `normalize_block_sparse_config`。分支 `tensors.block_size is None`。块配置 `(sparse_block_size_q, sparse_block_size_kv)` 取 `(q_stage * m_block_size, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L317)

<a id="rule-3ed338a56bda8"></a> `normalize_block_sparse_config`。分支 `tensors.cu_total_m_blocks is not None`。tile 配置 `q_subtile_factor` 取 `1`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L556)

<a id="rule-485d117380246"></a> `normalize_block_sparse_config`。分支 `tensors.cu_total_m_blocks is not None`。几何形状 `expected_count_shape` 取 `(num_head, total_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L554)

<a id="rule-d84150fa2b2e2"></a> `normalize_block_sparse_config`。分支 `tensors.cu_total_m_blocks is not None`。几何形状 `expected_index_shape` 取 `(num_head, total_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L555)

<a id="rule-2823b3b9de535"></a> `normalize_block_sparse_config`。分支 `tensors.cu_total_m_blocks is not None`。块配置 `base_m_block` 取 `q_stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L546)

<a id="rule-aeaf8bf472403"></a> `normalize_block_sparse_config_bwd`。分支 `tensors.block_size is None`。块配置 `(sparse_block_size_q, sparse_block_size_kv)` 取 `(q_subtile_factor * m_block_size, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L597)

<a id="rule-65f64f206d418"></a> `normalize_block_sparse_config_bwd`。分支 `tensors.block_size is None`。块配置 `(sparse_block_size_q, sparse_block_size_kv)` 取 `(subtile_factor * m_block_size, n_block_size)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L363)

<a id="rule-7b799b4cfc0c7"></a> `online_softmax_reduce`。分支 `const_expr(reduction_buffer is not None)；const_expr(warps_per_row > 1 or cluster_n > 1)`。warp 配置 `(lane_idx, warp_idx)` 取 `(cute.arch.lane_idx(), cute.arch.warp_idx())`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L224)

<a id="rule-d7d5f73e98016"></a> `online_softmax_reduce`。分支 `const_expr(reduction_buffer is not None)；const_expr(warps_per_row > 1 or cluster_n > 1)；非（const_expr(mbar_ptr is None)）；warp_idx == 0`。warp 数 `num_warps` 取 `rows_per_block * warps_per_row`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L246)

<a id="rule-751551c961b51"></a> `pack_gqa_layout`。几何形状 `shape_packed` 取 `((qhead_per_kvhead, T.shape[0]), *[T.shape[i] for i in range(1, head_idx)], nheads_kv, *[T.shape[i] for i in range(head_idx + 1, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/pack_gqa.py#L28)

<a id="rule-45ca805b3d910"></a> `pack_gqa_layout`。几何形状 `shape_packed` 取 `((qhead_per_kvhead, T.shape[0]), *[T.shape[i] for i in range(1, head_idx)], nheads_kv, *[T.shape[i] for i in range(head_idx + 1, len(T.shape))])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/pack_gqa.py#L28)

<a id="rule-3639b4f47f0b3"></a> `pack_gqa_layout`。几何形状 `shape_packed` 取 `((qhead_per_kvhead, T.shape[0]), *[T.shape[i] for i in range(1, head_idx)], nheads_kv, *[T.shape[i] for i in range(head_idx + 1, len(T.shape))])`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/pack_gqa.py#L28)

<a id="rule-248ec78d3477e"></a> `process_nvfp4_block_fp8`。分支 `cutlass.const_expr(disable_fp4_quant_fast_math)`。缩放项 `prescale` 取 `Float32(6.0) * rcp_rn(global_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1990)

<a id="rule-4407bdf9b7a4c"></a> `process_nvfp4_block_fp8`。分支 `非（cutlass.const_expr(disable_fp4_quant_fast_math)）`。缩放项 `prescale` 取 `Float32(6.0) * rcp_approx_ftz(global_scale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L1992)

<a id="rule-b03a786c2e6bc"></a> `process_nvfp4_block_fp8`。分支 `非（cutlass.const_expr(disable_fp4_quant_fast_math)）`。缩放项 `scale_float` 取 `global_scale * (block_max * fp4_max_rcp)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L2018)

<a id="rule-7db838ebffa22"></a> `produce_block_sparse_loads`。分支 `非（const_expr(full_block_cnt is not None)）`。块配置 `curr_full_block_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L203)

<a id="rule-52c153a531cd1"></a> `produce_block_sparse_loads_sm100`。分支 `非（const_expr(full_block_cnt is not None)）`。块配置 `curr_full_block_idx` 取 `None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L565)

<a id="rule-c423796cd56bb"></a> `produce_block_sparse_q_loads_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1297)

<a id="rule-e2732429e3473"></a> `produce_block_sparse_q_loads_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1188)

<a id="rule-8431cccc989c6"></a> `produce_block_sparse_q_loads_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1298)

<a id="rule-40836027631af"></a> `produce_block_sparse_q_loads_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1189)

<a id="rule-3065fffd0e6e9"></a> `produce_block_sparse_q_loads_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1323)

<a id="rule-86312b0667588"></a> `produce_block_sparse_q_loads_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1214)

<a id="rule-5ce01fb49c4fe"></a> `produce_block_sparse_q_loads_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1324)

<a id="rule-042cc4ea1d073"></a> `produce_block_sparse_q_loads_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1215)

<a id="rule-2ac736465f541"></a> `prune_invalid_rmsnorm_bwd_configs`。分支 `c.use_tma`。tile 配置 `tile_n` 取 `N // max(1, c.cluster_n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm_config.py#L490)

<a id="rule-48dee0a21fda5"></a> `quant_dequant_2`。缩放项 `inv_scale` 取 `Float32(1.0) / eff_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2144)

<a id="rule-d9a29185c1079"></a> `quantize_block_fp4`。缩放项 `scale_float` 取 `max_abs / (Float32(FLOAT4_E2M1_MAX) * global_scale_val)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2396)

<a id="rule-67ec981ac8064"></a> `quantize_block_fp4_fast`。分支 `global_scale_val != Float32(0.0)`。缩放项 `scale_float` 取 `gs_recip * (max_abs * fp4_max_rcp)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L2420)

<a id="rule-1d30cae89dfcc"></a> `r2s_partition_from_t2r`。坐标布局 `layout` 取 `LayoutEnum.COL_MAJOR if const_expr(transpose) else LayoutEnum.ROW_MAJOR`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1127)

<a id="rule-9fabc6af957ce"></a> `right_inverse`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L266)

<a id="rule-507c2faae9645"></a> `right_inverse`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L257)

<a id="rule-e41e05df27177"></a> `right_inverse`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L266)

<a id="rule-4c0ff895439a2"></a> `right_inverse`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L267)

<a id="rule-40cbb9b36db16"></a> `right_inverse`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L258)

<a id="rule-9f97115f0ba90"></a> `right_inverse`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L267)

<a id="rule-a76bdeaa8387f"></a> `rmsnorm`。几何形状 `last_shape` 取 `x_shape_og[-1:] if not per_head else x_shape_og[-2:]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1454)

<a id="rule-8741d1fe5f100"></a> `rmsnorm_bwd`。几何形状 `db_shape` 取 `(sm_count, H, N) if per_head else (sm_count, N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1281)

<a id="rule-1de5f45be8a5f"></a> `rmsnorm_bwd`。分支 `weight is not None`。几何形状 `dw_shape` 取 `(sm_count, H, N) if per_head else (sm_count, N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L1277)

<a id="rule-d7047b77666da"></a> `rmsnorm_fp4quant`。缩放项 `actual_scale_format` 取 `scale_format if scale_format else 'ue8m0' if block_size == 32 else 'e4m3'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L881)

<a id="rule-784aba1ac0836"></a> `rmsnorm_fp4quant`。分支 `block_scale is None`。块配置 `num_sf_blocks_per_row` 取 `hidden_size // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L909)

<a id="rule-f54e9fbb16b3b"></a> `rmsnorm_fp4quant`。分支 `block_scale is None`。缩放项 `scale_dtype` 取 `torch.uint8 if actual_scale_format == 'ue8m0' else torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L906)

<a id="rule-106eb456b33b4"></a> `rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout`。tile 配置 `num_k_tiles` 取 `(num_sf_blocks_per_row + 3) // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L914)

<a id="rule-7d43d8b027b1d"></a> `rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L913)

<a id="rule-219d5117a1651"></a> `rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout`。步幅 `k_tile_stride` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L915)

<a id="rule-d4bdca6c76e0a"></a> `rmsnorm_fp4quant`。分支 `is_3d`。缩放项 `block_scale_2d` 取 `block_scale.view(B * S, -1) if not is_sf_swizzled_layout else block_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L937)

<a id="rule-e22f29fa221bc"></a> `rmsnorm_fwd`。数据类型 `out_dtype` 取 `x.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L473)

<a id="rule-916fb20a79a3a"></a> `rowvec_reduce_accumulate`。分支 `const_expr(tDrReduce is not None)；非（const_expr(gemm.arch != 100)）；const_expr(rScale is not None)`。缩放项 `scale` 取 `(rScale[2 * i], rScale[2 * i + 1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/epi_ops.py#L788)

<a id="rule-5f5ec6ad00a48"></a> `run`。tile 配置 `blk_tile_n` 取 `grouped_head_tile * prediction_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2015)

<a id="rule-d87fe309304de"></a> `run`。tile 配置 `blk_tile_n` 取 `grouped_head_tile * prediction_tile`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1918)

<a id="rule-67289f199e37b"></a> `run`。tile 配置 `sequence_tile` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2086)

<a id="rule-a6273ac4ca3a2"></a> `run`。tile 配置 `sequence_tile` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1999)

<a id="rule-364340fcdb99d"></a> `run`。几何形状 `kv_paged_shape` 取 `(virtual_page_count, 2, page_size, heads_k, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2166)

<a id="rule-e37fc84a00ef0"></a> `run`。几何形状 `kv_ref_shape` 取 `(batches, ref_seqlen, heads_k, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2119)

<a id="rule-599fd810f4e2d"></a> `run`。几何形状 `kv_shape` 取 `(batches, min_seqlen, heads_k, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2030)

<a id="rule-191690b2ea194"></a> `run`。几何形状 `kv_shape` 取 `(batches, seqlen_k, heads_k, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2105)

<a id="rule-5496f73fac92f"></a> `run`。几何形状 `qo_shape` 取 `(kv_splits, batches, prediction, heads_q, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2029)

<a id="rule-e68a9cc108990"></a> `run`。几何形状 `qo_shape` 取 `(kv_splits, batches, seqlen_q, heads_q, headdim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2104)

<a id="rule-25e015db68b90"></a> `run`。分支 `blk_tile_n == 1 and qkv_dtype.width == 8`。参与组或分组 `grouped_head_tile` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2017)

<a id="rule-2cf15cb527d49"></a> `run`。分支 `blk_tile_n == 1 and qkv_dtype.width == 8`。参与组或分组 `grouped_head_tile` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1920)

<a id="rule-65089e8b5ff33"></a> `run`。分支 `debug_blasst`。tile 配置 `tiles_total` 取 `heads_k * sum((math.ceil(seq / tile_s) for seq in seqlens))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2126)

<a id="rule-46859776956fc"></a> `run`。分支 `debug_blasst；0 < tiles_fixed <= tiles_total`。tile 配置 `tile_indices` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2130)

<a id="rule-bfb3fd5fabdf1"></a> `run`。分支 `enable_blasst`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2001)

<a id="rule-9c329881f7c95"></a> `run`。分支 `prediction_tile > 1 and blk_tile_n > 8`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2088)

<a id="rule-563317e62ed25"></a> `run`。分支 `scale_s == 0`。缩放项 `scale_s` 取 `headdim ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode.py#L2084)

<a id="rule-a216dc28acb41"></a> `run`。分支 `scale_s == 0`。缩放项 `scale_s` 取 `headdim ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1992)

<a id="rule-82e62a0161f5c"></a> `run`。分支 `threshold_scale_factor == 0`。缩放项 `threshold_scale_factor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1994)

<a id="rule-1cdc511cc9858"></a> `run`。分支 `非（enable_blasst）；prediction_tile > 1 and blk_tile_n > 8`。tile 配置 `sequence_tile` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L2003)

<a id="rule-2edccdfd9ee95"></a> `run.create_barrier_flags`。tile 配置 `num_tiles` 取 `problem_shape_ntile_mn[0] * problem_shape_ntile_mn[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L290)

<a id="rule-9dacbe3ba40b9"></a> `run.create_barrier_flags`。几何形状 `cta_tile_shape_mn` 取 `(mma_tiler_mn[0] // (2 if use_2cta_instrs else 1), mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L285)

<a id="rule-88b58b8007a0a"></a> `run.create_barrier_flags`。几何形状 `problem_shape_ntile_mn` 取 `(m // cta_tile_shape_mn[0], n // cta_tile_shape_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_cute_dsl_gemm_allreduce_two_shot.py#L289)

<a id="rule-19fe1c10338ca"></a> `run_benchmark`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cute_dsl_add_rmsnorm_fp4quant.py#L281)

<a id="rule-14089d43129e7"></a> `run_benchmark`。块配置 `block_size` 取 `16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_cute_dsl_rmsnorm_fp4quant.py#L281)

<a id="rule-1c62ecd117e34"></a> `run_flex_per_sequence`。缩放项 `scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L176)

<a id="rule-99ce6e0e183ce"></a> `score_mod_block_diagonal`。块配置 `kv_block` 取 `kv_idx // 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/score_mod_definitions.py#L126)

<a id="rule-7c6108e048e58"></a> `score_mod_block_diagonal`。块配置 `kv_block` 取 `kv_idx // 64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/score_mod_definitions.py#L126)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
