# PORTABLE · 内核配置如何取值（13）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-8528aae12353d"></a> `_run_varlen_global_mask_test`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L539)

<a id="rule-b81e8796fde22"></a> `_run_varlen_mask_test`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(head_dim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod_varlen.py#L348)

<a id="rule-f4d296a7c5c67"></a> `_select_bf16_fp4_tile_shape`。tile 配置 `tile_k` 取 `128 if k % 128 == 0 else 64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_bf16_fp4_cute_dsl.py#L72)

<a id="rule-b5aeb9fb0c3d7"></a> `_setup_block_sparse_deterministic_validation_case`。tile 配置 `tile_m` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2229)

<a id="rule-cb4fc6fa4e1df"></a> `_setup_block_sparse_deterministic_validation_case`。tile 配置 `tile_n` 取 `128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L2230)

<a id="rule-1bb2991c0b14a"></a> `_sm100_dense_tma_cta_v_map`。步幅 `leading_panel_stride` 取 `rows * cute.E(0) if rest_l > 1 else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L169)

<a id="rule-57454e1b8aebf"></a> `_sm100_dense_tma_cta_v_map_from_shape`。步幅 `leading_panel_stride` 取 `rows * cute.E(0) if rest_rows > 1 else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L198)

<a id="rule-58089948a5232"></a> `_sm100_dense_tma_flat_cta_v_map`。步幅 `leading_panel_stride` 取 `rows * cute.E(0) if rest_rows > 1 else 0`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tma.py#L223)

<a id="rule-7f171fe9b52f4"></a> `_sm100_smem_tile_shape`。坐标布局 `layout` 取 `cute.select(smem_layout, mode=[0, 1, 2]) if cute.rank(smem_layout) == 4 else smem_layout`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/smem.py#L113)

<a id="rule-b5467faafef5e"></a> `_tail_store_pred`。几何形状 `pred_shape` 取 `(coords.shape[0][1], *coords.shape[1:])`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/transform/hadamard.py#L509)

<a id="rule-3a860eb2693aa"></a> `_tile_size_bwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；head_dim <= 128`。块配置 `m_block_size` 取 `64 if is_causal_or_local else 80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L200)

<a id="rule-ff668c08314f8"></a> `_tile_size_bwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；head_dim <= 128`。块配置 `m_block_size` 取 `64 if is_causal_or_local else 80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L198)

<a id="rule-a8e416adc52b0"></a> `_tile_size_bwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；head_dim <= 128；sparse_block_size_q is not None and sparse_block_size_q % m_block_size != 0`。块配置 `m_block_size` 取 `64`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L202)

<a id="rule-ae44dc4b906cb"></a> `_tile_size_fwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；非（head_dim <= 128）；head_dim <= 192`。tile 配置 `tile_n` 取 `96 if is_local else 128 if head_dim_v <= 128 else 112`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L151)

<a id="rule-edfb5847c65ab"></a> `_tile_size_fwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；非（head_dim <= 128）；head_dim <= 192`。tile 配置 `tile_n` 取 `96 if is_local else 128 if head_dim_v <= 128 else 112`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L148)

<a id="rule-60d64e5594e44"></a> `_tile_size_fwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；非（head_dim <= 128）；非（head_dim <= 192）`。tile 配置 `tile_n` 取 `64 if is_local else 80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/interface.py#L154)

<a id="rule-537a0ca669810"></a> `_tile_size_fwd_sm90`。分支 `非（head_dim <= 64）；非（head_dim <= 96）；非（head_dim <= 128）；非（head_dim <= 192）`。tile 配置 `tile_n` 取 `64 if is_local else 80`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/interface.py#L151)

<a id="rule-ecffa8b84779f"></a> `_topk_bwd`。数据类型 `val_dtype` 取 `torch2cute_dtype_map[values.dtype] if values is not None else None`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/topk.py#L489)

<a id="rule-1bd1e7d982ae3"></a> `_validate_qkv_common`。分支 `cu_seqlens_k is None`。几何形状 `expected_k_shape` 取 `(batch_size, seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L434)

