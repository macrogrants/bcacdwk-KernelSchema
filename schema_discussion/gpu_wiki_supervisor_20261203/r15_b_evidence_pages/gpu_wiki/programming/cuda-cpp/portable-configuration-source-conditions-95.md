# PORTABLE · 内核配置如何取值（95）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-89672edad169d"></a> `_calculate_block_scale_dims`。缩放项 `block_scale_dim_m` 取 `div_up(m, INDESTRUCTIBLE_128x4_BLOCK_M_N) * INDESTRUCTIBLE_128x4_BLOCK_M_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8387)

<a id="rule-3c78450fbf23d"></a> `_calculate_block_scale_dims`。缩放项 `block_scale_dim_n` 取 `div_up(n, INDESTRUCTIBLE_128x4_BLOCK_M_N) * INDESTRUCTIBLE_128x4_BLOCK_M_N`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8390)

<a id="rule-6ca0caabafe4f"></a> `_calculate_comm_bandwidth`。分支 `非（actual_traffic is not None）；quant_dtype == 'nvfp4'`。缩放项 `scale_bytes` 取 `num_tokens * (hidden_size // 16) * 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L732)

<a id="rule-1e41ccc380ec8"></a> `_calculate_comm_bandwidth`。分支 `非（actual_traffic is not None）；非（quant_dtype == 'nvfp4'）；quant_dtype == 'fp8'`。缩放项 `scale_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L736)

<a id="rule-bc5ac24b6ca49"></a> `_calculate_comm_bandwidth`。分支 `非（actual_traffic is not None）；非（quant_dtype == 'nvfp4'）；非（quant_dtype == 'fp8'）；quant_dtype == 'fp8_block_scale'`。缩放项 `scale_bytes` 取 `num_tokens * (hidden_size // 128) * 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L741)

<a id="rule-8eb4041a48358"></a> `_calculate_comm_bandwidth`。分支 `非（actual_traffic is not None）；非（quant_dtype == 'nvfp4'）；非（quant_dtype == 'fp8'）；非（quant_dtype == 'fp8_block_scale'）`。缩放项 `scale_bytes` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L746)

<a id="rule-4e47ff5fbc8b6"></a> `_calculate_exact_comm_traffic`。分支 `quant_dtype == 'nvfp4'`。缩放项 `scale_bytes_per_token` 取 `hidden_size // 16 * 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L627)

<a id="rule-f87c3df07a343"></a> `_calculate_exact_comm_traffic`。分支 `非（quant_dtype == 'nvfp4'）；quant_dtype == 'fp8'`。缩放项 `scale_bytes_per_token` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L631)

<a id="rule-5f4fa2657ba95"></a> `_calculate_exact_comm_traffic`。分支 `非（quant_dtype == 'nvfp4'）；非（quant_dtype == 'fp8'）`。缩放项 `scale_bytes_per_token` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L636)

<a id="rule-764b52bb35cd5"></a> `_candidate_exception_diagnostics`。几何形状 `shape_result` 取 `shape_result if isinstance(shape_result, dict) else {}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/transport_results.py#L216)

<a id="rule-1969def2590cd"></a> `_check_block_tables_shape`。分支 `block_tables.ndim != expected_ndim`。坐标布局 `layout` 取 `'shared' if uses_shared_paged_kv_idx else 'separate'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/utils.py#L634)

<a id="rule-6b5add226f322"></a> `_check_bmm_bf16_problem_size`。分支 `out is not None`。几何形状 `expected_shape` 取 `(A.shape[0], A.shape[1], B.shape[2])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L713)

<a id="rule-20da2e606ecbb"></a> `_check_dsv4_sparse_mla_inputs`。分支 `is_varlen_q`。几何形状 `out_shape` 取 `(sum_seq_q, num_heads, 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L853)

<a id="rule-84aa00c78528c"></a> `_check_dsv4_sparse_mla_inputs`。分支 `is_varlen_q`。几何形状 `sparse_indices_prefix_shape` 取 `(sum_seq_q,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L854)

<a id="rule-611634ca20803"></a> `_check_dsv4_sparse_mla_inputs`。分支 `非（is_varlen_q）`。几何形状 `out_shape` 取 `(batch_size, q_len_per_request, num_heads, 512)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L867)

<a id="rule-07195f25bd178"></a> `_check_dsv4_sparse_mla_inputs`。分支 `非（is_varlen_q）`。几何形状 `sparse_indices_prefix_shape` 取 `(sum_seq_q,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L868)

<a id="rule-619e4745526e6"></a> `_check_group_gemm_mxfp8_mxfp4_nt_groupwise_problem_size`。几何形状 `out_shape` 取 `(a.shape[0], n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7418)

