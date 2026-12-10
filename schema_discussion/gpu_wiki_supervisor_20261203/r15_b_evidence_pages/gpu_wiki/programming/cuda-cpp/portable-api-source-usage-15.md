# PORTABLE · 库调用的实际操作数（15）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-0cc65a04f7b452"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(try_get_property(ref_empty, property_with_value<int>{}).value() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/properties.pass.cpp#L136)

<a id="site-314d687375414d"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!try_get_property(ref, property_without_value<int>{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/properties.pass.cpp#L137)

<a id="site-ed7b038f64c958"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!try_get_property(ref_empty, property_without_value<int>{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/properties.pass.cpp#L138)

<a id="site-21a49e50d0b310"></a> `OutputIterator gather`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/gather.inl#L26)

<a id="site-48a409bdef5e2d"></a> `OutputIterator gather_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/gather.inl#L46)

<a id="site-3ca17e00e26af0"></a> `OutputIterator gather_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/gather.inl#L63)

<a id="site-3269a23a63863d"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L87)

<a id="site-85eb22625a321b"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T0>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L179)

<a id="site-ee572840d4e02a"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L256)

<a id="site-2eae0156dd9a4a"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L284)

<a id="site-c43e0297ac5016"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L331)

<a id="site-9f999c107c911f"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T0>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L385)

<a id="site-69ba4276e8badf"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L439)

<a id="site-f8ce4bf2dbbc7c"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L465)

<a id="site-598e84b31c4827"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T0>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L493)

<a id="site-3a0533b82d1f20"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L525)

<a id="site-bbc47707ca4940"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L537)

<a id="site-a1139a4818461a"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L555)

<a id="site-1187ad6368b04c"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T0>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L582)

<a id="site-e0c85cbae0e929"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L612)

<a id="site-9e309371ce5a82"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L650)

<a id="site-8a13076666be23"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L664)

<a id="site-028b6a53ff8cbd"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<thrust::complex<T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L670)

<a id="site-4302caa78dac6a"></a> `expand`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<difference_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L29)

<a id="site-abea67c2998c26"></a> `expand`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<difference_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L33)

<a id="site-3e371d091a45f9"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L65)

<a id="site-8a5cc5ed67ebe8"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L66)

<a id="site-c3a016e9552ed6"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L69)

<a id="site-66cf98eaed8425"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L349)

<a id="site-b28016262fc400"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L359)

<a id="site-95de6568d0cc4c"></a> `operator()`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L420)

<a id="site-7555ac7864fbfa"></a> `operator()`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L453)

<a id="site-dc6d228d3c12f7"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v2.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L25)

<a id="site-fc72d3a92e0896"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size > num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L26)

<a id="site-db20252934142e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L31)

<a id="site-53011c04c856bf"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(8lu, v2.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L33)

<a id="site-477c928a67a1dc"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v2.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L34)

<a id="site-b88347f7af3ba1"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v3.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L47)

<a id="site-ba01868e0d44a2"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size == num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L48)

<a id="site-5fbfc950e10ad9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L52)

<a id="site-390f6e14d81745"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v3.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L54)

<a id="site-20e2f35cfd2a10"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v3.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L55)

<a id="site-63ef1cf3cfac57"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v4.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L68)

<a id="site-ed49a16dc1ba0d"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size < num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L69)

<a id="site-e0fe73e8b71785"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L74)

<a id="site-f10aaee32878b9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(8lu, v4.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L76)

<a id="site-ea9cf6c0eab1d5"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v4.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L77)

<a id="site-77ace1a886c26c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v5.capacity() < new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L85)

<a id="site-094b61f3df84c9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L90)

<a id="site-2d9f22cb24edbd"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v5.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L92)

<a id="site-7ddbc0f4246e02"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L105)

<a id="site-941e0f77df2fac"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L106)

<a id="site-adead0062928d8"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L108)

<a id="site-87ad4a0a446783"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L109)

<a id="site-5a58b39ee78236"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_dst, d_dst)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L129)

<a id="site-25afef0abbf0c0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v1.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L150)

<a id="site-3a26ef1ed6efd0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size > num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L151)

<a id="site-d4a0bb69028907"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L156)

<a id="site-997249a49aa19c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(8lu, v1.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L158)

<a id="site-638a5710f617ee"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v1.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L159)

<a id="site-a68143006e3daa"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v2.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L172)

<a id="site-236476a1161f70"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size == num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L173)

<a id="site-c366eba3ef0fba"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L178)

<a id="site-4f2111357bcb82"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v2.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L180)

<a id="site-dae5de66bfcef0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v2.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L181)

<a id="site-279eafe8bb88af"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v3.capacity() >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L194)

