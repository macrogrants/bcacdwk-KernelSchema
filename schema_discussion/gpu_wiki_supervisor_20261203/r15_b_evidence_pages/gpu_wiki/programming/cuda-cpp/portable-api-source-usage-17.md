# PORTABLE · 库调用的实际操作数（17）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-64c735c3bc646b"></a> `TestEqualDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L83)

<a id="site-dc0eba73a18bb6"></a> `TestEqualDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L96)

<a id="site-d91e2d569c74fc"></a> `TestEqualDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L99)

<a id="site-4e86f709f2d0cf"></a> `TestEqualDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L99)

<a id="site-975253bee48c6c"></a> `TestEqualDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L99)

<a id="site-c661547eccbab2"></a> `TestEqualDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L101)

<a id="site-e74f8505238ee4"></a> `TestEqualWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L125)

<a id="site-2192dba5600852"></a> `TestEqualWithBigIndexesHelper`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L127)

<a id="site-a13b2a332d0261"></a> `TestEqualWithBigIndexesHelper`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(has_executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L130)

<a id="site-3790a9033e8697"></a> `TestEqualWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(thrust::equal(thrust::device, begin, end, begin, fn), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L132)

<a id="site-eaeeeb2506bbc1"></a> `TestEqualWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(has_executed_h, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L137)

<a id="site-e77ac4a8441aa7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(segment_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L96)

<a id="site-a594d6a4f1f3ea"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L101)

<a id="site-eb9b6523ec8665"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L117)

<a id="site-020b872c8e27e9"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L140)

<a id="site-349809ad7f207e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L159)

<a id="site-e425e7b6f4d307"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L177)

<a id="site-c469184ab48215"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L195)

<a id="site-fc2e9de0ea6242"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L213)

<a id="site-66f0d7f229a419"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L246)

<a id="site-9a0ff5f384c0d6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L266)

<a id="site-1a6b0a3cbdeb4d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L290)

<a id="site-b12fb1567f17a2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L315)

<a id="site-d254a7b88e898a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L333)

<a id="site-245ae6a64e2518"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L356)

<a id="site-a71d69c0a58a9c"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce.cu#L374)

<a id="site-ca1dbe24af3a4c"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L50)

<a id="site-0a7a8cd4a1c04c"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L58)

<a id="site-b09eea933940e0"></a> `testp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub_explicit(&t, 2, cuda::std::memory_order_seq_cst) == T(3 * sizeof(X)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L73)

<a id="site-33668c34587423"></a> `testp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub_explicit(&t, 2, cuda::std::memory_order_seq_cst) == T(3 * sizeof(X)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub_explicit.pass.cpp#L82)

<a id="site-6c8be23eabb6c2"></a> `compare`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(static_cast<::cuda::std::uint64_t>(b) == static_cast<::cuda::std::uint64_t>(x))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L19)

<a id="site-26647df79d8e8e"></a> `compare`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(static_cast<::cuda::std::uint64_t>(b >> 64) == static_cast<::cuda::std::uint64_t>(x >> 64))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L20)

<a id="site-ac13d61dc5c8f7"></a> `test_fallback_uint128`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `((a_ == a_) == true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L68)

<a id="site-073837062a4fee"></a> `test_fallback_uint128`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `((a_ == b_) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L69)

<a id="site-7e683e5f9525f9"></a> `test_fallback_uint128`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `((a_ != b_) == true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L70)

<a id="site-3206b42db01047"></a> `test_against_reference`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(rng() == reference_values[ref_index])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/random/pcg64.pass.cpp#L117)

<a id="site-dbaacabb0d71dd"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L144)

<a id="site-fca0da2bc181e9"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L145)

<a id="site-2e2952e1fe2257"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L219)

<a id="site-7aceedd7ce67d3"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L220)

<a id="site-a808f8f7bdf30f"></a> `Tensor4DPermuteBMM0213RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L360)

<a id="site-0d7e085efa9549"></a> `Tensor4DPermuteBMM0321ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L495)

<a id="site-552ba4c4bf5a58"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L572)

<a id="site-12a14b039ca13f"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L573)

<a id="site-79e355127a606b"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L637)

<a id="site-3ba728065fcb33"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L638)

<a id="site-92443bb70a5a80"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L711)

<a id="site-32d7886e416365"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L712)

<a id="site-0f112d6a21d4ca"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L775)

<a id="site-710108484b102b"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/layout/permute.h#L776)

<a id="site-aa9fdab1d89308"></a> `TestReplaceSimple`。用测试框架比较两个值相等。本处实参 `(data, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L32)

<a id="site-dab1269e9e2468"></a> `TestReplaceDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L44)

<a id="site-296f1da36fa4b6"></a> `TestReplaceDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L49)

<a id="site-6c8cb97e852a74"></a> `TestReplaceDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L61)

<a id="site-280cb27adee279"></a> `TestReplaceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L63)

<a id="site-0683d44599433e"></a> `TestReplaceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L63)

<a id="site-9fcb6f1a6b6409"></a> `TestReplaceDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L65)

<a id="site-84ecddc1f63566"></a> `TestReplace`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L72)

<a id="site-31815d8018d5bc"></a> `TestReplace`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L73)

