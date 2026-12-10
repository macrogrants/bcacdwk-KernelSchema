# PORTABLE · 内核配置如何取值（6）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-0cfde26169ae0"></a> `GroupedQueryAttentionDecodePaged.decode`。warp 配置 `tma_qk_warp_id` 取 `warpgroup_id * warpgroup_warps + 2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L583)

<a id="rule-9d9892960d183"></a> `GroupedQueryAttentionDecodePaged.decode`。warp 配置 `tma_vo_warp_id` 取 `warpgroup_id * warpgroup_warps + 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L584)

<a id="rule-16476c24a69bf"></a> `GroupedQueryAttentionDecodePaged.decode`。参与组或分组 `warpgroup_id` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L580)

<a id="rule-0df78212892db"></a> `GroupedQueryAttentionDecodePaged.decode`。参与组或分组 `warpgroup_tidx` 取 `tidx % warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L624)

<a id="rule-37a6a2cd330d0"></a> `GroupedQueryAttentionDecodePaged.decode`。参与组或分组 `warpgroup_widx` 取 `warp_idx % warpgroup_warps`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L625)

<a id="rule-380ddb8b45faf"></a> `GroupedQueryAttentionDecodePaged.decode`。寄存器数 `mma_tma_regs` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L603)

<a id="rule-691d21f1a9559"></a> `GroupedQueryAttentionDecodePaged.decode`。线程布局 `max_hw_regs_per_wg_thread` 取 `64 * 1024 // warpgroup_threads`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L602)

<a id="rule-c3209c5e7df6d"></a> `GroupedQueryAttentionDecodePaged.decode`。线程布局 `max_sw_regs_per_wg_thread` 取 `256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L601)

<a id="rule-0749c73636549"></a> `GroupedQueryAttentionDecodePaged.decode`。分支 `该源位置选中的条件分支`。tile 配置 `tiles_kept` 取 `o_consumer.current_handle().count if iters_s > 1 else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1801)

<a id="rule-1b0db134b9cae"></a> `GroupedQueryAttentionDecodePaged.decode`。分支 `该源位置选中的条件分支`。tile 配置 `tiles_skipped_ptr` 取 `seqlens_iter + batches`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1800)

<a id="rule-15ba36da95259"></a> `GroupedQueryAttentionDecodePaged.decode`。分支 `该源位置选中的条件分支`。tile 配置 `tiles_skipped` 取 `iters_s - tiles_kept`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1802)

<a id="rule-1ffd029917731"></a> `GroupedQueryAttentionDecodePaged.decode`。分支 `非（exit_early）；warp_idx == tma_qk_warp_id；s < iters_s - 1 and lane_load_page`。tile 配置 `tile_s_next` 取 `(s + 1) * kv_splits + kv_split_idx`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/gqa_decode_paged.py#L1048)

<a id="rule-53e569c2c3928"></a> `HadamardTransform.__call__`。tile 配置 `tiler_mn` 取 `(plan.rows_per_block, plan.N_padded)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L664)

<a id="rule-e89e099018cdc"></a> `HadamardTransform.kernel`。块配置 `row_block` 取 `block_row + i * num_cta`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L738)

<a id="rule-b43f2d4ae8739"></a> `HadamardTransform.kernel`。分支 `const_expr(self.async_load)`。块配置 `next_row_block` 取 `row_block + num_cta`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L744)

<a id="rule-7816fef590e88"></a> `HadamardTransformPlan.__init__`。流水级数 `self.stages` 取 `(self.log_n + self.log_ept - 1) // self.log_ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L382)

<a id="rule-49a8f968c587f"></a> `HadamardTransformPlan.__init__`。线程数 `self.num_threads` 取 `self.threads_per_transform * rows_per_block`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L370)

<a id="rule-f847c9bac0a83"></a> `HadamardTransformPlan.__init__`。线程数 `self.threads_per_transform` 取 `self.N_padded // ept`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L349)

<a id="rule-7b80c9d01c8c5"></a> `IndexFirstAxis.forward`。几何形状 `(ctx.first_axis_dim, other_shape)` 取 `(input.shape[0], input.shape[1:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L18)

<a id="rule-ff65304848dbd"></a> `IndexFirstAxis.forward`。几何形状 `(ctx.first_axis_dim, other_shape)` 取 `(input.shape[0], input.shape[1:])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L18)

