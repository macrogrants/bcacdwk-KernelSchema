# cudaLaunchKernelEx · 调用时的参数与作用域（2）

扩展 launch 以配置对象绑定 grid、block、stream 和可选 cluster 属性。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-0d8fd2a0749991"></a> `MultistageLaunchPolicy`：launch 配置为 `&cfg`，kernel为 `kernel`，参数起点为 `y_ptr`，`x_ptr`，`w_ptr`，`(float *)y_scale_ptr`，`(int *)seqlens_ptr`，`(int *)cu_seqlens_ptr`，`(int *)tiles_ptr`，`(int *)cu_tiles_ptr`，`tm_ptr_typed`，`tm_ub`，`m`，`n`，`k`，`num_group`，`flat_divider`。 [group_gemm_fp8.cu 第 297 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8.cu#L297)

<a id="args-5ebc297e3d1700"></a> `Reducer`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `params`。 [trtllm_allreduce.cuh 第 1609 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1609)

<a id="args-f2e3abd4ecbe87"></a> `Reducer`：launch 配置为 `&kernelConfig`，kernel为 `one_shot_all_reduce_norm_kernel<T`，参数起点为 `RanksPerNode`，`Bias`，`Affine`，`false>`，`params`。 [trtllm_allreduce.cuh 第 1124 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1124)

<a id="args-b5485ad4a04ff1"></a> `Reducer`：launch 配置为 `&kernelConfig`，kernel为 `one_shot_all_reduce_norm_kernel<T`，参数起点为 `RanksPerNode`，`Bias`，`Affine`，`true>`，`params`。 [trtllm_allreduce.cuh 第 1102 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1102)

<a id="args-3485f6c8881ae1"></a> `Reducer`：launch 配置为 `&kernelConfig`，kernel为 `one_shot_prenorm_all_reduce_norm_kernel<T`，参数起点为 `RanksPerNode`，`Bias`，`Affine>`，`params`。 [trtllm_allreduce.cuh 第 1106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1106)

<a id="args-bb1c3f50587ae9"></a> `Reducer`：launch 配置为 `&kernelConfig`，kernel为 `twoShotAllReduceKernel<T`，参数起点为 `RANKS_PER_NODE`，`!USE_MEMCPY`，`PUSH_MODE`，`Bias`，`true>`，`params`。 [trtllm_allreduce.cuh 第 1553 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L1553)

<a id="args-443e95ee417447"></a> `Reducer`：launch 配置为 `\ &kernel_config`，kernel为 `\ lamport_style_one_shot_all_reduce_norm_kernel<CLUSTER_SIZE`，参数起点为 `T`，`RanksPerNode`，`Bias`，`\ Affine>`，`\ params`。 [trtllm_allreduce.cuh 第 839 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L839)

<a id="args-6591cdaa28e5ce"></a> `RopeQuantizeAppendPagedKVCacheParams`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `q_rope_in`，`k_rope_in`，`q_nope_in`，`k_nope_in`，`q_rope_out`，`k_rope_out`，`q_nope_out`，`k_nope_out`，`cos_sin_cache`，`pos_ids`，`nnz`，`num_qo_heads`，`num_kv_heads`，`rope_dim`，`no_rope_dim`，`q_rope_in_stride_n`，`q_rope_in_stride_h`，`q_nope_in_stride_n`，`q_nope_in_stride_h`，`q_rope_out_stride_n`，`q_rope_out_stride_h`，`q_nope_out_stride_n`，`q_nope_out_stride_h`，`k_rope_in_stride`，`k_rope_in_stride_h`，`k_nope_in_stride`，`k_nope_in_stride_h`，`k_rope_out_stride`，`k_rope_out_stride_h`，`k_nope_out_stride`，`k_nope_out_stride_h`，`quant_scale_q`，`quant_scale_kv`。 [pos_enc.cuh 第 1116 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1116)

