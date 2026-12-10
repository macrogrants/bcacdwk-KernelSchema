# PORTABLE · 读具名调用的输入（14）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-fea6ec9ae1a059"></a> `cuda::std::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L80)

<a id="read-7d2815ca9e4914"></a> `cuda::std::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L82)

<a id="read-c487432e9baa66"></a> `cuda::std::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L85)

<a id="read-ca806f7155da83"></a> `cuda::std::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>, int`。 [atomic_copyable.pass.cpp 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L87)

<a id="read-e2f0d2b7063e7d"></a> `cuda::std::atomic_ref`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。本调用没有显式数据实参。模板选择 `int>`。 [atomic_copyable.pass.cpp 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/atomic_copyable.pass.cpp#L77)

<a id="read-9d8f05875e18b7"></a> `cuda::std::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `>>, a2_w_w`。 [barrier.pass.cpp 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier.pass.cpp#L126)

<a id="read-fc9fb8004be780"></a> `cuda::std::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `>>, aw_aw_pw1`。 [barrier_parity.std.pass.cpp 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.std.pass.cpp#L92)

<a id="read-d9aa1f850ff4e5"></a> `cuda::std::barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实际传入 `2`。模板选择 `>>, aw_aw_pw2`。 [barrier_parity.std.pass.cpp 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/barrier_parity.std.pass.cpp#L93)

<a id="read-8a366abcd92a9d"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `counting_it, index_to_key_value_op<key_t>{}`。 [catch2_test_device_merge_sort.cu 第 477 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L477)

<a id="read-e7adb1c59315bd"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator(buffer_offset_t{0}), prepend_n_constants_op<decltype(d_buffer_sizes.cbegin()), buffer_size_t>{ d_buffer_sizes.cbegin(), buffer_size_t{0}, num_empty_buffers}`。 [catch2_test_device_memcpy_batched.cu 第 208 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L208)

<a id="read-6639c67931a010"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator(std::size_t{}), index_to_expected_key_op<key_t>(num_items)`。 [catch2_test_device_merge_sort.cu 第 458 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L458)

<a id="read-d954d9ec3c4524"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator(std::size_t{}), index_to_expected_key_op<key_t>(num_items)`。 [catch2_test_device_merge_sort.cu 第 486 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L486)

<a id="read-bb1837004795d4"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator{0}, plus_one{}`。 [catch2_test_cuda_iterators.cu 第 319 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L319)

<a id="read-1b3444b669cae1"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator{0}, plus_one{}`。 [catch2_test_cuda_iterators.cu 第 328 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L328)

<a id="read-e34e44c630f398"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `cuda::counting_iterator{0}, plus_one{}`。 [catch2_test_cuda_iterators.cu 第 337 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_cuda_iterators.cu#L337)

<a id="read-9630fb0c46b399"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `d_offsets.begin(), dst_transform_op`。 [test_device_batch_copy.cu 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L211)

<a id="read-2100495c7df10c"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `iota, RepeatIndex<AtomicT>{}`。 [test_device_batch_copy.cu 第 184 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L184)

<a id="read-48c68f3adcaca0"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `key_ranks_it, rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L220)

<a id="read-c451c5e4d1d755"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `key_ranks_it, rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L244)

<a id="read-21dce2e4e54aa3"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `key_ranks_it, rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 331 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L331)

<a id="read-4b3a8349a2e505"></a> `cuda::transform_iterator`。按需对被解引用的底层值应用 unary 函子。实际传入 `key_ranks_it, rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 361 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L361)

<a id="read-d66c793dee0d95"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&_wt_clock_khz, cudaDevAttrClockRate, 0`。 [hybrid_ep.cuh 第 4512 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/device/hybrid_ep.cuh#L4512)

<a id="read-6ece2b40faee13"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&attr, cudaDevAttrGPUDirectRDMASupported, cudaDev`。 [net.cc 第 415 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net.cc#L415)

<a id="read-ec994fb63f1714"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cached, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [tinygemm2.cu 第 426 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/tinygemm2.cu#L426)

<a id="read-69f1d6f8298538"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&capability_major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&capability_minor, cudaDevAttrComputeCapabilityMinor, device`。 按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device`。 [hardware_info.h 第 32 行等 3 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/hardware_info.h#L32)

<a id="read-f7b1e55468eb22"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [native_hierarchy_queries.pass.cpp 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/native_hierarchy_queries.pass.cpp#L90)

<a id="read-89d2947b9d9495"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [native_hierarchy_queries.pass.cpp 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/native_hierarchy_queries.pass.cpp#L62)

<a id="read-ee135e64ce578a"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [native_hierarchy_queries.pass.cpp 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/warp_level/native_hierarchy_queries.pass.cpp#L129)

<a id="read-d31aa72947301f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [hierarchy_queries.pass.cpp 第 215 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/block_level/hierarchy_queries.pass.cpp#L215)

<a id="read-6080459ff1d579"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [native_hierarchy_queries.pass.cpp 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/native_hierarchy_queries.pass.cpp#L134)

<a id="read-9fba03bf514915"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [hierarchy_queries.pass.cpp 第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/thread_level/hierarchy_queries.pass.cpp#L260)

<a id="read-d473de9105c5f4"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [address_space.pass.cpp 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/address_space.pass.cpp#L90)

<a id="read-afe2c48d076c2e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&cc_major, cudaDevAttrComputeCapabilityMajor, 0`。 [hierarchy_queries.pass.cpp 第 165 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/cluster_level/hierarchy_queries.pass.cpp#L165)

<a id="read-92680edd0c7c1b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_KHz, cudaDevAttrClockRate, 0`。 [options.cu 第 179 行等 2 处](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/src/options.cu#L179)

<a id="read-5b8a2f20bb57df"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_KHz, cudaDevAttrClockRate, 0`。 [filter_architecture.cpp 第 63 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/common/filter_architecture.cpp#L63)

<a id="read-f2c44d22ee17fd"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_KHz, cudaDevAttrClockRate, 0`。 [options.cu 第 179 行等 2 处](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/profiler/src/options.cu#L179)

<a id="read-0670603cdcf5d7"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_KHz, cudaDevAttrClockRate, 0`。 [filter_architecture.cpp 第 63 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/common/filter_architecture.cpp#L63)

<a id="read-76ccfe28906da7"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, 0`。 [concurrency_test.cu 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/concurrency_test.cu#L47)

<a id="read-616110941eca46"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [timing_with_fences.cu 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/utility/timing_with_fences.cu#L32)

<a id="read-4079a93edeaede"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [parse_arctyrex.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/fhe/parse_arctyrex.cu#L43)

<a id="read-5240088f63ecfd"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [stream.cu 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reclaiming/stream.cu#L37)

<a id="read-6f11b0f1262572"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [axpy-threads-pfor.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-pfor.cu#L42)

<a id="read-4e3da2544119f1"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [axpy-threads-2.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads-2.cu#L42)

<a id="read-d343b8a8da6901"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [1f1b.cu 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/1f1b.cu#L54)

<a id="read-55f28ecae14c87"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [user_streams.cu 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/user_streams.cu#L36)

<a id="read-a7b20babd6d5a8"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&clock_rate, cudaDevAttrClockRate, device`。 [axpy-threads.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/threads/axpy-threads.cu#L42)

<a id="read-6e6c6f2555dc33"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&computeCapabilityMajor, cudaDevAttrComputeCapabilityMajor, 0`。 [make_tma_descriptor.pass.cpp 第 220 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/tma/make_tma_descriptor.pass.cpp#L220)

<a id="read-a7b84070ae3f75"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&compute_cap_major, cudaDevAttrComputeCapabilityMajor, current_device`。 [doca_gpunetio.cpp 第 86 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gdaki/doca-gpunetio/src/doca_gpunetio.cpp#L86)

<a id="read-a312df7c3ef039"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&device_sms_, cudaDevAttrMultiProcessorCount, current_ordinal`。 [gemm_universal_base.h 第 150 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/gemm_universal_base.h#L150)

<a id="read-831788f1e6a851"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&device_sms_, cudaDevAttrMultiProcessorCount, current_ordinal`。 [gemm_universal_base.h 第 150 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/device/gemm_universal_base.h#L150)

<a id="read-b519aced854a23"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&device_sms_, cudaDevAttrMultiProcessorCount, current_ordinal`。 [gemm_universal_base.h 第 152 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/gemm_universal_base.h#L152)

<a id="read-750bc0e48cb51e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&device_sms_, cudaDevAttrMultiProcessorCount, current_ordinal`。 [gemm_universal_base.h 第 150 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/gemm_universal_base.h#L150)

<a id="read-4e52c66f6d8e86"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&device_sms_, cudaDevAttrMultiProcessorCount, current_ordinal`。 [gemm_universal_base.h 第 151 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/gemm_universal_base.h#L151)

<a id="read-ae82ebc9fddf10"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&i32value, cudaDevAttrMultiProcessorCount, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&i32value, cudaDevAttrMaxSharedMemoryPerBlock, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&major, cudaDevAttrComputeCapabilityMajor, current_device`。 按属性和目标 device 查询实例能力。实际传入 `&minor, cudaDevAttrComputeCapabilityMinor, current_device`。 按属性和目标 device 查询实例能力。实际传入 `&max_shmem, cudaDevAttrMaxSharedMemoryPerBlock, dev_id`。 [util.h 第 314 行等 5 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/core/util.h#L314)

<a id="read-1da26d51505d2b"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&lanes_per_warp, cudaDevAttrWarpSize, 0`。 按属性和目标 device 查询实例能力。实际传入 `&max_shmem, cudaDevAttrMaxSharedMemoryPerBlock, 0`。 [pipeline_arrive_on.pass.cpp 第 171 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_arrive_on.pass.cpp#L171)

<a id="read-0c64befbb55c9d"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&major, cudaDevAttrComputeCapabilityMajor, device_id`。 按属性和目标 device 查询实例能力。实际传入 `&minor, cudaDevAttrComputeCapabilityMinor, device_id`。 [utils.cuh 第 357 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/utils.cuh#L357)

<a id="read-ae42cc9b392e19"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&major, cudaDevAttrComputeCapabilityMajor, device_index`。 [tma.cuh 第 37 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/csrc/cuffpa/tma.cuh#L37)

<a id="read-f1815e7a64942e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&major, cudaDevAttrComputeCapabilityMajor, device`。 按属性和目标 device 查询实例能力。实际传入 `&minor, cudaDevAttrComputeCapabilityMinor, device`。 按属性和目标 device 查询实例能力。实际传入 `&reserved_smem_size, cudaDevAttrReservedSharedMemoryPerBlock, curr_device`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_size_optin, cudaDevAttrMaxSharedMemoryPerBlockOptin, curr_device`。 按属性和目标 device 查询实例能力。实际传入 `&uva, cudaDevAttrUnifiedAddressing, device`。 [util_device.cuh 第 417 行等 5 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_device.cuh#L417)

<a id="read-8ad08a360cdcaa"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&maxDynamicShmSize, cudaDevAttrMaxSharedMemoryPerBlockOptin, deviceId`。 按属性和目标 device 查询实例能力。实际传入 `&smCount, cudaDevAttrMultiProcessorCount, deviceId`。 [helixAllToAll.cu 第 501 行等 3 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/helixAllToAll.cu#L501)

<a id="read-67e37c4c085398"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&maxSharedMem, cudaDevAttrMaxSharedMemoryPerBlockOptin, cudaDev`。 按属性和目标 device 查询实例能力。实际传入 `&archMajor, cudaDevAttrComputeCapabilityMajor, cudaDev`。 按属性和目标 device 查询实例能力。实际传入 `&archMinor, cudaDevAttrComputeCapabilityMinor, cudaDev`。 [init.cc 第 1778 行等 3 处](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/init.cc#L1778)

<a id="read-ffea7c1fe5f211"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&maxThreadsPerSM, cudaDevAttrMaxThreadsPerMultiProcessor, device`。 [quantization.cuh 第 67 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/quantization.cuh#L67)

<a id="read-011399fafe908a"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_SMs, cudaDevAttrMultiProcessorCount, devid`。 [green_context.cuh 第 244 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/exec/green_context.cuh#L244)

<a id="read-7807badb036a24"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_dim_x, cudaDevAttrMaxGridDimX, device_ordinal`。 [dispatch_reduce_by_key.cuh 第 461 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce_by_key.cuh#L461)

<a id="read-95db0ae4007ec1"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_dim_x, cudaDevAttrMaxGridDimX, device_ordinal`。 [dispatch_scan_by_key.cuh 第 404 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L404)

<a id="read-fff631578428d4"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_shared_mem, cudaDevAttrMaxSharedMemoryPerBlockOptin, 0`。 [naive_ws_hgemm_sm8x.cu 第 428 行](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/ws-hgemm/naive_ws_hgemm_sm8x.cu#L428)

<a id="read-8df2611f11d48c"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [flash_bwd_launch_template.h 第 141 行等 6 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_bwd_launch_template.h#L141)

<a id="read-8fd43233dc1a4e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [cutlass_fused_moe_kernels.cuh 第 470 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/cutlass_backend/cutlass_fused_moe_kernels.cuh#L470)

<a id="read-62f8b65024747d"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [compute_occupancy.h 第 35 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/compute_occupancy.h#L35)

<a id="read-d8725cb490caf7"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block_optin, cudaDevAttrMaxSharedMemoryPerBlockOptin, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 [prefill.cuh 第 2062 行等 7 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/prefill.cuh#L2062)

<a id="read-921ccb60b55b42"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 [pod.cuh 第 254 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/pod.cuh#L254)

<a id="read-05d10b932e9c2a"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, dev_id`。 按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 [batch_pod.cuh 第 185 行等 2 处](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/batch_pod.cuh#L185)

<a id="read-7e1d70e7c5dfdb"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [flash_fwd_launch_template.h 第 295 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/csrc/flash_attn/src/flash_fwd_launch_template.h#L295)

<a id="read-fe0b7b627e7964"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_sm, cudaDevAttrMaxSharedMemoryPerMultiprocessor, device`。 按属性和目标 device 查询实例能力。实际传入 `&max_smem_per_block, cudaDevAttrMaxSharedMemoryPerBlockOptin, device`。 [flash_fwd_launch_template.h 第 282 行等 2 处](https://github.com/Dao-AILab/flash-attention/blob/5301a359f59ef8fa10f211618d9f7a69716a8898/csrc/flash_attn/src/flash_fwd_launch_template.h#L282)

<a id="read-2783af77393b8c"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_size, cudaDevAttrMaxSharedMemoryPerBlockOptin, device_idx`。 [testbed_conv.hpp 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device_3x/testbed_conv.hpp#L255)

<a id="read-7ee9354fe68199"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_size, cudaDevAttrMaxSharedMemoryPerBlockOptin, device_idx`。 [testbed_conv.hpp 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/device_3x/testbed_conv.hpp#L255)

<a id="read-c1fab0d3b473c2"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&max_smem_size, cudaDevAttrMaxSharedMemoryPerBlockOptin, device_idx`。 [testbed_conv.hpp 第 237 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/conv/device_3x/testbed_conv.hpp#L237)

<a id="read-97ec81671b29a6"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&memoryClockRate, cudaDevAttrMemoryClockRate, dev`。 按属性和目标 device 查询实例能力。实际传入 `&memoryBusWidth, cudaDevAttrGlobalMemoryBusWidth, dev`。 [test_util.h 第 293 行等 2 处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_util.h#L293)

<a id="read-ae5f015ecd12b3"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiProcessorCount, cudaDevAttrMultiProcessorCount, device`。 [quantization.cu 第 724 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/cpp/kernels/quantization.cu#L724)

<a id="read-ce15a6615f6e01"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multi_processor_count, cudaDevAttrMultiProcessorCount, device_id`。 [trtllm_alltoall.cuh 第 58 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/trtllm_alltoall.cuh#L58)

<a id="read-259538f73a81f9"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multi_processor_count, cudaDevAttrMultiProcessorCount, device_id`。 [trtllm_alltoall_prepare.cu 第 33 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_alltoall_prepare.cu#L33)

<a id="read-68f95f7b11e60c"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multi_processor_count, cudaDevAttrMultiProcessorCount, device_id`。 [decoder_impl_common.h 第 36 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/decoder_impl_common.h#L36)

<a id="read-a1130bd82364a7"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multi_processor_count_, cudaDevAttrMultiProcessorCount, device`。 [fpA_intB_gemm_template.h 第 403 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/fpA_intB_gemm/fpA_intB_gemm_template.h#L403)

<a id="read-711c4f5545a963"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multi_processor_count_, cudaDevAttrMultiProcessorCount, device`。 [moe_gemm_template_dispatch.h 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/kernels/cutlass_kernels/moe_gemm/moe_gemm_template_dispatch.h#L737)

<a id="read-35e7022e6722ca"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_idx`。 [base_grouped.h 第 304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/device/base_grouped.h#L304)

<a id="read-1313386fa44ee3"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_idx`。 [base_grouped.h 第 304 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/device/base_grouped.h#L304)

<a id="read-eac446d207fd62"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_idx`。 [base_grouped.h 第 304 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/device/base_grouped.h#L304)

<a id="read-de207b735dcf2f"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_idx`。 [base_grouped.h 第 304 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/device/base_grouped.h#L304)

<a id="read-ff35d57854dc65"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&numSms, cudaDevAttrMultiProcessorCount, device`。 [trtllm_fused_moe_dev_kernel.cu 第 350 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/fused_moe/trtllm_backend/trtllm_fused_moe_dev_kernel.cu#L350)

<a id="read-7b2625c7c2c8b4"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_device_sms, cudaDevAttrMultiProcessorCount, device_id`。 按属性和目标 device 查询实例能力。实际传入 `&device_clock_rate_khz, cudaDevAttrClockRate, device_id`。 [nixl_ep.cpp 第 119 行等 2 处](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/nixl_ep.cpp#L119)

<a id="read-fe6cdf046f5b8e"></a> `cudaDeviceGetAttribute`。按属性和目标 device 查询实例能力。实际传入 `&num_sm, cudaDevAttrMultiProcessorCount, dev_id`。 [decode.cuh 第 706 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/attention/decode.cuh#L706)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