<a id="rule-dae9a5a74c9b1"></a> `_check_group_gemm_nvfp4_nt_groupwise_problem_size`。几何形状 `out_shape` 取 `(a.shape[0], n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L7672)

<a id="rule-416eb24f8ff8a"></a> `_check_grouped_mm_bf16`。分支 `out is not None`。几何形状 `expected_shape` 取 `(a.shape[0], b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L68)

<a id="rule-14c1c55257978"></a> `_check_grouped_mm_fp4`。分支 `out is not None`。几何形状 `expected_shape` 取 `(a.shape[0], b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L479)

<a id="rule-4c024d7c1c218"></a> `_check_grouped_mm_fp8`。分支 `out is not None`。几何形状 `expected_shape` 取 `(a.shape[0], b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L193)

<a id="rule-664a2a03dd987"></a> `_check_grouped_mm_mxfp8`。分支 `out is not None`。几何形状 `expected_shape` 取 `(a.shape[0], b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/grouped_mm/core.py#L335)

<a id="rule-a906f14fd88ee"></a> `_check_mm_mxfp8_problem_size`。分支 `out is not None`。几何形状 `expected_shape` 取 `(a.shape[0], b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4273)

<a id="rule-cc348d3c1c8be"></a> `_check_mm_mxfp8_problem_size`。分支 `非（a_descale.ndim == 1）；a_descale.ndim == 2`。几何形状 `expected_shape` 取 `(a.shape[0], a.shape[1] // sf_vec_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4237)

<a id="rule-d5957656d84bb"></a> `_check_mm_mxfp8_problem_size`。分支 `非（a_descale.ndim == 2）`。坐标布局 `sf_layout` 取 `SfLayout.layout_8x4 if use_8x4_sf_layout else SfLayout.layout_128x4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4222)

<a id="rule-48a446807328d"></a> `_check_mm_mxfp8_problem_size`。分支 `非（b_descale.ndim == 1）；b_descale.ndim == 2`。几何形状 `expected_shape` 取 `(b.shape[0] // sf_vec_size, b.shape[1])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4261)

<a id="rule-50da386380308"></a> `_check_trtllm_gen_mla_shape`。分支 `sparse_mla_top_k > 0`。几何形状 `expected_page_table_shape` 取 `(query.size(0), sparse_mla_top_k) if is_flattened_query else (num_seqs, num_tokens, sparse_mla_top_k)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/mla/_core.py#L674)

<a id="rule-d815fc5c8b47c"></a> `_collect_amd`。MMA 组织 `command` 取 `[_tool('rocprofv3'), '--kernel-trace', '--marker-trace', '--output-format', 'csv', '--output-directory', str(directory)]`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_diagnostics.py#L391)

<a id="rule-f1d7b3874dd5c"></a> `_collect_amd`。分支 `kernel is not None and counter in counters`。计数 `kernel['metrics'][counter]` 取 `{'value': float(row['Counter_Value']), 'unit': ''}`。 [原条件](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/evaluation/source_diagnostics.py#L427)

<a id="rule-5f7dcdc3f5977"></a> `_compute_default_knobs`。warp 数 `warps_m` 取 `32 if dtype == 'nvfp4' else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/rmsnorm_silu.py#L231)

<a id="rule-9f655b84a7504"></a> `_compute_default_knobs`。warp 数 `warps_n` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/rmsnorm_silu.py#L232)

<a id="rule-11ed84b2f1c4e"></a> `_compute_optimal_threads`。线程数 `threads_per_row` 取 `K // MXFP4_SF_VEC_SIZE * threads_per_sf`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L120)

<a id="rule-ec8fe5760b15c"></a> `_compute_optimal_threads`。线程数 `threads_per_row` 取 `K // NVFP4_SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L120)

<a id="rule-9d4be2a24eb3d"></a> `_compute_optimal_warps`。warp 配置 `warp_multiple` 取 `num_sf_blocks // gcd_val`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L125)

<a id="rule-23690ea64e876"></a> `_compute_optimal_warps`。块配置 `num_sf_blocks` 取 `K // SF_VEC_SIZE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L120)

<a id="rule-e6970101db259"></a> `_compute_optimal_warps`。分支 `warp_multiple <= _MAX_WARPS`。warp 数 `warps` 取 `_MAX_WARPS // warp_multiple * warp_multiple`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L131)

<a id="rule-79691df5056a2"></a> `_compute_stages`。数量 `num_ab_stage` 取 `(smem_capacity // occupancy - (mbar_helpers_bytes + c_bytes)) // ab_bytes_per_stage`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L207)

