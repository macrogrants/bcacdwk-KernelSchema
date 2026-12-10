# PORTABLE · 库调用的实际操作数（42）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-9af25e4fb7eb33"></a> `TestVectorContainingLargeType`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L723)

<a id="site-ae0eedcfa69ddb"></a> `TestVectorContainingLargeType`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(dv3, hv3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L725)

<a id="site-de002aab51139d"></a> `TestVectorContainingLargeType`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(dv3, hv3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L733)

<a id="site-fac2777d14b9ec"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(3, v.rend() - v.rbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L742)

<a id="site-84a930b153d8bf"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(3, static_cast<const Vector&>(v).rend() - static_cast<const Vector&>(v).rbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L743)

<a id="site-f37c824fb522cd"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(3, v.crend() - v.crbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L744)

<a id="site-5094e0aa3e8ad7"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(2, *v.rbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L746)

<a id="site-57a457b1bb4cf4"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(2, *static_cast<const Vector&>(v).rbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L747)

<a id="site-7431fdadcd49ad"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(2, *v.crbegin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L748)

<a id="site-2468c386a246c9"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(1, *(v.rbegin() + 1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L750)

<a id="site-9520b24c384d95"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(0, *(v.rbegin() + 2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L751)

<a id="site-ea581ea3c751ae"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(0, *(v.rend() - 1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L753)

<a id="site-e4d4267bbbd6dd"></a> `TestVectorReversed`。用测试框架比较两个值相等。本处实参 `(1, *(v.rend() - 2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L754)

<a id="site-bda343c44a4f89"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(true, v1.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L772)

<a id="site-1a027592bd9476"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(v2, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L776)

<a id="site-f8e83a6a6b8c46"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(size1, size2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L777)

<a id="site-feac94e6a32fad"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(ptr1, ptr2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L780)

<a id="site-48275035018243"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(true, v3.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L793)

<a id="site-f2ce088ab901c7"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(v2, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L797)

<a id="site-855b2f6153ff4d"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(size3, size4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L798)

<a id="site-56af9293ad5baf"></a> `TestVectorMove`。用测试框架比较两个值相等。本处实参 `(ptr3, ptr4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L801)

<a id="site-d1c64e833b0110"></a> `TestVectorDefaultInitCtor`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L814)

<a id="site-dc98a980d5df89"></a> `TestVectorDefaultInitCtor`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L815)

<a id="site-bf5e6d9c090a43"></a> `TestVectorDefaultInitCtor`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<IntWithInit>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L820)

<a id="site-4d728ac53e3dee"></a> `TestVectorDefaultInitCtor`。用测试框架比较两个值相等。本处实参 `(e.value, 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L823)

<a id="site-56e57c5c7ef5ee"></a> `TestVectorDefaultInitCtor`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<IntWithInit>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L826)

<a id="site-7271f06abd5cce"></a> `TestVectorDefaultInitCtor`。用测试框架比较两个值相等。本处实参 `(static_cast<IntWithInit>(e).value, 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L829)

<a id="site-6e07490548a12d"></a> `TestVectorNoInitCtor`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L839)

<a id="site-a3fa2755fbd040"></a> `TestVectorNoInitCtor`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L840)

<a id="site-84364530a3f0c6"></a> `TestVectorDefaultInitResize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L853)

<a id="site-feef1c1c3bb409"></a> `TestVectorDefaultInitResize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L857)

<a id="site-114a42e5529ffc"></a> `TestVectorDefaultInitResize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<IntWithInit>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L863)

<a id="site-489e1c32087205"></a> `TestVectorDefaultInitResize`。用测试框架比较两个值相等。本处实参 `(e.value, 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L867)

<a id="site-1b6addeb696202"></a> `TestVectorDefaultInitResize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<IntWithInit>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L871)

<a id="site-ce1c6fa5a2528b"></a> `TestVectorDefaultInitResize`。用测试框架比较两个值相等。本处实参 `(static_cast<IntWithInit>(e).value, 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L875)

<a id="site-37e13617a61703"></a> `TestVectorNoInitResize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L885)

<a id="site-fbf05afa8e32ce"></a> `TestVectorNoInitResize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L889)

<a id="site-e0a902c3139774"></a> `unique_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L30)

<a id="site-3d1af1d66fc7a2"></a> `unique_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L41)

<a id="site-9ddbda48ec4e66"></a> `unique_by_key_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L64)

<a id="site-6e94e945b4b196"></a> `unique_by_key_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L83)

<a id="site-54dc89b4c544ec"></a> `unique_by_key_copy`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(keys_first, values_first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L100)

<a id="site-461f85326c49b4"></a> `unique_by_key_copy`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(keys_first, values_first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L101)

<a id="site-8a7bf1ea5243a5"></a> `unique_by_key_copy`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(keys_output, values_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L103)

