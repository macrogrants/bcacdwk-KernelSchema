# PORTABLE · 库调用的实际操作数（2）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-fe743b0300772b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(flag.test_and_set())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L55)

<a id="site-76aa50acbef16a"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaStreamDestroy(stream) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L56)

<a id="site-cb259998fa11b0"></a> `test`。回收已创建的流句柄。本处实参 `(stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.wait.pass.cpp#L56)

<a id="site-aae8dc91747529"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Allocator>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L13)

<a id="site-31d89cde0f7913"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<U, new_alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L17)

<a id="site-6edc55e0f43f89"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Allocator>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L21)

<a id="site-5aeef1d38477d3"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<U, typename Allocator::template rebind<U>::other>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L23)

<a id="site-7023a4ee2d5e19"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_custom_policy_hub.cu#L52)

<a id="site-868e134c17b901"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_custom_policy_hub.cu#L54)

<a id="site-ac91c1c147b3a0"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_custom_policy_hub.cu#L61)

<a id="site-be591694c2df79"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_custom_policy_hub.cu#L63)

<a id="site-6592f2cb6b9a57"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_custom_policy_hub.cu#L65)

<a id="site-c3bc06ec72a9b1"></a> `~tracked_resource`。用测试框架比较两个值相等。本处实参 `(id_to_allocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L113)

<a id="site-a1c2ce238376e3"></a> `~tracked_resource`。用测试框架比较两个值相等。本处实参 `(id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L114)

<a id="site-dba95b5d176e26"></a> `do_allocate`。用测试框架比较两个值相等。本处实参 `(id_to_allocate &#124;&#124; id_to_allocate == -1u, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L119)

<a id="site-40640cffdc3b36"></a> `do_deallocate`。用测试框架比较两个值相等。本处实参 `(p.id, id_to_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L143)

<a id="site-745bc4ed3b936d"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a1.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L178)

<a id="site-3a689f3c20b77d"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a2.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L182)

<a id="site-6458fc3ba82002"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a1.id, a3.id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L187)

<a id="site-2fb17c1cc63571"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a1.size, a3.size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L188)

<a id="site-4e183a776af5b6"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a1.alignment, a3.alignment)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L189)

<a id="site-b5d9a03104324c"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a1.offset, a3.offset)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L190)

<a id="site-f6cbc0c2c14bd0"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a4.id, 2u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L196)

<a id="site-b70590e6b9c996"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a4.alignment, (std::size_t) THRUST_MR_DEFAULT_ALIGNMENT * 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L197)

<a id="site-9084f58c94c5c6"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L202)

<a id="site-2904b7375ae24c"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L207)

<a id="site-5458df966cc1d5"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_allocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L212)

<a id="site-0fbcbc327b3b49"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a5.id, 3u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L213)

<a id="site-61609d35b0e589"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L217)

<a id="site-6b62379b414c07"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_allocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L223)

<a id="site-78ad5622e26b77"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(a6.id, 4u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L224)

<a id="site-e5ee356c117723"></a> `TestPool`。用测试框架比较两个值相等。本处实参 `(upstream.id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L232)

<a id="site-cb0c9ff1ce6165"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a1.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L264)

<a id="site-868fdd0629db49"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a2.id, 2u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L268)

<a id="site-9ac7f07e96cd21"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a3.id, 2u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L275)

<a id="site-78adf2628cc1ff"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a4.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L278)

<a id="site-a4320b679d0482"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a5.id, 3u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L286)

<a id="site-8b332b0d82024f"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a6.id, 4u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L293)

<a id="site-92319493d7441c"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a7.id, 5u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L297)

<a id="site-e89672032a8c11"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a8.id, 6u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L305)

<a id="site-9e3611a3c84f57"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a9.id, 7u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L311)

