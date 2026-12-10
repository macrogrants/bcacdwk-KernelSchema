# cudaMemcpy · 调用时的参数与作用域（1）

API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-c50bfe3e2cbd6d"></a> 调用未传显式数据参数。 [base_grouped.h 第 136 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L136)

<a id="args-8be7728f150bfe"></a> 目标为 `&clocks`，源为 `d_elapsed`，字节为 `sizeof(clock_t)`，方向为 `cudaMemcpyDeviceToHost`。 [example_block_scan.cu 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L224)

<a id="args-a8c81d35db7b0b"></a> 目标为 `&end_time_cpu`，源为 `end_time_ptr`，字节为 `sizeof(unsigned long long)`，方向为 `cudaMemcpyDeviceToHost`。 [utils.cu 第 36 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L36)

<a id="args-28c100d150201b"></a> 目标为 `&equal_flag`，源为 `device_equal_flag`，字节为 `sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [tensor_compare.h 第 154 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L154)

<a id="args-782d644f3c60b7"></a> 目标为 `&h_out`，源为 `d_out`，字节为 `sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [tu_a.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_a.cu#L44)

<a id="args-6e4cf1e67004a2"></a> 目标为 `&h_out`，源为 `d_out`，字节为 `sizeof(size_t)`，方向为 `cudaMemcpyDeviceToHost`。 [tu_b.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L42)

<a id="args-4845192e5943b4"></a> 目标为 `&identity`，源为 `workspace`，字节为 `sizeof(identity)`，方向为 `cudaMemcpyDeviceToHost`。 [tensor_reduce.h 第 238 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_reduce.h#L238)

<a id="args-9798ba1eb7063e"></a> 目标为 `&result`，源为 `recvbuff[i]`，字节为 `sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [main.cc 第 159 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L159)

<a id="args-25b40161f3c9ee"></a> 目标为 `&ret`，源为 `d_val`，字节为 `sizeof(size_t)`，方向为 `cudaMemcpyDeviceToHost`。 [kernel.cuh 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/different_architectures/kernel.cuh#L25)

<a id="args-5b9653d43fcea7"></a> 目标为 `&start_time_cpu`，源为 `start_time_ptr`，字节为 `sizeof(unsigned long long)`，方向为 `cudaMemcpyDeviceToHost`。 [utils.cu 第 35 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L35)

<a id="args-4f8f35330e4ddf"></a> 目标为 `A`，源为 `host_A.data()`，字节为 `count_A * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L333)

<a id="args-f456e1fce8936e"></a> 目标为 `B`，源为 `host_B.data()`，字节为 `count_B * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 338 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L338)

<a id="args-d102b4455885cc"></a> 目标为 `C`，源为 `host_C.data()`，字节为 `count_C * sizeof(float)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 343 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L343)

<a id="args-142f8979032a14"></a> 目标为 `C_reference`，源为 `C_cutlass`，字节为 `sizeof_C`，方向为 `cudaMemcpyDeviceToDevice`。 [basic_gemm.cu 第 342 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L342)

<a id="args-1a4af992a3332f"></a> 目标为 `a_device`，源为 `a_host`，字节为 `N * sizeof(half)`，方向为 `cudaMemcpyHostToDevice`。 [elementwise.cu 第 143 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L143)

<a id="args-8d6fb9f93d922e"></a> 目标为 `b_device`，源为 `b_host`，字节为 `N * sizeof(half)`，方向为 `cudaMemcpyHostToDevice`。 [elementwise.cu 第 150 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L150)

<a id="args-8f8a842806339b"></a> 目标为 `barrier_signal_ptrs_gpu`，源为 `barrier_signal_ptrs`，字节为 `sizeof(int*) * NUM_MAX_NVL_PEERS`，方向为 `cudaMemcpyHostToDevice`。 [nixl_ep.cpp 第 437 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L437)

