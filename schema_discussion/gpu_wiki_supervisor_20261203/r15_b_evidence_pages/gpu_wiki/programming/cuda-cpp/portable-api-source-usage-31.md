# PORTABLE · 库调用的实际操作数（31）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-a38f5a0431dd8a"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(x, thrust::get<0>(t1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L477)

<a id="site-fae3018a9dc916"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(y, thrust::get<1>(t1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L478)

<a id="site-7c03302d856892"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(z, thrust::get<2>(t1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L479)

<a id="site-a2777c627abb07"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(a, thrust::get<0>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L480)

<a id="site-f1d510f5a2c240"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(b, thrust::get<1>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L481)

<a id="site-7d1ac9e4425480"></a> `TestTupleSwap`。用测试框架比较两个值相等。本处实参 `(c, thrust::get<2>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L482)

<a id="site-b1f102149d9097"></a> `TestTupleSwap`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<swappable_tuple>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L486)

<a id="site-b46274160f41ed"></a> `TestTupleSwap`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<swappable_tuple>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L487)

<a id="site-a418330d7ad9cb"></a> `TestTupleSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_v1[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L494)

<a id="site-44c439ed9a0a86"></a> `TestTupleSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, h_v1[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L495)

<a id="site-284a500c7edc48"></a> `TestTupleSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, (swappable_tuple) d_v1[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L496)

<a id="site-bab542caff42b6"></a> `TestTupleSwap`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, (swappable_tuple) d_v1[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L497)

<a id="site-2afc948c8cbfb6"></a> `TestTupleStructuredBindings`。用测试框架比较两个值相等。本处实参 `(a, a2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L509)

<a id="site-a75829b5eff40c"></a> `TestTupleStructuredBindings`。用测试框架比较两个值相等。本处实参 `(b, b2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L510)

<a id="site-b525782a199109"></a> `TestTupleStructuredBindings`。用测试框架比较两个值相等。本处实参 `(c, c2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L511)

<a id="site-94a7c400e55c86"></a> `TestTupleCTAD`。用测试框架比较两个值相等。本处实参 `(a, a2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L523)

<a id="site-d4ed168c5e1e5f"></a> `TestTupleCTAD`。用测试框架比较两个值相等。本处实参 `(b, b2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L524)

<a id="site-c34abb062a0f48"></a> `TestTupleCTAD`。用测试框架比较两个值相等。本处实参 `(c, c2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L525)

<a id="site-97f1d5de482da3"></a> `TestTupleOfIteratorReferenceAssignsFromConst`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L532)

<a id="site-83dcfc847d1569"></a> `TestTupleOfIteratorReferenceAssignsFromConst`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L537)

<a id="site-2be4d5b18ca992"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(default_constructed) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L23)

<a id="site-b21a1130d4f42d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(value_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L28)

<a id="site-8982ad92e5b3e1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(value_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L33)

<a id="site-444e418ce49782"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(in_place_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L38)

<a id="site-02a0a969ab238b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(in_place_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L43)

<a id="site-90decbabc47354"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(init_list_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L49)

<a id="site-433209e34d002e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(init_list_initialization) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L54)

<a id="site-f82b2511f2e3ea"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L60)

<a id="site-98cdb00c9bace4"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L66)

<a id="site-c3c42c4c46885a"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L73)

<a id="site-25dbf63c7e97ad"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(dest) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L80)

<a id="site-eb53a1a8cc73c6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L86)

<a id="site-79aa459c5d89a5"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L92)

<a id="site-54c6d4c2d84db9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(var) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L98)

<a id="site-6cd09f2ad135f9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs == rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L104)

<a id="site-4166359038a4a0"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs != rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L105)

<a id="site-6fc01b91612700"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs < rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L106)

<a id="site-77694d92212d2a"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs <= rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L107)

<a id="site-6305dbb931d3a3"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs > rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L108)

<a id="site-e166e4b1417751"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs >= rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L109)

<a id="site-bb9efa777af85e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(lhs) == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L116)

<a id="site-aabca190aba352"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(rhs) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L117)

<a id="site-e8c08aeb155797"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(lhs) == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L120)

<a id="site-0ff41f7b33af81"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::get<0>(rhs) == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/variant/host_only_types.pass.cpp#L121)

