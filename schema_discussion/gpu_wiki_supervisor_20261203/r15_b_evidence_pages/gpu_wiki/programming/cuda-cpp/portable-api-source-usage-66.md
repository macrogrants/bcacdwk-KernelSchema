# PORTABLE · 库调用的实际操作数（66）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-6de10686b866c6"></a> `insert`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(b <= pos && pos <= e)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L711)

<a id="site-bdee500db2078b"></a> `insert`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(first <= last)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L712)

<a id="site-b57bd3c0397f8c"></a> `insert`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(size() == new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L718)

<a id="site-5ed7db0aafa21c"></a> `insert`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(size() == new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L728)

<a id="site-c2573fece3f91e"></a> `erase`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(b <= first && first <= last && last <= e)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L748)

<a id="site-bd90ca4ebc8a93"></a> `push_back`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!is_small())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L779)

<a id="site-eb45308a4ddca8"></a> `pop_back`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(small_length > 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L792)

<a id="site-355497a9624486"></a> `pop_back`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(big().size() > 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L797)

<a id="site-5edc0d4788824e"></a> `shrink_small`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(delta <= small_length)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L940)

<a id="site-0eee3aca037fa0"></a> `shrink_small`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(is_small())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L941)

<a id="site-7855bc4cc8917c"></a> `get`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(e)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L1077)

<a id="site-efe1a2d35eabf0"></a> `each`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L1107)

<a id="site-479f4b6d00f7dc"></a> `TestAlignment`。用测试框架比较两个值相等。本处实参 `(reinterpret_cast<std::size_t>(ptr) % alignment, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_new.cu#L10)

<a id="site-60b9e58191afcc"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input == with_equal_value)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L49)

<a id="site-b5870462bc7fca"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input != with_different_value)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L50)

<a id="site-4d42482a8a3a96"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} == ref{with_equal_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L52)

<a id="site-6582e1fa59810e"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != ref{with_different_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L53)

<a id="site-2ddd29fcecd096"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} == pertubed_properties{with_equal_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L56)

<a id="site-edd481a8641be7"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != pertubed_properties{with_different_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L57)

<a id="site-b0dbd296131511"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != ref{other_with_matching_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L62)

<a id="site-b17e1848d22824"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != ref{other_with_different_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L63)

<a id="site-6c7008155fc548"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != pertubed_properties{other_with_matching_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L65)

<a id="site-da9e0673bd2dee"></a> `test_equality`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref{input} != pertubed_properties{other_with_matching_value})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/equality.pass.cpp#L66)

<a id="site-1efd53c8f8f21d"></a> `trivial_cross_system_copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<D>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L67)

<a id="site-461ae9ace24924"></a> `trivial_cross_system_copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<D>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L75)

<a id="site-460a3fbfc5d2b9"></a> `non_trivial_cross_system_copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<D>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L84)

<a id="site-e935f3bf3fd083"></a> `non_trivial_cross_system_copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<D>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L117)

<a id="site-77074945f2c094"></a> `cross_system_copy_n`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L157)

<a id="site-a897ba5983d062"></a> `cross_system_copy_n`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*begin)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L158)

<a id="site-60fc69e6935c91"></a> `THRUST_RUNTIME_FUNCTION device_to_device`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L184)

<a id="site-d4a18123e8840c"></a> `THRUST_RUNTIME_FUNCTION device_to_device`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L185)

<a id="site-cfbe894ab06392"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L13)

<a id="site-59a350110b403a"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L16)

<a id="site-801e06416b19b9"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L17)

<a id="site-17ef0f5cbab147"></a> `main`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L30)

<a id="site-b9d7aade7c6135"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L35)

<a id="site-519c188280d72f"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(wrapped_ptr == d_ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L38)

<a id="site-855980c176854f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(!sender_executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_starts_on.cu#L69)

<a id="site-ec0d2baad38e9b"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(sender_executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_starts_on.cu#L75)

<a id="site-fce2e0b6ea32c2"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_starts_on.cu#L116)

<a id="site-0a0bb7e7547f40"></a> `test_is_open`。由 CUDAX 测试驱动核对该谓词。本处实参 `(cudax::cufile_driver.is_open() == is_open)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/driver_attributes.cu#L25)

<a id="site-24f1a4c0745cbc"></a> `query_device_multiprocessor_count`。查询当前 host 线程所选 device。本处实参 `(&device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L64)

<a id="site-f003df13251c68"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L68)

<a id="site-a49e94971e2301"></a> `query_device_multiprocessor_count`。按属性和目标 device 查询实例能力。本处实参 `(&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L72)

<a id="site-39e6a3c546499d"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L77)

<a id="site-d98f21cade1906"></a> `query_device_max_active_clusters`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L99)

<a id="site-21cb79c88bcab4"></a> `iter_swap`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/iter_swap.h#L44)

<a id="site-99d8136d6ef61f"></a> `iter_swap`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(a)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/iter_swap.h#L64)

<a id="site-69123fe778bc27"></a> `iter_swap`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(b)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/iter_swap.h#L64)

<a id="site-89e85ec0b42691"></a> `test_rank0`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.rank() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L38)

<a id="site-0618ec727f7323"></a> `test_rank0`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L39)

<a id="site-cb9fc5405746c5"></a> `test_rank0`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.data_handle() == &data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L40)

