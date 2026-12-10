# cudaMemsetAsync · 调用时的参数与作用域（1）

把逐字节填充排入给定流，跨流使用时需显式依赖。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-aa1aa050ed0c7d"></a> 调用未传显式数据参数。 [workspace.h 第 85 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/workspace.h#L85)

<a id="args-d03faaf500b101"></a> 目标为 `barrier_signal_ptrs[nvl_rank]`，字节值为 `0`，字节数为 `barrier_signal_bytes`，流为 `comm_stream`。 [nixl_ep.cpp 第 137 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L137)

<a id="args-f0fc4980fe4a29"></a> 目标为 `d_result`，字节值为 `0`，字节数为 `sizeof(int)`，流为 `stream`。 [data_place_vmm.cu 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L121)

<a id="args-a8157d12bc575f"></a> 目标为 `d_sum`，字节值为 `0`，字节数为 `sizeof(double)`，流为 `stream`。 [jacobi.cu 第 324 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L324)

<a id="args-e5e2617e7295cc"></a> 目标为 `d_sum.data_handle()`，字节值为 `0`，字节数为 `sizeof(double)`，流为 `stream`。 [jacobi_cudastf.cu 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L234)

<a id="args-7cb517868021d7"></a> 目标为 `d_x`，字节值为 `0`，字节数为 `sizeof(double) * N_ROWS`，流为 `stream1`。 [jacobi.cu 第 602 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L602)

<a id="args-0b87208b180a27"></a> 目标为 `d_x.data_handle()`，字节值为 `0`，字节数为 `sizeof(double) * N_ROWS`，流为 `stream`。 [jacobi_cudastf.cu 第 384 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L384)

<a id="args-47c141148aa76f"></a> 目标为 `d_x_new`，字节值为 `0`，字节数为 `sizeof(double) * N_ROWS`，流为 `stream1`。 [jacobi.cu 第 603 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L603)

<a id="args-be68513550455e"></a> 目标为 `d_x_new.data_handle()`，字节值为 `0`，字节数为 `sizeof(double) * N_ROWS`，流为 `stream`。 [jacobi_cudastf.cu 第 388 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L388)

<a id="args-f8b118d5000c58"></a> 目标为 `lse`。 [nvfp4_attention_sm120_binding.cu 第 298 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L298)

<a id="args-18c6d5906be85a"></a> 目标为 `lse.data_ptr()`，字节值为 `0`，字节数为 `numel(lse) * get_element_size(lse)`，流为 `stream`。 [nvfp4_attention_sm120_binding.cu 第 296 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L296)

<a id="args-d25db4336c3148"></a> 目标为 `out`。 [nvfp4_attention_sm120_binding.cu 第 295 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L295)