<a id="site-4a5f064cf7e3fc"></a> `unique_by_key_copy`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(keys_output, values_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L106)

<a id="site-241d1453cf9339"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L70)

<a id="site-b84c1434290851"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L15)

<a id="site-8c7e114400042c"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/reduce/basic.cu#L27)

<a id="site-5a0da343a42941"></a> `Conv2dFprop`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1052)

<a id="site-60753c46c3855a"></a> `Conv3dFprop`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1123)

<a id="site-d60eb30dd9011d"></a> `Conv2dDgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1194)

<a id="site-f59f7add805124"></a> `Conv3dDgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1265)

<a id="site-46416533bb8719"></a> `Conv2dWgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1336)

<a id="site-881cdf5d37da64"></a> `Conv3dWgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/device/convolution.h#L1407)











<a id="site-ff8927b2a8d402"></a> `TestSetUnionByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L31)

<a id="site-11359468a19d7f"></a> `TestSetUnionByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L37)

<a id="site-231c00df8fe2ec"></a> `TestSetUnionByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L64)

<a id="site-44eb9b0472504a"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L67)

<a id="site-e9f1dfdcd30cb1"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L67)

<a id="site-480b1a39ca5b6c"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L68)

<a id="site-a9ee70f876c485"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L68)

<a id="site-6e6ef6f8b142b4"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L69)

<a id="site-e7fb3e8048b962"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L69)

<a id="site-89c7c7111cc659"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L70)

<a id="site-55069e41db0810"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L70)

<a id="site-0a1223e09782b8"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L71)

<a id="site-dda5a35a3a5224"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L71)

<a id="site-d461a2fe8dc4a2"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L72)

<a id="site-d0fbb8f1513b0f"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L72)

<a id="site-bc955a7d0dcfb3"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L73)

<a id="site-0e9a6266386382"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L73)

<a id="site-e82c9a38f98099"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L74)

<a id="site-204aa0010b4e27"></a> `TestSetUnionByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L74)

<a id="site-f255b7ca25d347"></a> `TestSetUnionByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L76)

<a id="site-5325c7a313f27f"></a> `TestSetUnionByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), end.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L101)

<a id="site-3dac6208857de3"></a> `TestSetUnionByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), end.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L102)

<a id="site-9594eec8c1fcd3"></a> `TestSetUnionByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L103)

<a id="site-5ff0c668535438"></a> `TestSetUnionByKeySimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L104)

<a id="site-96202b9b74eae3"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L111)

<a id="site-aad9bab51e78d6"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L112)

<a id="site-8e764ce60c45ee"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L121)

<a id="site-a5316f1837576c"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L122)

<a id="site-af0e6604df6597"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L124)

<a id="site-3dd573fc5f6349"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L125)

<a id="site-dc47316a452a41"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L130)

<a id="site-b367f9e71b628b"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L131)

<a id="site-c04b06e20aee32"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L133)

<a id="site-75a4b8d9c748ed"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L134)

<a id="site-f019d56437f900"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L138)

<a id="site-45c5fe3c43f9ff"></a> `TestSetUnionByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L139)

<a id="site-79883392b11790"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L141)

<a id="site-dd4c5637946f44"></a> `TestSetUnionByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L142)

<a id="site-5d2762a21d55bc"></a> `TestSetUnionByKey`。用测试框架比较两个值相等。本处实参 `(h_result_keys, d_result_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L172)

<a id="site-48252a114a5413"></a> `TestSetUnionByKey`。用测试框架比较两个值相等。本处实参 `(h_result_vals, d_result_vals)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L173)

<a id="site-106080643114be"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L181)

<a id="site-dd4298289fb75b"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L183)

<a id="site-d0a118a4feaaef"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L185)

<a id="site-cf5f50ffe9b20f"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L187)

<a id="site-8001035e0dc344"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L188)

<a id="site-708ecde11f796e"></a> `TestSetUnionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L190)

<a id="site-49dc2288996e3f"></a> `TestSetUnionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L191)

<a id="site-c8abc5b7400d3e"></a> `TestSetUnionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L193)

<a id="site-1cda40b77ad52c"></a> `TestSetUnionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L194)

<a id="site-73f297ae38b949"></a> `TestSetUnionByKeyEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L198)

<a id="site-12773c25cf5922"></a> `TestSetUnionByKeyEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L199)

<a id="site-c7b7ef59be047f"></a> `TestSetUnionByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L229)

<a id="site-715bd7f455e6ea"></a> `TestSetUnionByKeyEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L230)

<a id="site-e1b3fdb1d90ca6"></a> `TestSetUnionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L237)

<a id="site-be50ae4d57f61f"></a> `TestSetUnionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L247)

<a id="site-f90762034d7053"></a> `TestSetUnionByKeyMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L248)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
