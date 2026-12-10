# PORTABLE · 读具名调用的输入（16）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-d9b19e08409a10"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `g_tma_a`。 释放对应分配的设备指针。实际传入 `g_tma_b`。 [hgemm_wgmma_fp32acc_stages_tn.cu 第 327 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp32acc_stages_tn.cu#L327)

<a id="read-57c70eb5ed9f9f"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `g_tma_a`。 释放对应分配的设备指针。实际传入 `g_tma_b`。 [hgemm_wgmma_fp16acc_stages_tn.cu 第 304 行等 4 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/wgmma/hgemm_wgmma_fp16acc_stages_tn.cu#L304)

<a id="read-5354dd39f00641"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `global_buffer`。 [pipeline_arrive_on.pass.cpp 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L204)

<a id="read-d05e1f0f60d6f8"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `in_ptr`。 释放对应分配的设备指针。实际传入 `out_ptr`。 [device_side_universal_vector.cu 第 69 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/device_side_universal_vector.cu#L69)

<a id="read-af88e61d72d4d9"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `object`。 [helpers.h 第 513 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L513)

<a id="read-c1d0b864e7f41e"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `p`。 [cluster_launch.cu 第 53 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L53)

<a id="read-d0850eaebe2024"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `p`。 [cluster_launch.cu 第 53 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/cluster_launch/cluster_launch.cu#L53)

<a id="read-2efd1d4470e9cf"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `plan->workBufPersistent`。 [enqueue.cc 第 1426 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L1426)

<a id="read-c534a908fe1a7a"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `pointer_`。 [device_allocation.cu 第 367 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/profiler/src/device_allocation.cu#L367)

<a id="read-67c207a7cff149"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `pointer_`。 [device_allocation.cu 第 337 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/device_allocation.cu#L337)

<a id="read-f7985a07e4d02b"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `pointer_`。 [device_allocation.cu 第 367 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/device_allocation.cu#L367)

<a id="read-185651764b880d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [test_transfer.cpp 第 89 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/test_transfer.cpp#L89)

<a id="read-673f5bc27edde6"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [hierarchy_smoke.cu 第 377 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/hierarchy/hierarchy_smoke.cu#L377)

<a id="read-f1f15333c8e6c3"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [ep_test.cu 第 24 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L24)

<a id="read-d63fb75dae4126"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [device_memory.h 第 86 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_memory.h#L86)

<a id="read-f85605b13c184b"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [memoryUtils.cu 第 122 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/common/memoryUtils.cu#L122)

<a id="read-5cb9c9e18c0a02"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [places.cuh 第 537 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L537)

<a id="read-f7074db95dc6de"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [nvbench_helper.cuh 第 644 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/nvbench_helper/nvbench_helper.cuh#L644)

<a id="read-9dbcbb0c819940"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [single_write_test.cu 第 117 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L117)

<a id="read-42df53f690e7b9"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [global_device_vector.cu 第 14 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/global_device_vector.cu#L14)

<a id="read-0e72614304a8fe"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [test_util.h 第 712 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_util.h#L712)

<a id="read-2a3d0aff917d3e"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [alloc.h 第 536 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L536)

<a id="read-1859a3b5b18af9"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [device_memory.h 第 86 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_memory.h#L86)

<a id="read-2d2ba4bf3f8eb2"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 [allocator.cc 第 129 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L129)

<a id="read-e9573a401cdffc"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `ptr`。 释放对应分配的设备指针。实际传入 `topk_data`。 [ep_bench.cu 第 168 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L168)

<a id="read-0b69384334608b"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `qp_gpu`。 [doca_gpunetio_high_level.cpp 第 979 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio_high_level.cpp#L979)

<a id="read-8e87b140b24bdb"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `scale_bmm2_d`。 释放对应分配的设备指针。实际传入 `cu_seqlens_d`。 [trtllm_fmha_v2_binding.cu 第 424 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fmha_v2_binding.cu#L424)

<a id="read-996305decc5a84"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `sendbuff[i]`。 释放对应分配的设备指针。实际传入 `recvbuff[i]`。 [main.cc 第 184 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/03_collectives/01_allreduce/main.cc#L184)

<a id="read-745cb7e37dbd2b"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `storage`。 [test_backend.cu 第 145 行等 3 处](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L145)

<a id="read-abc9a333f3c11c"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `temp_storage`。 释放对应分配的设备指针。实际传入 `d_decoded_sizes`。 释放对应分配的设备指针。实际传入 `d_decoded_offsets`。 释放对应分配的设备指针。实际传入 `d_decoded_out`。 释放对应分配的设备指针。实际传入 `d_relative_offsets`。 [catch2_test_block_run_length_decode.cu 第 443 行等 5 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L443)

<a id="read-bcf80cf8f92d2c"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `vram_addr[i]`。 [nixl_object_test.cpp 第 819 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/object/nixl_object_test.cpp#L819)

<a id="read-486e3d296c4086"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `vram_addr[i]`。 [nixl_gds_mt_test.cpp 第 746 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gds_mt/nixl_gds_mt_test.cpp#L746)

<a id="read-fa9a57edc2cf9a"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `vram_addr[i]`。 [nixl_gds_test.cpp 第 719 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/cuda_gds/nixl_gds_test.cpp#L719)

<a id="read-e11fcf5f1e88d5"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspaceHeuristic`。 [cublas_helpers.cu 第 548 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/cublas_helpers.cu#L548)

<a id="read-99ffd18f2a7b5f"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspaceHeuristic`。 [cublas_helpers.cu 第 548 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/cublas_helpers.cu#L548)

<a id="read-747181895867b2"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace_`。 [handle.cu 第 84 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/handle.cu#L84)

<a id="read-05cc23a3d4318e"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace_`。 [handle.cu 第 84 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/handle.cu#L84)

<a id="read-2c84fb03374a2e"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `workspace_`。 [handle.cu 第 84 行等 2 处](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/src/handle.cu#L84)

<a id="read-6748b9612af7d8"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `x_device`。 释放对应分配的设备指针。实际传入 `y_device`。 [relu.cu 第 256 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/relu.cu#L256)

<a id="read-7c87b6d76506eb"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `(void *)iov.addr, 0`。 [nixl_worker.cpp 第 492 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/benchmark/nixlbench/src/worker/nixl/nixl_worker.cpp#L492)

<a id="read-23a147c3870235"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `d_redux_buffer, stream`。 [parallel_for_scope.cuh 第 805 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/parallel_for_scope.cuh#L805)

<a id="read-88af9fb168b105"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `d_result, stream`。 [data_place_alloc.cu 第 118 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_alloc.cu#L118)

<a id="read-22eaa8ea346d49"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `d_result, stream`。 [data_place_vmm.cu 第 134 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/data_place_vmm.cu#L134)

<a id="read-67bf70d10871eb"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `instance.base, stream`。 [custom_data_interface.cu 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L210)

<a id="read-8d514980c28493"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `local_desc.addr, stream`。 [hashtable_linearprobing.cuh 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L131)

<a id="read-243a52237b3697"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `obj->devObj, stream`。 在传入流上把存储归还内存池。实际传入 `pool->pages->devObjs, stream`。 在传入流上把存储归还内存池。实际传入 `devObj, stream`。 [allocator.cc 第 298 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/allocator.cc#L298)

<a id="read-413bda416031dc"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `ptr, stream`。 [fused_sampler.cu 第 596 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler.cu#L596)

<a id="read-e79ee444bb9ab6"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `ptr, stream`。 [green_context.cuh 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/green_context.cuh#L149)

<a id="read-2f35109f975045"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `ptr, stream`。 [places.cuh 第 558 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L558)

<a id="read-2986651b5c72b0"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `th_dev_tmp_ptr, stream`。 [launch.cuh 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/launch.cuh#L134)

<a id="read-28f32eec8f3555"></a> `cudaFreeAsync`。在传入流上把存储归还内存池。实际传入 `tile_state_buf, stream`。 [seq_chunk_cumsum.cuh 第 235 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/seq_chunk_cumsum.cuh#L235)

<a id="read-626e94c3db3460"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&result`。 [graph_ctx.cuh 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/graph_ctx.cuh#L74)

<a id="read-8fa571f6fe9bc3"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void*) success_hptr`。 [pipeline_arrive_on.pass.cpp 第 205 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L205)

<a id="read-48386912c3a138"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `A`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `b`。 [jacobi.cu 第 632 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L632)

<a id="read-33351099fa5cde"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `b`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `A`。 [jacobi_cudastf.cu 第 338 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi_cudastf.cu#L338)

<a id="read-46936c6e7b8a9f"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `buffer`。 [catch2_test_util_device.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_util_device.cu#L53)

<a id="read-08cf93575a50bb"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `const_cast<int*>(moe_recv_counter)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `const_cast<int*>(moe_recv_expert_counter)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `const_cast<int*>(moe_recv_rdma_counter)`。 [nixl_ep.cpp 第 333 行等 3 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L333)

<a id="read-7743c600242a62"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ep_group->ht_buffers.dispatch_expert_output_scaling_factor_buffer_ptrs`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ep_group->ht_buffers.host_ptr_block`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ep_group->ht_buffers.peer_ipc_base_ptrs`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `handle->hybridep.num_tokens_for_experts_host`。 [nccl_ep.cc 第 614 行等 4 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L614)

<a id="read-2b6cca2332d819"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `h_num_decoded_total`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `h_decoded_out`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `h_relative_offsets`。 [catch2_test_block_run_length_decode.cu 第 447 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_run_length_decode.cu#L447)

<a id="read-ea00ecf4397f43"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `instance.base`。 [custom_data_interface.cu 第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/custom_data_interface.cu#L206)

<a id="read-b278534ca6142c"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `launch_config_info`。 [catch2_test_vsmem.cu 第 448 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L448)

<a id="read-4092a9dea95d9c"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `local_desc.addr`。 [hashtable_linearprobing.cuh 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/hashtable_linearprobing.cuh#L127)

<a id="read-d4fa84c63e335f"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `m_selector`。 [catch2_radix_sort_helper.cuh 第 65 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_radix_sort_helper.cuh#L65)

<a id="read-a884664b449244"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `m_selectors`。 [catch2_segmented_sort_helper.cuh 第 1121 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_segmented_sort_helper.cuh#L1121)

<a id="read-90292df34c263a"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ptr`。 [places.cuh 第 533 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/places.cuh#L533)

<a id="read-24a88f61849fa1"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ptr`。 [alloc.h 第 145 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/alloc.h#L145)

<a id="read-84f51d91f32f5b"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `pv`。 [utility.cuh 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/common/utility.cuh#L72)

<a id="read-19ecc21f96d1a0"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `pv`。 [utility.cuh 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/common/utility.cuh#L49)

<a id="read-e49452a8f5c191"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `rec_data`。 [ep_bench.cu 第 2275 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_bench.cu#L2275)

<a id="read-1ae613e8dea0b6"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `recv_counter_data`。 [ep_test.cu 第 926 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/ep_test.cu#L926)

<a id="read-cafbda5a661531"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `release`。 [operation_profiler.cu 第 828 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/profiler/src/operation_profiler.cu#L828)

<a id="read-5575c0f73c35f1"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `release`。 [operation_profiler.cu 第 856 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/operation_profiler.cu#L856)

<a id="read-1065ee4da8f471"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `release`。 [operation_profiler.cu 第 856 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/operation_profiler.cu#L856)

<a id="read-ef2c92c1706646"></a> `cudaFreeHost`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `test_input`。 [helpers.h 第 416 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L416)

<a id="read-98effe49ca0511"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, cutlass::device_kernel<GemmKernel>`。 按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, cutlass::Kernel<GemmKernel>`。 [compute_occupancy.h 第 39 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/compute_occupancy.h#L39)

<a id="read-74695e16a19f80"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, dummy_kernel`。 [testframework.cu 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/cuda/testframework.cu#L18)

<a id="read-600cceadfb0c43"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, fn`。 [enqueue.cc 第 57 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/enqueue.cc#L57)

<a id="read-a4b2097339abc5"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, kernel_name<BLOCK_SIZE_Y, LOCAL_TP_SIZE, LOCAL_DP_SIZE, \ USE_INTER_TP, USE_INTER_DP, MODE, T>`。 [mixed_comm.cu 第 253 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mixed_comm.cu#L253)

<a id="read-c68e96c33ed5bc"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attr, kernel`。 [trtllm_allreduce_fusion.cuh 第 1500 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L1500)

<a id="read-0c0118912f00c8"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attrib, arrive_on_kernel<int4>`。 [pipeline_arrive_on.pass.cpp 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L174)

<a id="read-bcb340caf30998"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attrs, f`。 [occupancy.cuh 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/occupancy.cuh#L108)

<a id="read-9585f73bfeaf81"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&attrs, unrelated_kernel`。 [catch2_test_device_transform.cu 第 729 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L729)

<a id="read-b6d4a117c4a8fc"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&empty_kernel_attrs, reinterpret_cast<void*>(empty_kernel)`。 按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&kernel_attrs, kernel_ptr`。 [util_device.cuh 第 298 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L298)

<a id="read-7abffa5a49b221"></a> `cudaFuncGetAttributes`。按实际 kernel 符号读取编译或加载的函数资源属性。实际传入 `&func_attr, *f`。 [cuda_kernel_scope.cuh 第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/cuda_kernel_scope.cuh#L226)

<a id="read-765c935265a8b9"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&after_activate`。 [test_pick_stream.cu 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L123)

<a id="read-ac074e734d9411"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&current_dev`。 [machine.cuh 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/machine.cuh#L70)

<a id="read-aa0338ed8393e1"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&current_device`。 [test_pick_stream_green_context.cu 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L58)

<a id="read-d24a048efea20a"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&current_device`。 [test_pick_stream.cu 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L30)

<a id="read-9eee9fe29584f2"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&current_device`。 [catch2_test_device_scan_env.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L70)

<a id="read-1f73ccf9ae67bb"></a> `cudaGetDevice`。查询当前 host 线程所选 device。实际传入 `&current_device`。 [catch2_test_device_scan_env.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L100)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