<a id="rule-09c5f36e22b8b"></a> `LinearActFunc.forward`。数据类型 `ctx.bias_dtype` 取 `bias.dtype if bias is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L230)

<a id="rule-e138d90852f66"></a> `LinearFunc.forward`。数据类型 `ctx.bias_dtype` 取 `bias.dtype if bias is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/linear.py#L176)

<a id="rule-16965891e42cc"></a> `LoaderRole.run`。分支 `not continue_cond；cutlass.const_expr(cum_seqlen_k is not None)`。块配置 `curr_block_coord_kv` 取 `(curr_block_coord[0], curr_block_coord[1], (curr_block_coord[2][0], Int32(0)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L213)

<a id="rule-edc963942beb2"></a> `LoaderRole.run`。分支 `not continue_cond；cutlass.const_expr(cum_seqlen_q is not None)`。块配置 `curr_block_coord_q` 取 `(curr_block_coord[0], curr_block_coord[1], (curr_block_coord[2][0], Int32(0)))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/loader_tma.py#L200)

<a id="rule-da3df378dbe13"></a> `MLAComputeRole.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L61)

<a id="rule-3d30fdf16b91f"></a> `MLAComputeRole.run`。分支 `k_tile_count > 0`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L568)

<a id="rule-246b1372dc0e3"></a> `MLAComputeRole.softmax`。tile 配置 `cta_qk_tiler` 取 `(self.mma_qk_tiler[0] // self.cluster_shape_mnk[0], self.mma_qk_tiler[1], self.mma_qk_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_compute.py#L223)

<a id="rule-2c63413dde465"></a> `MLACorrectionRole.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L58)

<a id="rule-6b0553585a5cf"></a> `MLACorrectionRole._epilogue_one_iter`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L390)

<a id="rule-f3886e43d273f"></a> `MLACorrectionRole._tmem_load_partition`。tile 配置 `cta_pv_tiler` 取 `(self.mma_pv_tiler[0] // self.cluster_shape_mnk[0], self.mma_pv_tiler[1], self.mma_pv_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L157)

<a id="rule-cb89ee2403f0c"></a> `MLACorrectionRole.run`。分支 `k_tile_count > 0`。计数 `k_tile_count` 取 `k_tile_count - 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_correction.py#L573)

<a id="rule-b1ead14829dc9"></a> `MLAFP8LoaderVRole._load_v_one_tile`。tile 配置 `page_per_tile` 取 `self.mma_pv_tiler[2] * self.iterations_pv_k // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader_fp8.py#L385)

<a id="rule-dc4eff05fe6df"></a> `MLALoaderRole._load_v_one_iter`。tile 配置 `page_per_tile` 取 `self.mma_pv_tiler[2] * self.iterations_pv_k // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L200)

<a id="rule-fd8cd7ee77151"></a> `MLALoaderRole._read_v_page_indices`。tile 配置 `page_per_tile` 取 `self.mma_pv_tiler[2] * self.iterations_pv_k // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_loader.py#L179)

<a id="rule-d965feefba233"></a> `MLAPageTableLoaderRole.__init__`。线程数 `self.threads_per_warp` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L29)

<a id="rule-40b66fec2d357"></a> `MLAPageTableLoaderRole.run`。tile 配置 `page_per_tile` 取 `self.mma_qk_tiler[1] // self.page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/roles/mla_pt_loader.py#L67)

<a id="rule-a31c2558f783d"></a> `MLAStaticTileScheduler.get_current_work`。分支 `self.params.is_persistent`。cluster 配置 `(current_work_cluster_batch, cluster_idx)` 取 `(self.current_work_linear_idx // self.params.cluster_shape_mnk[0], self.current_work_linear_idx % self.params.cluster_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L242)

<a id="rule-16155a2e3b5ee"></a> `MLAStaticTileScheduler.get_current_work`。分支 `self.params.is_persistent`。cluster 配置 `(current_work_cluster_batch, cluster_idx)` 取 `(self.current_work_linear_idx // self.params.cluster_shape_mnk[0], self.current_work_linear_idx % self.params.cluster_shape_mnk[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L204)

<a id="rule-c8d4289816be9"></a> `MLAStaticTileScheduler.get_grid_shape`。几何形状 `grid_shape` 取 `(params.cluster_shape_mnk[0], params.problem_shape_b * params.problem_shape_s, params.split_kv)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/monolithic/mla_helpers.py#L217)

<a id="rule-518001d181a36"></a> `MLAStaticTileScheduler.get_grid_shape`。几何形状 `grid_shape` 取 `(params.cluster_shape_mnk[0], params.problem_shape_b * params.problem_shape_s, params.split_kv)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/scheduler/mla_persistent.py#L179)

<a id="rule-ab448d39d0d1a"></a> `MLP.__init__`。分支 `self.gated；concat_layout`。几何形状 `self.fc1.weight._muon_reshape_functions` 取 `(lambda w: rearrange(w, '(two d) e -> two d e', two=2), lambda w: rearrange(w, 'two d e -> (two d) e'))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/mlp.py#L287)

<a id="rule-1ac826b8e67df"></a> `MLP.__init__`。分支 `self.gated；非（concat_layout）`。几何形状 `self.fc1.weight._muon_reshape_functions` 取 `(lambda w: rearrange(w, '(d two) e -> two d e', two=2), lambda w: rearrange(w, 'two d e -> (d two) e'))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/mlp.py#L292)

<a id="rule-92939086a96b7"></a> `MainloopSpec.resolve`。流水级数 `kv_stages` 取 `4 if dtype_width == 8 else 3`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/mainloop_spec.py#L75)

<a id="rule-d251259c5a66b"></a> `MatmulSpec.frag_A_tmem`。几何形状 `shape` 取 `layout.outer.shape if hasattr(layout, 'outer') else layout.shape`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tensor_spec.py#L1080)

<a id="rule-8c5c8077e1e01"></a> `PagedKVManager.create`。数据类型 `dtype_bytes` 取 `dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L68)

<a id="rule-f6eba202fdfdb"></a> `PagedKVManager.create`。数据类型 `dtype_bytes` 取 `dtype.width // 8`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L68)

