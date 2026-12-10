# PORTABLE · 内核配置如何取值（111）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-3c10c35d8ff02"></a> `generate_kernel_spec`。分支 `warp_specialization；非（dtype in ['fp16', 'bf16']）；dtype == 'e4m3'；head_size <= 64`。缓冲区 `spec['kv_tile_buffers']` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L269)

<a id="rule-d434bf3ef861f"></a> `generate_kernel_spec`。分支 `warp_specialization；非（dtype in ['fp16', 'bf16']）；dtype == 'e4m3'；非（head_size <= 128）；effective_output_dtype in ['e4m3', 'e4m3_fp32']`。缓冲区 `spec['kv_tile_buffers']` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L287)

<a id="rule-f37fe4e7d331c"></a> `generate_kernel_spec`。分支 `非（warp_specialization）；sm == 120`。MMA 组织 `spec['sm_mma']` 取 `80`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L293)

<a id="rule-b50b160f26ea5"></a> `generate_kernel_spec`。分支 `非（warp_specialization）；sm == 120；dtype in ['fp16', 'bf16']`。tile 配置 `spec['tiled']` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L311)

<a id="rule-66fab36989379"></a> `generate_m_grouped_contiguous`。坐标布局 `grouped_layout` 取 `torch.empty(num_groups, device='cuda', dtype=torch.int32) if use_psum_layout else torch.empty(m, device='cuda', dtype=torch.int32)`。 [原条件](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/tests/generators.py#L338)

<a id="rule-85a0829f441db"></a> `generate_sm100_from_heuristics_configs`。tile 配置 `tile_multiplier` 取 `(config['cluster_m'] // (2 if is_2sm else 1), config['cluster_n'], config['cluster_k'])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L244)

<a id="rule-5d50bcfe49888"></a> `generate_sm100_from_heuristics_configs`。tile 配置 `tile_multiplier` 取 `(config['cluster_m'] // (2 if is_2sm else 1), config['cluster_n'], config['cluster_k'])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L244)

<a id="rule-e2e76142875d3"></a> `generate_sm100_from_heuristics_configs`。几何形状 `instruction_shape` 取 `[2 * config['cta_tile_m'] if is_2sm else config['cta_tile_m'], config['cta_tile_n'], config['cta_tile_k'] // 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L225)

<a id="rule-76f3ec2389f93"></a> `generate_sm100_from_heuristics_configs`。几何形状 `instruction_shape` 取 `[2 * config['cta_tile_m'] if is_2sm else config['cta_tile_m'], config['cta_tile_n'], config['cta_tile_k'] // 4]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L225)

<a id="rule-058275bec062e"></a> `generate_sm100_grouped_gemm_operations`。几何形状 `cga_shapes` 取 `[(1, 1, 1), (2, 1, 1)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L886)

<a id="rule-ca5c09a67262e"></a> `generate_sm100_grouped_gemm_operations`。几何形状 `cta_shapes_m` 取 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L867)

<a id="rule-7316bc0ba2f70"></a> `generate_sm100_grouped_gemm_operations`。几何形状 `cta_shapes_n` 取 `[8, 16, 32, 64, 128, 192, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L868)

<a id="rule-ffbf68a5bbccd"></a> `generate_sm100_grouped_gemm_operations`。几何形状 `warp_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L871)

<a id="rule-a49fa059715b3"></a> `generate_sm100_grouped_gemm_operations`。数据类型 `supported_dtypes` 取 `[DataType.f16, DataType.bf16, DataType.f32, DataType.e4m3, e2m1, (DataType.e4m3, e2m1)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L857)

<a id="rule-2e633e5d467c8"></a> `generate_sm100_grouped_gemm_operations`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L872)

<a id="rule-69244480d1fa4"></a> `generate_sm120_grouped_gemm_operations`。几何形状 `cga_shapes` 取 `[[1, 1, 1]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L781)

<a id="rule-e44505e7103a5"></a> `generate_sm120_grouped_gemm_operations`。几何形状 `cta_shapes_mnk` 取 `[[128, 32, 128], [128, 32, 256], [128, 64, 128], [128, 64, 256], [128, 128, 128], [128, 128, 256], [256, 128, 128], [128, 256, 128]]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L762)

<a id="rule-950f19ba6c0d2"></a> `generate_sm120_grouped_gemm_operations`。几何形状 `warp_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L773)

<a id="rule-03c68fa6c0f9f"></a> `generate_sm120_grouped_gemm_operations`。数据类型 `supported_dtypes` 取 `[e2m1, (DataType.e4m3, e2m1)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L759)

<a id="rule-cccd5bf85622b"></a> `generate_sm120_grouped_gemm_operations`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L774)

