# PORTABLE · 内核配置如何取值（14）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-2a1ab8b40e018"></a> `concat_to_interleave`。几何形状 `shape` 取 `(*a.shape[:dim], (2, half), *a.shape[dim + 1:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L29)

<a id="rule-bb8deae7b70f9"></a> `concat_to_interleave`。步幅 `stride` 取 `(*a.stride[:dim], (half * a.stride[dim], a.stride[dim]), *a.stride[dim + 1:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L30)

<a id="rule-3f80ef633c056"></a> `consume_block_sparse_mma_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1419)

<a id="rule-6e59a6f4efa30"></a> `consume_block_sparse_mma_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1310)

<a id="rule-d10af62ce2cc3"></a> `consume_block_sparse_mma_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1420)

<a id="rule-20311bd51402a"></a> `consume_block_sparse_mma_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1311)

<a id="rule-6a4ecd6eec42e"></a> `consume_block_sparse_mma_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1437)

<a id="rule-02b9b8b57f25f"></a> `consume_block_sparse_mma_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1328)

<a id="rule-c0213e92e0501"></a> `consume_block_sparse_mma_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1438)

<a id="rule-514b71bc791a3"></a> `consume_block_sparse_mma_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1329)

<a id="rule-ddfc79ad919ce"></a> `convert_layout_acc_mn`。分支 `const_expr(transpose)`。几何形状 `shape` 取 `(shape[1], shape[0], *shape[2:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L193)

<a id="rule-c0e5b02ddd7ae"></a> `convert_layout_acc_mn`。分支 `const_expr(transpose)`。步幅 `stride` 取 `(stride[1], stride[0], *stride[2:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L194)

<a id="rule-f470dc7cbc57a"></a> `convert_layout_zero_stride`。几何形状 `new_shape` 取 `(tuple((layout_flat[i].shape for i in nonzero_modes)) if len(nonzero_modes) > 0 else (1,), tuple((layout_flat[i].shape for i in zero_modes)))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L265)

<a id="rule-0907164376214"></a> `convert_layout_zero_stride`。坐标布局 `layout` 取 `input.layout if const_expr(isinstance(input, cute.Tensor)) else input`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L257)

<a id="rule-a3e5196b51e9d"></a> `convert_layout_zero_stride`。步幅 `new_stride` 取 `(tuple((layout_flat[i].stride for i in nonzero_modes)) if len(nonzero_modes) > 0 else (0,), tuple((layout_flat[i].stride for i in zero_modes)))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L269)

<a id="rule-430e7c6b957c8"></a> `copy_partition_D_vec`。几何形状 `shape` 取 `(sVec.shape[0], expand_shape, stage) if const_expr(is_colvec) else (expand_shape, sVec.shape[0], stage)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L337)

<a id="rule-a04d2f4af0d7e"></a> `copy_partition_D_vec`。步幅 `stride` 取 `(1, 0, sVec.stride[1]) if const_expr(is_colvec) else (0, 1, sVec.stride[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L342)

<a id="rule-5708f820110d2"></a> `copy_partition_S_vec`。几何形状 `shape` 取 `(sVec.shape[0], expand_shape, stage) if const_expr(is_colvec) else (expand_shape, sVec.shape[0], stage)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L320)

<a id="rule-16a44d3dda413"></a> `copy_partition_S_vec`。步幅 `stride` 取 `(1, 0, sVec.stride[1]) if const_expr(is_colvec) else (0, 1, sVec.stride[1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L325)

<a id="rule-041d216b18f15"></a> `create_blockscaled_operand_tensor`。几何形状 `shape` 取 `(l, mode1, mode0) if is_mode0_major else (l, mode0, mode1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L172)

<a id="rule-229ed3cc02564"></a> `create_blockscaled_operand_tensor`。数据类型 `gen_dtype` 取 `torch.bfloat16 if torch_dtype in FLOAT8_DTYPES else torch_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L175)

<a id="rule-72a1c83fe460b"></a> `create_blockscaled_varlen_k_operands`。tile 配置 `tile` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L571)

<a id="rule-2848b7bb66765"></a> `create_blockscaled_varlen_m_operands`。tile 配置 `tile` 取 `128`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/blockscaled_gemm_utils.py#L454)

<a id="rule-44fe8fbf3f479"></a> `create_finalize_fusion_tensors`。缩放项 `token_final_scales` 取 `token_final_scales / token_final_scales.sum(dim=1, keepdim=True)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_grouped_gemm_finalize_fusion.py#L120)

