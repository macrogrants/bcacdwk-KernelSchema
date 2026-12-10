# PORTABLE cub · 复合类型与条件选择（1）

先确定实例化哪个特化。或条件列出允许的组合；且条件须同时成立。编译失败时，可先检查选择到哪一支，再逐项核数据类型和布局。

<a id="pred-918a545ae8667f8"></a> `catch2_test_device_transform`。排除以下情形（类型须能按字节作平凡复制；实际模板参数 `non_trivial`）。 [原特化第 543 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L543)

<a id="pred-a21fa649a1babf3"></a> `catch2_test_device_scan_invalid`。排除以下情形（编译期类型判定 `is_primitive` 必须对 `segment` 成立）。 [原特化第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L38)

<a id="pred-a04879f33c14a38"></a> `catch2_test_device_transform`。排除以下情形（编译期类型判定 `is_trivially_default_constructible` 必须对 `non_default_constructible` 成立）。 [原特化第 263 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L263)

<a id="pred-b8687a65fe64425"></a> `catch2_test_device_transform`。排除以下情形（编译期类型判定 `is_trivially_relocatable` 必须对 `non_trivial` 成立）。 [原特化第 544 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L544)

<a id="pred-9b7affa094da1c6"></a> `catch2_test_device_find_if`。排除以下情形（须有可用的默认构造；实际模板参数 `NotDefaultConstructible`）。 [原特化第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L240)

<a id="pred-333d972b9dc87a8"></a> `catch2_test_device_transform`。排除以下情形（须有可用的默认构造；实际模板参数 `non_default_constructible`）。 [原特化第 264 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L264)

<a id="pred-a1b21ffa732cd8e"></a> `dispatch_transform`。类型没有实例数据成员；实际模板参数 `PolicySelector`。 [原特化第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_transform.cuh#L99)

<a id="pred-581b9674a7ea09c"></a> `catch2_test_device_transform`。类型须能按字节作平凡复制；实际模板参数 `non_default_constructible`。 [原特化第 265 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L265)

<a id="pred-08e4ce7f73707fc"></a> `catch2_test_device_scan_invalid`。编译期类型判定 `is_primitive` 必须对 `primitive_t` 成立。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_invalid.cu#L39)

<a id="pred-fc110ad9d201c59"></a> `catch2_test_device_transform`。编译期类型判定 `is_trivially_relocatable` 必须对 `non_default_constructible` 成立。 [原特化第 266 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform.cu#L266)

<a id="pred-03f6cde9eb630ce"></a> `catch2_test_env_launch_helper`。编译期类型判定 `resource` 必须对 `device_memory_resource` 成立。 [原特化第 239 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L239)

<a id="pred-020e1292efd3a8d"></a> `catch2_test_env_launch_helper`。编译期类型判定 `resource` 必须对 `device_side_memory_resource` 成立。 [原特化第 341 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L341)

<a id="pred-3b32776422dd59e"></a> `catch2_test_env_launch_helper`。编译期类型判定 `resource` 必须对 `throwing_memory_resource` 成立。 [原特化第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L283)

<a id="pred-c4eb5456000d7e5"></a> `util_type`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，此特化执行编译期谓词 `::cuda::std::numeric_limits<T>::is_specialized`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 799 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L799)

<a id="pred-72e27df5558f72a"></a> `util_type`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，此特化执行编译期谓词 `::cuda::std::numeric_limits<T>::is_specialized`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 844 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L844)

<a id="pred-38e2d83e900e432"></a> `util_type`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，此特化执行编译期谓词 `::cuda::std::numeric_limits<T>::is_specialized`，结果必须为真；应沿该具名类型/函数的选中实现确定实际参数。 [原特化第 887 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L887)

<a id="pred-7016d52db320da3"></a> `util_type`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，要求浮点类型；实际模板参数 `T`。 [原特化第 889 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L889)

<a id="pred-8d25a1059107a19"></a> `util_type`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，要求浮点类型；实际模板参数 `T`。 [原特化第 890 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L890)

<a id="pred-1397f150d172e62"></a> `::ThreadScanExclusivePartial`。编译期类型判定 `has_binary_call_operator` 必须对 `ScanOp, ValueT` 成立。 [原特化第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L194)

