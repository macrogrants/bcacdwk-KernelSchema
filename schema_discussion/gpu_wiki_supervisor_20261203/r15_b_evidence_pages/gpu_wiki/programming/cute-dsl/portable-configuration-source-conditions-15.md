# PORTABLE · 内核配置如何取值（15）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-fa633e88eec98"></a> `gemm_dact`。分支 `varlen_m`。几何形状 `out_shape` 取 `(total_m, B.shape[-1] * 2) if is_dgated else (total_m, B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1145)

<a id="rule-6181ab5259c37"></a> `gemm_dact`。分支 `非（varlen_m）；A.ndim == 2`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1] * 2) if is_dgated else (A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1147)

<a id="rule-908c805c0d70e"></a> `gemm_dact`。分支 `非（varlen_m）；非（A.ndim == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[-2], n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1150)

<a id="rule-26875771eff9e"></a> `gemm_dact_ref`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1240)

<a id="rule-0eb9ce0caa05c"></a> `gemm_dact_ref`。数据类型 `postact_dtype` 取 `PreAct.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1241)

<a id="rule-968f9e13ca391"></a> `gemm_dact_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L437)

<a id="rule-9ae2ce41a51d8"></a> `gemm_dgated_out_fake`。分支 `非（not colvec_reduce）；cu_seqlens_m is not None`。几何形状 `out_shape` 取 `(total_m,)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1687)

<a id="rule-7d9536a4b135f"></a> `gemm_dgated_out_fake`。分支 `非（not colvec_reduce）；非（cu_seqlens_m is not None）；A.ndim == 2`。几何形状 `out_shape` 取 `(A.shape[0],)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1689)

<a id="rule-4a60a57f42fdb"></a> `gemm_dgated_out_fake`。分支 `非（not colvec_reduce）；非（cu_seqlens_m is not None）；非（A.ndim == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[-2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1691)

<a id="rule-4a4f3056e209c"></a> `gemm_dgated_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1539)

<a id="rule-b4f6a6b7d9c5e"></a> `gemm_dgated_tuned`。分支 `colvec_reduce`。几何形状 `shape_n` 取 `(B.shape[-2] + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1529)

<a id="rule-23c106488a653"></a> `gemm_dgated_tuned`。分支 `colvec_reduce；varlen_m`。几何形状 `colvec_shape` 取 `(total_m, shape_n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1532)

<a id="rule-059c2e44869d4"></a> `gemm_dgated_tuned`。分支 `colvec_reduce；非（varlen_m）`。几何形状 `colvec_shape` 取 `(A.shape[0], A.shape[-2], shape_n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1534)

<a id="rule-ca959be1cda99"></a> `gemm_gated_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1442)

<a id="rule-fdac9fbd3564b"></a> `gemm_norm_act`。几何形状 `postact_shape` 取 `(*out_shape[:-1], out_shape[-1] // 2) if is_gated else out_shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2370)

<a id="rule-fafd379a55d3e"></a> `gemm_norm_act`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2364)

<a id="rule-dac9c06e54525"></a> `gemm_norm_act`。数据类型 `postact_dtype` 取 `A.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2365)

<a id="rule-dd491a90da87b"></a> `gemm_norm_act`。分支 `A.ndim == 2`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2367)

<a id="rule-1c45d00058e4f"></a> `gemm_norm_act`。分支 `非（A.ndim == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[-2], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2369)

<a id="rule-a549ed09345ce"></a> `gemm_norm_act_fn`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_M * cluster_N) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L385)

<a id="rule-289138afb19fc"></a> `gemm_norm_act_fn`。数据类型 `c_dtype` 取 `torch2cute_dtype_map[C.dtype] if C is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L333)

<a id="rule-3047853448518"></a> `gemm_norm_act_fn`。数据类型 `d_dtype` 取 `torch2cute_dtype_map[D.dtype] if D is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_norm_act.py#L332)

<a id="rule-a8970687d82b4"></a> `gemm_norm_act_ref`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2424)

<a id="rule-321cac3336200"></a> `gemm_norm_act_ref`。数据类型 `postact_dtype` 取 `A.dtype if postact_dtype is None else postact_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2425)

<a id="rule-c512c90e307b7"></a> `gemm_norm_act_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2206)

<a id="rule-ff295521e9aa6"></a> `gemm_norm_gated_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2269)

<a id="rule-ceebde59ee20e"></a> `gemm_ref`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L601)

<a id="rule-48fc272791909"></a> `gemm_rms`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2133)

<a id="rule-f5e2ebc931f01"></a> `gemm_rms`。分支 `out is None`。几何形状 `out_shape` 取 `(*A.shape[:-1], N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L2136)