<a id="rule-1aa7b2eba1b61"></a> `_validate_qkv_common`。分支 `cu_seqlens_k is None`。几何形状 `expected_v_shape` 取 `(batch_size, seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L435)

<a id="rule-915a515fc71d0"></a> `_validate_qkv_common`。分支 `非（cu_seqlens_k is None）`。几何形状 `expected_k_shape` 取 `(seqlen_k, num_head_kv, head_dim)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L440)

<a id="rule-b48dc0defc9fb"></a> `_validate_qkv_common`。分支 `非（cu_seqlens_k is None）`。几何形状 `expected_v_shape` 取 `(seqlen_k, num_head_kv, head_dim_v)`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/_utils.py#L441)

<a id="rule-214a65b2a3ab6"></a> `add_rmsnorm_fp4quant`。块配置 `num_sf_blocks_per_row` 取 `hidden_size // block_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1200)

<a id="rule-26ebf158d3a8f"></a> `add_rmsnorm_fp4quant`。缩放项 `actual_scale_format` 取 `scale_format if scale_format else 'ue8m0' if block_size == 32 else 'e4m3'`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1190)

<a id="rule-2b047c77fc256"></a> `add_rmsnorm_fp4quant`。缩放项 `scale_dtype` 取 `torch.uint8 if actual_scale_format == 'ue8m0' else torch.float8_e4m3fn`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1199)

<a id="rule-d79c014a6cf02"></a> `add_rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout or output_both_sf_layouts`。tile 配置 `num_k_tiles` 取 `(num_sf_blocks_per_row + 3) // 4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1222)

<a id="rule-747c33d0808d4"></a> `add_rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout or output_both_sf_layouts`。tile 配置 `num_m_tiles` 取 `(batch_size + 127) // 128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1221)

<a id="rule-69b6089d0128c"></a> `add_rmsnorm_fp4quant`。分支 `block_scale is None；is_sf_swizzled_layout or output_both_sf_layouts`。步幅 `k_tile_stride` 取 `512`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1223)

<a id="rule-4f9b11c2dcc63"></a> `add_rmsnorm_fp4quant`。分支 `is_3d`。缩放项 `block_scale_2d` 取 `block_scale.view(B * S, -1) if not (is_sf_swizzled_layout or output_both_sf_layouts) else block_scale`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/add_rmsnorm_fp4quant.py#L1262)

<a id="rule-ae7d724b8b2da"></a> `alias_acc_as_tmem`。步幅 `stage_stride` 取 `0 if stage == 1 else acc_cols * elems_per_col`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/spec/tmem.py#L234)

<a id="rule-5bca9c78a77a8"></a> `attention_pytorch`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/benchmark_flash_attention_fp8.py#L60)

<a id="rule-e4028535eba7a"></a> `attention_ref`。几何形状 `q_shape` 取 `q.shape if q is not None else qv.shape`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L358)

<a id="rule-1d3eb982ad442"></a> `attention_ref`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d if qv is None else d + dv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/testing.py#L366)

<a id="rule-a70386b838d5d"></a> `attention_ref`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(d if qv is None or q is None else d + dv)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/testing.py#L375)

<a id="rule-701996164ff79"></a> `attention_ref`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(q.shape[-1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/bench_utils.py#L53)

<a id="rule-a838585190c50"></a> `attention_ref`。缩放项 `softmax_scale` 取 `1.0 / math.sqrt(q.shape[-1])`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/bench_utils.py#L100)

<a id="rule-fb2b1eb6ff382"></a> `benchmark_cute_block_sparsity`。块配置 `num_m_blocks` 取 `(config.seqlen_q + config.tile_m - 1) // config.tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_block_sparsity.py#L102)

<a id="rule-5879424c3e304"></a> `benchmark_cute_block_sparsity`。块配置 `num_m_blocks` 取 `(config.seqlen_q + config.tile_m - 1) // config.tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/benchmark_block_sparsity.py#L102)

<a id="rule-01f89a7c4abad"></a> `benchmark_cute_block_sparsity`。块配置 `num_n_blocks` 取 `(config.seqlen_k + config.tile_n - 1) // config.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/benchmark_block_sparsity.py#L103)

