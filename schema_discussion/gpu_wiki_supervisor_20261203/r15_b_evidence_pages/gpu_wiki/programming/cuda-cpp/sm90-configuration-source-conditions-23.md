# SM90 · 内核配置如何取值（23）

按固定修订的具名调用或特化查看适用条件。源级分配、参数选择和测试预期与一次已知 GPU 的实际执行分开使用。

<a id="rule-435522cb75ee0"></a> `_FullyFusedDeltaRuleSm90.kernel`。参与组或分组 `WARPS_PER_WARP_GROUP` 取 `4`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1954)

<a id="rule-37dcd3f168357"></a> `_FullyFusedDeltaRuleSm90.kernel`。块配置 `MIN_BLOCKS_PER_MP` 取 `1`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1955)

<a id="rule-cc87f1450ee08"></a> `_FullyFusedDeltaRuleSm90.kernel`。块配置 `num_blocks` 取 `(work_desc.seq_len + cutlass.Int32(self.BLK_KV) - cutlass.Int32(1)) // cutlass.Int32(self.BLK_KV)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1992)

<a id="rule-7635a5aa5f98a"></a> `_FullyFusedDeltaRuleSm90.kernel`。线程数 `MAX_THREADS_PER_BLOCK` 取 `(NUM_LOAD_WARP_GROUPS + NUM_STATE_MMA_WARP_GROUPS + NUM_AUX_MMA_WARP_GROUPS) * THREADS_PER_WARP_GROUP`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1956)

<a id="rule-4f3e92feff98f"></a> `_FullyFusedDeltaRuleSm90.kernel`。线程数 `THREADS_PER_WARP_GROUP` 取 `128`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_sm90.py#L1953)

<a id="rule-37c62ac7809e7"></a> `bench_bwd`。缩放项 `softmax_scale` 取 `hdim ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/bench_sm90.py#L161)

<a id="rule-f97998c01e616"></a> `bench_bwd`。缩放项 `softmax_scale` 取 `hdim ** (-0.5)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/bench_sm90.py#L161)

<a id="rule-d144d92ade4dd"></a> `bench_fwd`。分支 `tile_m is not None and tile_n is not None`。tile 配置 `kwargs['tile_mn']` 取 `(tile_m, tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/bench_sm90.py#L118)

<a id="rule-86ad9e56ad62c"></a> `bench_fwd`。分支 `tile_m is not None and tile_n is not None`。tile 配置 `kwargs['tile_mn']` 取 `(tile_m, tile_n)`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/bench_sm90.py#L118)

<a id="rule-bfb39eb7bf6d1"></a> `can_tile_desc_use_shmem_in_epilogue`。数据类型 `(dtype_a, dtype_b, dtype_c, dtype_d, dtype_acc, dtype_epi)` 取 `(data_types['a_type'], data_types['b_type'], data_types['c_type'], data_types['d_type'], data_types['acc_type'], data_types['epi_type'])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L407)

<a id="rule-40b0c02d89b7a"></a> `can_tile_desc_use_shmem_in_epilogue`。数据类型 `(dtype_a, dtype_b, dtype_c, dtype_d, dtype_acc, dtype_epi)` 取 `(data_types['a_type'], data_types['b_type'], data_types['c_type'], data_types['d_type'], data_types['acc_type'], data_types['epi_type'])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L414)

<a id="rule-9c5472132d2cb"></a> `can_tile_desc_use_shmem_in_epilogue`。数据类型 `(dtype_a, dtype_b, dtype_c, dtype_d, dtype_acc, dtype_epi)` 取 `(data_types['a_type'], data_types['b_type'], data_types['c_type'], data_types['d_type'], data_types['acc_type'], data_types['epi_type'])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L414)

<a id="rule-41fdfd030687c"></a> `cp_delta_rule_dsl_sm90`。几何形状 `expected_state_shape` 取 `(num_seqs, num_sab_heads, d, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3918)