<a id="rule-ca0bd1bd836b9"></a> `gemm_sq_reduce`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_M * cluster_N) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sq_reduce.py#L307)

<a id="rule-84b48b45e8e21"></a> `gemm_sq_reduce`。分支 `非（aux_out is not None）`。数据类型 `aux_out_dtype` 取 `None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_sq_reduce.py#L272)

<a id="rule-2d60b0777b4d1"></a> `gemm_symmetric`。cluster 配置 `cluster_shape_mnk` 取 `(cluster_M, cluster_N, 1)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L403)

<a id="rule-6ea35c1afd335"></a> `gemm_symmetric`。cluster 配置 `cluster_size` 取 `cluster_M * cluster_N`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L433)

<a id="rule-e2bce9fa8ee2b"></a> `gemm_symmetric`。cluster 配置 `max_active_clusters` 取 `get_max_active_clusters(cluster_size, device_capacity=device_capacity) if persistent else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L434)

<a id="rule-a486b67016e4b"></a> `gemm_symmetric`。几何形状 `tile_shape_mn` 取 `(tile_M, tile_N, tile_K) if tile_K is not None else (tile_M, tile_N)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_symmetric.py#L402)

<a id="rule-4ecd0e5de2cf5"></a> `gemm_symmetric`。数据类型 `out_dtype` 取 `A.dtype if out_dtype is None else out_dtype`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1354)

<a id="rule-394cd36ad4ad9"></a> `gemm_symmetric`。分支 `A.ndim == 2`。几何形状 `out_shape` 取 `(A.shape[0], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1357)

<a id="rule-370a1f0f71aba"></a> `gemm_symmetric`。分支 `非（A.ndim == 2）`。几何形状 `out_shape` 取 `(A.shape[0], A.shape[-2], B.shape[-1])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1359)

<a id="rule-4345883a598ed"></a> `gemm_symmetric_out`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L1318)

<a id="rule-d882942a8f3fb"></a> `gemm_tuned`。计数 `tile_count_semaphore` 取 `torch.zeros(1, dtype=torch.int32, device=A.device) if dynamic_scheduler and get_device_capacity(A.device)[0] == 9 else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L269)

<a id="rule-00a4e925311ea"></a> `gemm_tuned`。分支 `varlen_m`。几何形状 `out_shape` 取 `(total_m, B.shape[-2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L264)

<a id="rule-3f8ede7971e34"></a> `gemm_tuned`。分支 `非（varlen_m）`。几何形状 `out_shape` 取 `(batch_size, A.shape[-2], B.shape[-2])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_interface.py#L266)

<a id="rule-a9ceeb7cd7283"></a> `get_block_sparse_expected_shapes`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L289)

<a id="rule-49077221d3481"></a> `get_block_sparse_expected_shapes`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L103)

<a id="rule-f71e472b2505a"></a> `get_block_sparse_expected_shapes`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_m_blocks, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L290)

<a id="rule-0a48da70cd19f"></a> `get_block_sparse_expected_shapes`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_m_blocks, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L104)

<a id="rule-117ba347e22b0"></a> `get_block_sparse_expected_shapes`。块配置 `m_block_size_effective` 取 `q_stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L286)

<a id="rule-a99e229e1f93e"></a> `get_block_sparse_expected_shapes`。块配置 `m_block_size_effective` 取 `q_stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L100)

<a id="rule-3364a2f166570"></a> `get_block_sparse_expected_shapes_bwd`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L405)

<a id="rule-dce56926189b3"></a> `get_block_sparse_expected_shapes_bwd`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L220)

<a id="rule-9ae9d3994092e"></a> `get_block_sparse_expected_shapes_bwd`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_n_blocks, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L406)

<a id="rule-3b0b3970cbbcf"></a> `get_block_sparse_expected_shapes_bwd`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_n_blocks, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L221)

<a id="rule-7b3b6f8b5246a"></a> `get_block_sparse_expected_shapes_bwd`。块配置 `sparse_block_size_q` 取 `q_subtile_factor * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L402)

<a id="rule-96c27edde96bc"></a> `get_block_sparse_expected_shapes_bwd`。块配置 `sparse_block_size_q` 取 `subtile_factor * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L217)

<a id="rule-3e5ec45c15fad"></a> `get_block_sparse_iteration_info_bwd`。分支 `const_expr(full_cnt is not None)`。块配置 `sparse_block_count` 取 `sparse_block_count + curr_full_cnt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1062)

<a id="rule-ab0cdf9b3d1b7"></a> `get_block_sparse_iteration_info_bwd`。分支 `const_expr(full_cnt is not None)`。块配置 `sparse_block_count` 取 `sparse_block_count + curr_full_cnt`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1171)

