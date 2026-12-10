# PORTABLE · 库调用的实际操作数（32）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-b00fff1b7e4507"></a> `TestSetUnionSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result.end(), end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L63)

<a id="site-1b37769b350b3d"></a> `TestSetUnionSimple`。用测试框架比较两个值相等。本处实参 `(ref, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L64)

<a id="site-4fceb79531da6a"></a> `TestSetUnionWithEquivalentElementsSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result.end(), end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L80)

<a id="site-702d929a97cee1"></a> `TestSetUnionWithEquivalentElementsSimple`。用测试框架比较两个值相等。本处实参 `(ref, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L81)

<a id="site-6997fc2baf40d8"></a> `TestSetUnion`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L91)

<a id="site-81c95e64f93ad1"></a> `TestSetUnion`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L94)

<a id="site-b6247fced019ab"></a> `TestSetUnion`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L95)

<a id="site-a8269ffa192870"></a> `TestSetUnion`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L100)

<a id="site-541b09ebb480cf"></a> `TestSetUnion`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L101)

<a id="site-b41fc9407ab2f3"></a> `TestSetUnion`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L107)

<a id="site-45d3a71ba57d36"></a> `TestSetUnion`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L108)

<a id="site-346b6a6f159303"></a> `TestSetUnion`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L119)

<a id="site-1d13d33a7643ca"></a> `TestSetUnionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L127)

<a id="site-65482097a8e7e5"></a> `TestSetUnionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L128)

<a id="site-a4a40f500270a6"></a> `TestSetUnionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L129)

<a id="site-e8192a06d396fb"></a> `TestSetUnionToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L134)

<a id="site-cb1c669f2a71bd"></a> `TestSetUnionToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L135)

<a id="site-4946c4ba4c96ba"></a> `TestSetUnionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L140)

<a id="site-fd7b6fc8456354"></a> `TestSetUnionToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L145)

<a id="site-b526061d2af5b5"></a> `TestSetUnionToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L147)

<a id="site-4743a652922990"></a> `TestSetUnionToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L151)

<a id="site-54fabf855c7474"></a> `TestSetUnionToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L152)

<a id="site-88422a1faba99d"></a> `TestPartitionPointSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, thrust::partition_point(first, last, ::cuda::std::identity{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L27)

<a id="site-56ec1c2f3fe98a"></a> `TestPartitionPointSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(ref, thrust::partition_point(first, last, ::cuda::std::identity{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L31)

<a id="site-f27ade82241cc6"></a> `TestPartitionPoint`。用测试框架比较两个值相等。本处实参 `(ref - v.begin(), thrust::partition_point(v.begin(), v.end(), is_even<T>()) - v.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L47)

<a id="site-d7162641f0bce9"></a> `TestPartitionPointDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L60)

<a id="site-24e47d4bacafbe"></a> `TestPartitionPointDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L65)

<a id="site-b6d2b95858d50f"></a> `TestPartitionPointDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L78)

<a id="site-208c2e78d91acc"></a> `TestPartitionPointDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L80)

<a id="site-f3d48db5646b03"></a> `TestPartitionPointDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L80)

<a id="site-c65aa44c3ec14e"></a> `TestPartitionPointDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L82)

<a id="site-522520d0f61d56"></a> `TestPartitionPointWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L100)

<a id="site-4565fb97dad5d3"></a> `TestPartitionPointWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, thrust::partition_point(thrust::device, begin, end, fn)), (1ll << magnitude) - 17)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L104)

<a id="site-45cecacde28156"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/align_down.runfail.cpp#L29)

<a id="site-792228493e9072"></a> `keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L80)

<a id="site-57e636d3fad1bb"></a> `keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L81)

<a id="site-9bef88eb938eca"></a> `keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(buffer_1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L83)

<a id="site-b8a6c28f0d1de2"></a> `keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(buffer_2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L84)

<a id="site-08640376e2f907"></a> `keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L104)

<a id="site-f29a6fbb5e7210"></a> `keys`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L105)

<a id="site-7d950b626cc1d0"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(keys, NVBENCH_TYPE_AXES(all_types, offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L121)

<a id="site-2c582c2168a464"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L147)

<a id="site-c05f40c4f08e12"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L168)

<a id="site-126566690fa8c6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L168)

<a id="site-9b758f14929b34"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(error.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L305)

<a id="site-035a8aa6796888"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L339)

<a id="site-5eefad29472113"></a> `CudaBuffer`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&d_ptr_, size_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/util.h#L233)

<a id="site-56c3bc4213551e"></a> `CudaBuffer`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(err)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/util.h#L235)

<a id="site-e61fb92c0ce4dd"></a> `~CudaBuffer`。释放对应分配的设备指针。本处实参 `(d_ptr_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/util.h#L241)

<a id="site-4423441e71e958"></a> 释放对应分配的设备指针。本处实参 `(d_ptr_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/util.h#L256)

<a id="site-9d6a4be27b39c7"></a> `initialize_keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L30)