<a id="rule-9e417ebad087a"></a> `cp_delta_rule_prefill_dsl_sm90`。分支 `not _skip_check`。几何形状 `expected_fixed_state_shape` 取 `(total_cp_chunks, num_sab_heads, d, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3686)

<a id="rule-f72f74961af88"></a> `cp_delta_rule_prefill_dsl_sm90`。分支 `not _skip_check`。几何形状 `expected_state_shape` 取 `(num_seqs, num_sab_heads, d, d)`。 [原条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gdn_kernels/delta_rule_dsl/delta_rule_cp_sm90.py#L3687)

<a id="rule-22431e6364584"></a> `detail`。对齐要求 `cp_async_min_alignment_bytes` 取 `4`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L51)

<a id="rule-0d41e1f02cedf"></a> `detail`。对齐要求 `cp_async_min_alignment_bytes` 取 `4`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L56)

<a id="rule-81a8ea9656dd6"></a> `detail`。对齐要求 `cp_async_min_alignment_bytes` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L56)

<a id="rule-700bf87d04e40"></a> `detail`。对齐要求 `cp_async_min_alignment_bytes` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L56)

<a id="rule-a8d178ff9732d"></a> `detail`。对齐要求 `cp_async_min_alignment_bytes` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L56)

<a id="rule-feeb1c0c42789"></a> `detail`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L50)

<a id="rule-41508220522c5"></a> `detail`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm90_common.inl#L55)

<a id="rule-b407655d2f0f7"></a> `detail`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm90_common.inl#L55)

<a id="rule-ad77db51f653f"></a> `detail`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/builders/sm90_common.inl#L55)

<a id="rule-221851137d132"></a> `detail`。对齐要求 `tma_alignment_bytes` 取 `16`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm90_common.inl#L55)

<a id="rule-2a4a40963dc35"></a> `detail`。流水级数 `PrefetchInitialStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L62)

<a id="rule-f1d3671a6ca2f"></a> `detail`。流水级数 `PrefetchInitialStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L62)

<a id="rule-b05cbaa3529af"></a> `detail`。流水级数 `PrefetchInitialStages` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L63)

<a id="rule-6e185712c4207"></a> `detail`。流水级数 `PrefetchStagesActual` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L68)

<a id="rule-218bd98188fd9"></a> `detail`。流水级数 `PrefetchStagesActual` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L68)

<a id="rule-2180a8a63238a"></a> `detail`。流水级数 `PrefetchStagesActual` 取 `1`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L69)

<a id="rule-e715c832d8304"></a> `detail`。流水级数 `PrefetchStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L61)

<a id="rule-ca57dd6913258"></a> `detail`。流水级数 `PrefetchStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L61)

<a id="rule-f7c0dbdb87678"></a> `detail`。流水级数 `PrefetchStages` 取 `4`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/63_hopper_gemm_with_weight_prefetch/collective/sm90_mma_tma_gmma_ss_warpspecialized_with_prefetch.hpp#L62)

<a id="rule-b7eb9756edbaf"></a> `fix_alignments`。坐标布局 `new_layout` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L687)

<a id="rule-d0e570d632d04"></a> `fix_alignments`。坐标布局 `new_layout` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L737)

<a id="rule-a090b50336112"></a> `fix_alignments`。坐标布局 `new_layout` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L737)

<a id="rule-c338f6a078386"></a> `fix_alignments`。分支 `k in operands_to_fix and dtype_size_bits >= 1`。对齐要求 `layout_alignment` 取 `alignment_bits // dtype_size_bits`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L699)

<a id="rule-c980d867d9a5b"></a> `fix_alignments`。分支 `k in operands_to_fix and dtype_size_bits >= 1`。对齐要求 `layout_alignment` 取 `alignment_bits // dtype_size_bits`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L749)