<a id="rule-39745928a1a98"></a> `generate_sm80_fused_grouped_gemm_operations`。几何形状 `cta_shapes_mnk` 取 `[(16, 128, 64), (16, 256, 64), (32, 128, 64), (64, 128, 64), (128, 128, 64)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L994)

<a id="rule-45582a35e88e9"></a> `generate_sm80_fused_grouped_gemm_operations`。数据类型 `supported_dtypes` 取 `[DataType.f16, DataType.bf16]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L989)

<a id="rule-90ec41d5513df"></a> `generate_sm80_fused_grouped_gemm_operations`。流水级数 `stages` 取 `[2, 3, 4]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L1002)

<a id="rule-180b84c4a1d25"></a> `generate_sm90_from_heuristics_configs`。几何形状 `dummy_instr_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L298)

<a id="rule-3d4dad554bec4"></a> `generate_sm90_from_heuristics_configs`。几何形状 `dummy_instr_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L298)

<a id="rule-9fe844ee5910c"></a> `generate_sm90_from_heuristics_configs`。坐标布局 `layout` 取 `([config['layout_a'], config['alignment_a']], [config['layout_b'], config['alignment_b']], [LayoutType.ColumnMajor, 1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L294)

<a id="rule-12c6615a0bb97"></a> `generate_sm90_from_heuristics_configs`。坐标布局 `layout` 取 `([config['layout_a'], config['alignment_a']], [config['layout_b'], config['alignment_b']], [LayoutType.ColumnMajor, 1])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L294)

<a id="rule-bd0e01aa467c4"></a> `generate_sm90_from_heuristics_configs`。计数 `dummy_warp_count` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/heuristics.py#L311)

<a id="rule-15413241794f9"></a> `generate_sm90_from_heuristics_configs`。计数 `dummy_warp_count` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/heuristics.py#L311)

<a id="rule-38b1fc4f71f18"></a> `generate_sm90_grouped_gemm_operations`。tile 配置 `M_TILES` 取 `[128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L573)

<a id="rule-3094e7c061ad1"></a> `generate_sm90_grouped_gemm_operations`。tile 配置 `N_TILES` 取 `[16, 32, 64, 128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L574)

<a id="rule-0582361345cb3"></a> `generate_sm90_grouped_gemm_operations`。几何形状 `cta_shape_k` 取 `max_k_bits // GetDataTypeBits(dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L610)

<a id="rule-e43702070d635"></a> `generate_sm90_grouped_gemm_operations`。几何形状 `cta_shape_mnk` 取 `cta_shape_mn + (cta_shape_k,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L611)

<a id="rule-7b69382efbf8c"></a> `generate_sm90_grouped_gemm_operations`。几何形状 `cta_shapes_mn` 取 `list(product(M_TILES, N_TILES)) + [(256, 128)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L575)

<a id="rule-eedb1556e796c"></a> `generate_sm90_grouped_gemm_operations`。几何形状 `warp_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L577)

<a id="rule-1567f8d861736"></a> `generate_sm90_grouped_gemm_operations`。数据类型 `supported_dtypes` 取 `[DataType.f16, DataType.bf16, DataType.f32, DataType.e4m3]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L570)

<a id="rule-445533a8e7f88"></a> `generate_sm90_grouped_gemm_operations`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L578)

<a id="rule-c6a3df69f3091"></a> `generate_sm90_grouped_gemm_operations`。调度 `mainloop_schedule` 取 `KernelScheduleType.TmaWarpSpecializedCooperative if dtype != DataType.e4m3 else KernelScheduleType.TmaWarpSpecializedCooperativeFP8FastAccum`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L613)

