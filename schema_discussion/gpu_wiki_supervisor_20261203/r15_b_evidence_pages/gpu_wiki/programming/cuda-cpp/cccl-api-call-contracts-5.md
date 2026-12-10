# cccl · 按真实参数检查库调用（5）

在固定调用者或测试中识别模板实参、参与者和数据对象，再选用相同的底层 API。

<a id="api-50aa7989b5250"></a> **`make_transform_iterator`**（`::transpose`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `indices`, `transpose_index(n, m)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L56)

<a id="api-8a5d4a52dd292"></a> **`make_transform_iterator`**（`TestTransformOutputIteratorReduceByKey::operator()`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `h_values.begin()`, `::cuda::std::negate<T>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_output_iterator_reduce_by_key.cu#L34)

<a id="api-12d5c1acadb8b"></a> **`make_transform_iterator`**（`head_flags::namespace`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `thrust::counting_iterator<IndexType>(0)`, `head_flag_functor(first, binary_pred)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L59)

<a id="api-731b8889f318f"></a> **`make_transform_iterator`**（`tail_flags::tail_flags`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `thrust::counting_iterator<IndexType>(0)`, `tail_flag_functor(first, last)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L68)

<a id="api-ef3c0f5b590bf"></a> **`make_transform_iterator`**（`tail_flags::tail_flags`）。对底层元素按需应用一元变换后以 iterator 暴露，不强制先生成中间数组。实参 `thrust::counting_iterator<IndexType>(0)`, `tail_flag_functor(first, last, binary_pred)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L74)

<a id="api-bd0fdbe0dec46"></a> **`make_zip_iterator`**（`::jfa`）。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实参 `in.begin()`, `in.begin() + k`, `in.begin() + m * k`, `in.begin() - k`, `in.begin() - m * k`, `in.begin() + k + m * k`, `in.begin() + k - m * k`, `in.begin() - k + m * k`, `in.begin() - k - m * k`, `thrust::counting_iterator<int>(0)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/discrete_voronoi.cu#L178)

<a id="api-202e618507f7a"></a> **`make_zip_iterator`**（`::jfa`）。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实参 `in.begin()`, `in.begin() + k`, `in.begin() + m * k`, `in.begin() - k`, `in.begin() - m * k`, `in.begin() + k + m * k`, `in.begin() + k - m * k`, `in.begin() - k + m * k`, `in.begin() - k - m * k`, `thrust::counting_iterator<int>(0)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/discrete_voronoi.cu#L189)

<a id="api-78f6c8fa7d085"></a> **`make_zip_iterator`**（`TestNestedZipFunction::operator()`）。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。实参 `thrust::make_zip_iterator(thrust::make_permutation_iterator(PX.begin(), SS.begin()), thrust::make_permutation_iterator(PY.begin(), SS.begin()))`, `thrust::make_zip_iterator(thrust::make_permutation_iterator(PX.begin(), ST.begin()), thrust::make_permutation_iterator(PY.begin(), ST.begin()))`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L135)

<a id="api-2303a52feb4d2"></a> **`maximum`**。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。实参 `v1`, `v2`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_api.cu#L383)

<a id="api-29d323a1d8672"></a> **`maximum`**。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `>{}, init, static_cast<int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L21)

<a id="api-c903451021d2f"></a> **`maximum`**。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `>{}, init, static_cast<int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L32)

<a id="api-09a60946078ca"></a> **`maximum`**（`::TestMaximumFunctional`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L242)

<a id="api-024745efed1f6"></a> **`maximum`**（`::expand`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `difference_type`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L43)

<a id="api-e3487aeca4af6"></a> **`maximum`**（`::main`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `float`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/max_abs_diff.cu#L30)

<a id="api-ef44788c6e722"></a> **`maximum`**（`TestPairScan::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `P`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_scan.cu#L58)

<a id="api-b39c2142920d0"></a> **`maximum`**（`TestPairScan::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `P`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_scan.cu#L59)

<a id="api-011d8874d1a1a"></a> **`maximum`**（`TestPairScan::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `P`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_scan.cu#L68)

<a id="api-c57ca07b0add3"></a> **`maximum`**（`TestPairScan::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `P`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_scan.cu#L69)

<a id="api-860244f482456"></a> **`maximum`**（`TestScanWithOperator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L287)

<a id="api-8cb487c2d019e"></a> **`maximum`**（`TestScanWithOperator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L288)

<a id="api-1029aec03d41f"></a> **`maximum`**（`TestScanWithOperator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L291)

