# PORTABLE · 库调用的实际操作数（9）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-5d03b88b908b60"></a> `TestMergeDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L58)

<a id="site-a4f12ec79e332a"></a> `TestMergeDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L59)

<a id="site-2f4e62659c3888"></a> `TestMergeDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L59)

<a id="site-5ce91977a2ca2f"></a> `TestMergeDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L61)

<a id="site-1f1ebf4a0abd2f"></a> `TestMerge`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L71)

<a id="site-8103cb80675e74"></a> `TestMerge`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L74)

<a id="site-ae5c87bbc223b9"></a> `TestMerge`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L75)

<a id="site-1038a72d309e3b"></a> `TestMerge`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L80)

<a id="site-34d0662204ddeb"></a> `TestMerge`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L81)

<a id="site-c196d97530e6b7"></a> `TestMerge`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L87)

<a id="site-8f3c32374e3980"></a> `TestMerge`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L88)

<a id="site-a05d536aee272f"></a> `TestMerge`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L96)

<a id="site-cee2ee08cf0f18"></a> `TestMergeToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L104)

<a id="site-e189e5de3660c9"></a> `TestMergeToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L105)

<a id="site-2389167b602792"></a> `TestMergeToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L110)

<a id="site-fa8541d1155aff"></a> `TestMergeToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L111)

<a id="site-d0331e5ed059bd"></a> `TestMergeToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L113)

<a id="site-50235717997cea"></a> `TestMergeToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L114)

<a id="site-d2a9fd293c1c21"></a> `TestMergeToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L118)

<a id="site-e6aa39fafb3232"></a> `TestMergeToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L119)

<a id="site-f589e49d5e1e3e"></a> `TestMergeDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L126)

<a id="site-bc3addd26c9b6e"></a> `TestMergeDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L127)

<a id="site-f44543ef3e2e54"></a> `TestMergeDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L132)

<a id="site-cb1367ba2faab5"></a> `TestMergeDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L133)

<a id="site-e86ac3ef98b36b"></a> `TestMergeDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L135)

<a id="site-357d5ba6cfbdc6"></a> `TestMergeDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L136)

<a id="site-fa3591155beb3a"></a> `TestMergeDescending`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L143)

<a id="site-ed42680e28392e"></a> `TestMergeDescending`。用测试框架比较两个值相等。本处实参 `(h_end == h_result.end(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L144)

<a id="site-c903c55022819f"></a> `TestMergeDescending`。用测试框架比较两个值相等。本处实参 `(d_end == d_result.end(), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L145)

<a id="site-3bb7fcf4c7de4b"></a> `ForwardIterator min_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L141)

<a id="site-3b4b84211403f8"></a> `ForwardIterator min_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L150)

<a id="site-e816044898743b"></a> `ForwardIterator min_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L162)

<a id="site-64449cc9649745"></a> `ForwardIterator min_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L163)

<a id="site-b3fa4bf1096739"></a> `ForwardIterator max_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L172)

<a id="site-238ae72def633c"></a> `ForwardIterator max_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L181)

<a id="site-245d04fe0e374b"></a> `ForwardIterator max_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L193)

<a id="site-e2b5c16528a6de"></a> `ForwardIterator max_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L194)

<a id="site-e6378db0eb34a3"></a> `minmax_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L203)

<a id="site-996be5623f3843"></a> `minmax_element`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L212)

<a id="site-44d34e82f02796"></a> `minmax_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L225)

<a id="site-95092f326a841b"></a> `minmax_element`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, thrust::counting_iterator<IndexType>(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L226)

<a id="site-9ffec8a6d419d6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::__unwrap_iter(str.begin()) == str.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/unwrap_iter.pass.cpp#L65)

<a id="site-36926eae917f1b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::__unwrap_iter(str.end()) == str.data() + str.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/unwrap_iter.pass.cpp#L66)

<a id="site-8e30985452dbc3"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::__unwrap_iter(rev_rev_iter<Iter>(rev_iter<Iter>(str.begin()))) == str.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/unwrap_iter.pass.cpp#L67)

<a id="site-ffcadf8b3949df"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::__unwrap_iter(rev_rev_iter<Iter>(rev_iter<Iter>(str.end()))) == str.data() + str.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/iterators/unwrap_iter.pass.cpp#L68)

<a id="site-5e3a10a507d768"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= lower_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L108)

<a id="site-42bdf24b2997ed"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L109)

<a id="site-403dde766d6e12"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value >= 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L113)

<a id="site-c193349dc9f218"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < static_cast<int>(upper_bound))`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L114)

<a id="site-8034eaf2cd8272"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value <= static_cast<unsigned>(upper_bound))`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L127)

<a id="site-3c0891388cb7a0"></a> `integer_subbyte`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value < upper_bound)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/integer_subbyte.h#L131)

<a id="site-b296da05b81e55"></a> `TestSetIntersectionByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L29)

<a id="site-0b3661ca7b007c"></a> `TestSetIntersectionByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L35)

<a id="site-8967970c2fd722"></a> `TestSetIntersectionByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L60)