<a id="site-224534698dd15d"></a> `test_rank0`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan() == 42.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L41)

<a id="site-72d1bec26085e9"></a> `test_empty_tensor_layout_right_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L62)

<a id="site-2eaab31a7f6bc9"></a> `test_empty_tensor_layout_right_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L63)

<a id="site-a3e8c15b81db17"></a> `test_empty_tensor_layout_right_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L64)

<a id="site-bfd2e103f5c29b"></a> `test_empty_tensor_layout_right_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L65)

<a id="site-6f93e35dd69e0c"></a> `test_empty_tensor_layout_right_second_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L83)

<a id="site-7807e1eaa2c032"></a> `test_empty_tensor_layout_right_second_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L84)

<a id="site-e5460a84adeacc"></a> `test_empty_tensor_layout_right_second_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L85)

<a id="site-2463ff636b41f1"></a> `test_empty_tensor_layout_right_second_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L86)

<a id="site-7b3fb793175dbf"></a> `test_empty_tensor_layout_left_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L104)

<a id="site-7e5f5941c77888"></a> `test_empty_tensor_layout_left_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L105)

<a id="site-8fb81da4e2d057"></a> `test_empty_tensor_layout_left_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L106)

<a id="site-0aadbad1496028"></a> `test_empty_tensor_layout_left_first_dim_zero`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L107)

<a id="site-c0359465f20f86"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L125)

<a id="site-909e3a3426d820"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L126)

<a id="site-f0ffd9c89366f7"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(0) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L127)

<a id="site-f5df7b6999c44b"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(1) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L128)

<a id="site-ec3e9c109bedd4"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L129)

<a id="site-b6c679077a29fe"></a> `test_empty_tensor_layout_stride_explicit_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L130)

<a id="site-7a7b7ecd50b7e6"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L147)

<a id="site-bf3ee096053db0"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L148)

<a id="site-da47eb90303395"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(0) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L150)

<a id="site-d8fd40ce82b385"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(1) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L151)

<a id="site-f8485afec9dada"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.size() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L152)

<a id="site-3aff5d00782218"></a> `test_empty_tensor_layout_stride_null_strides`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L153)

<a id="site-42203233981414"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_right.rank() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L176)

<a id="site-19772c9ece083c"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_right.extent(0) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L177)

<a id="site-e43100c4af0279"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_right.stride(0) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L178)

<a id="site-164fba0f8656f8"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_right(i) == data[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L181)

<a id="site-1b4674ac915325"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_left.rank() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L183)

<a id="site-b00b1947969990"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_left.extent(0) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L184)

<a id="site-2c531d38a567bf"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_left.stride(0) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L185)

<a id="site-ce57aeadba112b"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_left(i) == data[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L188)

<a id="site-632768f27b1e7f"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_stride.rank() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L190)

<a id="site-c1a228c0edd7fb"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_stride.extent(0) == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L191)

<a id="site-90bb2ccb49cc0b"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_stride.stride(0) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L192)

<a id="site-f3e3cf53e2de85"></a> `test_rank1`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan_stride(i) == data[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L195)

<a id="site-d644b4d757cad1"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.rank() == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L218)

<a id="site-d1e331331d76bc"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L219)

<a id="site-389b4c185d75fd"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L220)

<a id="site-b5225658b31c1a"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(0) == 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L221)

<a id="site-73496a3be5c566"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(1) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L222)

<a id="site-5c6dfeb79c171b"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 0) == 1.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L224)

<a id="site-7e10021c2b9c37"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 1) == 2.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L225)

<a id="site-28c16ee8f8dab1"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 2) == 3.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L226)

<a id="site-6060cef5324dd8"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 0) == 4.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L227)

<a id="site-34c1293ff52add"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 1) == 5.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L228)

<a id="site-56f7e45cb4285a"></a> `test_rank2_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 2) == 6.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L229)

<a id="site-07e317d29be567"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.rank() == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L251)

<a id="site-92885ad4d25a66"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L252)

<a id="site-e8c27bf17ce7f3"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L253)

<a id="site-8d23d45753bd0b"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(0) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L254)

<a id="site-34dc33e6adbeb8"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(1) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L255)

<a id="site-f5effea1c6e852"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 0) == 1.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L257)

<a id="site-b214c06eca9c83"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 1) == 2.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L258)

<a id="site-863f799eaaee17"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 2) == 3.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L259)

<a id="site-3d73024f0848a1"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 0) == 4.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L260)

<a id="site-e7fa2de5fb244d"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 1) == 5.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L261)

<a id="site-2c11946a6cd76a"></a> `test_rank2_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 2) == 6.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L262)

<a id="site-a7740df9335c48"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.rank() == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L284)

<a id="site-acd9e596d71eca"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(0) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L285)

<a id="site-475640723dee92"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.extent(1) == 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L286)

<a id="site-12028be59de521"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(0) == 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L287)

<a id="site-a716594eda525a"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan.stride(1) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L288)

<a id="site-44784cb7ee9f9f"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 0) == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L289)

<a id="site-20cc1fd8ec271e"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 1) == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L290)

<a id="site-2fc39cfc661aa5"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(0, 2) == 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L291)

<a id="site-5d9aff06a9fc4b"></a> `test_rank2_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_mdspan(1, 0) == 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.pass.cpp#L292)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
