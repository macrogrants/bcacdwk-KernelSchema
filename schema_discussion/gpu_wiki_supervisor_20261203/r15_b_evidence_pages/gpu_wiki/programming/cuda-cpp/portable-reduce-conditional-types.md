# PORTABLE reduce · 复合类型与条件选择

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-04755774e9de549"></a> `segmented_reduce`。要求无符号整数；实际模板参数 `OffsetT`。 [原特化第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c/parallel/src/segmented_reduce.cu#L45)

<a id="pred-36c8e0045350f4d"></a> `::NondeterministicDeviceReduceAtomicKernel`。编译期类型判定 `is_cuda_std_plus` 必须对 `ReductionOpT` 成立。 [原特化第 536 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_reduce.cuh#L536)

<a id="pred-6bead2525b82f3c"></a> `::ThreadReduce`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `has_binary_call_operator` 必须对 `ReductionOp, ValueT` 成立。 [原特化第 416 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L416)

<a id="pred-d902682208af746"></a> `::ThreadReduce`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `has_binary_call_operator` 必须对 `ReductionOp, ValueT` 成立。 [原特化第 508 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L508)

<a id="pred-484704f8541a02b"></a> `::ThreadReduce`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Input` 成立。 [原特化第 414 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L414)

<a id="pred-4635525225d5f5c"></a> `::ThreadReduce`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Input` 成立。 [原特化第 506 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L506)

<a id="pred-ae54d2bf10ef90a"></a> `::ThreadReducePartial`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `has_binary_call_operator` 必须对 `ReductionOp, ValueT` 成立。 [原特化第 391 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L391)

<a id="pred-4e3221708386c7e"></a> `::ThreadReducePartial`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Input` 成立。 [原特化第 389 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_reduce.cuh#L389)

<a id="pred-3630e18f6283f47"></a> `::cudaError_t ArgMax`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 1922 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1922)

<a id="pred-c6c1b5f224b76e5"></a> `::cudaError_t ArgMin`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 1159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1159)

<a id="pred-3d01a938e42ed21"></a> `::cudaError_t Max`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 1544 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L1544)

<a id="pred-1ad7679442ba92d"></a> `::cudaError_t Min`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 909 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L909)

<a id="pred-c22cf824757f245"></a> `::cudaError_t Reduce`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 447 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L447)

<a id="pred-9fe90afe4b14537"></a> `::cudaError_t Sum`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 583 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_reduce.cuh#L583)

<a id="pred-26991dc37d23c4a"></a> `::multi_gpu_barrier`。排除以下情形（（`is_start` 必须为真）且（`need_fence` 必须为真））。 [原特化第 193 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/comm/vllm_custom_all_reduce.cuh#L193)

<a id="pred-51600acc3b71fc3"></a> `::namespace`。编译分支 _CCCL_HAS_CONCEPTS() 生效时，编译期类型判定 `reduce_policy_selector` 必须对 `policy_selector` 成立。 [原特化第 402 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_reduce.cuh#L402)

<a id="pred-1489f4a74db4180"></a> `::namespace detail::segmented_reduce`。编译分支 _CCCL_HAS_CONCEPTS() 生效时，编译期类型判定 `segmented_reduce_policy_selector` 必须对 `policy_selector` 成立。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_segmented_reduce.cuh#L67)

<a id="pred-b54dc73a1631c16"></a> `::reduce`。编译分支 0 生效时，编译期类型判定 `__queryable_with` 必须对 `decltype(env), ::cuda::mr::__get_memory_resource_t` 成立。 [原特化第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/base.cuh#L66)

<a id="pred-48e98c7c6c8380b"></a> `DeviceReduceKernelSource::namespace detail::reduce`。类型没有实例数据成员；实际模板参数 `PolicySelector`。 [原特化第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_reduce.cuh#L60)

<a id="pred-a850578ec5f7532"></a> `DeviceSegmentedReduceKernelSource::namespace detail::segmented_reduce`。类型没有实例数据成员；实际模板参数 `PolicySelector`。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_segmented_reduce.cuh#L54)

<a id="pred-0ccdbacbf9d24b8"></a> `WarpReduceShfl::namespace`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `LOGICAL_WARP_THREADS`。 [原特化第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_reduce_shfl.cuh#L94)

[返回PORTABLE reduce 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