<a id="site-d72790a96e1a24"></a> `TestPoolCachingOversized`。用测试框架比较两个值相等。本处实参 `(a11.ptr, a10.ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L319)

<a id="site-3fa3f02c21cab8"></a> `TestPoolCachingOversized`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(ptr4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L333)

<a id="site-2b7d36a14947a9"></a> `TestGlobalPool`。用测试框架比较两个值相等。本处实参 `(thrust::mr::get_global_resource<Pool>() != nullptr, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_pool.cu#L361)

<a id="site-b02addd13b909d"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_weak_explicit( &a, &t, T(3), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L51)

<a id="site-d5946a0d97d71f"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_weak_explicit( &a, &t, T(3), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_weak_explicit.pass.cpp#L67)

<a id="site-9440a72bd58eb7"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/macros/lifetime_bound.compile.fail.cpp#L39)

<a id="site-317de52c1dfb6d"></a> `do_pointer_comparison_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(comp(lhs, rhs) == ucomp(lhs_uint, rhs_uint))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/pointer_comparison_test_helper.h#L37)

<a id="site-10cdea2ee6ff46"></a> `do_pointer_comparison_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(vcomp(lhs, rhs) == ucomp(lhs_uint, rhs_uint))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/pointer_comparison_test_helper.h#L38)

<a id="site-d1983447efe823"></a> `do_pointer_comparison_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(comp(lhs, rhs) == comp(lhs_uint, rhs_uint))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/pointer_comparison_test_helper.h#L59)

<a id="site-1a288544900347"></a> `do_pointer_comparison_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(comp(lhs_void, rhs_void) == comp(lhs_uint, rhs_uint))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/pointer_comparison_test_helper.h#L60)

<a id="site-3b6cac3b2c9c75"></a> 将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(error)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/core_io.h#L61)

<a id="site-f3c1896385a53b"></a> 创建 CUDA 流供后续提交。本处实参 `(&handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/stream/stream_smoke.cu#L31)

<a id="site-4965f273fbb189"></a> 回收已创建的流句柄。本处实参 `(handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/stream/stream_smoke.cu#L41)

<a id="site-c08dbdcbadac6c"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/stream/stream_smoke.cu#L121)

<a id="site-802d4b9606bcbf"></a> `sequence`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sequence.h#L47)

<a id="site-9380e33d9e852c"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L331)

<a id="site-2ae43b86c9b431"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L345)

<a id="site-c5cf8a6b2dd97a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L61)

<a id="site-b3e726a2b650b2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L62)

<a id="site-91095c80dfe55d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L63)

<a id="site-91c453a0f9b2cb"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L64)

<a id="site-ef747e8693bbc5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L71)

<a id="site-d91dd4abaa278a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L72)

<a id="site-ded72f14d79087"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L73)

<a id="site-45f85a0f5d23ca"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L74)

<a id="site-110fd38250e4fd"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L110)

<a id="site-97164fb6fa9163"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L110)

<a id="site-4fd81a25a702d1"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L112)

<a id="site-cebbba0b021039"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L112)

<a id="site-2a3ffe8059a253"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L28)

<a id="site-e1e5818f1e50e6"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L35)

<a id="site-8637951ddf70a2"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L54)

<a id="site-e0d14610b36ec4"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L55)

<a id="site-ac5db0efd02e47"></a> `get_temporary_buffer`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/temporary_buffer.inl#L27)

<a id="site-221cda23e1570e"></a> `TestVectorLowerBoundDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(integral_output.end(), output_end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L41)

<a id="site-820ed2adcf5223"></a> `TestVectorLowerBoundDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref, integral_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L44)

<a id="site-02ed5baaaff1f2"></a> `TestVectorUpperBoundDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(output_end, integral_output.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L65)

<a id="site-1ee31f4dadb1a5"></a> `TestVectorUpperBoundDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref, integral_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L68)

<a id="site-c2a44313bdac41"></a> `TestVectorBinarySearchDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(bool_output_end, bool_output.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L90)

<a id="site-164176e6d5be53"></a> `TestVectorBinarySearchDescendingSimple`。用测试框架比较两个值相等。本处实参 `(bool_ref, bool_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L93)