<a id="rule-1fedb23250caa"></a> `benchmark_cute_block_sparsity`。块配置 `num_n_blocks` 取 `(config.seqlen_k + config.tile_n - 1) // config.tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/benchmark_block_sparsity.py#L103)

<a id="rule-314288aab9248"></a> `block_reduce`。warp 配置 `(lane_idx, warp_idx)` 取 `(cute.arch.lane_idx(), cute.arch.warp_idx())`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L58)

<a id="rule-39e6d1f97319f"></a> `blockscaled_contiguous_gather_grouped_gemm_act_fusion_nvfp4`。分支 `generate_sfc and out_scale is None`。缩放项 `scale_intermediate_size` 取 `intermediate_size // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/cute_dsl/blockscaled_contiguous_gather_grouped_gemm_act_fusion.py#L489)

<a id="rule-0a71a3b7259e3"></a> `build_fmha_launch_params`。cluster 配置 `cluster_shape_mnk` 取 `(*config.cluster_shape_mn, 1)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L86)

<a id="rule-9419137a7bf37"></a> `build_fmha_launch_params`。流水级数 `mma_corr_stages` 取 `mainloop.mma_corr_stage if not mainloop.has_logits_transform else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L175)

<a id="rule-54215ff1dd262"></a> `build_fmha_launch_params`。流水级数 `s0_corr_stages` 取 `mainloop.softmax_corr_stage if not mainloop.has_logits_transform else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L172)

<a id="rule-94fbdd6bf60bc"></a> `build_fmha_launch_params`。流水级数 `s0_epi_stages` 取 `mainloop.epi_stage if mainloop.has_logits_transform else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/attention/collective_builder.py#L178)

<a id="rule-0a6d71f5bc277"></a> `canonical_warp_group_idx`。参与组或分组 `warp_group_idx` 取 `cute.arch.thread_idx()[0] // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/utils.py#L421)

<a id="rule-94363e57fe5bd"></a> `canonical_warp_group_idx`。参与组或分组 `warp_group_idx` 取 `cute.arch.thread_idx()[0] // 128`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/utils.py#L502)

<a id="rule-91105f8437c5b"></a> `canonical_warp_group_idx`。参与组或分组 `warp_group_idx` 取 `cute.arch.thread_idx()[0] // 128`。 [原条件](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cute/utils/__init__.py#L395)

<a id="rule-29ab1b870bfa7"></a> `cluster_reduce`。warp 配置 `(lane_idx, warp_idx)` 取 `(cute.arch.lane_idx(), cute.arch.warp_idx())`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L82)

<a id="rule-c6f21c8c9be5d"></a> `cluster_reduce`。分支 `warp_idx == 0`。warp 数 `num_warps` 取 `rows_per_block * warps_per_row`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/cute_dsl/fp4_common.py#L1227)

<a id="rule-78e828dd94113"></a> `cluster_reduce`。分支 `warp_idx == 0`。warp 数 `num_warps` 取 `rows_per_block * warps_per_row`。 [原条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/quack/reduce.py#L87)

<a id="rule-35ff4278ffa9e"></a> `coalesce`。几何形状 `result_shape` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L143)

<a id="rule-0a9365a833c8f"></a> `coalesce`。几何形状 `result_shape` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L143)

<a id="rule-1d70770ea1ffc"></a> `coalesce`。几何形状 `result_shape` 取 `[1]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L143)

<a id="rule-adb024fb9b6d8"></a> `coalesce`。步幅 `result_stride` 取 `[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L144)

<a id="rule-55216a9ba57d5"></a> `coalesce`。步幅 `result_stride` 取 `[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L144)

<a id="rule-6261603f924d0"></a> `coalesce`。步幅 `result_stride` 取 `[0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L144)