<a id="args-48ab5e79a4f23f"></a> 目标为 `out.data_ptr()`，字节值为 `0`，字节数为 `numel(out) * get_element_size(out)`，流为 `stream`。 [nvfp4_attention_sm120_binding.cu 第 293 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nvfp4_attention_sm120/nvfp4_attention_sm120_binding.cu#L293)

<a id="args-dae16a7488e55f"></a> 目标为 `params.barrier`，字节值为 `0`，字节数为 `2 * ctas_per_col * sizeof(int32_t)`，流为 `stream`。 [rmsnorm_silu.cu 第 109 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rmsnorm_silu.cu#L109)

<a id="args-1222feac7b1218"></a> 目标为 `per_expert_token_counts`，字节值为 `0`，字节数为 `experts_per_rank * sizeof(int32_t)`，流为 `stream`。 [hybridep_adapter.cu 第 327 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybridep_adapter.cu#L327)

<a id="args-e313cef3a77993"></a> 目标为 `rankPtr`，字节值为 `0`，字节数为 `workspace.size(1)`，流为 `stream`。 [trtllm_moe_alltoall.cu 第 107 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_moe_alltoall.cu#L107)

<a id="args-55bc5648aeb499"></a> 目标为 `reinterpret_cast<void*>(input_ptr)`，字节值为 `0x0`，字节数为 `sizeof(half) * static_cast<size_t>(num_tokens) * static_cast<size_t>(hidden_size)`，流为 `stream`。 [moe_utils_binding.cu 第 227 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/moe_utils_binding.cu#L227)

<a id="args-200b90d6a657c4"></a> 目标为 `rngStates.data_handle()`，字节值为 `0`，字节数为 `plan->gridSize * THREAD_N * sizeof(curandState)`，流为 `stream`。 [MonteCarlo_kernel.cu 第 187 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/5_Domain_Specific/MonteCarloMultiGPU_cudastf/MonteCarlo_kernel.cu#L187)

<a id="args-1acfde9cfff50a"></a> 目标为 `task_map_ptr`，字节值为 `0xFF`，字节数为 `task_map_len * 4 * sizeof(int)`，流为 `stream`。 [entry.cc 第 78 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/group_gemm/cp_async/entry.cc#L78)

<a id="args-c40fc6d27e4b4b"></a> 目标为 `workspace`，字节值为 `0`，字节数为 `NUM_WORKSPACE_BYTES`，流为 `comm_stream`。 [nixl_ep.cpp 第 143 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L143)

<a id="args-e0a8f3dda9a8de"></a> `AllToAllChannelCommunicator`：目标为 `backwardRecvRankLocalIndices`，字节值为 `-1`，字节数为 `maxTokenCountPerRank * maxSendRanksPerToken * sizeof(int)`，流为 `stream`。 [trtllm_alltoall.cuh 第 834 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L834)

<a id="args-b20681e83d7b20"></a> `AllToAllChannelCommunicator`：目标为 `localGatherIndices`，字节值为 `-1`，字节数为 `maxTokenCountPerRank * worldInfo.epSize * sizeof(int)`，流为 `stream`。 [trtllm_alltoall.cuh 第 828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L828)

<a id="args-8c719a3c166580"></a> `AllToAllChannelCommunicator`：目标为 `recvRankCountCumSum`，字节值为 `0`，字节数为 `sizeof(int) * worldInfo.epSize`，流为 `stream`。 [trtllm_alltoall.cuh 第 825 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L825)

<a id="args-1b9bdee3b12d9f"></a> `AllToAllChannelCommunicator`：目标为 `recvRankLocalIndices`，字节值为 `-1`，字节数为 `maxTokenCountPerRank * worldInfo.epSize * sizeof(int)`，流为 `stream`。 [trtllm_alltoall.cuh 第 832 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L832)

<a id="args-61a22fac578c75"></a> `AllToAllChannelCommunicator`：目标为 `sendRankCountCumSum`，字节值为 `0`，字节数为 `sizeof(int) * worldInfo.epSize`，流为 `stream`。 [trtllm_alltoall.cuh 第 823 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L823)

<a id="args-f4148b23f9e0f3"></a> `AllToAllChannelCommunicator`：目标为 `sendRankLocalIndices`，字节值为 `-1`，字节数为 `maxTokenCountPerRank * maxSendRanksPerToken * sizeof(int)`，流为 `stream`。 [trtllm_alltoall.cuh 第 830 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L830)

<a id="args-acffa735c8de57"></a> `Arguments`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [gemm.h 第 421 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm.h#L421)

<a id="args-dbc4cdb3e0d83e"></a> `B2bImplicitGemmConvolution`：目标为 `workspace`，字节值为 `0`，字节数为 `get_workspace_size(args)`，流为 `stream`。 [b2b_implicit_gemm_convolution.h 第 209 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/device/b2b_implicit_gemm_convolution.h#L209)

<a id="args-a61b280dc1120e"></a> `DispatchTopK`：目标为 `allocations[0]`，字节值为 `0`，字节数为 `static_cast<char*>(allocations[2]) - static_cast<char*>(allocations[0])`，流为 `stream`。 [dispatch_topk.cuh 第 343 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L343)

<a id="args-22a860ef07d126"></a> `DistributedGemmState`：目标为 `reinterpret_cast<void *>(state_.params_array[iteration].distributed.peer_flag_ptr_)`，字节值为 `0b11111111`，字节数为 `sizeof(ElementFlag)`，流为 `stream`。 [dist_gemm_universal_wrapper.hpp 第 589 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/experimental/distributed/device/dist_gemm_universal_wrapper.hpp#L589)

<a id="args-c5e9b2db9d9d86"></a> `GridQueue`：目标为 `d_counters + DRAIN`，字节值为 `0`，字节数为 `sizeof(OffsetT)`，流为 `stream`。 [grid_queue.cuh 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_queue.cuh#L121)

<a id="args-98d7f8ded0e763"></a> `GridQueue`：目标为 `d_counters + FILL`，字节值为 `0`，字节数为 `sizeof(OffsetT)`，流为 `stream`。 [grid_queue.cuh 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_queue.cuh#L134)

<a id="args-f9514867beded0"></a> `ImplicitGemmConvolution`：目标为 `workspace`，字节值为 `0`，字节数为 `get_workspace_size(args)`，流为 `stream`。 [implicit_gemm_convolution.h 第 270 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution.h#L270)

<a id="args-03df87aa49ceb4"></a> `ImplicitGemmConvolutionFusion`：目标为 `workspace`，字节值为 `0`，字节数为 `get_workspace_size(args)`，流为 `stream`。 [implicit_gemm_convolution_fusion.h 第 180 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/device/implicit_gemm_convolution_fusion.h#L180)

<a id="args-f9e22673ab4d95"></a> `ModOp`：目标为 `d_decoded_offsets`，字节值为 `0`，字节数为 `sizeof(d_decoded_offsets[0])`。 [catch2_test_block_run_length_decode.cu 第 368 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L368)

<a id="args-f23f0fdc997258"></a> `Params`：目标为 `barrier_workspace`，字节值为 `0`，字节数为 `barrier_workspace_bytes`，流为 `stream`。 [gemm_universal_streamk.h 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_universal_streamk.h#L411)

<a id="args-77f754d5ca25cb"></a> `Params`：目标为 `params.dQ_acc`，字节值为 `0`，字节数为 `params.dQ_acc_size`，流为 `stream`。 [fmha_device_bwd.hpp 第 256 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/88_hopper_fmha/device/fmha_device_bwd.hpp#L256)

<a id="args-3a6aacf75a9642"></a> `Params`：目标为 `params.fmha_params.epilogue.ptr_o`，字节值为 `0`，字节数为 `sizeof(typename Kernel::ElementOut) * H * D_latent * B`，流为 `stream`。 [sm100_mla.hpp 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L288)

<a id="args-2db0d451e30cab"></a> `Params`：目标为 `workspace`，字节值为 `0`，字节数为 `workspace_size`，流为 `stream`。 [sm90_sparse_gemm_compressor_legacy.hpp 第 348 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/transform/device/sm90_sparse_gemm_compressor_legacy.hpp#L348)

<a id="args-6b2b78aef560c9"></a> `Params`：目标为 `ws`，字节值为 `0`，字节数为 `total_bytes`，流为 `stream`。 [sm100_mla.hpp 第 298 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/sm100_mla.hpp#L298)

<a id="args-c6f54780fdc85b"></a> `Params`：目标为 `ws`，字节值为 `0`，字节数为 `workspace_size`。 [sm100_fmha_mla_tma_warpspecialized.hpp 第 449 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/kernel/sm100_fmha_mla_tma_warpspecialized.hpp#L449)

<a id="args-89ca5f583440fe"></a> `PassConfig`：目标为 `d_bins`，字节值为 `0`，字节数为 `num_passes * RADIX_DIGITS * sizeof(OffsetT)`，流为 `stream`。 [dispatch_radix_sort.cuh 第 692 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L692)

<a id="args-fbb2e77b79de62"></a> `PassConfig`：目标为 `d_ctrs`，字节值为 `0`，字节数为 `num_portions * num_passes * sizeof(AtomicOffsetT)`，流为 `stream`。 [dispatch_radix_sort.cuh 第 686 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L686)

<a id="args-80bf3e15432ed7"></a> `PassConfig`：目标为 `d_lookback`，字节值为 `0`，字节数为 `num_blocks * RADIX_DIGITS * sizeof(AtomicOffsetT)`，流为 `stream`。 [dispatch_radix_sort.cuh 第 785 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L785)

<a id="args-87a7955f11613a"></a> `Rank2K`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [rank_2k.h 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_2k.h#L253)

<a id="args-13e7133c76dde6"></a> `RankK`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [rank_k.h 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/rank_k.h#L230)

<a id="args-80defeb5ff8b87"></a> `Result`：目标为 `exclusive_workspace_ptr_arr[device_idx]`，字节值为 `0`，字节数为 `exclusive_workspace_size`，流为 `stream_arr[device_idx]`。 [65_distributed_gemm.cu 第 663 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/65_distributed_gemm/65_distributed_gemm.cu#L663)

<a id="args-24fe7d8c3d8ac7"></a> `SparseGemmWithAbsmax`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [gemm_sparse_with_absmax.h 第 253 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_sparse_with_absmax.h#L253)

<a id="args-7fa51abb823d56"></a> `SwigluStepAdaptor`：目标为 `fc1_fp4_act_scale_`，字节值为 `weight_block_scale_value_int`，字节数为 `max_size`，流为 `stream`。 [cutlass_fused_moe_kernels.cuh 第 4182 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L4182)

<a id="args-e67a6412e630f9"></a> `SwigluStepAdaptor`：目标为 `final_output`，字节值为 `0x0`，字节数为 `sizeof(OutputType) * num_rows * unpadded_hidden_size`，流为 `stream`。 [cutlass_fused_moe_kernels.cuh 第 3327 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L3327)

<a id="args-fb16f4e1552bc7"></a> `Symm`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [symm.h 第 260 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/symm.h#L260)

<a id="args-8c15c88a3d0b8c"></a> `TripleChevronFactory`：目标为 `dst`，字节值为 `value`，字节数为 `num_bytes`，流为 `stream`。 [cuda_runtime.cuh 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/launcher/cuda_runtime.cuh#L78)

<a id="args-3a56e8c6ec2d7b"></a> `Trmm`：目标为 `workspace`，字节值为 `0`，字节数为 `bytes`，流为 `stream`。 [trmm.h 第 418 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/trmm.h#L418)

<a id="args-2fee185c6daa23"></a> `UniversalParamsBase`：目标为 `semaphore`，字节值为 `0`，字节数为 `workspace_bytes`，流为 `stream`。 [params_universal_base.h 第 193 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/params_universal_base.h#L193)

<a id="args-11482b60ebc999"></a> `UniversalParamsBase`：目标为 `static_cast<int *>(workspace)`，字节值为 `0`，字节数为 `workspace_bytes`，流为 `stream`。 [params_universal_base.h 第 184 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/params_universal_base.h#L184)

<a id="args-f1f12bf8715e2e"></a> `WorkspaceCache`：目标为 `c.counter`，字节值为 `0`，字节数为 `static_cast<size_t>(new_max) * sizeof(int32_t)`，流为 `stream`。 [fused_sampler_temperature.cu 第 423 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L423)

<a id="args-c12ace2927d592"></a> `WorkspaceCache`：目标为 `counter`。 [fused_sampler_temperature.cu 第 426 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L426)

<a id="args-3f351e2ac6aa93"></a> `ctxType`：目标为 `d_within_range`，字节值为 `true`，字节数为 `sizeof(bool)`，流为 `stream`。 [memoryUtils.cu 第 910 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L910)

<a id="args-e3bf1a2f907be5"></a> `hash_cache_key`：目标为 `infoPtr`，字节值为 `0`，字节数为 `senderInfoSize + receiverInfoSize`，流为 `stream`。 [helixAllToAll.cu 第 633 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L633)

<a id="args-49ef7cd9b2e836"></a> `hash_cache_key`：目标为 `local_workspace_ptr`，字节值为 `0xFF`，字节数为 `fifoSize`，流为 `stream`。 [helixAllToAll.cu 第 629 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L629)

<a id="args-0a3582660f4c5a"></a> `hashtable_stream_interface`：目标为 `base_ptr`，字节值为 `0xff`，字节数为 `s`，流为 `stream`。 [hashtable_linearprobing.cuh 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L109)

<a id="args-89ff8f8ad72277"></a> `hybrid_ep`：目标为 `d_wt`，字节值为 `0`，字节数为 `WT_TOTAL * sizeof(warp_timing_entry_t)`，流为 `stream`。 [hybrid_ep.cuh 第 4502 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4502)

<a id="args-26c14dc852be6c"></a> `hybrid_ep`：目标为 `preprocessing_tmp`，字节值为 `0`，字节数为 `preprocessing_tmp_sz`，流为 `stream`。 [hybrid_ep.cuh 第 4400 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4400)

<a id="args-47a6680901f243"></a> `if !defined(__CUDACC_RTC__)`：目标为 `workspace`，字节值为 `0`，字节数为 `workspace_size`，流为 `stream`。 [workspace.h 第 72 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/workspace.h#L72)

<a id="args-b680a599c0163a"></a> `if !defined(__CUDACC_RTC__) & alternate(if defined(CUTLASS_ENABLE_CUDA_HOST_ADAPTER) && CUTLASS_ENABLE_CUDA_HOST_ADAPTER) else`：目标为 `workspace`，字节值为 `0`，字节数为 `workspace_size`，流为 `stream`。 [workspace.h 第 82 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/workspace.h#L82)

[返回cudaMemsetAsync 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