<a id="rule-2bc58de184e96"></a> `create_gather_gemm_tensors`。tile 配置 `tile_idx_to_expert_idx` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L110)

<a id="rule-6c472b25be36a"></a> `create_gather_gemm_tensors`。tile 配置 `tile_idx_to_mn_limit` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L111)

<a id="rule-f4ca9c26e87d3"></a> `create_gather_gemm_tensors`。参与组或分组 `num_tiles_in_group` 取 `aligned_group_m // mma_tiler_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L118)

<a id="rule-df1ddb9115508"></a> `create_ragged_tensor_for_tma`。分支 `ptr_shift`。几何形状 `new_shape` 取 `T.shape[:ragged_dim] + (BIG_INT,) + T.shape[ragged_dim + 1:] + (MAX_INT,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L355)

<a id="rule-43efa55b5f181"></a> `create_ragged_tensor_for_tma`。分支 `ptr_shift`。步幅 `new_stride` 取 `T.stride + (T.stride[ragged_dim],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L356)

<a id="rule-62bb965b149af"></a> `create_ragged_tensor_for_tma`。分支 `非（ptr_shift）`。几何形状 `new_shape` 取 `T.shape[:ragged_dim] + (BIG_INT,) + T.shape[ragged_dim + 1:] + (MAX_INT, MAX_INT)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L363)

<a id="rule-379df39bca880"></a> `create_ragged_tensor_for_tma`。分支 `非（ptr_shift）`。步幅 `new_stride` 取 `T.stride[:ragged_dim] + (stride_r,) + T.stride[ragged_dim + 1:] + (BIG_INT_INV - stride_r, stride_r)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L366)

<a id="rule-04b19b88b141f"></a> `cross_entropy_fwd_out`。数据类型 `target_logit_dtype` 取 `torch2cute_dtype_map[target_logit.dtype] if target_logit is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L350)

<a id="rule-7aab3cd9635b1"></a> `cross_entropy_fwd_out`。数据类型 `weight_dtype` 取 `torch2cute_dtype_map[weight.dtype] if weight is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/cross_entropy.py#L354)

<a id="rule-8fa390178fe12"></a> `cute_block_diagonal_mask_vec`。块配置 `block_m` 取 `m_idx[0] // block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L566)

<a id="rule-fdb201184cfa2"></a> `cute_dsl_fmha_ragged_prefill`。缩放项 `scale_output` 取 `scale_v / scale_o`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L424)

<a id="rule-994ccca9dec3a"></a> `cute_dsl_fmha_ragged_prefill`。缩放项 `scale_softmax_log2` 取 `scale_softmax * log2_e`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L423)

<a id="rule-b5d6e32669d9d"></a> `cute_dsl_fmha_ragged_prefill`。缩放项 `scale_softmax` 取 `scale_q * scale_k * sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L422)

<a id="rule-e8f7f3740c7c0"></a> `cute_dsl_fmha_ragged_prefill`。分支 `sm_scale is None`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(D)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/attention/cute_dsl/fmha.py#L420)

<a id="rule-df4cdeeeda247"></a> `cute_dsl_mla_decode`。块配置 `block_split_kvs` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_decode.py#L486)

<a id="rule-839f65d6824cb"></a> `cute_dsl_mla_decode`。块配置 `block_split_kvs` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/wrappers/batch_mla.py#L856)

<a id="rule-69d37c5813cc7"></a> `dQaccum_store_block_sparse_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1516)

<a id="rule-5dfa4aa0e9a4d"></a> `dQaccum_store_block_sparse_bwd_sm90`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1407)

<a id="rule-84c4ca75688dc"></a> `dQaccum_store_block_sparse_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1517)

<a id="rule-7c40136271560"></a> `dQaccum_store_block_sparse_bwd_sm90`。块配置 `m_block` 取 `curr_q_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1408)

<a id="rule-2dff07a74a8ed"></a> `dQaccum_store_block_sparse_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1532)

<a id="rule-a15342dd4ad98"></a> `dQaccum_store_block_sparse_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1423)