<a id="rule-27bee5d427963"></a> `coalesce`。分支 `非（shape == 1）；非（result_shape[-1] == 1）；result_shape[-1] * result_stride[-1] == stride`。几何形状 `result_shape[-1]` 取 `result_shape[-1] * shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L155)

<a id="rule-15dbce3033909"></a> `coalesce`。分支 `非（shape == 1）；非（result_shape[-1] == 1）；result_shape[-1] * result_stride[-1] == stride`。几何形状 `result_shape[-1]` 取 `result_shape[-1] * shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L155)

<a id="rule-93153279fc8a4"></a> `coalesce`。分支 `非（shape == 1）；非（result_shape[-1] == 1）；result_shape[-1] * result_stride[-1] == stride`。几何形状 `result_shape[-1]` 取 `result_shape[-1] * shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L155)

<a id="rule-d3da97504f8bb"></a> `complement`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L236)

<a id="rule-7e6fffbb83567"></a> `complement`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L227)

<a id="rule-c1e5f6da949dd"></a> `complement`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L236)

<a id="rule-46b4c4ff80be7"></a> `complement`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L237)

<a id="rule-f20681960f40d"></a> `complement`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L228)

<a id="rule-6d05d6209f741"></a> `complement`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L237)

<a id="rule-19746eaf6e7ab"></a> `composition`。分支 `非（layoutB.stride == 0）`。几何形状 `rest_shape` 取 `rest_shape // new_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L218)

<a id="rule-22fc598c86408"></a> `composition`。分支 `非（layoutB.stride == 0）`。几何形状 `rest_shape` 取 `rest_shape // new_shape`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L218)

<a id="rule-d479879fd1b61"></a> `composition`。分支 `非（layoutB.stride == 0）`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L205)

<a id="rule-5caa6957b4f34"></a> `composition`。分支 `非（layoutB.stride == 0）`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L205)

<a id="rule-ca6cdc22fb2bd"></a> `composition`。分支 `非（layoutB.stride == 0）`。几何形状 `result_shape` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L205)

<a id="rule-9b5b88536755f"></a> `composition`。分支 `非（layoutB.stride == 0）`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/pycute/layout.py#L206)

<a id="rule-c564d60d1f2a2"></a> `composition`。分支 `非（layoutB.stride == 0）`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/pycute/layout.py#L206)

<a id="rule-f162ce66ee59f"></a> `composition`。分支 `非（layoutB.stride == 0）`。步幅 `result_stride` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/pycute/layout.py#L206)

