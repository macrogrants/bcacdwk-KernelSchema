# PORTABLE · 内核配置如何取值（109）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-be69f005323de"></a> `gated_delta_rule_mtp`。分支 `scale is None`。缩放项 `scale` 取 `K ** (-0.5)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_decode.py#L768)

<a id="rule-6470839d76612"></a> `gated_delta_rule_mtp_wide_vec`。步幅 `canonical_pool_stride` 取 `(HV_val * V_val * K_val, V_val * K_val, K_val, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3006)

<a id="rule-534c8a1b86da5"></a> `gated_delta_rule_mtp_wide_vec`。分支 `scale is None`。缩放项 `scale` 取 `1.0 / math.sqrt(K_val)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2986)

<a id="rule-00c0e8852ad37"></a> `gated_delta_rule_t1_wide_vec`。分支 `scale is None`。缩放项 `scale` 取 `1.0 / math.sqrt(K_val)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L3359)

<a id="rule-5705e6adcb7e9"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。分支 `cache_idx >= 0；cutlass.const_expr(T > 1)；i_t_pre < T；cutlass.const_expr(use_qk_l2norm)；cutlass.const_expr(not disable_output)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L326)

<a id="rule-7fb499a3c5f81"></a> `gdn_decode_bf16state_mtp_ilp4_kernel`。分支 `cache_idx >= 0；非（cutlass.const_expr(T > 1)）；cutlass.const_expr(use_qk_l2norm)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L502)

<a id="rule-d1101ea87057e"></a> `gdn_decode_kernel_big_batch_nontranspose`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L317)

<a id="rule-d5fb18e31e9ed"></a> `gdn_decode_kernel_big_batch_nontranspose`。分支 `pool_idx >= 0`。tile 配置 `next_v_tile` 取 `v_tile + prefetch_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L451)

<a id="rule-c39f4d7f4c01a"></a> `gdn_decode_kernel_big_batch_pretranspose`。分支 `pool_idx >= 0`。tile 配置 `next_v_tiles` 取 `v_tiles + prefetch_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L594)

<a id="rule-133c2697053dd"></a> `gdn_decode_kernel_small_batch_nontranspose`。tile 配置 `start_v_tile` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L88)

<a id="rule-06d150c09bd46"></a> `gdn_decode_kernel_small_batch_nontranspose`。warp 数 `NUM_WARPS_SMALL` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L80)

<a id="rule-a1fa0bef60780"></a> `gdn_decode_kernel_small_batch_nontranspose`。warp 配置 `V_PER_WARP_SMALL` 取 `TILE_V_SMALL_NT // NUM_WARPS_SMALL`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L81)

<a id="rule-554274c52143d"></a> `gdn_decode_kernel_small_batch_nontranspose`。warp 配置 `in_warp_tid` 取 `tidx % 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L75)

<a id="rule-b78a2a9a94c2f"></a> `gdn_decode_kernel_small_batch_nontranspose`。块配置 `num_v_tiles_per_block` 取 `num_v_tiles // NUM_BLOCKS_PER_STATE_SMALL_NT`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L87)

<a id="rule-bf61304762c0d"></a> `gdn_decode_kernel_small_batch_nontranspose`。分支 `pool_idx >= 0`。tile 配置 `next_v_tile_offset` 取 `v_tile_offset + prefetch_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L222)

<a id="rule-c25ab2b115c90"></a> `gdn_decode_kernel_small_batch_nontranspose`。分支 `pool_idx >= 0`。tile 配置 `v_tile` 取 `start_v_tile + v_tile_offset`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L123)

<a id="rule-a2bc9b0bb7bd8"></a> `gdn_decode_kernel_small_batch_nontranspose`。分支 `pool_idx >= 0`。tile 配置 `v_tile` 取 `start_v_tile + v_tile_offset`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L216)

<a id="rule-20a237b9f18bd"></a> `gdn_decode_kernel_small_batch_nontranspose`。分支 `pool_idx >= 0；next_v_tile_offset < num_v_tiles_per_block`。tile 配置 `next_v_tile` 取 `start_v_tile + next_v_tile_offset`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_nontranspose.py#L224)

<a id="rule-b0d00a4f8c5a3"></a> `gdn_decode_kernel_small_batch_pretranspose`。块配置 `num_v_tiles_per_block` 取 `num_v_tiles // NUM_BLOCKS_PER_STATE`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L83)