<a id="rule-ee139059f4dbc"></a> `PagedKVManager.create`。线程布局 `page_entry_per_thread` 取 `n_block_size // num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L89)

<a id="rule-8f94495f9fee5"></a> `PagedKVManager.create`。线程布局 `page_entry_per_thread` 取 `n_block_size // num_threads`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L89)

<a id="rule-e83f8b3558d63"></a> `PagedKVManager.create`。线程数 `gmem_threads_per_row` 取 `gmem_k_block_size // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/paged_kv.py#L75)

<a id="rule-1ebfed10eb05f"></a> `PagedKVManager.create`。线程数 `gmem_threads_per_row` 取 `gmem_k_block_size // async_copy_elems`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/paged_kv.py#L75)

<a id="rule-f0055b8be3e4d"></a> `PersistentDenseGemmKernel.__init__`。tile 配置 `self.mma_tiler` 取 `(*mma_tiler_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L315)

<a id="rule-57c78e9169ccc"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.epilog_warp_id` 取 `(0, 1, 2, 3)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L326)

<a id="rule-56135f7a295c6"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.mma_warp_id` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L332)

<a id="rule-59a4625f47b57"></a> `PersistentDenseGemmKernel.__init__`。warp 配置 `self.tma_warp_id` 取 `5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L333)

<a id="rule-f0b5377946912"></a> `PersistentDenseGemmKernel.__init__`。线程数 `self.threads_per_cta` 取 `32 * len((self.mma_warp_id, self.tma_warp_id, *self.epilog_warp_id, *self.all_reduce_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L339)

<a id="rule-05d13eb0845ad"></a> `PersistentDenseGemmKernel.__init__`。分支 `all_reduce != 'none'`。warp 配置 `self.all_reduce_warp_id` 取 `(6, 7, 8, 9)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L338)

<a id="rule-739c873ddf89b"></a> `PersistentDenseGemmKernel._compute_grid`。cluster 配置 `cluster_shape_mnl` 取 `(*cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1802)

<a id="rule-37a8968cb1caa"></a> `PersistentDenseGemmKernel._compute_stages`。坐标布局 `c_smem_layout_staged_one` 取 `sm100_utils.make_smem_layout_epi(c_dtype, c_layout, epi_tile, 1) if use_tma_store else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1736)

<a id="rule-59f2aa1d1c450"></a> `PersistentDenseGemmKernel._compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1761)

