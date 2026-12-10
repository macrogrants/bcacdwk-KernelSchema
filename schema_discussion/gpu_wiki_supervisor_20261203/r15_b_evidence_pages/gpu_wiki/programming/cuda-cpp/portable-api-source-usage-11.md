# PORTABLE · 库调用的实际操作数（11）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-f469b71930cd28"></a> `_CCCL_HOST_DEVICE mismatch`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first1, first2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/mismatch.h#L49)

<a id="site-3dd51a2bc620ec"></a> `_CCCL_HOST_DEVICE mismatch`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last1, first2 + n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/mismatch.h#L50)

<a id="site-8303e318db4d7d"></a> `word_count`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/word_count.cu#L23)

<a id="site-17d44d76eddb02"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/word_count.cu#L71)

<a id="site-1af12bf2145592"></a> `unstable_unique`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(first < last)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unstable_unique.cuh#L78)

<a id="site-d9d31f844ca666"></a> `unstable_unique`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(first < last)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unstable_unique.cuh#L85)

<a id="site-54bb3f2b2ab09e"></a> `unstable_unique`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!p(*first, *last))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unstable_unique.cuh#L91)

<a id="site-6772c8b17e7e58"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(v7.size() == 15)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unstable_unique.cuh#L164)

<a id="site-131412c8beb4c4"></a> 将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(error)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/core_io.h#L61)

<a id="site-02ae7be7fe9097"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L15)

<a id="site-85ea43472278ab"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L16)

<a id="site-46933cde2931f7"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L18)

<a id="site-c5721265e9d8a3"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L19)

<a id="site-ab7d073319449e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L41)

<a id="site-ae91787f19b125"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_iterators.cu#L77)

<a id="site-13c6fe73ae3698"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_unique_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_iterators.cu#L84)

<a id="site-12c4da46c813c9"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L33)

<a id="site-5029e69030d3bd"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L50)

<a id="site-3b652c7d0164e2"></a> `test_big_indices_helper`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_iterators.cu#L35)

<a id="site-33d7aea68c1b54"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_iterators.cu#L86)

<a id="site-d864d95992fcbc"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L14)

<a id="site-b4111fd3b1135a"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L15)

<a id="site-2ff7e9a46fd533"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L24)

<a id="site-d91d22a4c4021f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L28)

<a id="site-d85118cf735cec"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_api.cu#L36)

<a id="site-d662527093991f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L81)

<a id="site-8547c2bc4d7200"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(thrust::counting_iterator<int>(0), data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L114)

<a id="site-a52e8fc32d6a7f"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(cuda::std::tuple(thrust::counting_iterator<int>(0), data.begin()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L115)

<a id="site-7d0e0fbea016d2"></a> `TestBinaryFunctional`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<InputType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_arithmetic.cu#L17)

<a id="site-1a35c6c1690790"></a> `TestBinaryFunctional`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<InputType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_arithmetic.cu#L18)

<a id="site-3879d27f34afdd"></a> `TestBinaryFunctional`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<OutputType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_arithmetic.cu#L19)

<a id="site-1c5d40357c8a4f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L70)

<a id="site-689c3059163272"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L101)

<a id="site-f1227ff058e978"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L116)

<a id="site-d92627c11085c5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L133)

<a id="site-41849cd89d2e4e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L153)

<a id="site-a3daa9ebbcb014"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L174)

<a id="site-14014c5cf0fa69"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L199)

<a id="site-d9933e699df99f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L202)

<a id="site-a495b23d865b98"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L202)

<a id="site-647a4a14581bca"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L245)

<a id="site-346ad11513c290"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L293)

<a id="site-0769b7211eb190"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L318)

<a id="site-eeb8fb80bc05d8"></a> `ncclScheduleBcastTasksToPlan`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetAlgoInfo(comm, &tcoll, /*collNetSupport=*/0, /*nvlsSupport=*/0, /*nTasksPerChannel=*/1, /*simInfo=*/nullptr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/allgatherv_sched.cc#L54)

<a id="site-b7c3fdf022c1ea"></a> `ncclScheduleBcastTasksToPlan`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclAddProxyOpIfNeeded(comm, plan, &proxyOp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/scheduler/allgatherv_sched.cc#L196)

<a id="site-8b19d52b6f8efa"></a> `TestSortDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L15)

<a id="site-9b8307c792aad5"></a> `TestSortDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L20)

<a id="site-98014e15b3846a"></a> `TestSortDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L32)

<a id="site-c59c603a8fb388"></a> `TestSortDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L34)

<a id="site-33d8750d268a7d"></a> `TestSortDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L34)

<a id="site-ee8b773c8d305d"></a> `TestSortDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L36)

<a id="site-4adc7ad76f63e8"></a> `TestSortSimple`。用测试框架比较两个值相等。本处实参 `(unsorted_keys, sorted_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L60)

<a id="site-1400c00365f776"></a> `TestSortAscendingKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L67)