<a id="api-91f8fcd40fc5b"></a> **`maximum`**（`TestScanWithOperator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L292)

<a id="api-d1b4d55ad5207"></a> **`maximum`**（`TestScanWithOperatorToDiscardIterator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L309)

<a id="api-fefa41166bd9c"></a> **`maximum`**（`TestScanWithOperatorToDiscardIterator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L312)

<a id="api-d4319ebb0763b"></a> **`maximum`**（`TestScanWithOperatorToDiscardIterator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L318)

<a id="api-0895b8ef65dbf"></a> **`maximum`**（`TestScanWithOperatorToDiscardIterator::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L321)

<a id="api-9a60ed904b2e6"></a> **`maximum`**（`scan_op::operator()`）。在所选二元比较中返回较大值，类型与特殊值行为依实际函数对象。实参 `v1.maximum()`, `v2.maximum()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L98)

<a id="api-313c80bba740a"></a> **`minimum`**（`::TestMinimumFunctional`）。在所选二元比较中返回较小值。模板选择 `T`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L259)

<a id="api-aefc34048ed91"></a> **`minimum`**（`scan_op::operator()`）。在所选二元比较中返回较小值。实参 `v1.minimum()`, `v2.minimum()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L97)

<a id="api-529ab432e8a59"></a> **`reduce_by_key`**（`TestZipIteratorReduceByKey::operator()`）。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `d_data0.begin()`, `d_data0.end()`, `thrust::make_zip_iterator(d_data1.begin(), d_data2.begin())`, `d_data3.begin()`, `thrust::make_zip_iterator(d_data4.begin(), d_data5.begin())`, `cuda::std::equal_to<T>()`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L57)

<a id="api-da77cdf382f7d"></a> **`reduce_by_key`**（`TestZipIteratorReduceByKey::operator()`）。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `h_data0.begin()`, `h_data0.end()`, `thrust::make_zip_iterator(h_data1.begin(), h_data2.begin())`, `h_data3.begin()`, `thrust::make_zip_iterator(h_data4.begin(), h_data5.begin())`, `cuda::std::equal_to<T>()`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L47)

<a id="api-4cb1f72d901e4"></a> **`reduce_by_key`**（`TestZipIteratorReduceByKey::operator()`）。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data0.begin())`, `thrust::make_zip_iterator(d_data0.end(), d_data0.end())`, `thrust::make_zip_iterator(d_data1.begin(), d_data2.begin())`, `thrust::make_zip_iterator(d_data3.begin(), d_data4.begin())`, `thrust::make_zip_iterator(d_data5.begin(), d_data6.begin())`, `cuda::std::equal_to<Tuple>()`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L105)

<a id="api-4ab825d4f70fd"></a> **`reduce_by_key`**（`TestZipIteratorReduceByKey::operator()`）。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data0.begin())`, `thrust::make_zip_iterator(h_data0.end(), h_data0.end())`, `thrust::make_zip_iterator(h_data1.begin(), h_data2.begin())`, `thrust::make_zip_iterator(h_data3.begin(), h_data4.begin())`, `thrust::make_zip_iterator(h_data5.begin(), h_data6.begin())`, `cuda::std::equal_to<Tuple>()`, `TuplePlus<Tuple>()`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L95)

<a id="api-d6fdbd88208a7"></a> **`round_down`**。向下对齐到给定粒度。实参 `::cuda::std::to_underlying(__a)`, `::cuda::std::to_underlying(__b)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/round_down.h#L95)

<a id="api-2e4c72712aed3"></a> **`round_down`**（`::::cuda::std::common_type_t<::cuda::std::underlying_type_t<_Tp>, _Up> round_down`）。向下对齐到给定粒度。实参 `::cuda::std::to_underlying(__a)`, `__b`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/round_down.h#L81)

<a id="api-efd8f75f24564"></a> **`round_down`**（`::::cuda::std::common_type_t<_Tp, ::cuda::std::underlying_type_t<_Up>> round_down`）。向下对齐到给定粒度。实参 `__a`, `::cuda::std::to_underlying(__b)`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/round_down.h#L68)

<a id="api-1adf4e2f3c4a2"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::can_flush_remote_writes`, `::cudaDevAttrCanFlushRemoteWrites`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L165)

<a id="api-d08ef094563e9"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::can_map_host_memory`, `::cudaDevAttrCanMapHostMemory`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L131)

<a id="api-5ebaaa40e3b36"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::can_use_host_pointer_for_registered_mem`, `::cudaDevAttrCanUseHostPointerForRegisteredMem`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L161)

<a id="api-d9ef6f29e08fe"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::clock_rate`, `::cudaDevAttrClockRate`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L124)