<a id="rule-1bbd075a17138"></a> `compute_block_sparsity`。块配置 `full_block_cnt` 取 `torch.zeros((batch_size, num_heads, num_m_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L321)

<a id="rule-b0ee2445211e3"></a> `compute_block_sparsity`。块配置 `full_block_idx` 取 `torch.zeros((batch_size, num_heads, num_m_blocks, num_n_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L326)

<a id="rule-20fc87af2b42e"></a> `compute_block_sparsity`。块配置 `num_m_blocks` 取 `(seqlen_q + tile_m - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L312)

<a id="rule-b600d367e02c4"></a> `compute_block_sparsity`。块配置 `num_m_blocks` 取 `(seqlen_q + tile_m - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L385)

<a id="rule-bd3aff80c3761"></a> `compute_block_sparsity`。块配置 `num_n_blocks` 取 `(seqlen_k + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/flash_attn/cute/compute_block_sparsity.py#L313)

<a id="rule-2ea65c1f45f56"></a> `compute_block_sparsity`。块配置 `num_n_blocks` 取 `(seqlen_k + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L386)

<a id="rule-0be9e92e2c5bc"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None`。块配置 `full_block_cnt` 取 `torch.zeros((num_heads, total_m_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L418)

<a id="rule-7cf83c6a2dfc8"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None`。块配置 `full_block_idx` 取 `torch.zeros((num_heads, total_n_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L423)

<a id="rule-660bc35a2ab9e"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None；cu_block_idx_offsets is None and (cu_seqlens_k is not None or seqused_k is not None)`。batch 维 `num_m_blocks_batch` 取 `(batch_seqlen_q + tile_m - 1) // tile_m`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L402)

<a id="rule-8db5798cb81af"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None；cu_block_idx_offsets is None and (cu_seqlens_k is not None or seqused_k is not None)`。batch 维 `num_n_blocks_batch` 取 `(batch_seqlen_k + tile_n - 1) // tile_n`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L403)

<a id="rule-f29f4513d2ec9"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None；cu_block_idx_offsets is None and (cu_seqlens_k is not None or seqused_k is not None)`。块配置 `cu_block_idx_offsets_list` 取 `[0]`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L393)

<a id="rule-104a8a4b63674"></a> `compute_block_sparsity`。分支 `cu_seqlens_q is not None；非（cu_block_idx_offsets is not None）`。块配置 `total_n_blocks` 取 `total_m_blocks * num_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L414)

<a id="rule-35f1c7c006e9a"></a> `compute_block_sparsity`。分支 `非（cu_seqlens_q is not None）`。块配置 `full_block_cnt` 取 `torch.zeros((batch_size, num_heads, num_m_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L438)

<a id="rule-ef96b088b6157"></a> `compute_block_sparsity`。分支 `非（cu_seqlens_q is not None）`。块配置 `full_block_idx` 取 `torch.zeros((batch_size, num_heads, num_m_blocks, num_n_blocks), device=device, dtype=torch.int32) if compute_full_blocks else None`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L443)

<a id="rule-f80dcd1f84637"></a> `compute_block_sparsity`。分支 `非（cu_seqlens_q is not None）`。块配置 `total_m_blocks` 取 `batch_size * num_m_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L429)

<a id="rule-b3181fcaffe66"></a> `compute_block_sparsity`。分支 `非（cu_seqlens_q is not None）`。块配置 `total_n_blocks` 取 `batch_size * num_m_blocks * num_n_blocks`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/compute_block_sparsity.py#L430)

<a id="rule-2c4d68c15b86d"></a> `compute_reference_flex_attn`。块配置 `block_mask_kwargs` 取 `{}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L94)

<a id="rule-8a1a1657ec0eb"></a> `compute_reference_flex_attn`。块配置 `block_mask_kwargs` 取 `{}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L116)

<a id="rule-a305b5a956c50"></a> `compute_reference_flex_attn`。缩放项 `scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/tests/cute/test_mask_mod.py#L87)

<a id="rule-9f14500e2660a"></a> `compute_reference_flex_attn`。缩放项 `scale` 取 `1.0 / math.sqrt(headdim)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/tests/cute/test_mask_mod.py#L109)

<a id="rule-c93b85f2f9a95"></a> `compute_sf_index_swizzled_128x4_gpu`。步幅 `rowGroupStride` 取 `kRowGroup1Size * padded_cols`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L555)

<a id="rule-1dd71dcfb2fd8"></a> `compute_sf_index_swizzled_8x4_gpu`。tile 配置 `kTileIdx` 取 `col_idx // kKTileSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L585)

<a id="rule-b145d4bbf5617"></a> `compute_sf_index_swizzled_8x4_gpu`。tile 配置 `mTileIdx` 取 `row_idx // kMTileSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L586)

<a id="rule-90a47496ad8ec"></a> `compute_sf_index_swizzled_8x4_gpu`。tile 配置 `numKTiles` 取 `(padded_cols + kKTileSize - Int32(1)) // kKTileSize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/quantization_cute_dsl_utils.py#L588)

<a id="rule-7f76845787603"></a> `compute_sm100_fmha_grid_clc`。几何形状 `problem_shape_mbh` 取 `(cute.ceil_div(cute.size(o_shape[0]), cta_tiler[0]), cute.size(o_shape[2][0]), cute.size(o_shape[2][1]))`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/flash_attn/cute/tile_scheduler.py#L1631)

[返回PORTABLE 专题](layout-and-pipelines.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-dispatch-guide.md#category-ad8ee0625)
