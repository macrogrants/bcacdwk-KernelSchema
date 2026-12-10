# cudaMemcpy · 调用时的参数与作用域（4）

API 按字节数和 direction 拷贝，主机阻塞条件依内存类型与方向。下列调用位置分辨本地对象、模板参数和实际传入的值。静态调用位点只证明该版源码在此使用了接口。

<a id="args-fb446541619462"></a> `ncclEpGroup`：目标为 `ep_group->gin_config.d_dcomms`，源为 `ep_group->gin_config.dcomms`，字节为 `sizeof(ncclDevComm_t) * ep_group->gin_config.num_dcomms`，方向为 `cudaMemcpyHostToDevice`。 [nccl_ep.cc 第 853 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L853)

<a id="args-0f48a592d2b906"></a> `ncclEpGroup`：目标为 `ep_group->nccl_dev_comms`，源为 `nccl_dev_comms_host`，字节为 `sizeof(ncclDevComm_t)`，方向为 `cudaMemcpyHostToDevice`。 [nccl_ep.cc 第 1087 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1087)

<a id="args-71640df84f2708"></a> `ncclEpGroup`：目标为 `ep_group->nccl_wins`，源为 `nccl_wins_host`，字节为 `sizeof(ncclWindow_t)`，方向为 `cudaMemcpyHostToDevice`。 [nccl_ep.cc 第 1097 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L1097)

<a id="args-5ac5494f2331ec"></a> `ncclEpGroup`：目标为 `host_buf.get()`，源为 `d_buffer`，字节为 `total_size`，方向为 `cudaMemcpyDeviceToHost`。 [nccl_ep.cc 第 354 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L354)

<a id="args-e13f7e78e727e1"></a> `ncclEpGroup`：目标为 `static_cast<uint8_t*>(d_buffer) + rank * per_rank_size`，源为 `pack_buf.get()`，字节为 `per_rank_size`，方向为 `cudaMemcpyHostToDevice`。 [nccl_ep.cc 第 342 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L342)

<a id="args-76d9a6309c9baf"></a> `ncclEpHandle`：目标为 `&actual_recv_tokens`，源为 `handle->hybridep.num_tokens_for_experts`，字节为 `sizeof(actual_recv_tokens)`，方向为 `cudaMemcpyDeviceToHost`。 [nccl_ep.cc 第 2493 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L2493)

<a id="args-cd5648d5b4ea93"></a> `ncclGinGdakiGPUContext`：目标为 `&ctx`，源为 `handle`，字节为 `sizeof(ctx)`，方向为 `cudaMemcpyDeviceToHost`。 [dev_runtime.cc 第 1178 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/dev_runtime.cc#L1178)

<a id="args-8949ed88c2e868"></a> `ncclMemManager`：目标为 `entry->cpuBackup`，源为 `entry->ptr`，字节为 `entry->size`，方向为 `cudaMemcpyDeviceToHost`。 [mem_manager.cc 第 500 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mem_manager.cc#L500)

<a id="args-bcdeff4701b875"></a> `ncclMemManager`：目标为 `entry->ptr`，源为 `entry->cpuBackup`，字节为 `entry->size`，方向为 `cudaMemcpyHostToDevice`。 [mem_manager.cc 第 639 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mem_manager.cc#L639)

<a id="args-544eedda26500a"></a> `ncclNDTensor`：目标为 `host_buffer`，源为 `d_buffer`，字节为 `total_size`，方向为 `cudaMemcpyDeviceToHost`。 [nccl_ep.cc 第 126 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L126)

<a id="args-d3a9a3693d4827"></a> `ncclNDTensor`：目标为 `static_cast<uint8_t*>(d_buffer) + rank * element_size`，源为 `static_cast<uint8_t*>(host_buffer) + rank * element_size`，字节为 `element_size`，方向为 `cudaMemcpyHostToDevice`。 [nccl_ep.cc 第 118 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L118)

<a id="args-11cd4dfa988b82"></a> `pair_t`：目标为 `d_keys`，源为 `h_keys.get()`，字节为 `sizeof(Key) * tile_size`，方向为 `cudaMemcpyHostToDevice`。 [test_block_radix_rank.cu 第 158 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_block_radix_rank.cu#L158)

<a id="args-13512d931e70f9"></a> `pointer_t`：目标为 `&value`，源为 `ptr + i`，字节为 `sizeof(T)`，方向为 `cudaMemcpyDeviceToHost`。 [test_util.h 第 720 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_util.h#L720)

<a id="args-e860e318b2c6a3"></a> `pointer_t`：目标为 `ptr`，源为 `vec.data()`，字节为 `vec.size() * sizeof(T)`，方向为 `cudaMemcpyHostToDevice`。 [test_util.h 第 699 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_util.h#L699)

<a id="args-0fdba4eb243bb4"></a> `pointer_t`：目标为 `vec.data()`，源为 `ptr`，字节为 `sizeof(T) * size`，方向为 `cudaMemcpyDeviceToHost`。 [test_util.h 第 740 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/test/test_util.h#L740)

<a id="args-3bb51f5228897f"></a> `putParams`：目标为 `&value`，源为 `ptr_.get()`，字节为 `sizeof(T)`，方向为 `cudaMemcpyDeviceToHost`。 [single_write_test.cu 第 103 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/single_write_test.cu#L103)

<a id="args-52b9500e4d5de0"></a> `scalar`：目标为 `&value_host_`，源为 `ptr_gpu_.get()`，字节为 `num_bytes`，方向为 `cudaMemcpyDeviceToHost`。 [cluster_launch.cu 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L100)

<a id="args-e7a671bfb0aca3"></a> `scalar`：目标为 `ptr_gpu.get()`，源为 `&value_host_`，字节为 `num_bytes`，方向为 `cudaMemcpyHostToDevice`。 [cluster_launch.cu 第 91 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/cluster_launch/cluster_launch.cu#L91)

<a id="args-6d0dabb9526155"></a> `sysinfo`：目标为 `tmp`，源为 `ptr`，字节为 `sizeInByte`，方向为 `cudaMemcpyDeviceToHost`。 [cudaUtils.h 第 418 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L418)

<a id="args-fd0f95f0f8ebd5"></a> `sysinfo`：目标为 `tmp.data()`，源为 `ptr`，字节为 `sizeof(T) * nElement`，方向为 `cudaMemcpyDeviceToHost`。 [cudaUtils.h 第 508 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L508)

<a id="args-4d21bae78dcc9e"></a> `testHndlIterator`：目标为 `ptr`，源为 `addr`，字节为 `len`，方向为 `cudaMemcpyDeviceToHost`。 [ucx_backend_test.cpp 第 251 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_backend_test.cpp#L251)

[返回cudaMemcpy 专题](launch-and-data-movement.md#copy) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-copy-guide.md#category-6317310cf)