<a id="api-f84b2956f6b38"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::compute_capability_major`, `::cudaDevAttrComputeCapabilityMajor`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L141)

<a id="api-452bb647d6b0d"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::compute_capability_minor`, `::cudaDevAttrComputeCapabilityMinor`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L142)

<a id="api-c2c5a9b745e19"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::compute_mode`, `::cudaDevAttrComputeMode`, `::cudaComputeMode`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L132)

<a id="api-f83cd7eaf30ad"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::compute_preemption_supported`, `::cudaDevAttrComputePreemptionSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L160)

<a id="api-f6f83c0531f65"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::concurrent_kernels`, `::cudaDevAttrConcurrentKernels`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L133)

<a id="api-3d7eb5ff262dd"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::concurrent_managed_access`, `::cudaDevAttrConcurrentManagedAccess`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L159)

<a id="api-471e194eefb59"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::cooperative_launch`, `::cudaDevAttrCooperativeLaunch`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L164)

<a id="api-c68e1bf8bf13f"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::deferred_mapping_cuda_array_supported`, `::cudaDevAttrDeferredMappingCudaArraySupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L201)

<a id="api-30887927f5e6b"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::direct_managed_mem_access_from_host`, `::cudaDevAttrDirectManagedMemAccessFromHost`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L170)

<a id="api-041c0dafb47d2"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::ecc_enabled`, `::cudaDevAttrEccEnabled`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L134)

<a id="api-32449705a68c0"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::global_l1_cache_supported`, `::cudaDevAttrGlobalL1CacheSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L144)

<a id="api-62febef935bd1"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::gpu_direct_rdma_supported`, `::cudaDevAttrGPUDirectRDMASupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L191)

<a id="api-0fa2c6382d2a0"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::gpu_direct_rdma_writes_ordering`, `::cudaDevAttrGPUDirectRDMAWritesOrdering`, `::cudaGPUDirectRDMAWritesOrdering`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L195)

<a id="api-3febd71413dfb"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::gpu_overlap`, `::cudaDevAttrGpuOverlap`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L127)

<a id="api-5f3e9ec71f60e"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::host_native_atomic_supported`, `::cudaDevAttrHostNativeAtomicSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L154)

<a id="api-16d6ef2834108"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::host_register_read_only_supported`, `::cudaDevAttrHostRegisterReadOnlySupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L187)

<a id="api-3276c181ea2c5"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::host_register_supported`, `::cudaDevAttrHostRegisterSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L166)

<a id="api-e3a0778d28cd1"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::integrated`, `::cudaDevAttrIntegrated`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L130)

<a id="api-e5606895a598b"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::ipc_event_support`, `::cudaDevAttrIpcEventSupport`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L204)

<a id="api-a3878f3c9ca38"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::is_multi_gpu_board`, `::cudaDevAttrIsMultiGpuBoard`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L152)

<a id="api-988e8843efb8c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::kernel_exec_timeout`, `::cudaDevAttrKernelExecTimeout`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L129)

<a id="api-a67fdd1ee7c54"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::l2_cache_size`, `::cudaDevAttrL2CacheSize`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L138)

<a id="api-2e7d74aa90256"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::local_l1_cache_supported`, `::cudaDevAttrLocalL1CacheSupported`, `bool`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L145)

<a id="api-87c7ddd41259a"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_access_policy_window_size`, `::cudaDevAttrMaxAccessPolicyWindowSize`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L180)

<a id="api-9a32473644a7e"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_block_dim_x`, `::cudaDevAttrMaxBlockDimX`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L63)

<a id="api-6ebf2254d597e"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_block_dim_y`, `::cudaDevAttrMaxBlockDimY`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L64)

<a id="api-4f9064e699434"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_block_dim_z`, `::cudaDevAttrMaxBlockDimZ`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L65)

<a id="api-b0dfffb9221f3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_blocks_per_multiprocessor`, `::cudaDevAttrMaxBlocksPerMultiprocessor`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L176)

<a id="api-4f459167ddbd2"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_grid_dim_x`, `::cudaDevAttrMaxGridDimX`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L66)

<a id="api-3ad0748f919a0"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_grid_dim_y`, `::cudaDevAttrMaxGridDimY`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L67)

<a id="api-f6483bb4665fb"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_grid_dim_z`, `::cudaDevAttrMaxGridDimZ`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L68)

<a id="api-4053726632eb7"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_persisting_l2_cache_size`, `::cudaDevAttrMaxPersistingL2CacheSize`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L177)

<a id="api-68512a1f84a00"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_pitch`, `::cudaDevAttrMaxPitch`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L74)

<a id="api-72c7bbb8fbcc1"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_registers_per_block`, `::cudaDevAttrMaxRegistersPerBlock`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L123)