<a id="rule-c8709de5572ac"></a> `generate_sm90_mixed_gemm_operations`。tile 配置 `M_TILES` 取 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L515)

<a id="rule-97788239a6c12"></a> `generate_sm90_mixed_gemm_operations`。tile 配置 `N_TILES` 取 `[16, 32, 64, 128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L516)

<a id="rule-09632a2b74810"></a> `generate_sm90_mixed_gemm_operations`。几何形状 `cta_shape_k` 取 `max_k_bits // GetDataTypeBits(dtype_combo[0])`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L531)

<a id="rule-e92fb3a49e819"></a> `generate_sm90_mixed_gemm_operations`。几何形状 `cta_shape_mnk` 取 `cta_shape_mn + (cta_shape_k,)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L532)

<a id="rule-12d1902a86e73"></a> `generate_sm90_mixed_gemm_operations`。几何形状 `warp_shape` 取 `[4, 1, 1]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L519)

<a id="rule-98016e61c4428"></a> `generate_sm90_mixed_gemm_operations`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L520)

<a id="rule-df2ed0205a676"></a> `generate_sm90_mixed_gemm_operations`。调度 `mainloop_schedule` 取 `KernelScheduleType.TmaWarpSpecializedCooperative if use_coop else KernelScheduleType.TmaWarpSpecializedPingpong`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L535)

<a id="rule-16cc5fef76f74"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `K_TILES` 取 `[128, 256, 512]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L681)

<a id="rule-ea3de8d0143ec"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `K_TILES` 取 `[128, 256]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L686)

<a id="rule-a5a339bdd5396"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `M_TILES` 取 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L679)

<a id="rule-352127737d913"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `M_TILES` 取 `[64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L684)

<a id="rule-73d7b51759068"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `N_TILES` 取 `[16, 32, 64, 128]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L680)

<a id="rule-7d06f9a803aa1"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。tile 配置 `N_TILES` 取 `[16, 32, 64]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L685)

<a id="rule-94894b8ef4f26"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。几何形状 `warp_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L690)

<a id="rule-0b424f251b4e0"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。数据类型 `supported_dtypes_int4` 取 `[(DataType.e4m3, DataType.u4, DataType.f16, DataType.f16, DataType.f16), (DataType.e4m3, DataType.u4, DataType.bf16, DataType.bf16, DataType.bf16)]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L656)

<a id="rule-4f63901cd661a"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。流水级数 `stages` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L691)

<a id="rule-97c91e279c851"></a> `generate_sm90_mixed_type_grouped_gemm_operations`。分支 `非（is_cuda_version_at_least('12.8')）`。数据类型 `supported_dtypes_fp4` 取 `[]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/gemm/cutlass/generate_kernels.py#L673)

<a id="rule-55d2aa2868256"></a> `generate_sparse_indices`。分支 `cur_seq_len > 0`。块配置 `cur_blocked_indices` 取 `block_tables_cpu[i, cur_abs_indices // page_size] * page_size + cur_abs_indices % page_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/tests/attention/test_trtllm_gen_mla.py#L78)

<a id="rule-9655615eedf2a"></a> `generate_test_data`。块配置 `block_table[i][cur_num_blocks:]` 取 `2147480000`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_dense_decoding.py#L69)

<a id="rule-6b573b006f6d3"></a> `generate_test_data`。块配置 `blocked_k` 取 `torch.randn(block_table.numel(), t.block_size, t.h_kv, t.d) / 10`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/test_flash_mla_dense_decoding.py#L60)

<a id="rule-ddb5312c3bcf5"></a> `generate_testcase_for_decode`。缩放项 `sm_scale` 取 `t.d_qk ** (-0.55)`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/lib.py#L304)

<a id="rule-9dbbc5a9e6dcc"></a> `generate_testcase_for_decode.generate_one_k_scope`。块配置 `blocked_k` 取 `kk.gen_non_contiguous_randn_tensor((block_table.numel(), block_size, t.h_kv, t.d_qk)) / 10`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/lib.py#L261)

<a id="rule-e7cecde7af8f3"></a> `generate_testcase_for_decode.generate_one_k_scope`。对齐要求 `max_seqlen_alignment` 取 `4 * block_size`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/lib.py#L253)

<a id="rule-4c2c10661de49"></a> `generate_visualizations`。MMA 组织 `summary_dir` 取 `output_root / 'summary'`。 [原条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/plugins/profiler/inspector/exporter/example/perf_summary_exporter.py#L451)

<a id="rule-ae3243601e1e3"></a> `get_GMMA_shape`。MMA 组织 `gmma_m` 取 `64`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L355)

<a id="rule-7c811e35d21ad"></a> `get_GMMA_shape`。MMA 组织 `gmma_n` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L356)

<a id="rule-1b2010807f4bd"></a> `get_allreduce_mnnvl_workspace`。数量 `max_num_elements` 取 `workspace.buffer_size_bytes // stride`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L835)