<a id="site-2295be7bc0d2bb"></a> `TestReplaceCopySimple`。用测试框架比较两个值相等。本处实参 `(dest, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L99)

<a id="site-5b80bf6b200fd2"></a> `TestReplaceCopyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L113)

<a id="site-b95c66d2af622a"></a> `TestReplaceCopyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L118)

<a id="site-bb51e778059f6e"></a> `TestReplaceCopyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L131)

<a id="site-d6c68e9c36d74c"></a> `TestReplaceCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L134)

<a id="site-63a08f2051116f"></a> `TestReplaceCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L134)

<a id="site-a45265f7b165f3"></a> `TestReplaceCopyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L136)

<a id="site-e8952f21ed120e"></a> `TestReplaceCopy`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L143)

<a id="site-6a7d37ff4275dc"></a> `TestReplaceCopy`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L144)

<a id="site-2a124d523d2742"></a> `TestReplaceCopy`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L149)

<a id="site-c0d3979881175b"></a> `TestReplaceCopy`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L150)

<a id="site-3c2aa89639893e"></a> `TestReplaceCopyToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L163)

<a id="site-46fcfaacdb623e"></a> `TestReplaceCopyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L164)

<a id="site-660dd7358adad8"></a> `TestReplaceCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L170)

<a id="site-2e6411bd3ae195"></a> `TestReplaceCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L173)

<a id="site-c4b6d2672f5b51"></a> `TestReplaceCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L177)

<a id="site-f7eca20649bee2"></a> `TestReplaceCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L178)

<a id="site-94dee36bdff3fe"></a> `TestReplaceIfSimple`。用测试框架比较两个值相等。本处实参 `(data, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L202)

<a id="site-cd40107b04bf9d"></a> `TestReplaceIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L214)

<a id="site-665e74dd0a1f85"></a> `TestReplaceIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L219)

<a id="site-88e5e796df0283"></a> `TestReplaceIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L231)

<a id="site-091c308b1cbef7"></a> `TestReplaceIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L233)

<a id="site-5208e4b9930436"></a> `TestReplaceIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L233)

<a id="site-a448b692d07013"></a> `TestReplaceIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L235)

<a id="site-f7e527cfa656e5"></a> `TestReplaceIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(data, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L251)

<a id="site-51a8ae85de5738"></a> `TestReplaceIfStencilDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L263)

<a id="site-de50ca7b133091"></a> `TestReplaceIfStencilDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L268)

<a id="site-09662f6b2b001c"></a> `TestReplaceIfStencilDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L280)

<a id="site-2084b346405195"></a> `TestReplaceIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L283)

<a id="site-d59dd0317c3e16"></a> `TestReplaceIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L283)

<a id="site-2bac3118e38a4f"></a> `TestReplaceIfStencilDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L285)

<a id="site-316f6dc802cafc"></a> `TestReplaceIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L292)

<a id="site-ada0f635cdd0fd"></a> `TestReplaceIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L293)

<a id="site-88c47108f66c7e"></a> `TestReplaceIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L305)

<a id="site-ae701348d592d9"></a> `TestReplaceIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L306)

<a id="site-1dcdaeb8f402ab"></a> `TestReplaceIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L308)

<a id="site-eca1e6f24e4833"></a> `TestReplaceIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L309)

<a id="site-a99a23a8050f63"></a> `TestReplaceCopyIfSimple`。用测试框架比较两个值相等。本处实参 `(dest, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L330)

<a id="site-3d48f3461f84e0"></a> `TestReplaceCopyIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L344)

<a id="site-929ce5cfe596ce"></a> `TestReplaceCopyIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L349)

<a id="site-818a5ecf6f823a"></a> `TestReplaceCopyIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L362)

<a id="site-36303c7e3b3f90"></a> `TestReplaceCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L365)

<a id="site-35ba5aa35706ce"></a> `TestReplaceCopyIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L365)

<a id="site-de7884c89ff334"></a> `TestReplaceCopyIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L367)

<a id="site-8e601c74e6b32b"></a> `TestReplaceCopyIfStencilSimple`。用测试框架比较两个值相等。本处实参 `(dest, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L385)

<a id="site-de2be7950b1697"></a> `TestReplaceCopyIfStencilDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L399)

<a id="site-545590a9a8680b"></a> `TestReplaceCopyIfStencilDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L404)

<a id="site-71684a24fdbc1a"></a> `TestReplaceCopyIfStencilDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L418)

<a id="site-7bc1d1c2c06e3f"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L421)

<a id="site-84f53561a0990e"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L421)

<a id="site-55bf43fda77a45"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L422)

<a id="site-c2b5773911b946"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L422)

<a id="site-d411d24b30d726"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L423)

<a id="site-e498c09a29e2ee"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L423)

<a id="site-697b79cefaa3ea"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L424)

<a id="site-b315b02e464f5d"></a> `TestReplaceCopyIfStencilDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L424)

<a id="site-51788c012ca5ed"></a> `TestReplaceCopyIfStencilDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L428)

<a id="site-aeead00f985b13"></a> `TestReplaceCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L435)

<a id="site-222175dd6c66a4"></a> `TestReplaceCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L436)

<a id="site-b5e00d785aa017"></a> `TestReplaceCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L438)

<a id="site-564c29292aded1"></a> `TestReplaceCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L439)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