<a id="site-ceb379ae4b48eb"></a> `initialize_keys`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L35)

<a id="site-fec4ceb1057b72"></a> `initialize_keys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<MyStruct>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L45)

<a id="site-7bcafb66dc37fb"></a> `initialize_keys`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<MyStruct>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L50)

<a id="site-a07db9076a0614"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<MyStruct>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L66)

<a id="site-220d929430d902"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(thrust::is_sorted(structures.begin(), structures.end()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L73)

<a id="site-2c144f5bea06c5"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L80)

<a id="site-ded8614ebbad40"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L81)

<a id="site-8852db8d9f7303"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(thrust::is_sorted(keys.begin(), keys.end()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L88)

<a id="site-c00625c6561427"></a> `test_conversion`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_input.first == T1{42})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/utility/pair/interop/pair.conv.pass.cpp#L24)

<a id="site-804586aeeceb91"></a> `test_conversion`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_input.second == U1{1337})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/utility/pair/interop/pair.conv.pass.cpp#L25)

<a id="site-cad85252ba52e8"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= lower_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L108)

<a id="site-e829a9d39dab32"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L109)

<a id="site-ea590edc301e47"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L113)

<a id="site-09bfa56e6cec9f"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < static_cast<int>(upper_bound))`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L114)

<a id="site-b6d99819e3751b"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= static_cast<unsigned>(upper_bound))`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L127)

<a id="site-01ca6351508412"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/integer_subbyte.h#L131)

<a id="site-f471e7532e68c9"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L19)

<a id="site-25f7808ecce10d"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L20)

<a id="site-c2ee63345e3498"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/merge/basic.cu#L41)

<a id="site-f40458fca15aa7"></a> `a`。按 key 排序并使 value 跟随同一置换。本处实参 `(nullptr, temp_storage_bytes, d_keys, d_values, 1024)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/link_a.cu#L10)

<a id="site-b01398a86c06e9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L21)

<a id="site-3abc0b968caa04"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L22)

<a id="site-8a7964d5e44af4"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L22)

<a id="site-702e7a41216c80"></a> 按初值和二元运算归约实际输入范围。本处实参 `(input.begin(), output.begin(), input.size(), op, init, env)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L27)

<a id="site-400df257b2eb73"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L33)

<a id="site-f8a1c3c4c9508c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L44)

<a id="site-184b552ab23ef3"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L45)

<a id="site-f15f6e63bf54d1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L45)

<a id="site-5708232e383f53"></a> 按初值和二元运算归约实际输入范围。本处实参 `(input.begin(), output.begin(), input.size(), op, init, env)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L50)

<a id="site-01e56f9e8cfee9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L56)

<a id="site-64b2b4ac35bccc"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L67)

<a id="site-0e93cb12b7b52c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L68)

<a id="site-ecb1d284188780"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L68)

<a id="site-657ae0c69057c1"></a> 按初值和二元运算归约实际输入范围。本处实参 `(input.begin(), output.begin(), input.size(), op, init, stream_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L74)

<a id="site-594bdc2d28095c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L80)

<a id="site-6fe0cc1ea20103"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L90)

<a id="site-457e3c6c9589ee"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L91)

<a id="site-1eefb9f93fed68"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L91)

<a id="site-4fe03565d4356b"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L99)

<a id="site-4a9098f3966a56"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L109)

<a id="site-6621034db5fba9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L110)

<a id="site-1d92f719f112e7"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L110)

<a id="site-1ff014b86f8178"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L120)

<a id="site-8bee1cf13891f9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L130)

<a id="site-1896cfb6c70f66"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L131)

<a id="site-b5358f6e4882fe"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L131)

<a id="site-8bbdfdee3533a1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L141)

<a id="site-b5fc45ea6fd433"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L151)

<a id="site-69e10dc9a0c1ee"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L152)

<a id="site-5046f3e32807a0"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L152)

<a id="site-dcdaed29912d32"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L163)

<a id="site-82b3b8a3cd961f"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L173)

<a id="site-b4ced7471e3921"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L174)

<a id="site-f84e5b321c416c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L174)

<a id="site-5c253ca14a248d"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L184)

<a id="site-e9cf45f3994a39"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L194)

<a id="site-72c5ed5d690339"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L195)

<a id="site-7c4f4cfed1e6bf"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L195)

<a id="site-d85c1da056c06c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L206)

<a id="site-35240a514790d8"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L216)

<a id="site-cff2d503d5da67"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L217)

<a id="site-7326a498fb89f6"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L217)

<a id="site-03b1614112a19b"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L227)

<a id="site-1f87b576d9d0de"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L237)

<a id="site-e6df94b1b1a763"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L238)

<a id="site-e25853a2b35123"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本处实参 `(1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L238)

<a id="site-14db04cbfff2d5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L249)

<a id="site-4d2b7bacaf702f"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L259)

<a id="site-a674f56209f4c3"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L260)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