<a id="rule-a3f2eaf3097a9"></a> `fix_alignments`。分支 `k in operands_to_fix and dtype_size_bits >= 1`。对齐要求 `layout_alignment` 取 `alignment_bits // dtype_size_bits`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L749)

<a id="rule-1399afe7a038e"></a> `generate_tile_descriptions_sm90`。cluster 配置 `(mma_multipliers, cluster_sizes)` 取 `(get_mma_multipliers(level), get_cluster_sizes(level, is_aligned))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L375)

<a id="rule-e6deece16ecaa"></a> `generate_tile_descriptions_sm90`。cluster 配置 `(mma_multipliers, cluster_sizes)` 取 `(get_mma_multipliers(level), get_cluster_sizes(level, is_aligned))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L375)

<a id="rule-bdc3fbd1bc3a8"></a> `generate_tile_descriptions_sm90`。cluster 配置 `(mma_multipliers, cluster_sizes)` 取 `(get_mma_multipliers(level), get_cluster_sizes(level, is_aligned))`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L375)

<a id="rule-00752667843fd"></a> `generate_tile_descriptions_sm90`。几何形状 `math_inst_stub.instruction_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L383)

<a id="rule-ea072225f200f"></a> `generate_tile_descriptions_sm90`。几何形状 `math_inst_stub.instruction_shape` 取 `[0, 0, 0]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L383)

<a id="rule-ccbbe2594e756"></a> `generate_tile_descriptions_sm90`。分支 `math_inst.opcode_class == OpcodeClass.SparseTensorOp`。线程布局 `tile_desc.threadblock_shape[2]` 取 `tile_desc.threadblock_shape[2] // 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L393)

<a id="rule-4e94dbe71dc6d"></a> `generate_tile_descriptions_sm90`。分支 `math_inst.opcode_class == OpcodeClass.SparseTensorOp`。线程布局 `tile_desc.threadblock_shape[2]` 取 `tile_desc.threadblock_shape[2] // 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L400)

<a id="rule-73d727be8e6c1"></a> `generate_tile_descriptions_sm90`。分支 `math_inst.opcode_class == OpcodeClass.SparseTensorOp`。线程布局 `tile_desc.threadblock_shape[2]` 取 `tile_desc.threadblock_shape[2] // 2`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L400)

<a id="rule-430ea6252c07b"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L442)

<a id="rule-a495cb06a7e1a"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L593)

<a id="rule-dcbe327324fcd"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L449)

<a id="rule-dc640f1527cd6"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L620)

<a id="rule-879181d0b49d3"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L449)

<a id="rule-21c89cd221438"></a> `get_valid_schedules`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L620)

<a id="rule-f685b75ec4882"></a> `get_valid_schedules`。分支 `a_type_size != b_type_size and CudaToolkitVersionSatisfies(cuda_version, 12, 1)`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L561)

<a id="rule-c4fcaef085818"></a> `get_valid_schedules`。分支 `a_type_size != b_type_size and CudaToolkitVersionSatisfies(cuda_version, 12, 1)`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L561)

<a id="rule-5d41019fb0e69"></a> `get_valid_schedules`。分支 `level < 1；is_fp8 and (not is_large_fp8_tile)`。数据类型 `valid_dtypes_for_c` 取 `[DataType.f32, DataType.bf16, DataType.f16, DataType.void]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L528)

<a id="rule-57682874c3d68"></a> `get_valid_schedules`。分支 `level < 1；is_fp8 and (not is_large_fp8_tile)`。数据类型 `valid_dtypes_for_c` 取 `[DataType.f32, DataType.bf16, DataType.f16, DataType.void]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L542)