<a id="rule-72f2d9460700f"></a> `gdn_decode_kernel_small_batch_pretranspose`。分支 `pool_idx >= 0`。tile 配置 `end_v_tiles` 取 `start_v_tiles + num_v_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L274)

<a id="rule-4b871e005d623"></a> `gdn_decode_kernel_small_batch_pretranspose`。分支 `pool_idx >= 0`。tile 配置 `next_v_tiles` 取 `v_tiles + prefetch_count`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L283)

<a id="rule-6ec237904e060"></a> `gdn_decode_kernel_small_batch_pretranspose`。分支 `pool_idx >= 0`。tile 配置 `start_v_tiles` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L178)

<a id="rule-e2566163fab79"></a> `gdn_decode_kernel_small_batch_pretranspose`。分支 `非（pool_idx >= 0）`。tile 配置 `end_v_tiles` 取 `start_v_tiles + num_v_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L358)

<a id="rule-4293612399076"></a> `gdn_decode_kernel_small_batch_pretranspose`。分支 `非（pool_idx >= 0）`。tile 配置 `start_v_tiles` 取 `batch_inner * num_v_tiles_per_block`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_pretranspose.py#L357)

<a id="rule-1ea0babd722ec"></a> `gdn_verify_kernel_mtp`。参与组或分组 `group_in_warp` 取 `lane_id // threads_per_group`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L263)

<a id="rule-0f3bf15ee89e4"></a> `gdn_verify_kernel_mtp`。分支 `cache_idx >= 0；cutlass.const_expr(use_smem_v)`。tile 配置 `v_tile_base` 取 `i_v * tile_v`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1500)

<a id="rule-73ec656c38702"></a> `gdn_verify_kernel_mtp`。分支 `cache_idx >= 0；warp_idx == 0；cutlass.const_expr(use_qk_l2norm)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L396)

<a id="rule-4a3340219e3ef"></a> `gdn_verify_kernel_mtp`。分支 `cache_idx >= 0；warp_idx == 0；cutlass.const_expr(use_smem_v)`。tile 配置 `v_tile_start` 取 `i_v * tile_v`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L443)

<a id="rule-42ca859f1d636"></a> `gdn_verify_kernel_mtp`。分支 `cache_idx >= 0；非（warp_idx == 0）；cutlass.const_expr(use_smem_v)`。tile 配置 `v_tile_start` 取 `i_v * tile_v`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L511)

<a id="rule-4610c760edb87"></a> `gdn_verify_kernel_mtp_inline`。参与组或分组 `group_in_warp` 取 `lane_id // threads_per_group`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1686)

<a id="rule-8d78766657958"></a> `gdn_verify_kernel_mtp_inline`。分支 `cache_idx >= 0；cutlass.const_expr(ilp_rows == 4)；v_idx_d < V；cutlass.const_expr(use_qk_l2norm)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_sq_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2057)

<a id="rule-379babe419159"></a> `gdn_verify_kernel_mtp_inline`。分支 `cache_idx >= 0；cutlass.const_expr(use_smem_v)`。tile 配置 `v_tile_base` 取 `i_v * tile_v`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L2386)

<a id="rule-81a6ca54d905c"></a> `gdn_verify_kernel_mtp_inline`。分支 `cache_idx >= 0；cutlass.const_expr(use_smem_v)`。tile 配置 `v_tile_start` 取 `i_v * tile_v`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_mtp.py#L1739)

<a id="rule-e219cb313c888"></a> `gdn_wide_vec_kernel`。warp 配置 `lane_in_warp` 取 `tidx % 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L897)

<a id="rule-0d0ad42835495"></a> `gdn_wide_vec_kernel`。分支 `cache_idx >= 0；i_t_pre < T；cutlass.const_expr(use_qk_l2norm)；cutlass.const_expr(do_q_pass)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1147)

<a id="rule-acadad090f087"></a> `gdn_wide_vec_kernel_t1`。warp 配置 `lane_in_warp` 取 `tidx % 32`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L1968)

<a id="rule-1ae1686c9de0f"></a> `gdn_wide_vec_kernel_t1`。分支 `cache_idx >= 0；i_t_pre < T；cutlass.const_expr(use_qk_l2norm)`。缩放项 `inv_norm_q_scaled` 取 `cute.rsqrt(sum_q + 1e-06, fastmath=True) * scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/gdn_decode_bf16_state.py#L2108)

