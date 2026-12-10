# PORTABLE · 库调用的实际操作数（19）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-efb188c3eb5d14"></a> `test`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `((ValueType) ts.begin()[2], ValueType(1, 13))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L17)

<a id="site-04e2d0a0d8cc87"></a> `test`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `((ValueType) ts.begin()[3], ValueType(0, 10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L18)

<a id="site-b93173aba608ad"></a> `test`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `((ValueType) ts.begin()[4], ValueType(1, 12))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L19)

<a id="site-472ce74678ea88"></a> `test`。用测试框架比较两个值相等。本处实参 `(thrust::is_contiguous_iterator_v<Iterator>, false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L29)

<a id="site-27d3ea35dbc702"></a> `test`。用测试框架比较两个值相等。本处实参 `(thrust::is_contiguous_iterator_v<TrivialIterator>, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L30)

<a id="site-cc5f8d23519c26"></a> `TestTrivialSequence`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.begin(), B.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L39)

<a id="site-73b3223deffeed"></a> `TestTrivialSequence`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.end(), B.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L39)

<a id="site-e92337ce68834b"></a> `TestTrivialSequence`。用测试框架比较两个值相等。本处实参 `(A, refA)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L42)

<a id="site-44809a069bfd2f"></a> `TestTrivialSequence`。用测试框架比较两个值相等。本处实参 `(B, refB)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L45)

<a id="site-adff6360445f2d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(default_constructed) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L21)

<a id="site-a66c2e3429493e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(value_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L26)

<a id="site-53dfe6401a8794"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(value_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L31)

<a id="site-d19b7ddbf2c29a"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(in_place_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L36)

<a id="site-8b901034c677ac"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(in_place_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L41)

<a id="site-b113cbb85f1575"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(init_list_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L47)

<a id="site-c3b82ccf7352f9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(init_list_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L52)

<a id="site-68e01927b996d2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L58)

<a id="site-788dcdc5d1529e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L64)

<a id="site-55dc665fe1d8f9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L71)

<a id="site-48c8381f7da336"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L77)

<a id="site-a83975e6e7df90"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L83)

<a id="site-9e81b073ef8af1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L89)

<a id="site-03a8d883536d27"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs == rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L95)

<a id="site-d8dc86266b2098"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs != rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L96)

<a id="site-e676b5973444d1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs < rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L97)

<a id="site-bd14239f8fd342"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs <= rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L98)

<a id="site-4a8d95c0497963"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs > rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L99)

<a id="site-f8d51a6a3835a6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs >= rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L100)

<a id="site-2403ce72bb8b91"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(lhs) == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L107)

<a id="site-4ae402f08644e1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(rhs) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L108)

<a id="site-507615bbba1c4f"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(lhs) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L111)

<a id="site-7c65860296314d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(rhs) == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/device_only_types.pass.cpp#L112)

<a id="site-73544bf69b811f"></a> `add_one`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda/binding.cpp#L15)

<a id="site-46af8d0246f56c"></a> `add_one`。在 kernel 发射后核 CUDA 的 last-error 状态。本处实参 `()`。 [真实调用或声明](https://github.com/alibaba/atrex-kernel-agent/blob/e09aea9a1c888171d188559398e9d9ebe5b9eadf/src/aka/execution/skills/atrex-gpu-gateway/assets/eval-manifest/cuda/binding.cpp#L16)

<a id="site-1f94f539493a13"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L96)

<a id="site-36b4f4bc74cc81"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_first.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L97)

<a id="site-57254523ed0d8f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_second.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L98)

<a id="site-3ab95208b7f397"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_unselected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L99)

<a id="site-cb8eb6b9803cbf"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L100)

<a id="site-04b337536dc517"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L107)

<a id="site-55c0a69094ef98"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L109)

<a id="site-d985df5af2c5af"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_first.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L110)

<a id="site-660539cd082021"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_second.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L111)

<a id="site-f0c1da2245304e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_unselected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L112)

<a id="site-4f9d2f71ba6ebc"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition_custom_policy_hub.cu#L113)

<a id="site-13d556f79b8af1"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L33)

<a id="site-50aaa1f9727492"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L34)

<a id="site-0487ed915728f7"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L50)