<a id="rule-857616211a017"></a> `dQaccum_store_block_sparse_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * q_subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1533)

<a id="rule-9e83a1581a3f5"></a> `dQaccum_store_block_sparse_bwd_sm90`。分支 `const_expr(full_cnt is not None)`。块配置 `m_block` 取 `curr_full_idx[sparse_idx] * subtile_factor + subtile_offset`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1424)

<a id="rule-16a56d0f44f20"></a> `debug_smem_usage`。分支 `tidx == 0 and bidx == 0 and (bidy == 0) and (bidz == 0)`。warp 数 `num_warps` 取 `bdx * bdy * bdz // 32`。 [原条件](https://github.com/deciding/cutex/blob/1690d578bd07f7cb01de46616510646b9bef63c1/cutez/trace/core.py#L58)

<a id="rule-a50aac2c41028"></a> `exchange`。线程数 `log_threads_in_phase` 取 `min(5, bit_shift, log_threads_per_transform) - log_vecsize`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L579)

<a id="rule-3cb67f7dcf427"></a> `exchange`。线程数 `threads_per_transform` 取 `cute.size(smem) // ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L567)

<a id="rule-c3a8c24fc5f03"></a> `exp2_scale`。缩放项 `minus_max_scale` 取 `(0.0 - row_max) * scale_log2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/softmax_math.py#L17)

<a id="rule-10be3681da410"></a> `expand`。几何形状 `shape` 取 `(*a.shape[:dim], size, *a.shape[dim:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L35)

<a id="rule-9269a7a3e2848"></a> `expand`。步幅 `stride` 取 `(*a.layout.stride[:dim], 0, *a.layout.stride[dim:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/layout_utils.py#L36)

<a id="rule-21644f3561598"></a> `expected_total_tiles_mha`。块配置 `num_block` 取 `(seqlen_q + q_stage * 128 - 1) // (q_stage * 128)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_clc_fuzz.py#L101)

<a id="rule-8ad7f8a3ff8d0"></a> `filter`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L174)

<a id="rule-6e30a70483955"></a> `filter`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L174)

<a id="rule-c71ea6bf18919"></a> `filter`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L174)

<a id="rule-a72b87af0fc4a"></a> `filter`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L175)

<a id="rule-516971da42caa"></a> `filter`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L175)

<a id="rule-cfa365ed2cc35"></a> `filter`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L175)

<a id="rule-9aad5486655ab"></a> `flex_block_diagonal_mask`。块配置 `block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/mask_mod_definitions.py#L216)

<a id="rule-19e2c90146f0e"></a> `flex_block_diagonal_mask`。块配置 `block_size` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/mask_mod_definitions.py#L307)

<a id="rule-09d630cb9a929"></a> `gather_k_get_copy_fn`。几何形状 `tile_shape_mk` 取 `(cute.size(sA, mode=[0]), cute.size(sA, mode=[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1290)

<a id="rule-54d7f0943239b"></a> `gather_m_get_copy_fn`。tile 配置 `(tile_M, tile_K)` 取 `(cute.size(sA, mode=[0]), cute.size(sA, mode=[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1216)

<a id="rule-891d27c2f2e15"></a> `gather_m_get_tma_copy_fn`。tile 配置 `tile_K` 取 `cute.size(sA[None, None, 0]) // tile_M`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L1398)

<a id="rule-f76bd221d1375"></a> `gemm`。cluster 配置 `cluster_size` 取 `cluster_M * cluster_N * cluster_K`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L267)

<a id="rule-ff2ad68285601"></a> `gemm`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_size, device_capacity=device_capacity) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L268)

<a id="rule-c172bde47c41b"></a> `gemm`。几何形状 `tile_shape_mnk` 取 `(tile_M, tile_N) if tile_K is None else (tile_M, tile_N, tile_K)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L221)

<a id="rule-eaa943a7ce71f"></a> `gemm`。坐标布局 `concat_layout` 取 `tuple(sorted(concat_layout)) if concat_layout else ()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm.py#L216)

<a id="rule-67e13a080a0ab"></a> `gemm`。分支 `out is None`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L485)

<a id="rule-3eb480e52a79a"></a> `gemm`。分支 `out is None；varlen_m`。几何形状 `out_shape` 取 `(total_m, B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L490)

<a id="rule-2592c7346dd49"></a> `gemm`。分支 `out is None；非（varlen_m）；varlen_k`。几何形状 `out_shape` 取 `(L, A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L494)

<a id="rule-6fa69fba983e7"></a> `gemm`。分支 `out is None；非（varlen_m）；非（varlen_k）`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1]) if A.ndim == 2 else (A.shape[0], A.shape[-2], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L496)