<a id="rule-f35f9c61fe6b3"></a> `PersistentDenseGemmKernel._compute_stages`。数量 `num_acc_stage` 取 `2`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1718)

<a id="rule-a9fc33c75e2d7"></a> `PersistentDenseGemmKernel._compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1721)

<a id="rule-12f879db8d1be"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `mma_inst_tile_k` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L396)

<a id="rule-1cbb642ea79e5"></a> `PersistentDenseGemmKernel._setup_attributes`。tile 配置 `self.mma_tiler` 取 `(self.mma_tiler[0], self.mma_tiler[1], mma_inst_shape_k * mma_inst_tile_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L397)

<a id="rule-2e06093920050"></a> `PersistentDenseGemmKernel._setup_attributes`。几何形状 `self.cta_tile_shape_mnk` 取 `(self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape), self.mma_tiler[1], self.mma_tiler[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L402)

<a id="rule-871c01283282b"></a> `PersistentDenseGemmKernel._setup_attributes`。坐标布局 `self.c_smem_layout_staged` 取 `sm100_utils.make_smem_layout_epi(self.c_dtype, self.c_layout, self.epi_tile, self.num_c_stage) if self.use_tma_store else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L458)

<a id="rule-47bf0fb9acda7"></a> `PersistentDenseGemmKernel.is_valid_epilog_store_option`。几何形状 `cta_tile_shape_mn` 取 `(mma_tiler_mn[0] // (2 if use_2cta_instrs else 1), mma_tiler_mn[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L2053)

<a id="rule-ff98e41bc60b1"></a> `PersistentDenseGemmKernel.is_valid_tensor_alignment.check_contigous_16B_alignment`。数量 `num_contiguous_elements` 取 `16 * 8 // dtype.width`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L2011)

<a id="rule-5a842e3a5f36d"></a> `PersistentDenseGemmKernel.kernel`。tile 配置 `mma_tile_coord_v` 取 `bidx % cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L702)

<a id="rule-e84f24ae19128"></a> `PersistentDenseGemmKernel.kernel`。线程数 `num_acc_consumer_threads` 取 `len(self.epilog_warp_id) * (2 if use_2cta_instrs else 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L739)

<a id="rule-b0966b3c7e5a3"></a> `PersistentDenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.all_reduce == 'two_shot')；warp_idx >= self.all_reduce_warp_id[0]`。tile 配置 `cta_mma_tile_m` 取 `self.mma_tiler[0] // cute.size(tiled_mma.thr_id.shape)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1454)

<a id="rule-15504e04327ea"></a> `PersistentDenseGemmKernel.kernel`。分支 `cutlass.const_expr(self.all_reduce == 'two_shot')；warp_idx >= self.all_reduce_warp_id[0]`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1425)

<a id="rule-26bcc8d5a8215"></a> `PersistentDenseGemmKernel.kernel`。分支 `use_2cta_instrs；warp_idx == self.tma_warp_id`。线程数 `num_tmem_dealloc_threads` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L756)

<a id="rule-658ea28b4e761"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1204)

<a id="rule-8c45567058f0d"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `num_prev_subtiles` 取 `tile_sched.num_tiles_executed * subtile_cnt`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1259)

<a id="rule-8c362cf2e176a"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。tile 配置 `tiled_copy_r2s` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1148)

<a id="rule-88fb8afca8606"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `epilog_threads` 取 `32 * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1360)

<a id="rule-ef9548f00cd0d"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1118)

<a id="rule-92df267094462"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx < self.mma_warp_id；cutlass.const_expr(self.use_tma_store)`。线程数 `epilog_threads` 取 `32 * len(self.epilog_warp_id)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1289)

<a id="rule-8c79aefa538df"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1013)

<a id="rule-913dd9ecee10c"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id`。线程数 `tmem_ptr_read_threads` 取 `32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L978)