<a id="rule-d4617b2e78674"></a> `get_allreduce_mnnvl_workspace`。步幅 `stride` 取 `3 * 2 * dtype.itemsize`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_mnnvl_ar.py#L817)

<a id="rule-16e2c328bad8e"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_k` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L819)

<a id="rule-2e26131964283"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_k` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L602)

<a id="rule-6ddaf2b0c5035"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_q` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L818)

<a id="rule-7635794bc697a"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_q` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L601)

<a id="rule-699439011aede"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_v` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L820)

<a id="rule-388d86bf78659"></a> `get_api_code.gen_call`。分支 `kspec.version == 2`。块配置 `sage_block_size_v` 取 `0`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L603)

<a id="rule-42e5662809ee6"></a> `get_api_code.gen_warp_spec`。warp 数 `nl_warps_m` 取 `kspec.warps_m if effective_sm == 90 else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1022)

<a id="rule-1eb79fe767cb1"></a> `get_api_code.gen_warp_spec`。warp 数 `nl_warps_m` 取 `kspec.warps_m if effective_sm == 90 else 1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L801)

<a id="rule-282f662c2ee7f"></a> `get_api_code.gen_warp_spec`。warp 数 `nl_warps_n` 取 `kspec.warps_n if effective_sm == 90 else kspec.warps_m * kspec.warps_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/fmha_library.py#L1023)

<a id="rule-0481019a5e637"></a> `get_api_code.gen_warp_spec`。warp 数 `nl_warps_n` 取 `kspec.warps_n if effective_sm == 90 else kspec.warps_m * kspec.warps_n`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/jit/attention/fmha_v2/utils.py#L802)

<a id="rule-52cbe5892e1a1"></a> `get_attention_decode_task_workspace`。tile 配置 `kMinTileN` 取 `64`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L544)

<a id="rule-d51dcdbb9ae22"></a> `get_attention_decode_task_workspace`。tile 配置 `num_tile_per_cta_store_task` 取 `1`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L552)

<a id="rule-26fe80b794e0d"></a> `get_attention_decode_task_workspace`。步幅 `kTaskStrideInts` 取 `kTaskInfoByteSize // int_size`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/hpc/attention.py#L559)

<a id="rule-14effad201509"></a> `get_best_configs`。块配置 `(best_block_m, best_block_n)` 取 `(None, None)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L503)

<a id="rule-aad0302921b08"></a> `get_best_configs`。块配置 `(best_block_m, best_block_n)` 取 `(block_m, block_n) if success else (best_block_m, best_block_n)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L530)

<a id="rule-6b0f83b812c54"></a> `get_best_configs`。块配置 `block_k` 取 `128 // get_element_size(ab_dtype)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L489)

<a id="rule-2be396eee7bdb"></a> `get_best_configs`。块配置 `block_ns` 取 `tuple(range(16, 257, 16)) if major_b == MajorTypeAB.KMajor else tuple(range(32, 257, 32))`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L482)

<a id="rule-7eabb3a16094c"></a> `get_best_configs`。流水级数 `(best_num_stages, best_smem_config, sm100_capacity)` 取 `(None, None, 232448)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L553)