<a id="rule-72acf2e4f32b5"></a> `get_coarse_block_mask_pair._cute_coarse_block_mask`。块配置 `n_block` 取 `n_idx // tile_n_ssa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L125)

<a id="rule-2c470af616bea"></a> `get_coarse_block_mask_pair._cute_coarse_block_mask`。块配置 `n_block` 取 `n_idx // tile_n_ssa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L217)

<a id="rule-976d7c564cb7d"></a> `get_coarse_block_mask_pair._cute_coarse_block_mask`。块配置 `q_block` 取 `m_idx // sparse_tile_m_ssa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L124)

<a id="rule-035dabaf0d4fa"></a> `get_coarse_block_mask_pair._cute_coarse_block_mask`。块配置 `q_block` 取 `m_idx // sparse_tile_m_ssa`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L216)

<a id="rule-0e9a9c807dd1f"></a> `get_coarse_block_mask_pair._flex_coarse_block_mask`。块配置 `n_block` 取 `kv_idx // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L133)

<a id="rule-7bfe7dc1dd571"></a> `get_coarse_block_mask_pair._flex_coarse_block_mask`。块配置 `n_block` 取 `kv_idx // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L225)

<a id="rule-231136e6fe501"></a> `get_coarse_block_mask_pair._flex_coarse_block_mask`。块配置 `q_block` 取 `q_idx // sparse_tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L132)

<a id="rule-8a8f9e91d68af"></a> `get_coarse_block_mask_pair._flex_coarse_block_mask`。块配置 `q_block` 取 `q_idx // sparse_tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L224)

<a id="rule-bc2ad1e9cce06"></a> `get_dtypes`。数据类型 `c_dtype` 取 `torch2cute_dtype_map[C.dtype] if C is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/gemm_tvm_ffi_utils.py#L57)

<a id="rule-f4a50d2d3ce9c"></a> `get_gemm1_valid_tactics`。cluster 配置 `cluster_shape_mn_candidates` 取 `[(tile_size // 128, 1)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/tuner.py#L82)

<a id="rule-496829ee9b593"></a> `get_gemm1_valid_tactics`。tile 配置 `mma_tiler_mn_candidates` 取 `[(tile_size, 128), (tile_size, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/tuner.py#L81)

<a id="rule-fceec688e500c"></a> `get_gemm2_valid_tactics`。cluster 配置 `cluster_shape_mn_candidates` 取 `[(tile_size // 128, 1), (tile_size // 128, 2)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/tuner.py#L129)

<a id="rule-7e203ffbb9e3c"></a> `get_gemm2_valid_tactics`。tile 配置 `mma_tiler_mn_candidates` 取 `[(tile_size, 128), (tile_size, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/tuner.py#L128)

<a id="rule-4e9535b21f8c3"></a> `get_m_block_from_iter_bwd`。tile 配置 `subtile_offset` 取 `iter_idx % q_subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1194)

<a id="rule-c14c52b74bb47"></a> `get_m_block_from_iter_bwd`。tile 配置 `subtile_offset` 取 `iter_idx % subtile_factor`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1085)

<a id="rule-5baabef01a6e8"></a> `get_m_block_from_iter_bwd`。块配置 `is_full_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1088)

<a id="rule-f76b3a94ff4b1"></a> `get_m_block_from_iter_bwd`。块配置 `is_full_block` 取 `False`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1197)

<a id="rule-954f614562605"></a> `get_m_block_from_iter_bwd`。分支 `const_expr(curr_full_idx is not None)；非（sparse_iter_idx < curr_q_cnt）`。块配置 `is_full_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L1094)

<a id="rule-8277db8c3a008"></a> `get_m_block_from_iter_bwd`。分支 `const_expr(curr_full_idx is not None)；非（sparse_iter_idx < curr_q_cnt）`。块配置 `is_full_block` 取 `True`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L1203)

<a id="rule-ef8bedc6a58d0"></a> `get_smem_layout_atom`。块配置 `smem_k_block_size` 取 `cutlass.const_expr(128 if bytes_per_row % 128 == 0 else 64 if bytes_per_row % 64 == 0 else 32 if bytes_per_row % 32 == 0 else 16) // dtype_byte`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/ampere_helpers.py#L11)

<a id="rule-75885c8af9668"></a> `get_smem_layout_atom`。块配置 `smem_k_block_size` 取 `cutlass.const_expr(128 if bytes_per_row % 128 == 0 else 64 if bytes_per_row % 64 == 0 else 32 if bytes_per_row % 32 == 0 else 16) // dtype_byte`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/ampere_helpers.py#L16)