<a id="rule-2399e14c683a5"></a> `gelu_and_mul`。几何形状 `out_shape` 取 `x.shape[:-1] + (x.shape[-1] // 2,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/gemma3_flashinfer_jax.py#L398)

<a id="rule-e2c9d1bd5804a"></a> `gemm_mxfp8_mxfp4_nt_groupwise_ref`。几何形状 `A_f32_scale_reshape` 取 `A_f32_reshape * rearrange(torch.exp2(As.to(torch.float32) - ue8m0_bias), 'm k -> m k 1')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L147)

<a id="rule-e3a9ac01843b8"></a> `gemm_mxfp8_mxfp4_nt_groupwise_ref`。几何形状 `B_f32_scale_reshape` 取 `B_f32_reshape * rearrange(torch.exp2(Bs.to(torch.float32) - ue8m0_bias), 'n k -> n k 1')`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/gemm/test_groupwise_scaled_gemm_mxfp4.py#L152)

<a id="rule-29f5b1754f912"></a> `gen_all_modules`。分支 `add_misc`。数据类型 `_ssu_cu_seqlens_dtypes` 取 `[torch.int32, torch.int64]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L675)

<a id="rule-02c082d7ff911"></a> `gen_all_modules`。分支 `add_misc`。数据类型 `_ssu_num_accepted_dtypes` 取 `[torch.int32, torch.int64]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/aot.py#L676)

<a id="rule-f3433100b68e1"></a> `gen_batch_decode_mla_module`。分支 `cuda_arch_major >= 9`。tile 配置 `qo_tile_len` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L244)

<a id="rule-e97d3793d50bd"></a> `gen_batch_decode_mla_module`。分支 `非（cuda_arch_major >= 9）`。tile 配置 `qo_tile_len` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L246)

<a id="rule-098c6ab4e0121"></a> `gen_batch_pod_module`。数据类型 `additional_scalar_dtypes` 取 `['float', 'float', 'float', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L686)

<a id="rule-28f1a38b4f861"></a> `gen_batch_pod_module`。数据类型 `additional_tensor_dtypes` 取 `['uint8_t', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L679)

<a id="rule-41975e51ba99d"></a> `gen_batch_prefill_module`。分支 `backend == 'fa2'`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double', 'double', 'int64_t']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1030)

<a id="rule-19f3fbea2125f"></a> `gen_batch_prefill_module`。分支 `backend == 'fa2'`。数据类型 `additional_tensor_dtypes` 取 `['uint8_t', 'int32_t', 'float', 'uint32_t', 'uint16_t', 'uint16_t', 'uint8_t', 'uint8_t']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1013)

<a id="rule-3f6a77f5f27d0"></a> `gen_batch_prefill_module`。分支 `非（backend == 'fa2'）；not fp8_enabled`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double', 'int64_t']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1048)

<a id="rule-da88acabc22a4"></a> `gen_batch_prefill_module`。分支 `非（backend == 'fa2'）；not fp8_enabled`。数据类型 `additional_tensor_dtypes` 取 `['uint32_t', 'uint16_t', 'uint16_t', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1041)

<a id="rule-36e3c4ee26cd4"></a> `gen_batch_prefill_module`。分支 `非（backend == 'fa2'）；非（not fp8_enabled）`。数据类型 `additional_scalar_dtypes` 取 `['double', 'double', 'double', 'double']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1064)

<a id="rule-f3ab8429223f0"></a> `gen_batch_prefill_module`。分支 `非（backend == 'fa2'）；非（not fp8_enabled）`。数据类型 `additional_tensor_dtypes` 取 `['float', 'float', 'float']`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/modules.py#L1057)

<a id="rule-5055d3b106367"></a> `gen_checkpointing_ssu_module`。缩放项 `state_scale_type` 取 `_dtype_map[state_scale_dtype] if state_scale_dtype is not None else 'void'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/mamba/checkpointing_ssu.py#L149)