<a id="rule-2aa187b382bd1"></a> `get_best_configs`。分支 `gemm_type == GemmType.GroupedContiguous`。块配置 `block_ms` 取 `(get_m_alignment_for_contiguous_layout(),)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L478)

<a id="rule-271d03915f5a7"></a> `get_best_configs`。分支 `非（gemm_type == GemmType.GroupedContiguous）`。块配置 `block_ms` 取 `(128,) if major_b == MajorTypeAB.KMajor else (128, 256)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/deep_gemm.py#L480)

<a id="rule-46477eeb96373"></a> `get_comm_alltoall_module.moe_prepare`。分支 `非（scales is not None）`。缩放项 `prepared_local_scales` 取 `None`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/comm/trtllm_alltoall.py#L244)

<a id="rule-9c0f8f10d224c"></a> `get_cutlass_fused_moe_module._fake_cutlass_fused_moe`。分支 `min_latency_mode`。几何形状 `active_expert_global_ids_shape` 取 `[num_experts_on_rank]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L683)

<a id="rule-c9fdb084a6d37"></a> `get_cutlass_fused_moe_module._fake_cutlass_fused_moe`。分支 `min_latency_mode`。几何形状 `experts_to_token_score_shape` 取 `[num_experts_on_rank, seq_len]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L682)

<a id="rule-45f2dfc15375a"></a> `get_cutlass_fused_moe_module._fake_cutlass_fused_moe`。分支 `min_latency_mode`。几何形状 `output_shape` 取 `[seq_len * num_experts_on_rank, hidden_size]`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/fused_moe/core.py#L681)

<a id="rule-064c966137a3d"></a> `get_epilogue_bias_shape`。分支 `非（bias_tp == 'mat'）；bias_tp == 'vec'`。几何形状 `mn_shape[0]` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L113)

<a id="rule-d3d62b76b7a2b"></a> `get_epilogue_bias_shape`。分支 `非（bias_tp == 'mat'）；bias_tp == 'vec'`。几何形状 `mn_shape[0]` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L113)

<a id="rule-99106e7dc1df3"></a> `get_epilogue_bias_shape`。分支 `非（bias_tp == 'mat'）；bias_tp == 'vec'`。几何形状 `mn_shape[0]` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/ir_gen/helper.py#L113)

<a id="rule-b6ace54ea0386"></a> `get_fp4_quantization_module._fake_nvfp4_quant_and_per_token_scale_sm100`。缩放项 `out_scale_cols` 取 `round_up(k // 16, 4) if sf_layout != SfLayout.layout_linear.value else k // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L525)

<a id="rule-42377030b13fc"></a> `get_fp4_quantization_module._fake_nvfp4_quant_and_per_token_scale_sm100`。缩放项 `out_scale_rows` 取 `round_up(m, 128 if sf_layout == SfLayout.layout_128x4.value else 8) if sf_layout != SfLayout.layout_linear.value else m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L530)

<a id="rule-310594b2f17d6"></a> `get_fp4_quantization_module._fake_scaled_fp4_grouped_quant_sm100`。缩放项 `scale_k` 取 `k // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L712)

<a id="rule-c038bff89d9da"></a> `get_fp4_quantization_module._fake_silu_and_mul_scaled_nvfp4_experts_quantize_sm100`。缩放项 `scale_k` 取 `k // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L624)

<a id="rule-bfc0794c6deda"></a> `get_fp4_quantization_module.nvfp4_quant_and_per_token_scale_sm100`。缩放项 `out_scale_cols` 取 `round_up(k // 16, 4) if sf_layout != SfLayout.layout_linear.value else k // 16`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L489)

<a id="rule-8bfab72732687"></a> `get_fp4_quantization_module.nvfp4_quant_and_per_token_scale_sm100`。缩放项 `out_scale_rows` 取 `round_up(m, 128 if sf_layout == SfLayout.layout_128x4.value else 8) if sf_layout != SfLayout.layout_linear.value else m`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L494)

<a id="rule-a0832dd387269"></a> `get_fp4_quantization_module.scaled_fp4_grouped_quant_sm100`。缩放项 `scale_k` 取 `k // sf_vec_size`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/fp4_quantization.py#L672)

[返回PORTABLE 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-ad8ee0625)