<a id="api-a9a4b7091a3fe"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_registers_per_multiprocessor`, `::cudaDevAttrMaxRegistersPerMultiprocessor`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L149)

<a id="api-c9370c8ca8dc3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_shared_memory_per_block_optin`, `::cudaDevAttrMaxSharedMemoryPerBlockOptin`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L173)

<a id="api-91e155b499205"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_shared_memory_per_block`, `::cudaDevAttrMaxSharedMemoryPerBlock`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L69)

<a id="api-d7b92d82519b3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_shared_memory_per_multiprocessor`, `::cudaDevAttrMaxSharedMemoryPerMultiprocessor`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L146)

<a id="api-14fce4e70df05"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_1d_layered_layers`, `::cudaDevAttrMaxSurface1DLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L112)

<a id="api-1b0e79ca55af7"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_1d_layered_width`, `::cudaDevAttrMaxSurface1DLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L111)

<a id="api-c6431c9322249"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_1d_width`, `::cudaDevAttrMaxSurface1DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L105)

<a id="api-af765e8a3907a"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_2d_height`, `::cudaDevAttrMaxSurface2DHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L107)

<a id="api-57e75c1495e85"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_2d_layered_height`, `::cudaDevAttrMaxSurface2DLayeredHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L114)

<a id="api-63859c4cc37d8"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_2d_layered_layers`, `::cudaDevAttrMaxSurface2DLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L115)

<a id="api-e93fa9e531fa3"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_2d_layered_width`, `::cudaDevAttrMaxSurface2DLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L113)

<a id="api-6f91fe1a70cb9"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_2d_width`, `::cudaDevAttrMaxSurface2DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L106)

<a id="api-b34b483ca0936"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_3d_depth`, `::cudaDevAttrMaxSurface3DDepth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L110)

<a id="api-0f7d4afd6bf0c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_3d_height`, `::cudaDevAttrMaxSurface3DHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L109)

<a id="api-c3b66ad3ace0a"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_3d_width`, `::cudaDevAttrMaxSurface3DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L108)

<a id="api-0d96ce8ced2b8"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_cubemap_layered_layers`, `::cudaDevAttrMaxSurfaceCubemapLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L120)

<a id="api-85cca15924df5"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_cubemap_layered_width`, `::cudaDevAttrMaxSurfaceCubemapLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L117)

<a id="api-3a9a3ae6da6fc"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_surface_cubemap_width`, `::cudaDevAttrMaxSurfaceCubemapWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L116)

<a id="api-80b653ef8591f"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_1d_layered_layers`, `::cudaDevAttrMaxTexture1DLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L95)

<a id="api-d9fc7acee276c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_1d_layered_width`, `::cudaDevAttrMaxTexture1DLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L94)

<a id="api-c1d676472e1cc"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_1d_linear_width`, `::cudaDevAttrMaxTexture1DLinearWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L76)

<a id="api-f87e132de80a6"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_1d_mipmapped_width`, `::cudaDevAttrMaxTexture1DMipmappedWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L77)

<a id="api-2085adfb5f7f2"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_1d_width`, `::cudaDevAttrMaxTexture1DWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L75)

<a id="api-c8fdccb1d3f7a"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_height`, `::cudaDevAttrMaxTexture2DHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L79)

<a id="api-86f59207d684e"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_layered_height`, `::cudaDevAttrMaxTexture2DLayeredHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L97)

<a id="api-e7d7774808974"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_layered_layers`, `::cudaDevAttrMaxTexture2DLayeredLayers`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L98)

<a id="api-d6123b93d2a1c"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_layered_width`, `::cudaDevAttrMaxTexture2DLayeredWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L96)

<a id="api-6c61ccfe8479b"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_linear_height`, `::cudaDevAttrMaxTexture2DLinearHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L81)

<a id="api-38163de87f1b5"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_linear_pitch`, `::cudaDevAttrMaxTexture2DLinearPitch`, `cuda::std::size_t`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L82)

<a id="api-364d7bd6d282d"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_linear_width`, `::cudaDevAttrMaxTexture2DLinearWidth`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L80)

<a id="api-0b9483fc3b7b6"></a> **`test_device_attribute`**。测试给定设备选择器的属性，对应能力由被查询的真实 device 决定。模板选择 `attributes::max_texture_2d_mipmapped_height`, `::cudaDevAttrMaxTexture2DMipmappedHeight`, `int`。 [实际使用处](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/device_smoke.c2h.cu#L86)

[返回cccl 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)