<a id="rule-0034ad327170a"></a> `gen_default_b2b_mma.gen_fragment_iterator`。MMA 组织 `curr_MmaCore` 取 `'MmaCore' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L128)

<a id="rule-fadf6264fcc26"></a> `gen_default_b2b_mma.gen_fragment_iterator`。MMA 组织 `curr_MmaCore` 取 `'MmaCore' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L128)

<a id="rule-e9f4d3f939e4d"></a> `gen_default_b2b_mma.gen_fragment_iterator`。MMA 组织 `prev_MmaCore` 取 `'MmaCore' + str(i - 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L129)

<a id="rule-a126758a5d99c"></a> `gen_default_b2b_mma.gen_fragment_iterator`。MMA 组织 `prev_MmaCore` 取 `'MmaCore' + str(i - 1)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L129)

<a id="rule-ef235cbb4839a"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Curr_shape_kK` 取 `curr_MmaCore + '::Shape::kK'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L132)

<a id="rule-188b9c22f3283"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Curr_shape_kK` 取 `curr_MmaCore + '::Shape::kK'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L132)

<a id="rule-4e85079be81ef"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Matrix_shape_curr` 取 `'cutlass::MatrixShape<' + curr_MmaCore + '::WarpShape::kM, ' + curr_MmaCore + '::InstructionShape::kK>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L130)

<a id="rule-0ce37eddb5288"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Matrix_shape_curr` 取 `'cutlass::MatrixShape<' + curr_MmaCore + '::WarpShape::kM, ' + curr_MmaCore + '::InstructionShape::kK>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L130)

<a id="rule-fc79e983d7b6d"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Matrix_shape_prev` 取 `'cutlass::MatrixShape<' + prev_MmaCore + '::WarpShape::kM, ' + prev_MmaCore + '::WarpShape::kN>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L131)

<a id="rule-5749cdf0d3465"></a> `gen_default_b2b_mma.gen_fragment_iterator`。几何形状 `Matrix_shape_prev` 取 `'cutlass::MatrixShape<' + prev_MmaCore + '::WarpShape::kM, ' + prev_MmaCore + '::WarpShape::kN>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L131)

<a id="rule-23b43cb8231e4"></a> `gen_default_b2b_mma.gen_threadblockmma`。MMA 组织 `MmaPolicy` 取 `'typename MmaCore' + str(i) + '::MmaPolicy'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L172)

<a id="rule-678a72fc72662"></a> `gen_default_b2b_mma.gen_threadblockmma`。MMA 组织 `MmaPolicy` 取 `'typename MmaCore' + str(i) + '::MmaPolicy'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L172)

<a id="rule-42480662a9d08"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_iteratorA` 取 `'FragmentIteratorA' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L155)

<a id="rule-a0a93d97a59ef"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_iteratorA` 取 `'FragmentIteratorA' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L155)

<a id="rule-64300b1d6d5a2"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_iteratorB` 取 `'IteratorB' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L156)

<a id="rule-49161ec4192f8"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_iteratorB` 取 `'IteratorB' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L156)

<a id="rule-a43d228fd7156"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_shape` 取 `'typename MmaCore' + str(i) + '::Shape'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L154)

<a id="rule-078cc079dc0cf"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_shape` 取 `'typename MmaCore' + str(i) + '::Shape'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L154)

<a id="rule-b20e6147f776d"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_smemIteratorB` 取 `'typename MmaCore' + str(i) + '::SmemIteratorB'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L157)

<a id="rule-be6026dcbef2e"></a> `gen_default_b2b_mma.gen_threadblockmma`。流水模式 `MmaPipelined_param_Mma_smemIteratorB` 取 `'typename MmaCore' + str(i) + '::SmemIteratorB'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L157)

<a id="rule-041aa16369fa3"></a> `gen_default_b2b_mma.gen_using_Iterator`。MMA 组织 `MmaCore` 取 `'MmaCore' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L113)

<a id="rule-14cda647fdea5"></a> `gen_default_b2b_mma.gen_using_Iterator`。MMA 组织 `MmaCore` 取 `'MmaCore' + str(i)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L113)