<a id="site-5d46bc06e47ccf"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L63)

<a id="site-5f8be97ec6b0b2"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L63)

<a id="site-710cfe98a0d874"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L64)

<a id="site-cda2ac490682dd"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L64)

<a id="site-c5379ef5cd3ba3"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L65)

<a id="site-ab27272e1b8714"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L65)

<a id="site-8d8178275d3bbf"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L66)

<a id="site-c2826ba69d4e23"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L66)

<a id="site-b0a9652b5b8c65"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L67)

<a id="site-b8dd783ffa9f1a"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L67)

<a id="site-4c4ea27c8663e5"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L68)

<a id="site-0ccd8ae9db5ca7"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L68)

<a id="site-80695b4ecff084"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L69)

<a id="site-2a7a417eac0cdb"></a> `TestSetIntersectionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L69)

<a id="site-a8a5de9b4fab56"></a> `TestSetIntersectionByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L71)

<a id="site-ba8971fb61ef80"></a> `TestSetIntersectionByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), end.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L89)

<a id="site-b098a1f4b788ca"></a> `TestSetIntersectionByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), end.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L90)

<a id="site-5312f0f206207e"></a> `TestSetIntersectionByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L91)

<a id="site-c64d3ec5d8fef0"></a> `TestSetIntersectionByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L92)

<a id="site-d634c611dce05c"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L99)

<a id="site-39e0a0184cfc9b"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L100)

<a id="site-008a9120cf29d9"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L109)

<a id="site-96624d8c355840"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L110)

<a id="site-de0fe510f22943"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L112)

<a id="site-bd8ac171437f3f"></a> `TestSetIntersectionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L117)

<a id="site-b6520a41c1b32a"></a> `TestSetIntersectionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L118)

<a id="site-629e72e590f94f"></a> `TestSetIntersectionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L120)

<a id="site-8aefa2b6f1bb0f"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L122)

<a id="site-30c620943cc5fb"></a> `TestSetIntersectionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L123)

<a id="site-86bc136622545a"></a> `TestSetIntersectionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L125)

<a id="site-1384a5cfbfc0ce"></a> `TestSetIntersectionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L126)

<a id="site-b7736c096fe3a9"></a> `TestSetIntersectionByKey`。用测试框架比较两个值相等。本处实参 `(h_result_keys, d_result_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L154)

<a id="site-8f5138feccfa73"></a> `TestSetIntersectionByKey`。用测试框架比较两个值相等。本处实参 `(h_result_vals, d_result_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L155)

<a id="site-82d1e6d103fe10"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L163)

<a id="site-ba9791fac75db4"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L165)

<a id="site-92a642b89ad440"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L167)

<a id="site-f03a4d44c9df09"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L169)

<a id="site-568c4d6dcfd552"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L171)

<a id="site-948a89306861b9"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L172)

<a id="site-0b040c66f3e5d8"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L174)

<a id="site-e11a099691c428"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L176)

<a id="site-4f25d7fd5ac9db"></a> `TestSetIntersectionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L177)

<a id="site-867c644a1b93da"></a> `TestSetIntersectionByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L205)

<a id="site-2457c8d1954bde"></a> `TestSetIntersectionByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L206)

<a id="site-63e90271f05e69"></a> `TestSetIntersectionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L213)

<a id="site-fb4e1b472c5553"></a> `TestSetIntersectionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L223)

<a id="site-b14057378b3838"></a> `TestSetIntersectionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L224)

<a id="site-8cbd5cd06b6418"></a> `TestSetIntersectionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L229)

<a id="site-01ccba6a9775d4"></a> `TestSetIntersectionByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L231)

<a id="site-8c2293dffb8b48"></a> `TestSetIntersectionByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L232)

<a id="site-a040c96d37553c"></a> `TestSetIntersectionByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L234)

<a id="site-aa5358758ba282"></a> `TestSetIntersectionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L236)

<a id="site-01bb9971833796"></a> `TestSetIntersectionByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L237)

<a id="site-943bb07b003930"></a> `TestSetIntersectionByKeyMultiset`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L265)

<a id="site-ff7ec8eab31078"></a> `TestSetIntersectionByKeyMultiset`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L266)

<a id="site-deb67aaa3d48b5"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L13)

<a id="site-443b20d0b64b7a"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L14)

<a id="site-0fdeaf2a863e8e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L27)

<a id="site-8c72e043062753"></a> `TestUninitializedFillDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L17)

<a id="site-822ea762a1e0dc"></a> `TestUninitializedFillDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L22)

<a id="site-4b1cc2f4f97ced"></a> `TestUninitializedFillDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L34)

<a id="site-ca617c2224b43d"></a> `TestUninitializedFillDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L36)

<a id="site-bf3be901dcf09d"></a> `TestUninitializedFillDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L36)

<a id="site-6295c0f4d52add"></a> `TestUninitializedFillDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L38)

<a id="site-f6ee635f586251"></a> `TestUninitializedFillNDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L51)

<a id="site-37acb0d85431cd"></a> `TestUninitializedFillNDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L56)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