<a id="site-42c166e1c6b920"></a> `BatchPrefillWithKVCachePlan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill.cu#L73)

<a id="site-074ccbf04e5ac0"></a> `BatchPrefillWithRaggedKVCacheRun`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill.cu#L198)

<a id="site-8e5f58af0c2489"></a> `BatchPrefillWithPagedKVCacheRun`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_prefill.cu#L331)

<a id="site-7d201102c850e8"></a> `verify_results`。查询当前 host 线程所选 device。本处实参 `(&device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/check_results.cuh#L21)

<a id="site-19a537a3906c8e"></a> `verify_results_exact`。查询当前 host 线程所选 device。本处实参 `(&device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/check_results.cuh#L108)

<a id="site-3d08e91799e2e0"></a> `verify_results_exact`。按属性和目标 device 查询实例能力。本处实参 `(&compute_capability_major, cudaDevAttrComputeCapabilityMajor, device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/check_results.cuh#L109)

<a id="site-92666b6ac5422d"></a> `verify_results_exact`。按属性和目标 device 查询实例能力。本处实参 `(&compute_capability_minor, cudaDevAttrComputeCapabilityMinor, device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/check_results.cuh#L110)

<a id="site-5015dfc7556dfc"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L23)

<a id="site-d1342df6abc296"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L24)

<a id="site-ad9f038fc149c5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L24)

<a id="site-7d4a46c832d151"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L32)

<a id="site-09123b6da29ce5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L43)

<a id="site-6112ea48ea7154"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L46)

<a id="site-29f72a03992738"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L56)

<a id="site-2b140febbda5de"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L66)

<a id="site-30e773846eecd6"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L67)

<a id="site-c318ef4f99fe0c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L67)

<a id="site-bd3cca64e99fb2"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L75)

<a id="site-a9d0bb8b44ec77"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L86)

<a id="site-ad8d28933e6644"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L89)

<a id="site-e6588d88b4dc0a"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L99)

<a id="site-0cd3e3880ff1a9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L109)

<a id="site-fb02b2899b9094"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L111)

<a id="site-9a388bddbdb2bc"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L111)

<a id="site-7858a318f4ec56"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L112)

<a id="site-e05ac77adb4a81"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L112)

<a id="site-de5e1873cde3b1"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L120)

<a id="site-6b79a4a751395e"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L132)

<a id="site-7fd82cda6cc575"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L135)

<a id="site-f305024c6d34b2"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L147)

<a id="site-be738129821a00"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L148)

<a id="site-98d3ee55072dcb"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L159)

<a id="site-45d28da0a06e2a"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L161)

<a id="site-f05690db98c4a1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L161)

<a id="site-6da0c4c571e3b5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L162)

<a id="site-e1c7bfd73c555f"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(k, thrust::no_init)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L162)

<a id="site-4c547893436a9a"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L170)

<a id="site-2c69a0fb993385"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L182)

<a id="site-e7227f40a049ca"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L185)

<a id="site-9465c761187881"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L197)

<a id="site-371bb8113ee590"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L198)

<a id="site-f98090a9bea86e"></a> `_TestReduceWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_large.cu#L10)

<a id="site-06893d79ab366d"></a> `_TestReduceWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_large.cu#L17)

<a id="site-f50784b441bfac"></a> `_TestReduceWithLargeTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_large.cu#L22)

<a id="site-6d7f582c2b4e75"></a> `get_data_footprint`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(data_footprint >= new_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/task_statistics.cuh#L269)

<a id="site-b326c7c1f4f7d7"></a> `grayscale`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L57)

<a id="site-5d87c0091731e4"></a> `grayscale`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L58)

<a id="site-c7bd7c866d936f"></a> `grayscale`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L59)

<a id="site-18f33c8788c2a3"></a> `grayscale`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<pixel_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L61)

<a id="site-9bb5c66539e158"></a> `grayscale`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(r_data.begin(), g_data.begin(), b_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L63)

<a id="site-0ca91e1539a4e2"></a> `grayscale`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(r_data.end(), g_data.end(), b_data.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L64)

<a id="site-bada03044e05af"></a> `grayscale`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L70)

<a id="site-b327fc3fe74a20"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(grayscale, NVBENCH_TYPE_AXES(value_types, offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L89)

<a id="site-ec3d1e06944309"></a> `test_vectorized`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_d.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_binary_search.cu#L50)

<a id="site-cbf6c33cca0c1b"></a> `test_vectorized`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(target_values_d.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_binary_search.cu#L52)

<a id="site-8b520b111ee0ec"></a> `test_vectorized`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(offsets_d.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_binary_search.cu#L54)

<a id="site-563881dd6c90df"></a> `ForwardIterator remove`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L27)

<a id="site-05a123413c6937"></a> `OutputIterator remove_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L37)

<a id="site-04ee06d62ed186"></a> `ForwardIterator remove_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L51)

<a id="site-1898ebf303a2cf"></a> `ForwardIterator remove_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L64)

<a id="site-d4ca09c1f8701c"></a> `OutputIterator remove_copy_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L81)

<a id="site-60635fa0ff088e"></a> `OutputIterator remove_copy_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L96)

<a id="site-56e9e3c90c203c"></a> `TestSetUnionDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L20)

<a id="site-1779539c36d244"></a> `TestSetUnionDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L25)

<a id="site-dbc927ea9b93d0"></a> `TestSetUnionDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L38)

<a id="site-83c0bf7dcb517e"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L41)

<a id="site-da723ab3f56926"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L41)

<a id="site-cfb776e4dfe0c1"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L42)

<a id="site-a863a53532b48b"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L42)

<a id="site-43c52728bf5fcf"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L43)

<a id="site-98f8e9b5c18341"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L43)

<a id="site-624f746807dfda"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L44)

<a id="site-9a40184761476e"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L44)

<a id="site-12ba05edbefc9f"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L45)

<a id="site-5920fd8131949f"></a> `TestSetUnionDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L45)

<a id="site-7fa3dd2df93129"></a> `TestSetUnionDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L47)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
