# PORTABLE · 库调用的实际操作数（37）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-15c02f51113d1a"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!done)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/scope_guard.cuh#L140)

<a id="site-0d311d74d40299"></a> `equal`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/equal.inl#L26)

<a id="site-5af5c584b58a52"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(atom.load() == test_v)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L39)

<a id="site-2d98ed68fca410"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(atom.load() == test_v)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L50)

<a id="site-f165e562a5a44a"></a> `host_accessor_runtime_fail`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&device_ptr, 4) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/host_accessor/host_accessor.1.runfail.cpp#L18)

<a id="site-f0fa70316045de"></a> `host_accessor_runtime_fail`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&device_ptr, 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/host_accessor/host_accessor.1.runfail.cpp#L18)

<a id="site-55e85d3a27bdb6"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_accessor_runtime_fail())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/host_accessor/host_accessor.1.runfail.cpp#L27)

<a id="site-f76ef883066092"></a> `uninitialized_copy_with_allocator`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<FromSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L71)

<a id="site-3570b8de488b8f"></a> `uninitialized_copy_with_allocator`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ToSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L72)

<a id="site-4a5e186cb91c55"></a> `uninitialized_copy_with_allocator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L83)

<a id="site-eae90a16818d0b"></a> `uninitialized_copy_with_allocator_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<FromSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L116)

<a id="site-441df2f567cd40"></a> `uninitialized_copy_with_allocator_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ToSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L117)

<a id="site-4665513b48bb16"></a> `uninitialized_copy_with_allocator_n`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L128)

<a id="site-7514151901b3ae"></a> `copy_construct_range`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L152)

<a id="site-10b6fc4fde724e"></a> `copy_construct_range_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L167)

<a id="site-f468ba45644a2e"></a> `TestSetDifferenceByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L31)

<a id="site-0cb82c0a8c8b8e"></a> `TestSetDifferenceByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L37)

<a id="site-07a5c94bfa8ebb"></a> `TestSetDifferenceByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L64)

<a id="site-608306e5c53aae"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L67)

<a id="site-dd828887b1da27"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L67)

<a id="site-88e16ea951e1a8"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L68)

<a id="site-c065f5d3f1b9e1"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L68)

<a id="site-8eac71be93bdad"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L69)

<a id="site-d5e5ddac600b49"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L69)

<a id="site-5760acfdffc945"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L70)

<a id="site-5db45bf7ee8211"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L70)

<a id="site-bab34f4d7839aa"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L71)

<a id="site-8a20dcf7b66599"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L71)

<a id="site-724678a441c163"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L72)

<a id="site-93641682ed8f1f"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L72)

<a id="site-1d9e14943690e5"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L73)

<a id="site-98c7c979152d01"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L73)

<a id="site-c56dd874160d05"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L74)

<a id="site-d77478b8342f80"></a> `TestSetDifferenceByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L74)

<a id="site-3c4fa0bdd2cdcf"></a> `TestSetDifferenceByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L76)

<a id="site-3aa6c1ae0c8a08"></a> `TestSetDifferenceByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), end.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L106)

<a id="site-c1f8ee7ec5b923"></a> `TestSetDifferenceByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), end.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L107)

<a id="site-b62e85eaa0545c"></a> `TestSetDifferenceByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L108)

<a id="site-6f43edd77d3915"></a> `TestSetDifferenceByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L109)

<a id="site-9f41910126857f"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L116)

<a id="site-70013b80f81844"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L117)

<a id="site-6dc234bb5b98d2"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L126)

<a id="site-5e983005ec7798"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L127)

<a id="site-2f878a23310c76"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L129)

<a id="site-60dc4edc25aed9"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L130)

<a id="site-343b08af04ac00"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L135)

<a id="site-c50e57d4a0d7d4"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L136)

<a id="site-bf3cb973c539c0"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L138)

<a id="site-d648a37be629df"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L139)

<a id="site-296bbfdf615b13"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L141)

<a id="site-15467335dfc68e"></a> `TestSetDifferenceByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L142)

<a id="site-5ec4757ae264d7"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L144)

<a id="site-0690df9394c2b1"></a> `TestSetDifferenceByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L145)

<a id="site-bcb1dae94a5c56"></a> `TestSetDifferenceByKey`。用测试框架比较两个值相等。本处实参 `(h_result_keys, d_result_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L175)

<a id="site-3bc69e3fdd6a7b"></a> `TestSetDifferenceByKey`。用测试框架比较两个值相等。本处实参 `(h_result_vals, d_result_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L176)

<a id="site-123a5732780b85"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L184)

<a id="site-afdfbf005f94f6"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L186)

<a id="site-3430bdafac2eef"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L188)

<a id="site-416ffbf9b9cf9f"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L190)

<a id="site-d63f8dced2f530"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L191)

<a id="site-595c68c1cbc42c"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L193)

<a id="site-53505d0abc9bef"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L194)

<a id="site-315bccf0084a3d"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L196)

<a id="site-0aff32d4569382"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L197)

<a id="site-562ad761c1b0f4"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L199)

<a id="site-fb3add69f1b5be"></a> `TestSetDifferenceByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L200)

