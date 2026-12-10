# PORTABLE · 读具名调用的输入（25）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-f341b8ccd64eb0"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&result, n`。 [malloc_and_free.h 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/malloc_and_free.h#L70)

<a id="read-c3b911ac13c615"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&result, num_bytes`。 [nvbench_helper.cuh 第 630 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/nvbench_helper/nvbench_helper.cuh#L630)

<a id="read-dcb7b7e9782be6"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&result, s`。 [graph_ctx.cuh 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_ctx.cuh#L83)

<a id="read-341358afe3f33a"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&scale_bmm2_d, sizeof(uint32_t)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&cu_seqlens_d, sizeof(uint32_t) * cu_seqlens.size()`。 [trtllm_fmha_v2_binding.cu 第 355 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fmha_v2_binding.cu#L355)

<a id="read-789aa800c8dbb1"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&search_key.d_ptr, search_key.bytes`。 [util_allocator.cuh 第 512 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_allocator.cuh#L512)

<a id="read-b43d30049bb291"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&tbAssign, sizeof(int) * (num_sm + 2)`。 [pod.cuh 第 414 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L414)

<a id="read-3e08412c1c21fb"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&temp_storage, temp_storage_bytes`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_decoded_sizes, num_blocks * sizeof(*d_decoded_sizes)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_decoded_offsets, (num_blocks + 1) * sizeof(*d_decoded_offsets)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_decoded_out, (*h_num_decoded_total) * sizeof(RunItemT)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_relative_offsets, (*h_num_decoded_total) * sizeof(RunLengthT)`。 [catch2_test_block_run_length_decode.cu 第 356 行等 5 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L356)

<a id="read-6a959a5e44dd6a"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&tma_map_d, sizeof(CUtensorMap)`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 128 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L128)

<a id="read-9f379db5757577"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&tma_map_d, sizeof(CUtensorMap)`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 116 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L116)

<a id="read-5a7185c573601b"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&tma_map_d, sizeof(CUtensorMap)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_a, (size_t)N * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_b, (size_t)N * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, (size_t)N * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, (size_t)N * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_c, (size_t)N * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_idx, (size_t)N * sizeof(int)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_hist, BINS * sizeof(int)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, (size_t)N * K * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, (size_t)N * K * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, size`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, size`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, size_in`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, size_out`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_a, (size_t)M * K * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, (size_t)K * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_y, (size_t)M * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_a, (size_t)M * K16 * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_x, (size_t)K16 * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_a, size_a`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_b, size_b`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_c, size_c`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_b_t, size_b_t`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_q, sz`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_k, sz`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_v, sz`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_o, sz`。 [notes-v2.cu 第 2084 行等 46 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2084)

<a id="read-ed10c896e58dac"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&vram_addr[i], transfer_size`。 [nixl_object_test.cpp 第 459 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L459)

<a id="read-85bc9738299ab1"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&vram_addr[i], transfer_size`。 [nixl_gds_mt_test.cpp 第 421 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gds_mt/nixl_gds_mt_test.cpp#L421)

<a id="read-ca5427f5d2bba4"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&vram_addr[i], transfer_size`。 [nixl_gds_test.cpp 第 399 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/cuda_gds/nixl_gds_test.cpp#L399)

<a id="read-e550d9a4c88362"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&wasted_mem, wasted_size`。 [graph_real_oom.cu 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/graph_real_oom.cu#L40)

<a id="read-8d873bb5ee2aa7"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&a_device, N * sizeof(half)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&b_device, N * sizeof(half)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&c_device, N * sizeof(half)`。 [elementwise.cu 第 140 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L140)

<a id="read-e9b63ba777d43d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&d_sendbuff[i], size_bytes`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&d_recvbuff[i], size_bytes`。 [main.cc 第 161 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/main.cc#L161)

<a id="read-68d8368f2dc5fe"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&device_equal_flag, sizeof(int)`。 [tensor_compare.h 第 118 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L118)

<a id="read-14812876cfd460"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&device_equal_flag, sizeof(int)`。 [tensor_compare.h 第 117 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L117)

<a id="read-c3e0a85bb7218d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&device_equal_flag, sizeof(int)`。 [tensor_compare.h 第 118 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L118)

<a id="read-e4cf03832d43d3"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&qp_gpu_, sizeof(struct doca_gpu_dev_verbs_qp) * num_elems`。 [doca_gpunetio_high_level.cpp 第 964 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio_high_level.cpp#L964)

<a id="read-5fd4ddb04b186d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&sendbuff[i], size * sizeof(float)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&recvbuff[i], size * sizeof(float)`。 [main.cc 第 109 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L109)

<a id="read-3da01b44444211"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspaceHeuristic, workspaceSizeForHeuristics`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspace, heuristicResult_.workspaceSize`。 [cublas_helpers.cu 第 534 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L534)

<a id="read-f04cfb42f6fc7d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspaceHeuristic, workspaceSizeForHeuristics`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspace, heuristicResult_.workspaceSize`。 [cublas_helpers.cu 第 534 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/cublas_helpers.cu#L534)

<a id="read-1c6185f1d17e07"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspace_, workspace_size_`。 [handle.cu 第 181 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/handle.cu#L181)

<a id="read-7f1e2a3f785e5d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspace_, workspace_size_`。 [handle.cu 第 181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/handle.cu#L181)

<a id="read-aea9a292124e82"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&workspace_, workspace_size_`。 [handle.cu 第 181 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/handle.cu#L181)

<a id="read-a93407498ef34a"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&x_device, N * sizeof(half)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void **)&y_device, N * sizeof(half)`。 [relu.cu 第 125 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L125)

<a id="read-749d74398ed776"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dX, N * sizeof(double)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dY, N * sizeof(double)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dZ, N * sizeof(double)`。 [data_from_device_2.cu 第 51 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_2.cu#L51)

<a id="read-7ea73408ddc103"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dX, N * sizeof(double)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dY, N * sizeof(double)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dZ, N * sizeof(double)`。 [graph_use_device_data.cu 第 50 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/graph_use_device_data.cu#L50)

<a id="read-bbd03aacf56213"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dX, n * sizeof(double)`。 [data_from_device_wb.cu 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device_wb.cu#L51)

<a id="read-316e95414b7ae6"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dX, n * sizeof(double)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &dY, n * sizeof(double)`。 [data_from_device.cu 第 49 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/data_from_device.cu#L49)

<a id="read-e15b5353741a94"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_1024MB, timing_bytes`。 [test_allocator.cu 第 429 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L429)

<a id="read-ec9b4a4b2fe74a"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_in, sizeof(Key) * TILE_SIZE * g_grid_size`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_out, sizeof(Key) * TILE_SIZE * g_grid_size`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_elapsed, sizeof(clock_t) * g_grid_size`。 [example_block_radix_sort.cu 第 154 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L154)

<a id="read-88f96e91409710"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_in, sizeof(int) * BLOCK_THREADS`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_out, sizeof(int) * BLOCK_THREADS`。 [example_block_reduce_dyn_smem.cu 第 123 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce_dyn_smem.cu#L123)

<a id="read-c4b8ebfd7145be"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_in, sizeof(int) * TILE_SIZE`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_out, sizeof(int) * (TILE_SIZE + 1)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_elapsed, sizeof(clock_t)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&d_data, num_items * sizeof(int)`。 [example_block_scan.cu 第 150 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L150)

<a id="read-541e57a63252aa"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_in, sizeof(int) * TILE_SIZE`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_out, sizeof(int) * 1`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &d_elapsed, sizeof(clock_t)`。 [example_block_reduce.cu 第 122 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce.cu#L122)

<a id="read-d1ad693c2c43a5"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**) &ptr, 2 * 1024 * sizeof(unsigned int)`。 [hierarchy_smoke.cu 第 368 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L368)

<a id="read-f269e1e6b9cffa"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**)&device_ptr, elements_ * sizeof(T)`。 [utils.h 第 68 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/utils.h#L68)

<a id="read-58b372fceaa823"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**)&device_ptr, elements_ * sizeof(T)`。 [utils.h 第 68 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L68)

<a id="read-b3e687c10dc69f"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**)&ptr, bytes`。 [device_memory.h 第 61 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_memory.h#L61)

<a id="read-e232b87271bbad"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**)&ptr, bytes`。 [device_memory.h 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_memory.h#L61)

<a id="read-5e997157044e24"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `(void**)(ptr), sizeof(T) * size`。 [memoryUtils.cu 第 81 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L81)

<a id="read-6632b868ff2e50"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, bytes`。 [checked_allocator.cuh 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/checked_allocator.cuh#L141)

<a id="read-21a73300b1adb1"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, nelem*ncclSizeOfT<T>()`。 [alloc.h 第 418 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L418)

<a id="read-585ca85e99493e"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 [device_allocation.cu 第 2808 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/src/device_allocation.cu#L2808)

<a id="read-0cdfd006ed29f1"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 [ep_test.cu 第 20 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L20)

<a id="read-992255d8bbb45b"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 [device_allocation.cu 第 2777 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/device_allocation.cu#L2777)

<a id="read-30d6e2b609dee4"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 [device_allocation.cu 第 2808 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/device_allocation.cu#L2808)

<a id="read-8a6d54dee41a93"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 [allocator.cc 第 99 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L99)

<a id="read-8d2aa173dbb89b"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `ptr, size`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `&topk_idx_data, num_tokens * top_k * sizeof(int64_t)`。 [ep_bench.cu 第 164 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L164)

<a id="read-2438bd401535cc"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_syrk.cu 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L220)

<a id="read-6aa8b6db045b9d"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_syrk.cu 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/31_basic_syrk/basic_syrk.cu#L220)

<a id="read-4fb8f85cde54bc"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_trmm.cu 第 230 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/32_basic_trmm/basic_trmm.cu#L230)

<a id="read-af7ffc0eb2d232"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_gemm.cu 第 199 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L199)

<a id="read-3870b9325ab787"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_gemm.cu 第 199 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/00_basic_gemm/basic_gemm.cu#L199)

<a id="read-c0f80fe462bc06"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `reinterpret_cast<void **>(matrix), sizeof_matrix`。 [basic_trmm.cu 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/32_basic_trmm/basic_trmm.cu#L230)

<a id="read-08b7710e54cdc2"></a> `cudaMalloc`。申请指定字节的设备存储，检查返回码和生命周期。实际传入 `start_time_ptr, sizeof(unsigned long long)`。 申请指定字节的设备存储，检查返回码和生命周期。实际传入 `end_time_ptr, sizeof(unsigned long long)`。 [utils.cu 第 25 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cu#L25)

<a id="read-40bb907bdcdb7d"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&base_ptr, s, stream`。 [hashtable_linearprobing.cuh 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L105)

<a id="read-8df099cff72c44"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&base_ptr, sz, stream`。 [custom_data_interface.cu 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L184)

<a id="read-bbeac5b63547ba"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&d_redux_buffer, blocks * sizeof(*d_redux_buffer), stream`。 [parallel_for_scope.cuh 第 795 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L795)

<a id="read-3c0e9d44b21181"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&d_result, sizeof(int), stream`。 [data_place_alloc.cu 第 104 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L104)

<a id="read-3184cd4b479200"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&d_result, sizeof(int), stream`。 [data_place_vmm.cu 第 120 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L120)

<a id="read-7c808a16f3bf9d"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&device_ptr3, sizeof(int) * 2, stream`。 [is_pointer_accessible.pass.cpp 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/is_pointer_accessible.pass.cpp#L66)

<a id="read-81ef506fa7360a"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&fifoBufDev, workBytes, comm->memPool, deviceStream`。 [enqueue.cc 第 1299 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1299)

<a id="read-24ddd67a277aee"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&ptr, 33 << 20, get, stream`。 [memory_pools.cu 第 295 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resources/memory_pools.cu#L295)

<a id="read-242ab9b7d9b3c6"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&ptr, bytes, stream`。 [fused_sampler.cu 第 591 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L591)

<a id="read-0593664fd86767"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&result, size, stream`。 [green_context.cuh 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/green_context.cuh#L140)

<a id="read-d0a4e0e555a02b"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&result, size, stream`。 [places.cuh 第 505 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L505)

<a id="read-97cab32967cf15"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&th_dev_tmp_ptr, th_mem_config[1], stream`。 [launch.cuh 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L122)

<a id="read-a61a3e9aaede3e"></a> `cudaMallocAsync`。在实际流上按序申请显存，跨流消费时要建立依赖。实际传入 `&tile_state_buf, temp_bytes, stream`。 [seq_chunk_cumsum.cuh 第 215 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L215)

<a id="read-5f720403370271"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&b, N_ROWS * sizeof(double)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&A, N_ROWS * N_ROWS * sizeof(float)`。 [jacobi.cu 第 560 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L560)

<a id="read-3d959a8fe9cbd0"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&buffer, sizeof(*buffer)`。 [catch2_test_util_device.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_util_device.cu#L50)

<a id="read-e72c41aa276546"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&h_num_decoded_total, sizeof(*h_num_decoded_total)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&h_decoded_out, (*h_num_decoded_total) * sizeof(RunItemT)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&h_relative_offsets, (*h_num_decoded_total) * sizeof(RunLengthT)`。 [catch2_test_block_run_length_decode.cu 第 360 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L360)

<a id="read-518d83315dc6b6"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&host_ptr4, sizeof(int) * 2`。 [is_pointer_accessible.pass.cpp 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/is_pointer_accessible.pass.cpp#L55)

<a id="read-56a02ec7c32475"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&launch_config_info, sizeof(launch_config_test_info_t)`。 [catch2_test_vsmem.cu 第 421 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L421)

<a id="read-ac55c401adf2e4"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&m_selector, sizeof(int)`。 [catch2_radix_sort_helper.cuh 第 60 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L60)

<a id="read-4cfd1853d02957"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&m_selectors, 2 * sizeof(int)`。 [catch2_segmented_sort_helper.cuh 第 1116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_segmented_sort_helper.cuh#L1116)

<a id="read-5b49f40d73032b"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&moe_recv_counter, sizeof(int), cudaHostAllocMapped`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&moe_recv_expert_counter, sizeof(int) * NUM_MAX_LOCAL_EXPERTS, cudaHostAllocMapped`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&moe_recv_rdma_counter, sizeof(int), cudaHostAllocMapped`。 [nixl_ep.cpp 第 147 行等 3 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L147)

<a id="read-321d1576ac6130"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&pointer, sizeof(T)`。 [helpers.h 第 410 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L410)

<a id="read-b61c18a7e072b2"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&result, s`。 [graph_ctx.cuh 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_ctx.cuh#L71)

<a id="read-99a74031bac10e"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&result, size`。 [places.cuh 第 479 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L479)

<a id="read-52d6c91ef53697"></a> `cudaMallocHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `N_ROWS * sizeof(double), 0`。模板选择 `double>`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `N_ROWS * N_ROWS * sizeof(float), 0`。模板选择 `float>`。 [jacobi_cudastf.cu 第 335 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L335)

<a id="read-6fcf6cb0868f31"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&X, N * sizeof(double)`。 [managed_from_user.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/managed_from_user.cu#L65)

<a id="read-eea910122c6741"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&a, N * sizeof(int)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&b, N * sizeof(int)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&c, N * sizeof(int)`。 [for_each_canceled.pass.cpp 第 110 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L110)

<a id="read-e3d89859e40bd2"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&data, 6 * sizeof(float)`。 [mdspan_to_dlpack.pass.cpp 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/mdspan_to_dlpack/mdspan_to_dlpack.pass.cpp#L162)

<a id="read-b12ccbf110d580"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&device_buffer, sizeof(T) * problem_size`。 [host_device_comparison.h 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L97)

<a id="read-c08fef45968995"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&in_ptr, sizeof(*in_ptr)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&out_ptr, sizeof(*out_ptr)`。 [device_side_universal_vector.cu 第 50 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/device_side_universal_vector.cu#L50)

<a id="read-d37b98f7e470c7"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&managed_ptr2, sizeof(int) * 2`。 [is_pointer_accessible.pass.cpp 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/is_pointer_accessible.pass.cpp#L69)

<a id="read-791048a1e2723d"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&pointer, sizeof(T)`。 [helpers.h 第 501 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L501)

<a id="read-eb3e8eb486bcf2"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&result, size`。 [places.cuh 第 483 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L483)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