<a id="rule-7449de415dfe4"></a> `_compute_stages`。数量 `num_acc_stage` 取 `2`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L182)

<a id="rule-fcfd6ff5fcbc6"></a> `_compute_stages`。数量 `num_c_stage` 取 `2 if use_tma_store else 0`。 [原条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L185)

<a id="rule-6a3d54ad8c367"></a> `_compute_tactic_for_m`。tile 配置 `best_tile_m` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L87)

<a id="rule-6e338fbe24442"></a> `_compute_tactic_for_m`。tile 配置 `best_tile_n` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L88)

<a id="rule-af622ce35ee72"></a> `_compute_tactic_for_m`。tile 配置 `m_tiles` 取 `(prob_m + tile_m - 1) // tile_m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L104)

<a id="rule-504f5c0ef59c6"></a> `_compute_tactic_for_m`。tile 配置 `max_tile_area` 取 `256 * 256`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L86)

<a id="rule-b659917dc91e1"></a> `_compute_tactic_for_m`。tile 配置 `n_tiles` 取 `(prob_n + tile_n - 1) // tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L94)

<a id="rule-ebab26341a358"></a> `_compute_tactic_for_m`。tile 配置 `tile_area_factor` 取 `(tile_m * tile_n / max_tile_area) ** 0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L96)

<a id="rule-7ee58e90f3faa"></a> `_compute_tactic_for_m`。tile 配置 `tile_bal` 取 `min(tile_m, tile_n) / max(tile_m, tile_n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L97)

<a id="rule-df27f0ac05e61"></a> `_compute_tactic_for_m`。tile 配置 `tile_tp` 取 `tile_area_factor * tile_bal ** 0.25`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L98)

<a id="rule-1b963d919ea5c"></a> `_compute_tactic_for_m`。tile 配置 `tiles_on_n` 取 `(prob_n + best_tile_n - 1) // best_tile_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L114)

<a id="rule-b3f2a80f5c358"></a> `_compute_tactic_for_m`。分支 `real_k <= 1024`。tile 配置 `large_tile_penalty` 取 `0.5`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L79)

<a id="rule-9a3cdb1b0bd7b"></a> `_compute_tactic_for_m`。分支 `非（real_k <= 1024）；real_k <= 2048`。tile 配置 `large_tile_penalty` 取 `0.8`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L81)

<a id="rule-4e95fed8e5f1f"></a> `_compute_tactic_for_m`。分支 `非（real_k <= 1024）；非（real_k <= 2048）`。tile 配置 `large_tile_penalty` 取 `1.0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/kernels/utils.py#L83)

<a id="rule-4f0a8a8bf74f3"></a> `_compute_with_active_experts`。分支 `alpha is not None and limit is not None and (beta is not None)`。缩放项 `x1_scaled` 取 `x1 * torch.sigmoid(alpha * x1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/moe/test_trtllm_cutlass_fused_moe.py#L2672)

<a id="rule-08bb67e554f23"></a> `_create_moe_inputs`。缩放项 `global_scale` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L524)

<a id="rule-6c999675b2439"></a> `_create_moe_inputs`。缩放项 `scale_factor` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/routines/moe_comm.py#L523)

<a id="rule-1d627ba009e1c"></a> `_cudnn_gemm_bf16`。分支 `非（bias is not None）`。几何形状 `bias_shape` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3737)

<a id="rule-d03983bd57a08"></a> `_cudnn_gemm_bf16`。分支 `非（bias is not None）`。步幅 `bias_stride` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3738)

<a id="rule-c8cea17bf8fb2"></a> `_cudnn_gemm_bf16_runner.CudnnBf16GemmRunner.get_valid_tactics`。分支 `非（self._use_override_shape）；非（bias is not None）`。几何形状 `bias_shape` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3866)

<a id="rule-0b817b7e56230"></a> `_cudnn_gemm_bf16_runner.CudnnBf16GemmRunner.get_valid_tactics`。分支 `非（self._use_override_shape）；非（bias is not None）`。步幅 `bias_stride` 取 `(1, 1, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L3867)

<a id="rule-925ff17525e0b"></a> `_cudnn_gemm_mxfp8`。块配置 `block_size` 取 `32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L8547)

<a id="rule-fefe0d94538e5"></a> `_cute_dsl_batch_mla_run_reference`。几何形状 `out_shape` 取 `(B, q_len, H, kv_lora_rank)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L3603)

