# PORTABLE · 库调用的实际操作数（79）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-04d830304c1007"></a> `ncclCollNet_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCollNet_v8->init(logfn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v8.cc#L220)

<a id="site-bca6861b90c2da"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(segment_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L102)

<a id="site-d1497f99ce2050"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L107)

<a id="site-849ffe00dc81e8"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L123)

<a id="site-8f7e52af11a9bf"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L135)

<a id="site-cbe2e9fb840fff"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L154)

<a id="site-6770f2f0c0bc0e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L166)

<a id="site-54ac71a551c19d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L185)

<a id="site-a400f94e00b57d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L198)

<a id="site-8e0e8318d7fa9e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L221)

<a id="site-c792b9083371f0"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L235)

<a id="site-ad538b122d81ff"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(segment_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L289)

<a id="site-4c4a7127b96ae4"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key.cu#L294)

<a id="site-afde4e5ea8c7a3"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_BOOL_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_BOOL_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_BOOL_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L32)

<a id="site-d2f956cc583b56"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_CHAR_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L34)

<a id="site-93b75044b7a3fd"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_CHAR16_T_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR16_T_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR16_T_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L36)

<a id="site-d92c24adc70ce3"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_CHAR32_T_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR32_T_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_CHAR32_T_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L38)

<a id="site-53a0e5b19a8ee2"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_WCHAR_T_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_WCHAR_T_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_WCHAR_T_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L40)

<a id="site-38807eb3b4cc33"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_SHORT_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_SHORT_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_SHORT_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L42)

<a id="site-7e0c41c26c2468"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_INT_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_INT_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_INT_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L44)

<a id="site-0843a6e4cdbc5c"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_LONG_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_LONG_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_LONG_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L46)

<a id="site-e26af44e8695f1"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_LLONG_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_LLONG_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_LLONG_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L48)

<a id="site-90952bd976649f"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(LIBCUDACXX_ATOMIC_POINTER_LOCK_FREE == 0 &#124;&#124; LIBCUDACXX_ATOMIC_POINTER_LOCK_FREE == 1 &#124;&#124; LIBCUDACXX_ATOMIC_POINTER_LOCK_FREE == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.lockfree/lockfree.pass.cpp#L50)

<a id="site-8dcf03dcba7e31"></a> `test_implementation`。用测试框架比较两个值相等。本处实参 `(p, p2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/caching_allocator.cu#L17)

<a id="site-3d676a61a1e615"></a> `OutputIterator copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy.inl#L29)

<a id="site-46032b6a9cb394"></a> `OutputIterator copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy.inl#L36)

<a id="site-d7f617fc071a06"></a> `OutputIterator copy_n`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy.inl#L45)

<a id="site-1615f3b35eb024"></a> 将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(e.cudaError())`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/exceptions.h#L66)

<a id="site-7b26dc7a605285"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/basic_vector.cu#L9)

<a id="site-9ba7819d6b4b4d"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/basic_vector.cu#L26)

<a id="site-0889884c041845"></a> 包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_reference.h#L183)

<a id="site-826dff4ae687c3"></a> 包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_reference.h#L186)

<a id="site-a74564d70e2457"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(shapes[ii] >= (uint64_t(1)))`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L50)

<a id="site-1ea930b25d9541"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(shapes[ii] <= (uint64_t(1) << 32))`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L51)

<a id="site-dd7d0c581e8004"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(static_cast<int32_t>(strides.size()) == dim)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L55)

<a id="site-9af97fbb24d5b5"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(strides[0] == 1)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L56)

<a id="site-c3a5100e0e1898"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(static_cast<int32_t>(tileShapes.size()) <= dim)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L66)

<a id="site-e5786b954dab8a"></a> `buildNdDescriptor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。本处实参 `(false)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/mamba/create_tensor_map.cuh#L72)

<a id="site-6da6ef3d85c277"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(sort_key_it, key_idx_it)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_iterators.cu#L62)

<a id="site-15d9c5be92ec73"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L89)

<a id="site-b27fbf443dde6b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L107)

<a id="site-2837059b540e42"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L126)

<a id="site-82f53f1a03afef"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L151)

<a id="site-674b4ebcda3fb6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L175)

<a id="site-1f582d50fe36e5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L204)

<a id="site-a7bcf983a9903a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L233)

<a id="site-496b36f05019b2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L243)

<a id="site-36ad794bf12e06"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L243)

<a id="site-58c97555300b74"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L283)

<a id="site-72212d67097660"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L331)

<a id="site-82c7f9b2f94556"></a> `swap`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(m_allocator == other.m_allocator)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/contiguous_storage.h#L121)

<a id="site-007f2bd30b357c"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/contiguous_storage.h#L136)

<a id="site-0adb8b986b5ac7"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/contiguous_storage.h#L143)

<a id="site-68c875d34ed32c"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_zero_initialization.error() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L21)

<a id="site-18c6cf07321930"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L26)

<a id="site-3e7eaf38292a5c"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L31)

<a id="site-759301fbdd4e5a"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(init_list_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L36)

<a id="site-33b12701383145"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L42)

<a id="site-114dc229df916e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L48)

<a id="site-55ab0d7f297990"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L55)