<a id="rule-dc27012214e1f"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.mma_warp_id；is_leader_cta`。块配置 `kblock_coord` 取 `(None, None, kblock_idx, ab_consumer_state.index)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L1055)

<a id="rule-a01e7e19e5170"></a> `PersistentDenseGemmKernel.kernel`。分支 `warp_idx == self.tma_warp_id`。tile 配置 `mma_tile_coord_mnl` 取 `(cur_tile_coord[0] // cute.size(tiled_mma.thr_id.shape), cur_tile_coord[1], cur_tile_coord[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/gemm_allreduce_two_shot.py#L902)

<a id="rule-603fd1a9ff404"></a> `RMSNorm._set_cluster_n`。cluster 配置 `max_cluster` 取 `8 if arch.major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L98)

<a id="rule-9d0de82ec1d1e"></a> `RMSNorm._set_cluster_n`。分支 `arch < Arch.sm_90`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L95)

<a id="rule-962ffc1df1885"></a> `RMSNorm.kernel`。cluster 配置 `cluster_y` 取 `const_expr(0) if const_expr(self.cluster_n == 1) else cute.arch.block_idx()[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L162)

<a id="rule-763be9a695951"></a> `RMSNorm.kernel`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L219)

<a id="rule-49fd0383ff993"></a> `RMSNorm.kernel`。几何形状 `shape` 取 `(cute.size(mX, mode=[0]), cute.size(mX, mode=[1]))`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L184)

<a id="rule-d74dad90411af"></a> `RMSNormBackward.__init__`。tile 配置 `tile_n` 取 `N // max(1, config.cluster_n)`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L601)

<a id="rule-adc2a7a264854"></a> `RMSNormBackward._set_cluster_n`。cluster 配置 `max_cluster` 取 `8 if arch.major == 12 else 16`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L624)

<a id="rule-0c80e1032e8ad"></a> `RMSNormBackward._set_cluster_n`。分支 `arch < Arch.sm_90`。cluster 配置 `self.cluster_n` 取 `1`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L622)

<a id="rule-d958b8ce2c774"></a> `RMSNormBackward.kernel`。cluster 配置 `cluster_y` 取 `const_expr(0) if const_expr(self.cluster_n == 1) else cute.arch.block_idx()[1]`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L717)

<a id="rule-e3d4ba788d245"></a> `RMSNormBackward.kernel`。warp 数 `num_warps` 取 `cute.size(tiled_copy) // cute.arch.WARP_SIZE`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/rmsnorm.py#L806)

<a id="rule-b28af8b60639d"></a> `RMSNormFP4QuantKernel.__call__`。tile 配置 `tiler_mn` 取 `(self.rows_per_block, self.cols_per_tile)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L291)

<a id="rule-7a5ce14443a38"></a> `RMSNormFP4QuantKernel.__init__`。tile 配置 `self.cols_per_tile` 取 `self.vec_size * self.num_vec_blocks * self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L138)

<a id="rule-ca1fd587871ea"></a> `RMSNormFP4QuantKernel.__init__`。块配置 `self.num_sf_blocks_per_row` 取 `H // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L141)

<a id="rule-8513f3b3e6bfe"></a> `RMSNormFP4QuantKernel.__init__`。块配置 `self.rows_per_block` 取 `self.num_threads // self.threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L127)

<a id="rule-6814273a14586"></a> `RMSNormFP4QuantKernel.__init__`。分支 `output_swizzled`。tile 配置 `self.num_k_tiles` 取 `(num_col_vecs + 3) // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L146)

<a id="rule-452242d380a29"></a> `RMSNormFP4QuantKernel.__init__`。分支 `output_swizzled`。步幅 `self.k_tile_stride` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L147)

<a id="rule-97db5550f7cb6"></a> `RMSNormFP4QuantKernel.__init__`。分支 `scale_format is None`。缩放项 `self.scale_format` 取 `'ue8m0' if block_size == 32 else 'e4m3'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L108)

<a id="rule-8aa870a730450"></a> `RMSNormFP4QuantKernel._estimate_smem_bytes`。tile 配置 `cols_per_tile` 取 `vec_size * num_vec_blocks * threads_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/rmsnorm_fp4quant.py#L213)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