<a id="rule-ad2ab3f940d12"></a> `_cute_dsl_batch_prefill_run_reference`。缩放项 `sm_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L3677)

<a id="rule-1d054c67e13aa"></a> `_cute_dsl_gemm_fp4_runner`。数据类型 `c_cutlass_dtype` 取 `getattr(cutlass, cutlass_dtype_attr) if cutlass_dtype_attr is not None else None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5602)

<a id="rule-572c89b234b7d"></a> `_cute_dsl_gemm_fp4_runner.CuteDSLFp4GemmRunner.forward`。数据类型 `sf_dtype` 取 `cutlass.Float8E4M3FN if use_nvfp4 else cutlass.Float8E8M0FNU`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5736)

<a id="rule-7656fd1e43aa1"></a> `_cute_dsl_gemm_fp4_runner.CuteDSLFp4GemmRunner.forward`。分支 `swap_ab`。scale factor 配置 `(kernel_a_sf, kernel_b_sf)` 取 `(b_descale.T, a_descale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5761)

<a id="rule-8aef26950880d"></a> `_cute_dsl_gemm_fp4_runner.CuteDSLFp4GemmRunner.forward`。分支 `非（swap_ab）`。scale factor 配置 `(kernel_a_sf, kernel_b_sf)` 取 `(a_descale, b_descale.T)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5766)

<a id="rule-4421879188a16"></a> `_cute_dsl_gemm_fp4_runner.CuteDSLFp4GemmRunner.get_valid_tactics`。数据类型 `sf_dtype` 取 `cutlass.Float8E4M3FN if use_nvfp4 else cutlass.Float8E8M0FNU`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5634)

<a id="rule-1d971e52536bd"></a> `_cute_dsl_gemm_fp4_runner.CuteDSLFp4GemmRunner.get_valid_tactics`。分支 `sm_version == 103 and Sm103Kernel is not None`。tile 配置 `sm103_mma_tiler_candidates` 取 `[(128, 128), (256, 128), (128, 256), (256, 256)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L5668)

<a id="rule-0b4b2dbe04695"></a> `_cute_dsl_gemm_mxfp8_runner.CuteDSLMxfp8GemmRunner.forward`。分支 `swap_ab`。scale factor 配置 `(kernel_a_sf, kernel_b_sf)` 取 `(b_descale, a_descale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4704)

<a id="rule-191987a43f892"></a> `_cute_dsl_gemm_mxfp8_runner.CuteDSLMxfp8GemmRunner.forward`。分支 `非（swap_ab）`。scale factor 配置 `(kernel_a_sf, kernel_b_sf)` 取 `(a_descale, b_descale)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4708)

<a id="rule-165a0a7b8c311"></a> `_define_kernels`。warp 数 `NUM_WARPS_SMALL` 取 `4`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L291)

<a id="rule-19de24c9fdf45"></a> `_define_kernels`。warp 配置 `V_PER_WARP_SMALL` 取 `TILE_V_SMALL // NUM_WARPS_SMALL`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L292)

<a id="rule-035d567b2e4ff"></a> `_define_kernels.kda_kernel_large_batch`。tile 配置 `v_tile` 取 `batch_idx % num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L828)

<a id="rule-f5f8ea6cc8404"></a> `_define_kernels.kda_kernel_large_batch`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L822)

<a id="rule-437b93372731f"></a> `_define_kernels.kda_kernel_large_batch_varlen`。tile 配置 `v_tile` 取 `batch_idx % num_v_tiles`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1043)

<a id="rule-234cdd124e280"></a> `_define_kernels.kda_kernel_large_batch_varlen`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1037)

<a id="rule-91be0255356af"></a> `_define_kernels.kda_kernel_small_batch`。tile 配置 `start_v_tile` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L340)

<a id="rule-3b1261d105947"></a> `_define_kernels.kda_kernel_small_batch`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L332)

<a id="rule-d4e31d28d5e34"></a> `_define_kernels.kda_kernel_small_batch`。块配置 `num_v_tiles_per_block` 取 `num_v_tiles // num_blocks_per_state_small`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L339)

<a id="rule-5be82f8c24261"></a> `_define_kernels.kda_kernel_small_batch`。分支 `pool_idx >= 0`。tile 配置 `v_tile` 取 `start_v_tile + v_tile_offset`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L472)

<a id="rule-aeb87beac7d86"></a> `_define_kernels.kda_kernel_small_batch_varlen`。tile 配置 `start_v_tile` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L593)

<a id="rule-e8c58fed49882"></a> `_define_kernels.kda_kernel_small_batch_varlen`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L585)