<a id="rule-9ee538e09af0b"></a> `get_smem_store_C`。分支 `const_expr(isinstance(tiled_mma, cute.TiledCopy))`。坐标布局 `layout` 取 `LayoutEnum.COL_MAJOR if const_expr(transpose) else LayoutEnum.ROW_MAJOR`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L536)

<a id="rule-37fe9b41d793f"></a> `get_smem_store_epi`。几何形状 `sC_shape` 取 `sC.shape[:2] if sC is not None else epi_tile`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L623)

<a id="rule-9559b43bb63a0"></a> `get_smem_store_epi`。数据类型 `dtype` 取 `sC.element_type if const_expr(sC is not None) else cutlass.Float16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/copy_utils.py#L612)

<a id="rule-5f5d5f8eaea53"></a> `get_sparse_q_block_size`。块配置 `max_block_size` 取 `seqlen_q if num_m_blocks == 1 else (seqlen_q - 1) // (num_m_blocks - 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L192)

<a id="rule-29ad7ab594b56"></a> `get_trip_count`。分支 `非（mask_type == MaskType.NO_MASK or mask_type == MaskType.RESIDUAL_MASK）；非（mask_type == MaskType.CAUSAL_MASK）；mask_type == MaskType.SLIDING_WINDOW_MASK`。块配置 `start_block` 取 `min_kv // tile_shape[1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/fusion/mask.py#L51)

<a id="rule-9396fb92221c8"></a> `handle_block_sparse_empty_tile_correction_sm100`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L690)

<a id="rule-9281b4a7c0568"></a> `handle_block_sparse_empty_tile_correction_sm100`。warp 配置 `warp_idx` 取 `cute.arch.make_warp_uniform(cute.arch.warp_idx()) % 4`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L790)

<a id="rule-054da16195ba5"></a> `handle_block_sparse_empty_tile_correction_sm100`。分支 `tidx < m_block_size`。缩放项 `scale_row_idx` 取 `tidx + stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparse_utils.py#L715)

<a id="rule-b918a0bacb403"></a> `handle_block_sparse_empty_tile_correction_sm100`。分支 `tidx < m_block_size`。缩放项 `scale_row_idx` 取 `tidx + stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L816)

<a id="rule-e79d9ecfc181a"></a> `host`。块配置 `block` 取 `32`。 [原条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/cutlass/cute_dsl/sgemm/sgemm.py#L35)

<a id="rule-a5c11ce164413"></a> `infer_block_sparse_expected_shapes`。tile 配置 `q_subtile_factor` 取 `sparse_block_size_q // base_m_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L346)

<a id="rule-3ee04f844bcd1"></a> `infer_block_sparse_expected_shapes`。tile 配置 `q_subtile_factor` 取 `sparse_block_size_q // base_m_block`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L163)

<a id="rule-36325176bfa5e"></a> `infer_block_sparse_expected_shapes`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L347)

<a id="rule-7f357e5d29bab"></a> `infer_block_sparse_expected_shapes`。几何形状 `expected_count_shape` 取 `(batch_size, num_head, expected_m_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L164)

<a id="rule-27d4c4e00056e"></a> `infer_block_sparse_expected_shapes`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_m_blocks, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L348)

<a id="rule-5787445cd1d6b"></a> `infer_block_sparse_expected_shapes`。几何形状 `expected_index_shape` 取 `(batch_size, num_head, expected_m_blocks, expected_n_blocks)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L165)

<a id="rule-b63ff9b6e13f9"></a> `infer_block_sparse_expected_shapes`。块配置 `base_m_block` 取 `q_stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparsity.py#L318)

<a id="rule-c2aef38f91ad3"></a> `infer_block_sparse_expected_shapes`。块配置 `base_m_block` 取 `q_stage * m_block_size`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L132)

<a id="rule-dd9ff784fc765"></a> `infer_block_sparse_expected_shapes`。分支 `sparse_block_size_q is None；非（num_m_blocks == 1）`。块配置 `max_block_size` 取 `(seqlen_q - 1) // (num_m_blocks - 1)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/block_sparsity.py#L147)

<a id="rule-d1c64631a5179"></a> `load_block_list_sm100`。块配置 `block_count` 取 `block_end - block_begin`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/block_sparse_utils.py#L577)

<a id="rule-42f21d0cd05d7"></a> `main`。缩放项 `softmax_scale` 取 `headdim ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L309)

<a id="rule-7a937039691ce"></a> `make_aux_tensors_for_bwd`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_score_mod.py#L1107)

<a id="rule-549160a8d38b7"></a> `make_aux_tensors_for_bwd`。缩放项 `pos_scale` 取 `torch.arange(seqlen_q, device='cuda', dtype=dtype) * 0.01`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_score_mod.py#L886)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