<a id="rule-92db66d094b0b"></a> `gemm_act`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_M * cluster_N) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L579)

<a id="rule-e456e256c5981"></a> `gemm_act`。几何形状 `postact_shape` 取 `(*out_shape[:-1], out_shape[-1] // 2) if is_gated else out_shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1009)

<a id="rule-fb95b6cc50121"></a> `gemm_act`。坐标布局 `concat_layout` 取 `tuple(sorted(concat_layout)) if concat_layout else ()`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L543)

<a id="rule-12270e3237cef"></a> `gemm_act`。数据类型 `c_dtype` 取 `torch2cute_dtype_map[C.dtype] if C is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L524)

<a id="rule-21855ca12cbbd"></a> `gemm_act`。数据类型 `d_dtype` 取 `torch2cute_dtype_map[D.dtype] if D is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_act.py#L523)

<a id="rule-ac894a9e6515a"></a> `gemm_act`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L998)

<a id="rule-0525385da02b9"></a> `gemm_act`。数据类型 `postact_dtype` 取 `A.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L999)

<a id="rule-35e172cc571c1"></a> `gemm_act`。分支 `varlen_m`。几何形状 `out_shape` 取 `(total_m, B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1004)

<a id="rule-5f7b915a32171"></a> `gemm_act`。分支 `非（varlen_m）；A.ndim == 2`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1006)

<a id="rule-ba5c04e36c7a0"></a> `gemm_act`。分支 `非（varlen_m）；非（A.ndim == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[-2], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1008)

<a id="rule-c8f21a32bab79"></a> `gemm_act_ref`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1096)

<a id="rule-f69399d0c8dff"></a> `gemm_act_ref`。数据类型 `postact_dtype` 取 `A.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1097)

<a id="rule-a4b51023c3d5c"></a> `gemm_act_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L368)

<a id="rule-caaf7a59781aa"></a> `gemm_add`。分支 `out is None`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L674)

<a id="rule-6b89e23731d65"></a> `gemm_add`。分支 `out is None；varlen_m`。几何形状 `out_shape` 取 `(total_m, B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L680)

<a id="rule-1bf9765da9ab2"></a> `gemm_add`。分支 `out is None；非（varlen_m）；varlen_k`。几何形状 `out_shape` 取 `(L, A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L684)

<a id="rule-6535926f4938d"></a> `gemm_add`。分支 `out is None；非（varlen_m）；非（varlen_k）`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1]) if A.ndim == 2 else (A.shape[0], A.shape[-2], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L686)

<a id="rule-3213e3e4eee6d"></a> `gemm_add_ref`。分支 `cu_seqlens_m is None and cu_seqlens_k is None；非（isinstance(alpha, float) and isinstance(beta, float)）`。数据类型 `out_dtype` 取 `out.dtype if out is not None else out_dtype if out_dtype is not None else A.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L821)

<a id="rule-4d05c025c351a"></a> `gemm_add_ref`。分支 `非（cu_seqlens_m is None and cu_seqlens_k is None）；cu_seqlens_m is not None；out is None`。数据类型 `out_dtype` 取 `out_dtype if out_dtype is not None else A.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L837)

<a id="rule-9d3f5e9c92426"></a> `gemm_add_ref`。分支 `非（cu_seqlens_m is None and cu_seqlens_k is None）；非（cu_seqlens_m is not None）`。数据类型 `out_dtype` 取 `out_dtype if out_dtype is not None else A.dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L854)

<a id="rule-c446b51163aa2"></a> `gemm_dact`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_M * cluster_N) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L461)

<a id="rule-2b2f44487c918"></a> `gemm_dact`。几何形状 `postact_shape` 取 `(*out_shape[:-1], out_shape[-1] // 2) if is_dgated else out_shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1151)

<a id="rule-44ce516ee8973"></a> `gemm_dact`。数据类型 `implicit_dtype` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_dact.py#L386)

<a id="rule-c2deefaae34db"></a> `gemm_dact`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1140)

<a id="rule-209ee833288e8"></a> `gemm_dact`。数据类型 `postact_dtype` 取 `PreAct.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1141)

<a id="rule-7b82736f3756e"></a> `gemm_dact`。分支 `dx_out.numel() == 0 or A.numel() == 0；colvec_reduce`。几何形状 `colvec_shape` 取 `(*out_shape[:-1],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1163)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