<a id="site-604f518cd5cad5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(data_input_buffer.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_vectorized_copy.cu#L41)

<a id="site-49af042fb91631"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(data_output_buffer.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_vectorized_copy.cu#L42)

<a id="site-995a30948a9284"></a> `recursive_check_device_setter`。由 CUDAX 测试驱动核对该谓词。本处实参 `(test::count_driver_stack() == cuda::devices.size() - id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L23)

<a id="site-e2311ccfca0a34"></a> `recursive_check_device_setter`。查询当前 host 线程所选 device。本处实参 `(&cudart_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L25)

<a id="site-e8ab92d81d9810"></a> `recursive_check_device_setter`。由 CUDAX 测试驱动核对该谓词。本处实参 `(cudart_id == id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L26)

<a id="site-2c945465d01abc"></a> `recursive_check_device_setter`。由 CUDAX 测试驱动核对该谓词。本处实参 `(test::count_driver_stack() == cuda::devices.size() - id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L32)

<a id="site-24c7f27c4159ed"></a> `recursive_check_device_setter`。由 CUDAX 测试驱动核对该谓词。本处实参 `(ctx == driver::__ctxGetCurrent())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L33)

<a id="site-004f072893c850"></a> `recursive_check_device_setter`。查询当前 host 线程所选 device。本处实参 `(&cudart_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L34)

<a id="site-3c8716cdc8817c"></a> `recursive_check_device_setter`。由 CUDAX 测试驱动核对该谓词。本处实参 `(cudart_id == id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L35)

<a id="site-a693f4714c3c86"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(test::count_driver_stack() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/utility/ensure_current_device.cu#L49)

<a id="site-b3eb0c384db5d3"></a> `TestStableSortDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L15)

<a id="site-a52fda591ba7d1"></a> `TestStableSortDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L20)

<a id="site-fe378bf2946984"></a> `TestStableSortDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L32)

<a id="site-02d40246d7b0f9"></a> `TestStableSortDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L34)

<a id="site-94d283b96ae89a"></a> `TestStableSortDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L34)

<a id="site-d14e1c805e5468"></a> `TestStableSortDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L36)

<a id="site-b1673cb44eb8d8"></a> `TestStableSortSimple`。用测试框架比较两个值相等。本处实参 `(unsorted_keys, sorted_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L71)

<a id="site-8fa371140135a8"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L80)

<a id="site-63c12ea0d29fbc"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L81)

<a id="site-b97434397d866d"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L86)

<a id="site-e0343f8307f96d"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L96)

<a id="site-60d9aaa24ee2ea"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L97)

<a id="site-06937b5c8b4578"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L102)

<a id="site-f494478cb81fb1"></a> `TestStableSortWithIndirection`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&table[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L132)

<a id="site-e68d65da18f63c"></a> `TestStableSortWithIndirection`。用测试框架比较两个值相等。本处实参 `(data, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L135)

<a id="site-7035cf42cd26af"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace/basic.cu#L24)

<a id="site-5d332d689b2075"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace/basic.cu#L39)

<a id="site-622ae6257b6067"></a> `std::__cccl_verbose_abort`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!GlobalMatcher().empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L318)

<a id="site-6c9aec55b2a656"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L12)

<a id="site-3070d7b51178f7"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L13)

<a id="site-c363cc7859eb94"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L15)

<a id="site-c4eab04df4dad3"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L16)

<a id="site-acfa2783826a94"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L18)

<a id="site-56fa24c2da1f7d"></a> `TestSetUnionKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L28)

<a id="site-1d8c62b198b671"></a> `TestSetUnionKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L29)

<a id="site-021f3d8a9744fb"></a> `TestSetUnionKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L31)

<a id="site-27bf6da2401725"></a> `TestSetUnionKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L32)

<a id="site-5326cb3fe7c21a"></a> `TestSetUnionKeyValue`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L43)

<a id="site-ce0e372a14161c"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L52)

<a id="site-9d7de7963134b0"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L53)

<a id="site-664ce744295851"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L55)

<a id="site-ce8e673cdfce3d"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L56)

<a id="site-362e656cd48ef7"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L58)

<a id="site-671179b1d6e7ef"></a> `TestSetUnionKeyValueDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L68)