<a id="site-13d14ee029072d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs == rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L61)

<a id="site-c56163fa1b9a5c"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs != rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L62)

<a id="site-ea11ac57ae4f58"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs.error() == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L69)

<a id="site-ee4fd9f4533f56"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(rhs.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L70)

<a id="site-18b65ad22f941b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L73)

<a id="site-5daabbb59a0443"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(rhs.error() == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/device_only_types.pass.cpp#L74)

<a id="site-37e815f20d2999"></a> `negate_if_stencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L19)

<a id="site-ed26461a0ac701"></a> `negate_if_stencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L20)

<a id="site-36ab9ca9d3dbdd"></a> `negate_if_stencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L21)

<a id="site-63fa6d01335b16"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(negate_if_stencil, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L36)

<a id="site-0e7cd2de23628e"></a> `radix_sort_keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L36)

<a id="site-0215a591ff7427"></a> `radix_sort_keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L37)

<a id="site-b259c92897b867"></a> `radix_sort_keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(buffer_1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L39)

<a id="site-46fe4e3ab6ce21"></a> `radix_sort_keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(buffer_2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L40)

<a id="site-4b621bdf8eafa7"></a> `radix_sort_keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L70)

<a id="site-a4dd1a15deae89"></a> `radix_sort_keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L71)

<a id="site-7620159c34f619"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(radix_sort_keys, NVBENCH_TYPE_AXES(fundamental_types, offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L96)

<a id="site-5397a52d623c49"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L132)

<a id="site-62ef6430c97485"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L152)

<a id="site-b965f6b3b140ae"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L182)

<a id="site-856a343374ce58"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L206)

<a id="site-3f0411b9581513"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L260)

<a id="site-700511cc99ec3c"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.begin(), reference_vals.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L268)

<a id="site-252c99c5f80a46"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.end(), reference_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L269)

<a id="site-aa354bf63d0725"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L296)

<a id="site-2d4bd8e7b34842"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L299)

<a id="site-5c36f5a38b196f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(vals_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L300)

<a id="site-10c7960763abca"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L301)

<a id="site-018c6fa1fcd962"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(vals_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L302)

<a id="site-a6caf7005f1bf9"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.begin(), reference_vals.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L309)

<a id="site-b087dcacc1c219"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.end(), reference_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L310)

<a id="site-a7fd66eaf5e262"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L357)

<a id="site-c3771b4dfd00a7"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.begin(), reference_vals.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L365)

<a id="site-6d5fc700252d9a"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.end(), reference_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L366)

<a id="site-b913f46c18c4d9"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L395)

<a id="site-b41115890657ea"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L398)

<a id="site-7f7dccca8cb81a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L400)

<a id="site-ffa36e2604d6ee"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(vals_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L401)

<a id="site-8e597e18f941d8"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L440)

<a id="site-4fa82e49a7d309"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L464)

<a id="site-ad7764a4431b19"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L489)

<a id="site-5ede819d4bcfd8"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.begin(), reference_vals.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L506)

<a id="site-5c50b7ac748d83"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(reference_keys.end(), reference_vals.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key.cu#L507)

<a id="site-aeb4f19f2d252f"></a> `~test_allocator`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L137)

<a id="site-3fda8647131a9d"></a> `~test_allocator`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(id_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L138)

<a id="site-5945d9a3d9c979"></a> `allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L153)

<a id="site-4d5651356cb1a2"></a> `deallocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L168)

<a id="site-35b7b4782b52a6"></a> `~non_default_test_allocator`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L246)

<a id="site-db7754f70f384c"></a> `allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L260)

<a id="site-e14793ce0e0fff"></a> `deallocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_ >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L275)

<a id="site-82fe7da60ca6a8"></a> `deallocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(outstanding_ >= N)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/test_allocator.h#L543)

<a id="site-632959efbccc74"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference_by_key.cu#L39)

<a id="site-2482dfa03f9cc2"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/norm.cu#L33)

<a id="site-405d864f8b8015"></a> `ncclGin_createContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin_v11->createContext(collComm, config->nSignals, config->nCounters, ginCtx, devHandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/gin/gin_v11.cc#L25)

<a id="site-0ff4454de13097"></a> `ncclGin_destroyContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin_v11->destroyContext(ginCtx))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/gin/gin_v11.cc#L32)

<a id="site-d9356d68f08a3a"></a> `ncclGin_getProperties`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin_v11->getProperties(dev, &props_v11))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/gin/gin_v11.cc#L65)

<a id="site-34ed03859edebd"></a> `operator()`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(p)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/allocate_unique.h#L74)

<a id="site-a07a6f7c48ab9c"></a> `原行表达式；符号 std::unique_ptr, allocator_delete, typename, cuda::std, allocator_traits, remove_cvref_t, Allocator, template, rebind_traits, allocator_type, allocate_unique`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(hold.get())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/allocate_unique.h#L220)

<a id="site-cd7e9bac31a962"></a> `BatchMLAPagedAttentionPlan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_mla_plan.cu#L55)

<a id="site-4e2575e7d5856b"></a> `ncclProfiler_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfiler_v3->init(context, eActivationMask))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler/profiler_v3.cc#L105)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