<a id="site-728ef44d72ee67"></a> `TestVectorBinarySearchDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(int_output_end, integral_output.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L100)

<a id="site-754bac96dbe78d"></a> `TestVectorBinarySearchDescendingSimple`。用测试框架比较两个值相等。本处实参 `(int_ref, integral_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L104)

<a id="site-6b2018266735ec"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L113)

<a id="site-03141e899296d8"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L115)

<a id="site-38713b4ef0a85f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L117)

<a id="site-9e02cec4995d19"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L118)

<a id="site-5ebf9c55288b5a"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L121)

<a id="site-026cc3f9976842"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L122)

<a id="site-02975b4669e659"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L129)

<a id="site-7580da837b510f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L139)

<a id="site-9a2f640e42994a"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L141)

<a id="site-db8142bd3b9715"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L143)

<a id="site-fd7b786f6af97b"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L144)

<a id="site-331e0c8f3dad20"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L147)

<a id="site-0981271cdd97eb"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L148)

<a id="site-559e4a7c6c9f5f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L155)

<a id="site-fb4de657f7c66e"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L165)

<a id="site-3cd2f114bffd16"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L167)

<a id="site-4ad37fc8239ac4"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L169)

<a id="site-20e20af1efa5dd"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L170)

<a id="site-d76d6c3aa2ffae"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L173)

<a id="site-7840baffd9e919"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int_type>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L174)

<a id="site-677c1068485c2a"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L181)

<a id="site-f6a28954cb31ab"></a> `getNewCollEntry`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&coll, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L73)

<a id="site-42bc640a7efeab"></a> `getNewCollEntry`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&coll->fwdConns, nRasConns))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L81)

<a id="site-80e9774da75c11"></a> `rasNetSendCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(getNewCollEntry(&coll))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L117)

<a id="site-05eb2542ee89bf"></a> `rasConnSendCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasMsgAlloc(&msg, msgLen))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L191)

<a id="site-da30b5c1bf45a1"></a> `rasMsgHandleCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasConnSendCollResp(sock->conn, &msg->collReq.rootAddr, msg->collReq.rootId, /*peers*/nullptr, /*nPeers*/0, /*data*/nullptr, /*nData*/0, /*nLegTimeouts*/0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L226)

<a id="site-823c3ea7140360"></a> `rasMsgHandleCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasConnSendCollResp(sock->conn, &msg->collReq.rootAddr, msg->collReq.rootId, /*peers*/nullptr, /*nPeers*/0, /*data*/nullptr, /*nData*/0, /*nLegTimeouts*/0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L242)

<a id="site-565b7c5198ac35"></a> `rasMsgHandleCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasNetSendCollReq(&msg->collReq, &allDone, &coll, sock->conn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L255)

<a id="site-9ffd1232b17296"></a> `rasMsgHandleCollReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasCollReadyResp(coll))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L262)

<a id="site-8e40784a630265"></a> `rasCollReadyResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasConnSendCollResp(coll->fromConn, &coll->rootAddr, coll->rootId, coll->peers, coll->nPeers, coll->data, coll->nData, coll->nLegTimeouts))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L278)

<a id="site-0989155eeca038"></a> `rasCollReadyResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasClientResume(coll))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L291)

<a id="site-ada1b177763e60"></a> `rasConnSendCollResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasMsgAlloc(&msg, msgLen))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L312)

<a id="site-a0cdd6d9973bef"></a> `rasMsgHandleCollResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasCollConnsMerge(coll, msg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L367)

<a id="site-648deaacccb2b2"></a> `rasMsgHandleCollResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasCollCommsMerge(coll, msg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L369)

<a id="site-ab1c386b682d65"></a> `rasMsgHandleCollResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRealloc(&coll->peers, coll->nPeers, coll->nPeers + msg->collResp.nPeers))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L373)

<a id="site-0f6cb60d38106d"></a> `rasMsgHandleCollResp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasCollReadyResp(coll))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L380)

<a id="site-76948e4d1db3d2"></a> `rasCollConnsInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(pData, *pNData))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L540)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