<a id="rule-54420fe4ff8bc"></a> `gen_default_b2b_mma.gen_using_Iterator`。几何形状 `matrix_shape` 取 `'cutlass::MatrixShape<' + MmaCore + '::Shape::kK, ' + MmaCore + '::Shape::kN>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L114)

<a id="rule-5269e527c73e9"></a> `gen_default_b2b_mma.gen_using_Iterator`。几何形状 `matrix_shape` 取 `'cutlass::MatrixShape<' + MmaCore + '::Shape::kK, ' + MmaCore + '::Shape::kN>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L114)

<a id="rule-517c66dff981d"></a> `gen_default_b2b_mma.gen_using_Iterator`。几何形状 `matrix_shape` 取 `'cutlass::MatrixShape<' + MmaCore + '::Shape::kM, ' + MmaCore + '::Shape::kK>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L105)

<a id="rule-6834031de946d"></a> `gen_default_b2b_mma.gen_using_Iterator`。几何形状 `matrix_shape` 取 `'cutlass::MatrixShape<' + MmaCore + '::Shape::kM, ' + MmaCore + '::Shape::kK>'`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_threadblock.py#L105)

<a id="rule-149b783dfac39"></a> `gen_device.set_arch`。分支 `mma_tp is 'hmma1688'`。几何形状 `self.mma_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L86)

<a id="rule-aaad4c4f571d7"></a> `gen_device.set_arch`。分支 `mma_tp is 'hmma1688'`。几何形状 `self.mma_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L86)

<a id="rule-94a85d01bd1b8"></a> `gen_device.set_arch`。分支 `mma_tp is 'hmma1688'`。几何形状 `self.mma_shape` 取 `[16, 8, 8]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L86)

<a id="rule-b53f7fd75348d"></a> `gen_device.set_arch`。分支 `非（mma_tp is 'hmma1688'）；mma_tp is 'imma8816'`。几何形状 `self.mma_shape` 取 `[8, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L90)

<a id="rule-3908e08fe5b2a"></a> `gen_device.set_arch`。分支 `非（mma_tp is 'hmma1688'）；mma_tp is 'imma8816'`。几何形状 `self.mma_shape` 取 `[8, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L90)

<a id="rule-db0705c252a85"></a> `gen_device.set_arch`。分支 `非（mma_tp is 'hmma1688'）；mma_tp is 'imma8816'`。几何形状 `self.mma_shape` 取 `[8, 8, 16]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L90)

<a id="rule-7c0e68fe5f473"></a> `gen_device.update_b2b_args`。tile 配置 `Max_Ntile` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L157)

<a id="rule-35bd91734506e"></a> `gen_device.update_b2b_args`。tile 配置 `Max_Ntile` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L157)

<a id="rule-37a0cd3ff8a9f"></a> `gen_device.update_b2b_args`。tile 配置 `Max_Ntile` 取 `0`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L157)

<a id="rule-6c3da65bd6a50"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[0]` 取 `4 * warp_M_tile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L209)

<a id="rule-44db3340059c4"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[0]` 取 `4 * warp_M_tile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L209)

<a id="rule-dfd62e2c6c828"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[0]` 取 `4 * warp_M_tile`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L209)

<a id="rule-5dbcb57e1f8b0"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[2]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L186)

<a id="rule-c4a1c062bc9d8"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[2]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L186)

<a id="rule-7d6f04d3eb72c"></a> `gen_device.update_b2b_args`。tile 配置 `tile_mnk[2]` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L186)

<a id="rule-1a28666c72595"></a> `gen_device.update_b2b_args`。warp 配置 `warp_M_tile` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L154)

<a id="rule-0ca8f9b7bd628"></a> `gen_device.update_b2b_args`。warp 配置 `warp_M_tile` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L154)

<a id="rule-cde619e2cb636"></a> `gen_device.update_b2b_args`。warp 配置 `warp_M_tile` 取 `32`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L154)

<a id="rule-62484dd086234"></a> `gen_device.update_b2b_args`。几何形状 `WarpShape_str` 取 `'WarpShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L244)

<a id="rule-bac034b526cb0"></a> `gen_device.update_b2b_args`。几何形状 `WarpShape_str` 取 `'WarpShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L244)

<a id="rule-0d79b3f7f33ca"></a> `gen_device.update_b2b_args`。几何形状 `WarpShape_str` 取 `'WarpShape' + cnt_str`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/gen_device.py#L244)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