<a id="site-aeedfeb2fcf51c"></a> `TestSortAscendingKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L68)

<a id="site-9ad11bc5c38670"></a> `TestSortAscendingKey`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L73)

<a id="site-f013869328c838"></a> `TestSortDescendingKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L81)

<a id="site-b7446ec1912695"></a> `TestSortDescendingKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L82)

<a id="site-b121c32ec7549a"></a> `TestSortDescendingKey`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L87)

<a id="site-f34a313f320e02"></a> `TestSortBool`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L95)

<a id="site-4952f454a887b4"></a> `TestSortBool`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L96)

<a id="site-e90065084f91c0"></a> `TestSortBool`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L101)

<a id="site-d2a08d32043ccc"></a> `TestSortBoolDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L109)

<a id="site-4c45ebe33f623f"></a> `TestSortBoolDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L110)

<a id="site-316c02c58ee4ff"></a> `TestSortBoolDescending`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L115)

<a id="site-1c4d1ac31e35d6"></a> `TestSortTrivial`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L122)

<a id="site-de13fd6abba2ca"></a> `TestSortTrivial`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L123)

<a id="site-d8191df5e2a68f"></a> `TestSortTrivial`。用测试框架比较两个值相等。本处实参 `(h_data, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L126)

<a id="site-8b8da75cebe9f7"></a> `sequence`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L18)

<a id="site-bb0fd7223ba805"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(sequence, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L31)

<a id="site-9b66d43d227682"></a> `seg_size`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L53)

<a id="site-bf4ec3854b6371"></a> `seg_size`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L54)

<a id="site-89e8d2ab8251a1"></a> `seg_size`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L61)

<a id="site-ac2438319988a2"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(seg_size, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L68)

<a id="site-2f8be8a4a0f49d"></a> `partition`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L106)

<a id="site-b08f10b12bbe6d"></a> `partition`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<offset_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L107)

<a id="site-7f467e7795e6e7"></a> `partition`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L109)

<a id="site-90650d4e469b2b"></a> `partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L111)

<a id="site-521af81aa77b42"></a> `partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L113)

<a id="site-6028ba76e6508d"></a> `partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L115)

<a id="site-8b9080a80dec39"></a> `partition`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L126)

<a id="site-46dce0cdedf506"></a> `partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L127)

<a id="site-d1d8b8dc8abf1e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(partition, NVBENCH_TYPE_AXES(fundamental_types, offset_types, distinct_partitions))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L152)

<a id="site-765adf5c9d62c3"></a> `TestUninitializedCopyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L18)

<a id="site-5fbc17fa1a4658"></a> `TestUninitializedCopyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L23)

<a id="site-9c9ac5ca3df965"></a> `TestUninitializedCopyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L36)

<a id="site-6161399a3f9170"></a> `TestUninitializedCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L39)

<a id="site-946bb01d8c16e2"></a> `TestUninitializedCopyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L39)

<a id="site-3c8284f5d1e24d"></a> `TestUninitializedCopyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L41)

<a id="site-37e8d04f35fc95"></a> `TestUninitializedCopyNDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L54)

<a id="site-96f04de62d719d"></a> `TestUninitializedCopyNDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L59)

<a id="site-830c423d5ed30a"></a> `TestUninitializedCopyNDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L72)

<a id="site-b393354bd35724"></a> `TestUninitializedCopyNDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L74)

<a id="site-8c33332c2ba8ea"></a> `TestUninitializedCopyNDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L74)

<a id="site-5cae8806c760a8"></a> `TestUninitializedCopyNDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L76)

<a id="site-9bc866d101f805"></a> `TestUninitializedCopySimplePOD`。用测试框架比较两个值相等。本处实参 `(v2, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L89)

<a id="site-ca089dd5b005a5"></a> `TestUninitializedCopyNSimplePOD`。用测试框架比较两个值相等。本处实参 `(v2, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L102)

<a id="site-d273c3a878a25c"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L137)

<a id="site-e753d9f298169e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L140)

<a id="site-ab1d546e2b7817"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L141)

<a id="site-67438f862278ef"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L144)

<a id="site-67374100567e36"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L145)

<a id="site-0b9eebbaa1c88e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L150)

<a id="site-d9bd7e10f94b35"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L151)

<a id="site-fa2cac88c5e230"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L162)

<a id="site-fa6a0f5e384319"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L165)

<a id="site-c68a0f372b3930"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L166)

<a id="site-751423122dea25"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L169)

<a id="site-5a3d0ebd4b5a5b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L170)

<a id="site-5f56e43b4f3ca3"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L175)

<a id="site-6fb851627610c9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L176)

<a id="site-527330c967657d"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L187)

<a id="site-652823b5a74274"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L190)

<a id="site-db7d196f58d124"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L191)

<a id="site-2da4d2b90245dd"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L194)

<a id="site-cf6652c0087755"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L195)

<a id="site-6b17af1fca7cd4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L200)

<a id="site-0f84551451e57f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L201)

<a id="site-3f139fa954197f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L212)

<a id="site-45d2ccf490ab29"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L215)

<a id="site-88415167ec57c9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L216)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