<a id="args-4916174b81f54e"></a> 目标为 `buffer_ptrs_gpu`，源为 `buffer_ptrs`，字节为 `sizeof(void*) * NUM_MAX_NVL_PEERS`，方向为 `cudaMemcpyHostToDevice`。 [nixl_ep.cpp 第 436 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L436)

<a id="args-528e85d6eff81a"></a> 目标为 `c_host`，源为 `c_device`，字节为 `N * sizeof(half)`，方向为 `cudaMemcpyDeviceToHost`。 [elementwise.cu 第 185 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L185)

<a id="args-d4d37e6f35fa56"></a> 目标为 `cached_ctwi_data`，源为 `out1_data_for_copy`，字节为 `num_recv_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyDeviceToDevice`。 [ep_test.cu 第 792 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L792)

<a id="args-df73992b1af90d"></a> 目标为 `combined_output_host`，源为 `combined_output_data`，字节为 `num_tokens * hidden * 2`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 691 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L691)

<a id="args-72ebbc8c6ab2dd"></a> 目标为 `cu_seqlens_d`，源为 `cu_seqlens.data()`，字节为 `sizeof(uint32_t) * cu_seqlens.size()`，方向为 `cudaMemcpyHostToDevice`。 [trtllm_fmha_v2_binding.cu 第 364 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fmha_v2_binding.cu#L364)

<a id="args-515713ab7a1f31"></a> 目标为 `d_a`，源为 `h_a`，字节为 `size_a`，方向为 `cudaMemcpyHostToDevice`。 [utils.h 第 124 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L124)

<a id="args-5e93798bd409a0"></a> 目标为 `d_b`，源为 `h_b`，字节为 `size_b`，方向为 `cudaMemcpyHostToDevice`。 [utils.h 第 125 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L125)

<a id="args-b8f317b2db6655"></a> 目标为 `d_flags`，源为 `h_flags`，字节为 `sizeof(unsigned char) * num_items`，方向为 `cudaMemcpyHostToDevice`。 [example_device_select_flagged.cu 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_select_flagged.cu#L161)

<a id="args-d8751c24991dfc"></a> 目标为 `d_in`，源为 `h_in`，字节为 `sizeof(Key) * TILE_SIZE * g_grid_size`，方向为 `cudaMemcpyHostToDevice`。 [example_block_radix_sort.cu 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L174)

<a id="args-5c24cf0f86c06a"></a> 目标为 `d_in`，源为 `h_in`，字节为 `sizeof(int) * BLOCK_THREADS`，方向为 `cudaMemcpyHostToDevice`。 [example_block_reduce_dyn_smem.cu 第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce_dyn_smem.cu#L138)

<a id="args-2388de73cb8b9f"></a> 目标为 `d_in`，源为 `h_in`，字节为 `sizeof(int) * TILE_SIZE`，方向为 `cudaMemcpyHostToDevice`。 [example_block_scan.cu 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L171)

<a id="args-200c1e05719bae"></a> 目标为 `d_in`，源为 `h_in`，字节为 `sizeof(int) * num_items`，方向为 `cudaMemcpyHostToDevice`。 [example_device_scan.cu 第 121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_scan.cu#L121)

<a id="args-19ce83a87c1ade"></a> 目标为 `d_sendbuff`，源为 `h_data`，字节为 `size_bytes`，方向为 `cudaMemcpyHostToDevice`。 [main.cu 第 184 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/01_allreduce_lsa/main.cu#L184)

<a id="args-dbeeb118d42fdc"></a> 目标为 `d_sendbuff`，源为 `h_sendbuff`，字节为 `size_bytes`，方向为 `cudaMemcpyHostToDevice`。 [main.cu 第 185 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/02_alltoall_gin/main.cu#L185)

<a id="args-4b1a232926c8ea"></a> 目标为 `d_sendbuff[i]`，源为 `h_sendbuff[i]`，字节为 `size_bytes`，方向为 `cudaMemcpyHostToDevice`。 [main.cc 第 168 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/main.cc#L168)

<a id="args-227abd8057d806"></a> 目标为 `data()`，源为 `ptr`，字节为 `bytes()`，方向为 `cudaMemcpyDeviceToDevice`。 [device_allocation.cu 第 526 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/device_allocation.cu#L526)

<a id="args-8585887c68fd0e"></a> 目标为 `data()`，源为 `ptr`，字节为 `bytes()`，方向为 `cudaMemcpyHostToDevice`。 [device_allocation.cu 第 541 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/device_allocation.cu#L541)

<a id="args-578c1759be5948"></a> 目标为 `device_equal_flag`，源为 `&equal_flag`，字节为 `sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [tensor_compare.h 第 122 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L122)

<a id="args-4a3a1d7bdf17be"></a> 目标为 `dst`，源为 `src`，字节为 `bytes`，方向为 `kind`。 [device_memory.h 第 103 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_memory.h#L103)

<a id="args-24784c5a3e9bb8"></a> 目标为 `expert_outputs_data`，源为 `expert_outputs_host`，字节为 `num_recv_tokens * hidden * 2`，方向为 `cudaMemcpyHostToDevice`。 [ep_test.cu 第 656 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L656)

<a id="args-9ea41d098913a4"></a> 目标为 `first_combine_output`，源为 `comb_out_data`，字节为 `num_tokens * hidden * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 761 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L761)

<a id="args-c37c911d1ef0a8"></a> 目标为 `first_dispatch_output0`，源为 `out0_data`，字节为 `num_recv_tokens * hidden * sizeof(uint16_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 746 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L746)

<a id="args-0bbf89889eed63"></a> 目标为 `first_dispatch_output1`，源为 `out1_data`，字节为 `num_recv_tokens * top_k * sizeof(float)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 750 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L750)

<a id="args-534f6fe6903d51"></a> 目标为 `first_dispatch_output2`，源为 `out2_data`，字节为 `num_recv_tokens * top_k * sizeof(int64_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 754 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L754)

<a id="args-eb06a7d10cb092"></a> 目标为 `gpu_buffer`，源为 `host_buffer`，字节为 `size`，方向为 `cudaMemcpyHostToDevice`。 [nixl_gds_test.cpp 第 144 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/cuda_gds/nixl_gds_test.cpp#L144)

<a id="args-1e63f1b0bf670a"></a> 目标为 `gpu_ctx_ptr`，源为 `&gpu_ctx`，字节为 `sizeof(gpu_ctx)`，方向为 `cudaMemcpyHostToDevice`。 [nixl_ep.cpp 第 1301 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L1301)

<a id="args-bb976c92053cf2"></a> 目标为 `h_c`，源为 `d_c`，字节为 `size_c`，方向为 `cudaMemcpyDeviceToHost`。 [utils.h 第 132 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L132)

<a id="args-6136daa29f2aa6"></a> 目标为 `h_c_ref`，源为 `d_c_ref`，字节为 `size_c`，方向为 `cudaMemcpyDeviceToHost`。 [utils.h 第 133 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L133)

<a id="args-baae4b9164bcf6"></a> 目标为 `h_data`，源为 `d_recvbuff`，字节为 `size_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [main.cu 第 227 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/01_allreduce_lsa/main.cu#L227)

<a id="args-a19e7061e3a864"></a> 目标为 `h_elapsed`，源为 `d_elapsed`，字节为 `sizeof(clock_t) * g_grid_size`，方向为 `cudaMemcpyDeviceToHost`。 [example_block_radix_sort.cu 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L216)

<a id="args-d83c3157504bb4"></a> 目标为 `h_recvbuff`，源为 `d_recvbuff`，字节为 `size_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [main.cu 第 234 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/06_device_api/02_alltoall_gin/main.cu#L234)

<a id="args-49584c6406ef8b"></a> 目标为 `h_recvbuff[i]`，源为 `d_recvbuff[i]`，字节为 `size_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [main.cc 第 217 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/main.cc#L217)

<a id="args-0e8389ea8d1555"></a> 目标为 `h_result`，源为 `d_recvbuff`，字节为 `size_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [main.cc 第 151 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/05_symmetric_memory/01_allreduce/main.cc#L151)

<a id="args-843ece7545ca8a"></a> 目标为 `h_result`，源为 `d_recvbuff`，字节为 `sizeof(float) * count`，方向为 `cudaMemcpyDeviceToHost`。 [main.cc 第 145 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/04_user_buffer_registration/01_allreduce/main.cc#L145)

<a id="args-a799cd390e5aad"></a> 目标为 `host_buffer`，源为 `gpu_buffer`，字节为 `size`，方向为 `cudaMemcpyDeviceToHost`。 [nixl_gds_test.cpp 第 168 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/cuda_gds/nixl_gds_test.cpp#L168)

<a id="args-403485210d7385"></a> 目标为 `host_cutlass.data()`，源为 `C_cutlass`，字节为 `sizeof_C`，方向为 `cudaMemcpyDeviceToHost`。 [basic_gemm.cu 第 397 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L397)

<a id="args-cace221aa41ee9"></a> 目标为 `host_reference.data()`，源为 `C_reference`，字节为 `sizeof_C`，方向为 `cudaMemcpyDeviceToHost`。 [basic_syrk.cu 第 411 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L411)

<a id="args-9734d0e769d764"></a> 目标为 `input0_data`，源为 `input_host`，字节为 `num_tokens * hidden * 2`，方向为 `cudaMemcpyHostToDevice`。 [ep_test.cu 第 401 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L401)

<a id="args-e8354ed7ddf1b5"></a> 目标为 `mask_buffer_ptr + remote_rank`，源为 `&mask`，字节为 `sizeof(int)`，方向为 `cudaMemcpyHostToDevice`。 [nixl_ep.cpp 第 468 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L468)

<a id="args-1c66db9ea759bc"></a> 目标为 `output_host`，源为 `output0_data`，字节为 `num_local_experts * config.max_tokens_per_rank * nRanks * hidden * 2`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 459 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L459)

<a id="args-cc0f2a28174d1a"></a> 目标为 `output_host`，源为 `output0_data`，字节为 `num_recv_tokens * hidden * 2`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 508 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L508)

<a id="args-23256341228719"></a> 目标为 `params.scale_bmm2_d`，源为 `&params.scale_bmm2`，字节为 `sizeof(uint32_t)`，方向为 `cudaMemcpyHostToDevice`。 [trtllm_fmha_v2_binding.cu 第 212 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fmha_v2_binding.cu#L212)

<a id="args-190a19fac49e3a"></a> 目标为 `ptr`，源为 `data()`，字节为 `bytes()`，方向为 `cudaMemcpyDeviceToHost`。 [device_allocation.cu 第 556 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/device_allocation.cu#L556)

<a id="args-19fa93c5fefab5"></a> 目标为 `ptr_A`，源为 `host_ptr_A.data()`，字节为 `batch_count * sizeof(float*)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 386 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L386)

<a id="args-4019159deefc1f"></a> 目标为 `ptr_B`，源为 `host_ptr_B.data()`，字节为 `batch_count * sizeof(float*)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 391 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L391)

<a id="args-6e2b3ef95fbd94"></a> 目标为 `ptr_C`，源为 `host_ptr_C.data()`，字节为 `batch_count * sizeof(float*)`，方向为 `cudaMemcpyHostToDevice`。 [batched_gemm.cu 第 396 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L396)

<a id="args-e337aa33d885de"></a> 目标为 `recv_count_host`，源为 `local_tensor0_data`，字节为 `num_local_experts * sizeof(int)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 438 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L438)

<a id="args-0635d467aa0529"></a> 目标为 `recv_topk_idx_host`，源为 `output2_data`，字节为 `num_recv_tokens * top_k * sizeof(int64_t)`，方向为 `cudaMemcpyDeviceToHost`。 [ep_test.cu 第 546 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L546)

[返回cudaMemcpy 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
