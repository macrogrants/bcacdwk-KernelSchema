# PORTABLE · 读具名调用的输入（15）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-84f85632679c41"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 [batch_pod.cu 第 330 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_pod.cu#L330)

<a id="read-1815204488f063"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&num_sm90_ctas, cudaDevAttrMultiProcessorCount, device`。 [scheduler.cuh 第 179 行等 7 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/scheduler.cuh#L179)

<a id="read-de7fc7d72adba1"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, dev_id`。 [cascade.cuh 第 695 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/cascade.cuh#L695)

<a id="read-e2d2e72c7ba72b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, dev_id`。 [norm.cuh 第 370 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/norm.cuh#L370)

<a id="read-7b22742e5f3c13"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, dev_id`。 [pos_enc.cuh 第 1053 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/pos_enc.cuh#L1053)

<a id="read-a7754cb2f5bd1f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, dev_id`。 [page.cuh 第 340 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/page.cuh#L340)

<a id="read-ade26cacffe13b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, device`。 [dispatch_topk.cuh 第 359 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_topk.cuh#L359)

<a id="read-cc39bfe8b56a9b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, device`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device_id`。 [topk.cuh 第 1531 行等 11 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/topk.cuh#L1531)

<a id="read-3bc403cddc4a58"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sms, cudaDevAttrMultiProcessorCount, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_ordinal`。 [dispatch_radix_sort.cuh 第 704 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L704)

<a id="read-ab48ff80fcc065"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&optin_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, dev`。 按属性和目标 device 查询实例能力。实际传入 `&smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, dev`。 [gpu_pipe_microbench.cu 第 874 行等 2 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L874)

<a id="read-ee5c16ca909b39"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&property_value, is_async ? cudaDevAttrConcurrentManagedAccess : cudaDevAttrManagedMemory, current_device`。 [helpers.h 第 566 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/helpers.h#L566)

<a id="read-4659f26480ac7d"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&smCnt, cudaDevAttrMultiProcessorCount, dev`。 [air_top_p.cuh 第 500 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/air_top_p.cuh#L500)

<a id="read-031253d74fd591"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, ::cudaDevAttrMultiProcessorCount, device_ordinal`。 按属性和目标 device 查询实例能力。实际传入 `&max_grid_dim_x, ::cudaDevAttrMaxGridDimX, device_ordinal`。 按属性和目标 device 查询实例能力。实际传入 `&max_shared_memory, cudaDevAttrMaxSharedMemoryPerBlock, device`。 [cuda_runtime.cuh 第 52 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/launcher/cuda_runtime.cuh#L52)

<a id="read-5c0b32985eb2fd"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_id`。 [cudnn_sdpa_kernel_launcher.cu 第 974 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/cudnn_sdpa_kernel_launcher.cu#L974)

<a id="read-0698ee445e07ad"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_id`。 [trtllm_moe_allreduce_fusion.cuh 第 932 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_moe_allreduce_fusion.cuh#L932)

<a id="read-90ae3fa51de504"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_ordinal`。 [dispatch_find.cuh 第 130 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_find.cuh#L130)

<a id="read-188427956db68a"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_ordinal`。 [dispatch_batch_memcpy.cuh 第 504 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_batch_memcpy.cuh#L504)

<a id="read-8a0997a102a067"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_ordinal`。 [dispatch_reduce_deterministic.cuh 第 241 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_deterministic.cuh#L241)

<a id="read-64f26294439555"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_ordinal`。 按属性和目标 device 查询实例能力。实际传入 `&max_grid_dim_x, cudaDevAttrMaxGridDimX, device_ordinal`。 [catch2_test_env_launch_helper.h 第 130 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L130)

<a id="read-c46445673cbe19"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_major, cudaDevAttrComputeCapabilityMajor, dev`。 [moe_bgmv_impl.cuh 第 324 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/bgmv_moe/moe_bgmv_impl.cuh#L324)

<a id="read-de4821549152aa"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_minor, cudaDevAttrComputeCapabilityMinor, device`。 [common.h 第 87 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common.h#L87)

<a id="read-91661949e2c186"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_minor, cudaDevAttrComputeCapabilityMinor, device`。 按属性和目标 device 查询实例能力。实际传入 `&count, cudaDevAttrMultiProcessorCount, device`。 [cudaUtils.h 第 285 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/common/cudaUtils.h#L285)

<a id="read-4aaf349f4f2dfa"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_minor, cudaDevAttrComputeCapabilityMinor, device`。 按属性和目标 device 查询实例能力。实际传入 `&nSM, cudaDevAttrMultiProcessorCount, deviceID`。 按属性和目标 device 查询实例能力。实际传入 `&nByteMaxSharedMemoryPerSM, cudaDevAttrMaxSharedMemoryPerMultiprocessor, deviceID`。 按属性和目标 device 查询实例能力。实际传入 `&nByteMaxSharedMemoryPerBlockOptin, cudaDevAttrMaxSharedMemoryPerBlockOptin, deviceID`。 [cudaUtils.h 第 278 行等 5 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/include/tensorrt_llm/common/cudaUtils.h#L278)

<a id="read-72642b20f27077"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&sm_major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_minor, cudaDevAttrComputeCapabilityMinor, device`。 按属性和目标 device 查询实例能力。实际传入 `&regs_per_block, cudaDevAttrMaxRegistersPerBlock, device`。 按属性和目标 device 查询实例能力。实际传入 `&sm_count, cudaDevAttrMultiProcessorCount, device_id`。 [trtllm_allreduce_fusion.cuh 第 431 行等 4 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_allreduce_fusion.cuh#L431)

<a id="read-0ff9092821af6e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&smem_limit_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device`。 [group_gemm.cuh 第 56 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/group_gemm.cuh#L56)

<a id="read-c3537b39103609"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&smem_limit_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device`。 [mla.cuh 第 1114 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/mla.cuh#L1114)

<a id="read-112c9b7690446a"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [tensor_reduce_strided.cu 第 118 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_strided.cu#L118)

<a id="read-0a2497ce6e16f4"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [tensor_reduce_contiguous.cu 第 102 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/reduction/device/tensor_reduce_contiguous.cu#L102)

<a id="read-38710774d14b40"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [conv2d_with_reduction_testbed.h 第 288 行等 2 处](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/test/unit/conv/device/conv2d_with_reduction_testbed.h#L288)

<a id="read-ae15f95ff4f082"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [tensor_reduce_contiguous.cu 第 102 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_contiguous.cu#L102)

<a id="read-0bee17e01d8a72"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [conv2d_with_reduction_testbed.h 第 288 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device/conv2d_with_reduction_testbed.h#L288)

<a id="read-30778c80ea1d2d"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [conv2d_with_reduction_testbed.h 第 288 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_with_reduction_testbed.h#L288)

<a id="read-dfd5a4d965ae6f"></a> `cudaDeviceSynchronize`。主机等待当前设备此前提交的工作，可能报告先前异步错误。本调用没有显式数据实参。 [tensor_reduce_strided.cu 第 118 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/reduction/device/tensor_reduce_strided.cu#L118)

<a id="read-9fa5f480b6d277"></a> `cudaEventDestroy`。销毁事件句柄，生命周期与后续查询的关系须核。实际传入 `ev`。 [event_smoke.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L42)

<a id="read-66641cad7255ff"></a> `cudaEventDestroy`。销毁事件句柄，生命周期与后续查询的关系须核。实际传入 `ev`。 [event_smoke.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L61)

<a id="read-2b445c4bc6694b"></a> `cudaEventDestroy`。销毁事件句柄，生命周期与后续查询的关系须核。实际传入 `ev`。 [event_smoke.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/event/event_smoke.cu#L86)

<a id="read-99f5917fa13b40"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `0`。 [backend_ctx.cuh 第 122 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/backend_ctx.cuh#L122)

<a id="read-75992eefa0908d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `0`。 [exec_place_guard.cu 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/exec_place_guard.cu#L268)

<a id="read-4a1c2503a7f089"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `0`。 [nixl_gpunetio_stream_test.cu 第 234 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/gpunetio/nixl_gpunetio_stream_test.cu#L234)

<a id="read-92359fa2b90f63"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `0`。 [gpunetio_backend.cpp 第 164 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/gpunetio/gpunetio_backend.cpp#L164)

<a id="read-f9d7b2ec09c453"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_trmm.cu 第 348 行等 30 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/32_basic_trmm/basic_trmm.cu#L348)

<a id="read-f22ec82dc9f91c"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_gemm.cu 第 321 行等 30 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/00_basic_gemm/basic_gemm.cu#L321)

<a id="read-bc8154244fc5f4"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_gemm.cu 第 321 行等 30 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/00_basic_gemm/basic_gemm.cu#L321)

<a id="read-025b3e332d3f28"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_trmm.cu 第 348 行等 30 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/32_basic_trmm/basic_trmm.cu#L348)

<a id="read-bf7e7e83557759"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C`。 [batched_gemm.cu 第 434 行等 3 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/05_batched_gemm/batched_gemm.cu#L434)

<a id="read-0e120327c03194"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C`。 [batched_gemm.cu 第 433 行等 3 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/05_batched_gemm/batched_gemm.cu#L433)

<a id="read-5b14404b94890d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `B`。 释放对应分配的设备指针。实际传入 `C`。 [batched_gemm.cu 第 434 行等 3 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/05_batched_gemm/batched_gemm.cu#L434)

<a id="read-2ea5c184e6803d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_syrk.cu 第 334 行等 21 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/31_basic_syrk/basic_syrk.cu#L334)

<a id="read-b5a1de59e41e36"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `A`。 释放对应分配的设备指针。实际传入 `C_cutlass`。 释放对应分配的设备指针。实际传入 `C_reference`。 [basic_syrk.cu 第 334 行等 21 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/31_basic_syrk/basic_syrk.cu#L334)

<a id="read-1937c9975ed59d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `NULL`。 [cudawrap.cc 第 300 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/cudawrap.cc#L300)

<a id="read-0265f3c25c88c4"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `NULL`。 [init.cc 第 2341 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L2341)

<a id="read-19534e0438f7fd"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `__ptr`。 [utility.cuh 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/utility.cuh#L195)

<a id="read-28977bf73a5846"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `a_device`。 释放对应分配的设备指针。实际传入 `b_device`。 释放对应分配的设备指针。实际传入 `c_device`。 [elementwise.cu 第 287 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/nvidia-nsight/elementwise.cu#L287)

<a id="read-820717fa555a7b"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `a`。 释放对应分配的设备指针。实际传入 `b`。 释放对应分配的设备指针。实际传入 `c`。 [for_each_canceled.pass.cpp 第 128 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/work_stealing/for_each_canceled/for_each_canceled.pass.cpp#L128)

<a id="read-95a9949bfd1562"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `addr`。 [ucx_backend_test.cpp 第 217 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_backend_test.cpp#L217)

<a id="read-a06f895a784391"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `addr`。 [mooncake_backend_test.cpp 第 227 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/mooncake/mooncake_backend_test.cpp#L227)

<a id="read-cbdc5c25da67e4"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `arr0`。 [memcpy_async.pass.cpp 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/memcpy_async.pass.cpp#L111)

<a id="read-d046555a3921fa"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `arr0`。 [annotated_ptr_bench.pass.cpp 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L144)

<a id="read-05d13a92831b57"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `block_itr->d_ptr`。 释放对应分配的设备指针。实际传入 `d_ptr`。 释放对应分配的设备指针。实际传入 `begin->d_ptr`。 [util_allocator.cuh 第 540 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_allocator.cuh#L540)

<a id="read-aa055e82b49e7c"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `buf_`。 [memory_handler.h 第 166 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/plugins/memory_handler.h#L166)

<a id="read-b35c16f5f03e49"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `buffer[0]`。 释放对应分配的设备指针。实际传入 `buffer[1]`。 [ucx_worker_test.cpp 第 202 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/unit/plugins/ucx/ucx_worker_test.cpp#L202)

<a id="read-731d3a9e4cab57"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `buffer_ptrs[nvl_rank]`。 释放对应分配的设备指针。实际传入 `local_ht_barrier_counter`。 释放对应分配的设备指针。实际传入 `last_ht_barrier_counter`。 释放对应分配的设备指针。实际传入 `gpu_ctx_ptr`。 [nixl_ep.cpp 第 290 行等 4 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L290)

<a id="read-e96ac302c2d208"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `c.scratch_score`。 释放对应分配的设备指针。实际传入 `c.scratch_tok`。 释放对应分配的设备指针。实际传入 `c.counter`。 [fused_sampler_temperature.cu 第 398 行等 3 处](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/src/sampler/fused_sampler_temperature.cu#L398)

<a id="read-741d4f3b696ac5"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `cuda_ret`。 [force_include.h 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/force_include.h#L116)

<a id="read-1b8eada7f308c2"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `cudev_memptr_gpu_orig_`。 释放对应分配的设备指针。实际传入 `(void *)mentry->base_addr`。 [doca_gpunetio.cpp 第 265 行等 4 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L265)

<a id="read-16b5df2dbdc28a"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `dA`。 [cap_tmp_buffers.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/allocators/cap_tmp_buffers.cu#L55)

<a id="read-b50e8f2d27b717"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_1024MB`。 [test_allocator.cu 第 430 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_allocator.cu#L430)

<a id="read-61ef6dfddd83e1"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_a`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_c`。 [hgemm_cublas.cu 第 122 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/cublas/hgemm_cublas.cu#L122)

<a id="read-e88943f58886f3"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_a`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_c`。 [mma_simple_swizzle.cu 第 233 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mma_simple_swizzle.cu#L233)

<a id="read-240dc883aa14f6"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_a`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_c`。 [hgemm_mma_swizzle.cu 第 639 行等 3 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/hgemm_mma_swizzle.cu#L639)

<a id="read-c086a2fcbfff2f"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_a`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_c`。 释放对应分配的设备指针。实际传入 `d_c_ref`。 [utils.h 第 40 行等 18 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/hgemm/utils/utils.h#L40)

<a id="read-166620daa537c9"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_a`。 释放对应分配的设备指针。实际传入 `d_x`。 释放对应分配的设备指针。实际传入 `d_idx`。 释放对应分配的设备指针。实际传入 `d_y`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_b_t`。 释放对应分配的设备指针。实际传入 `d_c`。 释放对应分配的设备指针。实际传入 `tma_a`。 释放对应分配的设备指针。实际传入 `tma_b`。 释放对应分配的设备指针。实际传入 `d_q`。 [notes-v2.cu 第 2744 行等 25 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/interview/notes-v2.cu#L2744)

<a id="read-374131446c53c0"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_buffer`。 释放对应分配的设备指针。实际传入 `nccl_barrier_var`。 释放对应分配的设备指针。实际传入 `ep_group->ht_buffers.ipc_mega_buffer`。 释放对应分配的设备指针。实际传入 `ep_group->ht_buffers.intra_node_write_completion_flags`。 释放对应分配的设备指针。实际传入 `ep_group->gin_config.d_dcomms`。 释放对应分配的设备指针。实际传入 `ep_group->nccl_wins`。 释放对应分配的设备指针。实际传入 `ep_group->nccl_dev_comms`。 [nccl_ep.cc 第 127 行等 8 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/nccl_ep.cc#L127)

<a id="read-89a10fd3e2b56d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_cycles`。 释放对应分配的设备指针。实际传入 `d_sink`。 [gpu_pipe_microbench.cu 第 920 行等 6 处](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.cu#L920)

<a id="read-58c6945f8f212d"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_in`。 释放对应分配的设备指针。实际传入 `d_out`。 [example_block_reduce_dyn_smem.cu 第 173 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce_dyn_smem.cu#L173)

<a id="read-1183ce0da6ddc7"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_in`。 释放对应分配的设备指针。实际传入 `d_out`。 释放对应分配的设备指针。实际传入 `d_elapsed`。 [example_block_reduce.cu 第 215 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce.cu#L215)

<a id="read-bfdae4521b04fa"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_in`。 释放对应分配的设备指针。实际传入 `d_out`。 释放对应分配的设备指针。实际传入 `d_elapsed`。 [example_block_radix_sort.cu 第 253 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L253)

<a id="read-130ffb583722af"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_in`。 释放对应分配的设备指针。实际传入 `d_out`。 释放对应分配的设备指针。实际传入 `d_elapsed`。 释放对应分配的设备指针。实际传入 `d_data`。 [example_block_scan.cu 第 258 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L258)

<a id="read-13a4e447bd4e18"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_sendbuff[i]`。 释放对应分配的设备指针。实际传入 `d_recvbuff[i]`。 [main.cc 第 251 行等 2 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/docs/examples/02_point_to_point/01_ring_pattern/main.cc#L251)

<a id="read-796c965375c8ca"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_sum`。 释放对应分配的设备指针。实际传入 `d_b`。 释放对应分配的设备指针。实际传入 `d_A`。 释放对应分配的设备指针。实际传入 `d_x`。 释放对应分配的设备指针。实际传入 `d_x_new`。 [jacobi.cu 第 344 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cuda-samples/3_CUDA_Features/jacobiCudaGraphs/jacobi.cu#L344)

<a id="read-c94d1fe02c01d5"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `d_wt`。 [hybrid_ep.cuh 第 4537 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4537)

<a id="read-29c3d734309271"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `data`。 释放对应分配的设备指针。实际传入 `data_32B`。 [make_tma_descriptor.pass.cpp 第 54 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L54)

<a id="read-86c37c09ab1177"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `dev_A`。 释放对应分配的设备指针。实际传入 `dev_B`。 [mat_trans_swizzle.cu 第 108 行等 2 处](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/swizzle/mat_trans_swizzle.cu#L108)

<a id="read-4a56708a52e819"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_buffer`。 [host_device_comparison.h 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/float/host_device_comparison.h#L120)

<a id="read-b0d13cabe4c563"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_equal_flag`。 [tensor_compare.h 第 160 行等 4 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L160)

<a id="read-9df8dd2099b400"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_equal_flag`。 [tensor_compare.h 第 157 行等 4 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L157)

<a id="read-bb09b206546ace"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_equal_flag`。 [tensor_compare.h 第 160 行等 4 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L160)

<a id="read-4ef77ffa60d61a"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_ptr`。 [utils.h 第 64 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/44_multi_gemm_ir_and_codegen/utils.h#L64)

<a id="read-4f992fccb0b3cc"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `device_ptr`。 [utils.h 第 64 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/44_multi_gemm_ir_and_codegen/utils.h#L64)

<a id="read-94229a23c664bf"></a> `cudaFree`。释放对应分配的设备指针。实际传入 `entry.second`。 [memory.cuh 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L111)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