<a id="rule-d1e9ebcd91c52"></a> `_define_kernels.kda_kernel_small_batch_varlen`。块配置 `num_v_tiles_per_block` 取 `num_v_tiles // num_blocks_per_state_small`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L592)

<a id="rule-62418ced55217"></a> `_define_kernels.kda_kernel_small_batch_varlen`。分支 `pool_idx >= 0`。tile 配置 `v_tile` 取 `start_v_tile + v_tile_offset`。 [原条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L711)

<a id="rule-427bd7e8405af"></a> `_dequantize_fp4_hidden_states`。分支 `hidden_states.dtype == torch.float8_e4m3fn`。块配置 `block_size` 取 `hidden_states.shape[-1] // scales.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1097)

<a id="rule-572d098c4bc5c"></a> `_dequantize_fp4_tensor`。块配置 `block_size` 取 `unpacked.shape[-1] // scales.shape[-1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/moe.py#L1071)

<a id="rule-67f15ff13e3a2"></a> `_dit_ln_check_strided_tensor`。步幅 `expected_row_stride` 取 `6 * hidden_dim`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L888)

<a id="rule-8bf6db8727b43"></a> `_dit_ln_prepare_outputs`。分支 `output_format == _DIT_LN_OUTPUT_NVFP4`。tile 配置 `numKTiles` 取 `(hidden_size + 63) // 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L990)

<a id="rule-039a58173a0d9"></a> `_dit_ln_prepare_outputs`。分支 `output_format == _DIT_LN_OUTPUT_NVFP4`。tile 配置 `numMTiles` 取 `(num_rows + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L989)

<a id="rule-74fc6921a2e4a"></a> `_dit_ln_prepare_outputs`。分支 `output_format == _DIT_LN_OUTPUT_NVFP4`。几何形状 `expected_norm_shape` 取 `(batch_size, num_rows, hidden_size // 8)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L987)

<a id="rule-9a653ed675156"></a> `_dit_ln_prepare_outputs`。分支 `output_format == _DIT_LN_OUTPUT_NVFP4`。几何形状 `expected_sf_shape` 取 `(batch_size, numMTiles, numKTiles, 32, 4, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L991)

<a id="rule-ffbc9f49898d7"></a> `_dit_ln_prepare_outputs`。分支 `output_format == _DIT_LN_OUTPUT_NVFP4`。缩放项 `sf_scale` 取 `global_scaling_factor if global_scaling_factor is not None else torch.ones(1, dtype=torch.float32, device=device)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L992)

<a id="rule-2834a76612752"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；output_format == _DIT_LN_OUTPUT_MXFP8`。tile 配置 `numKTiles` 取 `(hidden_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1001)

<a id="rule-0d501396c3ccc"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；output_format == _DIT_LN_OUTPUT_MXFP8`。tile 配置 `numMTiles` 取 `(num_rows + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1000)

<a id="rule-04006b13ab782"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；output_format == _DIT_LN_OUTPUT_MXFP8`。几何形状 `expected_norm_shape` 取 `(batch_size, num_rows, hidden_size // 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L998)

<a id="rule-1133e276db791"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；output_format == _DIT_LN_OUTPUT_MXFP8`。几何形状 `expected_sf_shape` 取 `(batch_size, numMTiles, numKTiles, 32, 4, 4)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1002)

<a id="rule-3d227e2e4d312"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；非（output_format == _DIT_LN_OUTPUT_MXFP8）`。几何形状 `expected_norm_shape` 取 `(batch_size, num_rows, hidden_size)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1005)

<a id="rule-2c51bc6534b6d"></a> `_dit_ln_prepare_outputs`。分支 `非（output_format == _DIT_LN_OUTPUT_NVFP4）；非（output_format == _DIT_LN_OUTPUT_MXFP8）`。几何形状 `expected_sf_shape` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/__init__.py#L1007)

<a id="rule-5d3bee13926fc"></a> `_dsa_paged_reference`。缩放项 `logits_scaled` 取 `logits * sm_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/trace/templates/attention.py#L1094)

<a id="rule-2aec4db1bdc99"></a> `_dump_function_outputs`。分支 `metadata is not None`。尺寸 `metadata['tensor_info']['output_size_mb']` 取 `output_size / (1024 * 1024)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1013)

<a id="rule-ed768aabb248d"></a> `_dump_function_outputs`。分支 `metadata is not None`。尺寸 `metadata['tensor_info']['total_size_bytes']` 取 `metadata['tensor_info']['input_size_bytes'] + output_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/api_logging.py#L1014)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