<a id="rule-ccd354b56b2c5"></a> `get_valid_schedules`。分支 `level < 1；is_fp8 and (not is_large_fp8_tile)`。数据类型 `valid_dtypes_for_c` 取 `[DataType.f32, DataType.bf16, DataType.f16, DataType.void]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L542)

<a id="rule-8d3183be2c03c"></a> `get_valid_schedules`。分支 `not is_aligned`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L572)

<a id="rule-e8b229f7a8129"></a> `get_valid_schedules`。分支 `not is_aligned and (not is_blockwise(gemm_kind))`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L599)

<a id="rule-0e85e0657e248"></a> `get_valid_schedules`。分支 `not is_aligned and (not is_blockwise(gemm_kind))`。调度 `stream_k_schedules` 取 `[]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L599)

<a id="rule-be2ed9069d713"></a> `is_tile_desc_valid`。cluster 配置 `(cluster_size, cta_shape)` 取 `(tile_description.cluster_shape, tile_description.threadblock_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L291)

<a id="rule-519180f669063"></a> `is_tile_desc_valid`。cluster 配置 `(cluster_size, cta_shape)` 取 `(tile_description.cluster_shape, tile_description.threadblock_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L291)

<a id="rule-97e7e704c2897"></a> `is_tile_desc_valid`。cluster 配置 `(cluster_size, cta_shape)` 取 `(tile_description.cluster_shape, tile_description.threadblock_shape)`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L291)

<a id="rule-fb4eaee19a4e5"></a> `is_tile_desc_valid`。cluster 配置 `cluster_shape` 取 `(cluster_size[0] * cta_shape[0], cluster_size[1] * cta_shape[1], cluster_size[2] * cta_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L301)

<a id="rule-87df1e623f2e2"></a> `is_tile_desc_valid`。cluster 配置 `cluster_shape` 取 `(cluster_size[0] * cta_shape[0], cluster_size[1] * cta_shape[1], cluster_size[2] * cta_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L301)

<a id="rule-d35e960c0fdf5"></a> `is_tile_desc_valid`。cluster 配置 `cluster_shape` 取 `(cluster_size[0] * cta_shape[0], cluster_size[1] * cta_shape[1], cluster_size[2] * cta_shape[2])`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L301)

<a id="rule-dbec96f679c1d"></a> `is_tile_desc_valid`。cluster 配置 `num_ctas_in_cluster` 取 `cluster_size[0] * cluster_size[1] * cluster_size[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass_library/sm90_utils.py#L300)

<a id="rule-7b503f3cf51c6"></a> `is_tile_desc_valid`。cluster 配置 `num_ctas_in_cluster` 取 `cluster_size[0] * cluster_size[1] * cluster_size[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_library/sm90_utils.py#L300)

<a id="rule-29c979c4f6634"></a> `is_tile_desc_valid`。cluster 配置 `num_ctas_in_cluster` 取 `cluster_size[0] * cluster_size[1] * cluster_size[2]`。 [原条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_library/sm90_utils.py#L300)

<a id="rule-a742ca2a35ffb"></a> `run_sweep_rs_overlap`。tile 配置 `tile_for_hdim` 取 `{64: (192, 128), 96: (192, 128), 128: (128, 128)}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/benchmarks/bench_sm90.py#L400)

<a id="rule-014b523506e1c"></a> `run_sweep_rs_overlap`。tile 配置 `tile_for_hdim` 取 `{64: (192, 128), 96: (192, 128), 128: (128, 128)}`。 [原条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/benchmarks/bench_sm90.py#L400)

<a id="rule-4e1a0551079ee"></a> `sm90`。块配置 `PAGE_BLOCK_SIZE` 取 `64`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/config.h#L19)

<a id="rule-0825c5e24cb1d"></a> `sm90`。尺寸 `QUANT_TILE_SIZE` 取 `128`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/config.h#L16)

<a id="rule-13b34399b61f3"></a> `sm90`。缩放项 `NUM_SCALES` 取 `HEAD_DIM_NOPE / QUANT_TILE_SIZE`。 [原条件](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/csrc/sm90/decode/sparse_fp8/components/config.h#L17)

[返回SM90 专题](launch-and-data-movement.md#geometry) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-geometry-guide.md#category-907c823e8)