<a id="site-8efb40a7c3a65c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, insertion_size < num_displaced)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L195)

<a id="site-bd80946e699269"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L200)

<a id="site-8e0d8b742208a6"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(8lu, v3.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L202)

<a id="site-0efab9803eee2e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v3.capacity())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L203)

<a id="site-01ca35c1fe768f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, v4.capacity() < new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L212)

<a id="site-d653170cf1a17d"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(ref, v4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L217)

<a id="site-28fe80ba3efb83"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(10lu, v4.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L219)

<a id="site-943d4d0be6d5f7"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L232)

<a id="site-2faee8da841087"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L234)

<a id="site-b464f777bdb8b8"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_dst, d_dst)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_insert.cu#L248)

<a id="site-41557e7c388d90"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 0), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L13)

<a id="site-0908261016dda2"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 1), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L14)

<a id="site-a513b377b004f2"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 2), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L21)

<a id="site-038e7ad5314c69"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 3), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L24)

<a id="site-e180ccb571aef9"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 4), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L25)

<a id="site-b27fbf4a51def5"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 3, ::cuda::std::less<T>()), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L27)

<a id="site-03757ba3452964"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 1, ::cuda::std::greater<T>()), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L29)

<a id="site-d318e5305ec1d8"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.begin() + 4, ::cuda::std::greater<T>()), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L30)

<a id="site-b4171b2481e206"></a> `TestIsSortedSimple`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.end()), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L32)

<a id="site-7bf8116ac4a081"></a> `TestIsSortedRepeatedElements`。用测试框架比较两个值相等。本处实参 `(true, thrust::is_sorted(v.begin(), v.end()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L41)

<a id="site-226c78931b9445"></a> `TestIsSorted`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.end()), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L57)

<a id="site-9ce69bab697c96"></a> `TestIsSorted`。用测试框架比较两个值相等。本处实参 `(thrust::is_sorted(v.begin(), v.end()), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L61)

<a id="site-58e672bbf67f88"></a> `TestIsSortedDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L74)

<a id="site-1b554fecadde30"></a> `TestIsSortedDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L79)

<a id="site-60d75c87e167f9"></a> `TestIsSortedDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L92)

<a id="site-a60c8512fb1f16"></a> `TestIsSortedDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L94)

<a id="site-a3a5fa12837d6b"></a> `TestIsSortedDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L94)

<a id="site-8e01eadd3a774f"></a> `TestIsSortedDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L94)

<a id="site-aeee5c27f3226a"></a> `TestIsSortedDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L96)

<a id="site-1b22e6c8c923dd"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L38)

<a id="site-933bca647f19b4"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L39)

<a id="site-5366b8bdcf3e3f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L42)

<a id="site-ef07f2bd39cebb"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L44)

<a id="site-42a610df1975aa"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L48)

<a id="site-ba8fe24489e6ff"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L49)

<a id="site-bdd4aba0eddec8"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L54)

<a id="site-a2961690ce8c2a"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_scan.cu#L61)

<a id="site-db02476c572119"></a> `_TestStableSortByKeyWithLargeValues`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L20)

<a id="site-b910390adb6863"></a> `_TestStableSortByKeyWithLargeValues`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<int, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L21)

<a id="site-7ebb3a642393bc"></a> `_TestStableSortByKeyWithLargeValues`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L31)

<a id="site-301c4816858a3e"></a> `_TestStableSortByKeyWithLargeValues`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<int, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L32)

<a id="site-34f821ea416e99"></a> `_TestStableSortByKeyWithLargeValues`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L37)

<a id="site-db8315c750c16a"></a> `_TestStableSortByKeyWithLargeValues`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_vals, d_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L38)

<a id="site-1cbf8c4f4f05c2"></a> `_TestStableSortByKeyWithLargeValues`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L44)

<a id="site-baab02aa6a04c8"></a> `_TestStableSortByKeyWithLargeValues`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_vals, d_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L45)

<a id="site-f228340c29668b"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(small_size > 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan.cu#L137)

<a id="site-8bcd05f06a235f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_segment_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan.cu#L149)

<a id="site-faedf5a919ff9e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan.cu#L157)

<a id="site-32eadc8c31d8f0"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(output_vec.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan.cu#L160)

<a id="site-a1ca17d2d7536c"></a> `test_ctor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(a)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_constructors.pass.cpp#L27)

<a id="site-5ff399c27ab856"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L80)

<a id="site-a704c5c51ca163"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env_api.cu#L21)

<a id="site-5e05f8c99265a7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env_api.cu#L22)

<a id="site-3ac3d9c6fad447"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_env_api.cu#L23)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