<a id="args-da1e448354d8a3"></a> `RopeQuantizeAppendPagedKVCacheParams`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `q_rope_in`，`k_rope_in`，`q_nope_in`，`k_nope_in`，`v_in`，`q_rope_out`，`q_nope_out`，`paged_kv`，`batch_indices`，`positions`，`cos_sin_cache`，`pos_ids`，`params`。 [pos_enc.cuh 第 1198 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1198)

<a id="args-ea1559ca64bc20"></a> `RopeQuantizeAppendPagedKVCacheParams`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `q_rope_in`，`k_rope_in`，`q_nope_in`，`k_nope_in`，`v_in_nullptr`，`q_rope_out`，`q_nope_out`，`paged_kv_mla`，`batch_indices`，`positions`，`cos_sin_cache`，`pos_ids`，`params`。 [pos_enc.cuh 第 1277 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1277)

<a id="args-5bda4ea56982b6"></a> `ScatterLaunchPolicy`：launch 配置为 `&cfg`，kernel为 `kernel`，参数起点为 `y_ptr`，`x_ptr`，`w_ptr`，`(float *)y_scale_ptr`，`(const int *)row_indices_ptr`，`(int *)seqlens_ptr`，`(int *)cu_seqlens_ptr`，`(int *)tiles_ptr`，`(int *)cu_tiles_ptr`，`tm_ptr_typed`，`tm_ub`，`m`，`n`，`k`，`num_group`，`flat_divider`。 [group_gemm_fp8_scatter.cu 第 378 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/group_gemm_fp8_scatter.cu#L378)

<a id="args-cc900221969d73"></a> `SwigluStepAdaptor`：launch 配置为 `&config`，kernel为 `fn`，参数起点为 `output`，`gemm_result`，`fp8_quant`，`bias`，`bias_is_broadcast`，`expert_first_token_offset`，`num_experts_per_node`，`inter_size`，`quant_params.fp4.fc2.act_global_scale`，`use_per_expert_act_scale`，`fc2_act_sf_flat`，`activation_type`。 [cutlass_fused_moe_kernels.cuh 第 2422 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L2422)

<a id="args-094924943ceeb7"></a> `SwigluStepAdaptor`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `expert_first_token_offset`，`layout_info1`，`layout_info2`，`num_tokens`，`expanded_num_tokens`，`gemm1_n`，`gemm1_k`，`gemm2_n`，`gemm2_k`，`num_experts_per_node`，`gemm1_in`，`gemm2_in`，`weights1`，`weights2`，`alpha_scale_flat1`，`alpha_scale_flat2`，`fp4_act_flat1`，`fp4_act_flat2`，`quant_params`，`bias1`，`bias2`，`gemm1_output`，`gemm2_output`，`router_scales`，`permuted_row_to_unpermuted_row`。 [cutlass_fused_moe_kernels.cuh 第 4040 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L4040)

<a id="args-448b4b2d13df95"></a> `TmaAtomA`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `mA_tma`，`mB_tma`，`mC`，`mBias`，`tma_atom_A`，`tma_atom_B`，`tiled_mma`，`pdl_count`。 [tgv_gemm.cuh 第 1278 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/tgv_gemm.cuh#L1278)

<a id="args-0448efec1a9d19"></a> `TypeQKV`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `mK_tma`，`mQ_tma`，`mV_tma`，`mO`，`mSink`，`mSeqLens`，`mPageTable`，`tma_atom_K`，`tma_atom_Q`，`tma_atom_V`，`tiled_bmm1`，`tiled_bmm2`，`softmax_scale * Log2_E`，`sliding_window_size`，`pdl_count`。 [tgv_gqa_paged.cuh 第 835 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa_paged.cuh#L835)

<a id="args-eeabde27da1a4b"></a> `TypeQKV`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `mK_tma`，`mQ_tma`，`mV_tma`，`mO`，`mSink`，`mSeqLens`，`tma_atom_K`，`tma_atom_Q`，`tma_atom_V`，`tiled_bmm1`，`tiled_bmm2`，`softmax_scale * Log2_E`，`sliding_window_size`，`pdl_count`。 [tgv_gqa.cuh 第 2109 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2109)

<a id="args-f05df49bd885d8"></a> `TypeQKV`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `mK_tma`，`mQ_tma`，`mV_tma`，`mO`，`mSink`，`seq_lens`，`tma_atom_K`，`tma_atom_Q`，`tma_atom_V`，`tiled_bmm1`，`tiled_bmm2`，`softmax_scale * Log2_E`，`sliding_window_size`，`pdl_count`。 [tgv_gqa.cuh 第 2187 行](https://github.com/NVIDIA/cutlass/blob/73c59c055c0fec87792470dbf33325158113db5e/examples/93_blackwell_low_latency_gqa/tgv_gqa.cuh#L2187)

<a id="args-ab825a47c62b13"></a> `_CCCL_VISIBILITY_HIDDEN`：launch 配置为 `&config`，kernel为 `k`，参数起点为 `args...`。 [triple_chevron_launch.h 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/triple_chevron_launch.h#L79)

<a id="args-17e8f615073f86"></a> `hash_cache_key`：launch 配置为 `&config`，kernel为 `kernel_instance`，参数起点为 `params`。 [helixAllToAll.cu 第 572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L572)

<a id="args-99f777de69b362"></a> `if !_CCCL_COMPILER(NVRTC)`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `hier`，`grid_exts`，`cluster_exts`，`block_exts`。 [hierarchy_queries.pass.cpp 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L199)

<a id="args-a4d8faf2435884"></a> `if !_CCCL_COMPILER(NVRTC)`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `hier`，`grid_exts_dyn`，`cluster_exts_dyn`，`block_exts_dyn`。 [hierarchy_queries.pass.cpp 第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L208)

<a id="args-33efd386d591eb"></a> `if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 4))`：launch 配置为 `&launch_config`，kernel为 `cutlass::distributed::kernel::full_barrier_kernel<NP`，参数起点为 `IntType`，`Iterations`，`FlagType>`，`device_arrival_ptrs`，`iteration_flag_ptrs`，`device_idx`。 [full_barrier.hpp 第 64 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/experimental/distributed/device/full_barrier.hpp#L64)

<a id="args-7a28feda871618"></a> `if (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 6))`：launch 配置为 `&launch_config`，kernel为 `cutlass::distributed::kernel::full_barrier_kernel<NP`，参数起点为 `IntType`，`Iterations`，`FlagType>`，`device_arrival_ptrs`，`iteration_flag_ptrs`，`device_idx`。 [full_barrier.hpp 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/full_barrier.hpp#L64)

<a id="args-8286185b5f098b"></a> `ifndef FLASHINFER_BATCH_POD_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `prefill_params`，`decode_params`，`sm_aware_sched`。 [batch_pod.cuh 第 353 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L353)

<a id="args-ab59ef8a5179d9"></a> `ifndef FLASHINFER_CASCADE_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `v`，`indptr`，`v_sum`，`max_seq_len`，`seq_len`，`num_heads`。 [cascade.cuh 第 781 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L781)

<a id="args-1d1df1b7550c2e"></a> `ifndef FLASHINFER_CASCADE_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `v`，`s`，`indptr`，`v_merged`，`s_merged`，`max_seq_len`，`seq_len`，`num_heads`。 [cascade.cuh 第 729 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L729)

<a id="args-7cc9297233bd35"></a> `ifndef FLASHINFER_DECODE_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `params`。 [decode.cuh 第 794 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L794)

<a id="args-8c4a8f05187b77"></a> `ifndef FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM100_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `A`，`B`，`SFA`，`SFB`，`D`，`m_indptr`，`max_m`，`n`，`k`，`num_groups`，`ScaleGranularityM`，`ScaleGranularityN`，`ScaleGranularityK`，`problem_sizes`，`A_ptr`，`B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_fp8_groupwise_sm100.cuh 第 203 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm100.cuh#L203)

<a id="args-aace9e51373e4b"></a> `ifndef FLASHINFER_GROUP_GEMM_FP8_GROUPWISE_SM120_CUH_ & if defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `A`，`B`，`SFA`，`SFB`，`D`，`m_indptr`，`max_m`，`n`，`k`，`num_groups`，`ScaleGranularityM`，`ScaleGranularityN`，`ScaleGranularityK`，`problem_sizes`，`A_ptr`，`B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_fp8_groupwise_sm120.cuh 第 213 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_fp8_groupwise_sm120.cuh#L213)

<a id="args-45aa1369880e79"></a> `ifndef FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `A`，`B`，`SFA`，`SFB`，`D`，`m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_mxfp4_groupwise_sm100.cuh 第 238 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L238)

<a id="args-8df5a799c82e4e"></a> `ifndef FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM100_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `B`，`A`，`SFB`，`SFA`，`D`，`m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_mxfp4_groupwise_sm100.cuh 第 233 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm100.cuh#L233)

<a id="args-101891d31f2233"></a> `ifndef FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `A`，`B`，`SFA`，`SFB`，`D`，`\ m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`\ B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`\ stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_mxfp4_groupwise_sm120.cuh 第 252 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L252)

<a id="args-a1112040d6d8bd"></a> `ifndef FLASHINFER_GROUP_GEMM_MXFP4_GROUPWISE_SM120_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `B`，`A`，`SFB`，`SFA`，`D`，`\ m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`\ B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`\ stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_mxfp4_groupwise_sm120.cuh 第 247 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_mxfp4_groupwise_sm120.cuh#L247)

<a id="args-0ac2a51c5eb5d1"></a> `ifndef FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `A`，`B`，`SFA`，`SFB`，`D`，`\ m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`\ B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`\ stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_nvfp4_groupwise_sm120.cuh 第 254 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L254)

<a id="args-67c7af92ee512c"></a> `ifndef FLASHINFER_GROUP_GEMM_NVFP4_GROUPWISE_SM120_CUH_`：launch 配置为 `&config`，kernel为 `prepare_args_kernel`，参数起点为 `B`，`A`，`SFB`，`SFA`，`D`，`\ m_indptr`，`n`，`k`，`num_groups`，`problem_sizes`，`A_ptr`，`\ B_ptr`，`SFA_ptr`，`SFB_ptr`，`D_ptr`，`stride_A`，`stride_B`，`\ stride_D`，`layout_SFA`，`layout_SFB`。 [group_gemm_nvfp4_groupwise_sm120.cuh 第 249 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm_nvfp4_groupwise_sm120.cuh#L249)

<a id="args-f28d52974ee02f"></a> `ifndef FLASHINFER_MAMBA_LAUNCH_CHECKPOINTING_SSU_CUH_`：launch 配置为 `&config`，kernel为 `func`，参数起点为 `params`。 [launch_checkpointing_ssu.cuh 第 106 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/launch_checkpointing_ssu.cuh#L106)

<a id="args-7822b4c727b931"></a> `ifndef FLASHINFER_NORM_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `input`，`residual`，`weight`，`d`，`stride_input`，`stride_residual`，`weight_bias`，`eps`。 [norm.cuh 第 509 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L509)

<a id="args-675fa364bd91ac"></a> `ifndef FLASHINFER_NORM_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `input`，`residual`，`weight`，`output`，`d`，`stride_input`，`stride_residual`，`stride_output`，`weight_bias`，`scale`，`eps`。 [norm.cuh 第 642 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L642)

<a id="args-9dff7730288a42"></a> `ifndef FLASHINFER_NORM_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `input`，`weight`，`output`，`d`，`batch_size`，`num_heads`，`stride_input_n`，`stride_input_h`，`stride_output_n`，`stride_output_h`，`weight_bias`，`eps`。 [norm.cuh 第 379 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L379)

<a id="args-6e722114c43e37"></a> `ifndef FLASHINFER_NORM_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `input`，`weight`，`output`，`d`，`stride_input`，`stride_output`，`weight_bias`，`eps`。 [norm.cuh 第 142 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L142)

<a id="args-f2645e9d07380a"></a> `ifndef FLASHINFER_NORM_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `input`，`weight`，`output`，`d`，`stride_input`，`stride_output`，`weight_bias`，`scale`，`eps`。 [norm.cuh 第 257 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L257)

<a id="args-3c97cf87f62a83"></a> `ifndef FLASHINFER_POD_CUH_`：launch 配置为 `&config`，kernel为 `kernel`，参数起点为 `xsize`，`prefill_params`，`decode_params`，`tbAssign`。 [pod.cuh 第 435 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L435)

<a id="args-549ce2b81940e1"></a> `ifndef FLASHINFER_TRTLLM_FMHA_LSE_CUH`：launch 配置为 `&config`，kernel为 `ComputeLSEFromMDKernel`，参数起点为 `md`，`lse`，`num_heads_q`，`lse_stride_tokens`，`lse_stride_heads`，`n`。 [lse.cuh 第 69 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/lse.cuh#L69)

<a id="args-f11bd718693b78"></a> `ifndef LAUNCH_KERNEL & ifndef DISABLE_SM90_FEATURES`：launch 配置为 `config`，kernel为 `kernel`，参数起点为 `##__VA_ARGS__`。 [launch.cuh 第 51 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/kernels/launch.cuh#L51)

<a id="args-db75c1dc335412"></a> `ifndef _LIBCUDACXX_FORCE_INCLUDE_H`：launch 配置为 `&config`，kernel为 `fake_main_kernel`，参数起点为 `cuda_ret`。 [force_include.h 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L106)

<a id="args-62d9ea825272ad"></a> `ifndef __COMMON_HOST_DEVICE_H__`：launch 配置为 `&config`，kernel为 `lambda_launcher<Dims`，参数起点为 `Lambda>`，`dims`，`lambda`。 [host_device.cuh 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/common/host_device.cuh#L86)

<a id="args-cc0d26ccb96014"></a> `neg_zero`：launch 配置为 `&cfg`，kernel为 `moefinalize_allreduce_fusion_kernel_oneshot_lamport<T`，参数起点为 `NRanks`，`ResidualOut`，`NormOut`，`QuantOut`，`ScaleType>`，`params`。 [trtllm_moe_allreduce_fusion.cuh 第 1400 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L1400)

<a id="args-3222252c5750a7"></a> `neg_zero`：launch 配置为 `&cfg`，kernel为 `moereduce_allreduce_fusion_kernel_oneshot_lamport<T`，参数起点为 `NRanks`，`AllReduceOut`，`ResidualOut`，`NormOut`，`QuantOut>`，`params`。 [trtllm_moe_allreduce_fusion.cuh 第 1095 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L1095)

<a id="args-dbedf7adec1ded"></a> `neg_zero`：launch 配置为 `&kernelConfig`，kernel为 `rms_norm_kernel<T`，参数起点为 `Bias`，`Residual`，`Affine`，`false>`，`params`。 [trtllm_allreduce.cuh 第 592 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L592)

<a id="args-7a508a24fa7364"></a> `neg_zero`：launch 配置为 `&kernelConfig`，kernel为 `rms_norm_kernel<T`，参数起点为 `Bias`，`Residual`，`Affine`，`true>`，`params`。 [trtllm_allreduce.cuh 第 572 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L572)

<a id="args-cd8473572167ae"></a> `neg_zero`：launch 配置为 `&kernelConfig`，kernel为 `rms_pre_post_norm_kernel<T`，参数起点为 `Bias`，`Residual`，`Affine>`，`params`。 [trtllm_allreduce.cuh 第 575 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce.cuh#L575)

[返回cudaLaunchKernelEx 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