<a id="site-ebae5dfe474246"></a> `TestSetUnionKeyValueDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L69)

<a id="site-d85b2dbf1e6088"></a> `TestSetUnionKeyValueDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L71)

<a id="site-0a4f2eda16538a"></a> `TestSetUnionKeyValueDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L72)

<a id="site-6cbb4b80c13833"></a> `TestSetUnionKeyValueDescending`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L85)

<a id="site-d99a87fec3270e"></a> `ncclIbPortRecoveryQpsToError`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpError(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L163)

<a id="site-12f999aa75c867"></a> `ncclIbPortRecoveryContextDestroy`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(recoveryContext)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L283)

<a id="site-b8ccc64dd44c67"></a> `ncclIbPortRecoveryDevInit`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(resCtx->recoveryEnabled)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L290)

<a id="site-8d289219f5dd73"></a> `ncclIbPortRecoveryDevInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_create_cq(&resDev->portRecoveryCq, ibDev->context, NCCL_IB_RESILIENCY_PORT_RECOVERY_CQ_SIZE, cqContext, NULL, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L294)

<a id="site-155f0bfc1fdac1"></a> `ncclIbPortRecoveryDevDestroy`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_destroy_cq(resDev->portRecoveryCq))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L301)

<a id="site-92a9d8d1d5307c"></a> `ncclIbPortRecoverySenderQpsCreate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(nQps > 0)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L308)

<a id="site-4154a6537984f2"></a> `ncclIbPortRecoverySenderQpsCreate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(resCtx->recoveryEnabled)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L309)

<a id="site-345f7b841516da"></a> `ncclIbPortRecoverySenderQpsCreate`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpCreate(localQp, &qpCreateAttrs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L325)

<a id="site-7c127541ac9fae"></a> `ncclIbPortRecoverySenderQpsCreate`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpInit(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L338)

<a id="site-a66dc704bbcd95"></a> `ncclIbPortRecoverySenderQpsToRts`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(nQps > 0)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L344)

<a id="site-6d31fe7b5e29cc"></a> `ncclIbPortRecoverySenderQpsToRts`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(resCtx->recoveryEnabled)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L345)

<a id="site-2ec3818fae29d2"></a> `ncclIbPortRecoverySenderQpsToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpRtr(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L372)

<a id="site-b2e1a96f489dfd"></a> `ncclIbPortRecoverySenderQpsToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpRts(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L374)

<a id="site-47ba4b95d1fc7b"></a> `ncclIbPortRecoveryReceiverQpsCreateToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpCreate(localQp, &qpCreateAttrs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L396)

<a id="site-0d79af55209510"></a> `ncclIbPortRecoveryReceiverQpsCreateToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpInit(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L409)

<a id="site-cd08bfd67ad55a"></a> `ncclIbPortRecoveryReceiverQpsCreateToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpRtr(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L425)

<a id="site-82fb4cd7e0197f"></a> `ncclIbPortRecoveryReceiverQpsCreateToRts`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbQpRts(localQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L427)

<a id="site-07a20faf17b009"></a> `ncclIbPortRecoveryQpsDestroy`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_destroy_qp(recoveryQp->qp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L440)

<a id="site-68c19d3ce394bd"></a> `ncclIbPortRecoveryHandleCompletionReceiver`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.opcode == IBV_WC_SEND)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L566)

<a id="site-b8c354b5eca05e"></a> `ncclIbPortRecoveryHandleCompletionReceiver`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.opcode == IBV_WC_RECV)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L570)

<a id="site-028bb7bb3f1bba"></a> `ncclIbPortRecoveryHandleCompletionReceiver`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.opcode == IBV_WC_RECV)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L592)

<a id="site-216302c01ab19d"></a> `ncclIbPortRecoveryHandleCompletionReceiver`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.imm_data == NCCL_IB_RESILIENCY_PORT_RECOVERY_ACK_MSG_ID)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L593)

<a id="site-8c4009e12671c7"></a> `ncclIbPortRecoveryHandleCompletionSender`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!recoveryContext->send.aliveMsgCompleted)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L605)

<a id="site-1655ef64c5fb5f"></a> `ncclIbPortRecoveryHandleCompletionSender`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(completion.opcode == IBV_WC_RECV)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p_resiliency_recovery.cc#L617)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