<a id="pred-2a642a599b10687"></a> `::ThreadScanExclusivePartial`。编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Input` 成立。 [原特化第 190 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L190)

<a id="pred-8a240f254a86505"></a> `::ThreadScanExclusivePartial`。编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Output` 成立。 [原特化第 192 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L192)

<a id="pred-40562d0570f2b20"></a> `::ThreadScanInclusivePartial`。编译期类型判定 `has_binary_call_operator` 必须对 `ScanOp, ValueT` 成立。 [原特化第 444 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L444)

<a id="pred-8cadccb7cf61dfe"></a> `::ThreadScanInclusivePartial`。编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Input` 成立。 [原特化第 440 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L440)

<a id="pred-17a3595149f791e"></a> `::ThreadScanInclusivePartial`。编译期类型判定 `is_fixed_size_random_access_range` 必须对 `Output` 成立。 [原特化第 442 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_scan.cuh#L442)

<a id="pred-4458ffde4cd1b15"></a> `::_CCCL_FORCEINLINE unsigned_implicit_prom_t<DivisorType> multiply_extract_higher_bits`。编译期类型判定 `supported_integral` 必须对 `R` 成立。 [原特化第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/fast_modulo_division.cuh#L92)

<a id="pred-29c925477bebcaf"></a> `::_CCCL_FORCEINLINE unsigned_implicit_prom_t<DivisorType> multiply_extract_higher_bits`。编译期类型判定 `supported_integral` 必须对 `T` 成立。 [原特化第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/fast_modulo_division.cuh#L91)

<a id="pred-9362b0036098e3e"></a> `::check_arch_is_in_list`。编译分支 CUDA_SM_LIST 生效时，参数包中的元素按折叠运算逐项检查 `((SelectedPolicyArch == arch_id{ArchList * CUDA_SM_LIST_SCALE / 10}) &#124;&#124; ...)`。 [原特化第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_arch_dispatch.cu#L47)

<a id="pred-d2f1bf8391d3c2a"></a> `::comparable_int_to_floating_point`。编译期类型判定 `__cccl_is_integer` 必须对 `IntegerType` 成立。 [原特化第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/integer_utils.cuh#L81)

<a id="pred-931f376d85c9b83"></a> `::cudaError_t Batched`。编译期类型判定 `is_pointer` 必须对 `cub::detail::it_value_t<InputBufferIt>` 成立。 [原特化第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_memcpy.cuh#L156)

<a id="pred-aa45835be6a44d9"></a> `::cudaError_t Batched`。编译期类型判定 `is_pointer` 必须对 `cub::detail::it_value_t<OutputBufferIt>` 成立。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_memcpy.cuh#L159)

<a id="pred-0348d4638018dcc"></a> `::cudaError_t dispatch_topk_hub`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_topk.cuh#L59)

<a id="pred-14a96fe9a5154d4"></a> `::device_merge_kernel`。编译期类型判定 `is_invocable` 必须对 `CompareOp, key_t, key_t` 成立。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_merge.cuh#L139)

<a id="pred-d72059fdfca20b1"></a> `::dispatch_arch`。类型没有实例数据成员；实际模板参数 `PolicySelector`。 [原特化第 139 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/arch_dispatch.cuh#L139)

<a id="pred-7ab52e38f2c689e"></a> `::floating_point_to_comparable_int`。编译期类型判定 `is_cuda_minimum_maximum` 必须对 `MinMaxOp, T` 成立。 [原特化第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/integer_utils.cuh#L68)

<a id="pred-6f4b21fc14fcb74"></a> `::floating_point_to_comparable_int`。要求浮点类型；实际模板参数 `T`。 [原特化第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/integer_utils.cuh#L67)

<a id="pred-e8f9927f3be3cfa"></a> `::inclusive_scan`。要求浮点类型；实际模板参数 `FloatingPointT`。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/log-cdf-from-log-pdfs.cu#L118)

<a id="pred-b6f04c2b20b9243"></a> `::inclusive_scan`。（`T` 必须满足整型条件）且（要求无符号整数；实际模板参数 `T`）。 [原特化第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L106)

<a id="pred-471104ea73bf0bb"></a> `::launch`。编译分支 TEST_LAUNCH == 2 生效时，排除以下情形（编译期类型判定 `__queryable_with` 必须对 `env_t, cuda::mr::__get_memory_resource_t` 成立）。 [原特化第 417 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L417)

<a id="pred-3c50653c43ea84c"></a> `::launch`。编译分支 TEST_LAUNCH == 2，编译分支 TEST_LAUNCH == 1 生效时，排除以下情形（编译期类型判定 `__queryable_with` 必须对 `env_t, cuda::mr::__get_memory_resource_t` 成立）。 [原特化第 493 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L493)

<a id="pred-0cf7cf4889bba3e"></a> `::launch`。编译分支 TEST_LAUNCH == 2，编译分支 TEST_LAUNCH == 1，前项的 else 分支 生效时，排除以下情形（编译期类型判定 `__queryable_with` 必须对 `env_t, cuda::mr::__get_memory_resource_t` 成立）。 [原特化第 548 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_env_launch_helper.h#L548)

<a id="pred-1780843e3141b5c"></a> `::load_store_type`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `Bytes`。 [原特化第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L171)

<a id="pred-23a57ffb3d22269"></a> `::merge_integers`。编译期类型判定 `__cccl_is_integer` 必须对 `Input` 成立。 [原特化第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/integer_utils.cuh#L53)

<a id="pred-04326168b7e0b9b"></a> `::namespace`。编译期类型判定 `is_valid_logical_warp_size` 必须对 `LogicalWarpSize` 成立。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L29)

<a id="pred-4a56ab5705e91a3"></a> `::namespace`。编译期类型判定 `is_valid_logical_warp_size` 必须对 `LogicalWarpSize` 成立。 [原特化第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/warp_utils.cuh#L43)

<a id="pred-e70096386f07274"></a> `::namespace detail::transform`。编译期类型判定 `is_trivial` 必须对 `decltype(aligned_ptr)` 成立。 [原特化第 946 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L946)

<a id="pred-eddf2109e66e57d"></a> `::namespace detail::transform`。编译分支 _CCCL_HAS_CONCEPTS() 生效时，编译期类型判定 `transform_policy_selector` 必须对 `policy_selector<1>` 成立。 [原特化第 462 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/tuning/tuning_transform.cuh#L462)

<a id="pred-41e28e93f1cdf30"></a> `::split_integer`。编译期类型判定 `__cccl_is_integer` 必须对 `Input` 成立。 [原特化第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/integer_utils.cuh#L39)

<a id="pred-a71fd8dff2ac6a2"></a> `::transform_kernel`。条件分支 (policy.algorithm == Algorithm::prefetch)，前项的 else 分支，条件分支 (policy.algorithm == Algorithm::vectorized)，前项的 else 分支，条件分支 (policy.algorithm == Algorithm::memcpy_async)，前项的 else 分支，条件分支 (policy.algorithm == Algorithm::ublkcp)，前项的 else 分支 生效时，排除以下情形（调用判定 `sizeof` 的结果须为真；判定实参 `Offset`）。 [原特化第 1082 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_transform.cuh#L1082)

<a id="pred-c2478dba6ad392a"></a> `BlockLoadToShared::SharedBufferSizeBytes`。调用判定 `has_single_bit` 的结果须为真；判定实参 `unsigned{GmemAlign}`。 [原特化第 425 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L425)

<a id="pred-c9d1f01df9f65ca"></a> `BlockLoadToShared::_CCCL_FORCEINLINE ::cuda::std::span<T> CopyAsync`。编译期类型判定 `is_trivially_relocatable` 必须对 `T` 成立。 [原特化第 291 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L291)

<a id="pred-03a6012b55d4451"></a> `BlockLoadToShared::_CCCL_FORCEINLINE ::cuda::std::span<T> CopyAsync`。调用判定 `has_single_bit` 的结果须为真；判定实参 `unsigned{GmemAlign}`。 [原特化第 292 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_load_to_shared.cuh#L292)

<a id="pred-9ec96c379dbed33"></a> `BlockMergeSortStrategy`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `NumThreads`。 [原特化第 177 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/block/block_merge_sort.cuh#L177)

<a id="pred-5be26bb48389917"></a> `ChunkToMat`。（`T` 必须满足整型条件）且（要求无符号整数；实际模板参数 `T`）。 [原特化第 138 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/rabin-karp-second-fingerprinting.cu#L138)

<a id="pred-5f927e90937a8af"></a> `CubVector`。编译分支 _CCCL_DOXYGEN_INVOKED 生效时，排除以下情形（调用判定 `sizeof` 的结果须为真；判定实参 `T`）。 [原特化第 457 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/util_type.cuh#L457)

<a id="pred-a44ef0016a28ef5"></a> `DeviceRadixSortKernelSource::namespace detail::radix_sort`。类型没有实例数据成员；实际模板参数 `PolicySelector`。 [原特化第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_radix_sort.cuh#L58)

<a id="pred-94f0684711bd8c3"></a> `DeviceScan::scan_impl_env`。排除以下情形（编译期类型判定 `__queryable_with` 必须对 `EnvT, ::cuda::execution::determinism::__get_determinism_t` 成立）。 [原特化第 159 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_scan.cuh#L159)

<a id="pred-a9974f358784295"></a> `DeviceTransform::cudaError_t Fill`。编译期类型判定 `is_assignable` 必须对 `detail::it_reference_t<RandomAccessIteratorOut>, Value` 成立。 [原特化第 509 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_transform.cuh#L509)

<a id="pred-2501a0a7c60faa9"></a> `DeviceTransform::cudaError_t Generate`。编译期类型判定 `is_assignable` 必须对 `detail::it_reference_t<RandomAccessIteratorOut>, invoke_result_t<Generator>` 成立。 [原特化第 442 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_transform.cuh#L442)

<a id="pred-da8012fd8e384d1"></a> `DeviceTransform::cudaError_t Generate`。编译期类型判定 `is_invocable` 必须对 `Generator` 成立。 [原特化第 441 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/device_transform.cuh#L441)

<a id="pred-38c5a2c16a7b5ac"></a> `DispatchScan`。（要求无符号整数；实际模板参数 `OffsetT`）且（`sizeof(OffsetT)` 取值至少为 `4`）。 [原特化第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan.cuh#L140)

<a id="pred-fef72c44a6aaeb1"></a> `DispatchScanByKey`。（要求无符号整数；实际模板参数 `OffsetT`）且（`sizeof(OffsetT)` 取值至少为 `4`）。 [原特化第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/dispatch_scan_by_key.cuh#L224)

<a id="pred-0dc4a491f2f0c2f"></a> `SimdMax`。该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L118)

<a id="pred-9f1d6f390a184f1"></a> `SimdMin`。该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L54)

<a id="pred-9c5b5ac3f23ec96"></a> `SimdMul`。该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L274)

<a id="pred-c5091585ed27e72"></a> `SimdMul<__nv_bfloat162>::CudaOperatorToSimdX2`。编译分支 _CCCL_HAS_NVBF16() 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 374 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L374)

<a id="pred-dd84cd460764cf3"></a> `SimdMul<__nv_bfloat162>::VectorTypeX2`。编译分支 _CCCL_HAS_NVBF16() 生效时，该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 330 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L330)

<a id="pred-1b7b60b8a4a34f1"></a> `SimdSum`。该模板分支在实例化时直接拒绝；实际模板参数 `T`。 [原特化第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/thread/thread_simd.cuh#L182)

<a id="pred-dcda1d7e0c06246"></a> `Transforms::ScaleTransform::namespace detail::histogram`。类型须能按字节作平凡复制；实际模板参数 `CommonT`。 [原特化第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/device/dispatch/kernels/kernel_histogram.cuh#L81)

<a id="pred-4f41fb00bd42fcc"></a> `WarpExchangeShfl::namespace`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `LOGICAL_WARP_THREADS`。 [原特化第 29 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_shfl.cuh#L29)

<a id="pred-0bb90f14883005a"></a> `WarpExchangeSmem::namespace`。调用判定 `is_power_of_two` 的结果须为真；判定实参 `LOGICAL_WARP_THREADS`。 [原特化第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/warp/specializations/warp_exchange_smem.cuh#L35)

[返回PORTABLE cub 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-956856639)