<a id="site-239d38c7d5c329"></a> `TestSetDifferenceByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L230)

<a id="site-b0d1e2b4f55f5b"></a> `TestSetDifferenceByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L231)

<a id="site-c8c1ddb853068d"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L238)

<a id="site-5a9e9b03ecc4fa"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L248)

<a id="site-34902d200829ec"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L249)

<a id="site-12abda4c096f98"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L254)

<a id="site-f9b6e88a2a87c6"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L255)

<a id="site-61f629f592e9b0"></a> `TestSetDifferenceByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L257)

<a id="site-33f24da18b493c"></a> `TestSetDifferenceByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L258)

<a id="site-4ff49074d25ed8"></a> `TestSetDifferenceByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L260)

<a id="site-ff8fd786a13eca"></a> `TestSetDifferenceByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L261)

<a id="site-63b8706e5293e5"></a> `TestSetDifferenceByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L263)

<a id="site-a7445b6c0ee5e1"></a> `TestSetDifferenceByKeyMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L264)

<a id="site-ba7aa9a2215183"></a> `TestSetDifferenceByKeyMultiset`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L294)

<a id="site-4a0117d4c1a011"></a> `TestSetDifferenceByKeyMultiset`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L295)

<a id="site-85116b24ce23d1"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*i == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L26)

<a id="site-b2a8ae7aaefb59"></a> 创建 CUDA 流供后续提交。本处实参 `(&handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L33)

<a id="site-a98e98238043a8"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*i == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L40)

<a id="site-5b5b289276a8d1"></a> 回收已创建的流句柄。本处实参 `(handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L43)

<a id="site-676c1eb246c48e"></a> `add_dependency_test`。由 CUDAX 测试驱动核对该谓词。本处实参 `(waiter != waitee)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L49)

<a id="site-b5042f0ee3735d"></a> `add_dependency_test`。由 CUDAX 测试驱动核对该谓词。本处实参 `(atomic_i.load() != 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L59)

<a id="site-dc594001ca96e7"></a> `add_dependency_test`。由 CUDAX 测试驱动核对该谓词。本处实参 `(!waiter.is_done())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L60)

<a id="site-b83bbae91034b3"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream_default_prio.priority() == cudax::stream::default_priority)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L109)

<a id="site-b0c287169f99ff"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream.priority() == priority)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L113)

<a id="site-0b9d60c9dcdc56"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(dev0_stream.device() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L119)

<a id="site-8f2e3a02796429"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L123)

<a id="site-0dd0a2beeb91b4"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream_cudart.device() == *std::prev(cuda::devices.end()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L125)

<a id="site-ddc9cab715ecb6"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream_ref_cudart.device() == *std::prev(cuda::devices.end()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L127)

<a id="site-821aecc3274f21"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ldev.kind() == cudax::logical_device::kinds::device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L134)

<a id="site-333a33b239bcdd"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(side_stream.device() == dev0_stream.device())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L136)

<a id="site-64ac5fab5ff55a"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(id1 != id2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L154)

<a id="site-8da016f3b73114"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream1.id() == id1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L157)

<a id="site-b75dc06976a29f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream2.id() == id2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L158)

<a id="site-419555e2545171"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ref1.id() != ref2.id())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L167)

<a id="site-3ee45d248862f8"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ref2.id() == id1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stream/stream_smoke.cu#L168)

<a id="site-2bea632d9f490e"></a> `do_stuff_with_vector`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(v1.back() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L15)

<a id="site-db0e1e7e368923"></a> `do_stuff_with_vector`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(v1.size() == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L24)

<a id="site-ca0f75b29085b9"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int, Alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L36)

<a id="site-440e7a2fe6b362"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int, Alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L45)

<a id="site-6454428ad478eb"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<void>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L51)

<a id="site-c559e471060dd7"></a> `main`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<void>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L53)

<a id="site-03bd930b4e812f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int, Alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L56)

<a id="site-6392135294bb67"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int, Alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L65)

<a id="site-8a68c9ea3ed04c"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int, Alloc>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mr_basic.cu#L75)

<a id="site-11418b10ac04d1"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(d_var(0) == (N * (N - 1)) / 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/successive_reductions_pfor.cu#L39)

<a id="site-e1dc84c0a86d19"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L16)

<a id="site-df531b1d7fb1de"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L18)

<a id="site-5522aed5509861"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L34)

<a id="site-3ba8385794cc4d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L90)

<a id="site-82faf6e03fcb1d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_buffer_src_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L92)

<a id="site-b949237dc222c3"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L95)

<a id="site-9dfca809174da6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_buffer_dst_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L97)

<a id="site-1ee9ccf37ab5ab"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L134)

<a id="site-35bcbd16a2a05e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L135)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
