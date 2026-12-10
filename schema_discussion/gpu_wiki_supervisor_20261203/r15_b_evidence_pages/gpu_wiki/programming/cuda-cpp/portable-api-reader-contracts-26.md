# PORTABLE · 读具名调用的输入（26）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-1ae5fcde250f94"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `&storage, bytes`。 [test_backend.cu 第 109 行](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/autonomous-gpu-kernel-timeline/backends/cuda_backend/test_backend.cu#L109)

<a id="read-669f9a6c288659"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &arr, N * sizeof(T)`。 [utils.h 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/utils.h#L55)

<a id="read-1671fcb1cf51d8"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &arr0, ARR_SZ * sizeof(int)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &arr1, ARR_SZ * sizeof(int)`。 [memcpy_async.pass.cpp 第 34 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/memcpy_async.pass.cpp#L34)

<a id="read-3e9abab2b0e3a2"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &arr0, ARR_SZ * sizeof(int)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &arr1, ARR_SZ * sizeof(int)`。 [annotated_ptr_bench.pass.cpp 第 65 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_bench.pass.cpp#L65)

<a id="read-e8010bddfa7449"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &in, sizeof(int) * size`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &out, sizeof(int) * size`。 [pipeline_divergent_threads.pass.cpp 第 123 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_divergent_threads.pass.cpp#L123)

<a id="read-5c208b007e3bf7"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &pool, cnt * sizeof(int)`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `(void**) &completion_flag, sizeof(int)`。 [callback_queues.cuh 第 112 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/host/callback_queues.cuh#L112)

<a id="read-ac465379ebe9d2"></a> `cudaMallocManaged`。本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `void** ptr, std::size_t bytes`。 本处申请或释放存储；异步版本按 stream 排序。计算热段须核申请所在位置。。实际传入 `ptr, bytes, cudaMemAttachGlobal`。 [memory_resource.h 第 63 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/memory_resource.h#L63)

<a id="read-cab9707284e751"></a> `cudaMemcpy2DAsync`。该 CUDA runtime 调用提交数据拷贝；direction、bytes/pitch 和 stream 由调用实参决定。。实际传入 `dst_ptr, dst_instance.stride(1) * sizeof(T), src_ptr, src_instance.stride(1) * sizeof(T), b.extent(0) * sizeof(T), b.extent(1), kind, s`。 [slice.cuh 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/stream/interfaces/slice.cuh#L244)

<a id="read-592231fac1b57a"></a> `cudaOccupancyMaxActiveClusters`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&max_active_clusters, kernel_ptr, &cluster_launch_config.launch_config`。 [kernel_hardware_info.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L95)

<a id="read-920ee61a2cb78e"></a> `cudaOccupancyMaxActiveClusters`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&max_active_clusters, kernel_ptr, &cluster_launch_config.launch_config`。 [kernel_hardware_info.h 第 100 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_hardware_info.h#L100)

<a id="read-4ed70b9abf61b7"></a> `cudaOccupancyMaxActiveClusters`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&max_active_clusters, kernel_ptr, &cluster_launch_config.launch_config`。 [kernel_hardware_info.h 第 95 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L95)

<a id="read-b76c9eafcbcb67"></a> `cudaOccupancyMaxActiveClusters`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&max_active_clusters, kernel_ptr, &cluster_launch_config.launch_config`。 [kernel_hardware_info.h 第 95 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L95)

<a id="read-14c4e51387dd77"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&_, &block_threads, kernel`。 [dispatch_for.cuh 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_for.cuh#L59)

<a id="read-15c6435d215391"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareEqual<Element>)`。 占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareRelativelyEqual<Element>)`。 [tensor_compare.h 第 134 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L134)

<a id="read-a1994f2cca223e"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareEqual<Element>)`。 占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareRelativelyEqual<Element>)`。 [tensor_compare.h 第 133 行等 2 处](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L133)

<a id="read-97b7aefd69c848"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareEqual<Element>)`。 占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockCompareRelativelyEqual<Element>)`。 [tensor_compare.h 第 134 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_compare.h#L134)

<a id="read-daa790a7ac5c05"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::TensorForEach<Func, Rank, Params>)`。 占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockForEach<Element, Func>)`。 [tensor_foreach.h 第 56 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L56)

<a id="read-26657db4fc2fb5"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::TensorForEach<Func, Rank, Params>)`。 占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&grid_size, &block_size, reinterpret_cast<void const *>(kernel::BlockForEach<Element, Func>)`。 [tensor_foreach.h 第 56 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/tensor_foreach.h#L56)

<a id="read-1c88007f1c7c74"></a> `cudaOccupancyMaxPotentialBlockSize`。占用率 API 的结果受函数、线程块、动态共享内存或 launch config 约束。。实际传入 `&result.min_grid_size, &result.block_size, f, dynamicSMemSize, blockSizeLimit`。 [occupancy.cuh 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/occupancy.cuh#L59)

<a id="read-a6e9ef751fc80a"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_reduce.cuh 第 299 行等 6 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L299)

<a id="read-0c8afd490fe8be"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_contiguous.h 第 330 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L330)

<a id="read-a17c464ffe84cd"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_load_to_shared.cu 第 119 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load_to_shared.cu#L119)

<a id="read-025e6755b108da"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_segmented_reduce.cu 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_segmented_reduce.cu#L114)

<a id="read-6cff7c47c5889d"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_merge_sort.cuh 第 305 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge_sort.cuh#L305)

<a id="read-8076f979053518"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [debug.hpp 第 93 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cute/util/debug.hpp#L93)

<a id="read-f0b2326b517b25"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [example_block_reduce_dyn_smem.cu 第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce_dyn_smem.cu#L163)

<a id="read-d51ec33c089b48"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_load.cu 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_load.cu#L83)

<a id="read-87d645ce6bae4d"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_contiguous.h 第 329 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L329)

<a id="read-907db4dd8b29fc"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tu_b.cu 第 23 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_b.cu#L23)

<a id="read-0d775686746f21"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_reduce.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_reduce.cu#L62)

<a id="read-046fb6a28219d5"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_strided.h 第 308 行等 2 处](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L308)

<a id="read-a5b3f1366d784f"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_store.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_store.cu#L98)

<a id="read-81a2794f7b94b0"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [example_block_scan.cu 第 229 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_scan.cu#L229)

<a id="read-126216eff33431"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_thread_scan_exclusive_partial.cu 第 194 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_exclusive_partial.cu#L194)

<a id="read-214f3ab9f101ba"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_scan.cu 第 80 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan.cu#L80)

<a id="read-7359b58cb1f952"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [example_block_reduce.cu 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_reduce.cu#L190)

<a id="read-d301b61b0ca835"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [mhc_pre_big_fuse.cu 第 462 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_pre_big_fuse.cu#L462)

<a id="read-44061c73a7730a"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_segmented_radix_sort.cuh 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_radix_sort.cuh#L315)

<a id="read-d532d56a781da5"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_thread_reduce.cu 第 260 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce.cu#L260)

<a id="read-494cd3274e5e90"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tu_b.cu 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_b.cu#L25)

<a id="read-d10c6c3917cf9f"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tu_a.cu 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/host_stub_visibility/tu_a.cu#L25)

<a id="read-ebf47edcbf11cc"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_scan_api.cu 第 69 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_api.cu#L69)

<a id="read-7ad1bc481bef1b"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [binary_search.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/binary_search.cu#L72)

<a id="read-bd406f2cf48c6b"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [debug.hpp 第 93 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cute/util/debug.hpp#L93)

<a id="read-66bad28693975e"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_launch_helper.h 第 101 行等 5 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_launch_helper.h#L101)

<a id="read-3971a8f89e6a8b"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [example_block_radix_sort.cu 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/block/example_block_radix_sort.cu#L190)

<a id="read-bbe8d540d67dae"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_three_way_partition.cuh 第 231 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_three_way_partition.cuh#L231)

<a id="read-49cb27c9665af5"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_histogram.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_histogram.cu#L46)

<a id="read-28b89c4d68b008"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_scan.cuh 第 298 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L298)

<a id="read-b723f19ab87b86"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_scan.cu 第 46 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan.cu#L46)

<a id="read-4b0040c354a5de"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [set_operations.h 第 1067 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/set_operations.h#L1067)

<a id="read-f3f125f316d6f0"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_segmented_scan.cuh 第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_scan.cuh#L190)

<a id="read-9962bad764708c"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_strided.h 第 309 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L309)

<a id="read-40237ff92aa651"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_iterator.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_iterator.cu#L77)

<a id="read-d42f90f8040d8e"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_load.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_load.cu#L53)

<a id="read-48587f571198a7"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_segmented_reduce.cuh 第 293 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_reduce.cuh#L293)

<a id="read-6ce230e8c538fd"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_fixed_size_segmented_reduce.cuh 第 237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_fixed_size_segmented_reduce.cuh#L237)

<a id="read-adf3fb42c9829d"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_env_launch_helper.h 第 448 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L448)

<a id="read-6b6a12a38f6dc4"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_vsmem.cu 第 308 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_vsmem.cu#L308)

<a id="read-baf9c1746ff545"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [for.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/for.cu#L62)

<a id="read-1874a9644b6100"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_radix_sort.cuh 第 385 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L385)

<a id="read-45489c6f2e500c"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [triple_chevron_launch.h 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/triple_chevron_launch.h#L87)

<a id="read-1c1cfa6a78be3a"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_reduce.cu 第 141 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/warp/catch2_test_warp_reduce.cu#L141)

<a id="read-8483610857499a"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [debug.hpp 第 93 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cute/util/debug.hpp#L93)

<a id="read-88d231ee3b379f"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [test_block_radix_rank.cu 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_block_radix_rank.cu#L165)

<a id="read-9927398a40b9df"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_reduce_nondeterministic.cuh 第 246 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_nondeterministic.cuh#L246)

<a id="read-49feb9533dc55c"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_debug.cu 第 15 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_debug.cu#L15)

<a id="read-42b6bcc104b7b7"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_segmented_sort.cuh 第 104 行等 3 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_sort.cuh#L104)

<a id="read-52ec01f2048064"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_merge_sort.cu 第 288 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_merge_sort.cu#L288)

<a id="read-77dba65e0ce611"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_shuffle.cu 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_shuffle.cu#L150)

<a id="read-4bfb4efbf4d6fc"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [reduce_by_key.h 第 752 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reduce_by_key.h#L752)

<a id="read-a923b6ebc48c4a"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_exchange.cuh 第 108 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_exchange.cuh#L108)

<a id="read-b089c7c167f560"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_adjacent_difference.cu 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_adjacent_difference.cu#L153)

<a id="read-8fe57e009f3838"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [mha.cu 第 2950 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/xqa/mha.cu#L2950)

<a id="read-1c5260a7bd8bd8"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_unique_by_key.cuh 第 312 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_unique_by_key.cuh#L312)

<a id="read-52a3aca0d2a965"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_radix_sort.cuh 第 75 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort.cuh#L75)

<a id="read-bd21b329a7bce4"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_contiguous.h 第 330 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_contiguous.h#L330)

<a id="read-7b4d2d0094787d"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tu_a.cu 第 24 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/cccl/development/visibility/examples/device_kernel_visibility/tu_a.cu#L24)

<a id="read-9c0abd3119bb52"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [tensor_reduce_affine_strided.h 第 309 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/device/tensor_reduce_affine_strided.h#L309)

<a id="read-3c1aac516e1db8"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_device_decoupled_look_back.cu 第 130 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_decoupled_look_back.cu#L130)

<a id="read-cbb1f7d7f3f88e"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [dispatch_histogram.cuh 第 356 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_histogram.cuh#L356)

<a id="read-1a76d8ebc45ffa"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_thread_scan_inclusive_partial.cu 第 202 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_thread_scan_inclusive_partial.cu#L202)

<a id="read-bc6a8474c33826"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [mhc_post.cu 第 549 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mhc/mhc_post.cu#L549)

<a id="read-f5bbefe0ff8dca"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_thread_reduce_check_sass.cu 第 133 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_check_sass.cu#L133)

<a id="read-321a996326b0ed"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_thread_reduce_partial.cu 第 150 行等 7 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_partial.cu#L150)

<a id="read-6e123914cb0aa8"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_scan_api.cu 第 49 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_scan_api.cu#L49)

<a id="read-748018d424690f"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_integer_utils.cu 第 119 行等 4 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/internal/catch2_test_integer_utils.cu#L119)

<a id="read-1ff16065c5f691"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_warp_scan_partial_helper.cuh 第 56 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_helper.cuh#L56)

<a id="read-f01a77199e9d3e"></a> `cudaPeekAtLastError`。读取上次错误而保留该状态。本调用没有显式数据实参。 [catch2_test_block_merge_sort.cu 第 150 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_merge_sort.cu#L150)

<a id="read-8294e4e3dbc20e"></a> `cudaSetDevice`。为当前 host 线程切换运行时 device 上下文。实际传入 `0`。 [strassen.cu 第 480 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/linear_algebra/strassen.cu#L480)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
