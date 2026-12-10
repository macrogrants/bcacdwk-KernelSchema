# PORTABLE · 库调用的实际操作数（26）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-ecaf446fc7681a"></a> `shuffle_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L83)

<a id="site-e2ffc97665732f"></a> `TestScatterSimple`。用测试框架比较两个值相等。本处实参 `(dst, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L22)

<a id="site-d86aaf36a48c05"></a> `TestScatterDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L34)

<a id="site-0d6aadcae29c59"></a> `TestScatterDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L39)

<a id="site-ade249f9124371"></a> `TestScatterDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L51)

<a id="site-7c1c4c767af2f4"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L53)

<a id="site-1440c44a679f5d"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L53)

<a id="site-266c121ebdd870"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L54)

<a id="site-fb68b499f869cb"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L54)

<a id="site-39b3ddc3fe8f9b"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L55)

<a id="site-6cc8c792c67b2e"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L55)

<a id="site-68a80a00aaf7f7"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L56)

<a id="site-cd5683deec4bad"></a> `TestScatterDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L56)

<a id="site-4f134cb64d8641"></a> `TestScatterDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L58)

<a id="site-7ddb6f8bb7dc6b"></a> `TestScatter`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L67)

<a id="site-1c9369e3901f90"></a> `TestScatter`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L68)

<a id="site-24307ce45c6bdd"></a> `TestScatter`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L70)

<a id="site-5d286407cb1309"></a> `TestScatter`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L77)

<a id="site-c00f6f4913fb15"></a> `TestScatter`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L79)

<a id="site-ff8ba2129b4f2b"></a> `TestScatter`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L80)

<a id="site-0ac458c409835b"></a> `TestScatter`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L85)

<a id="site-4127b8e37e6c39"></a> `TestScatterToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L94)

<a id="site-0994c1cf5e4951"></a> `TestScatterToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L95)

<a id="site-cf0aa7234e5ee2"></a> `TestScatterToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L97)

<a id="site-5592e450842837"></a> `TestScatterToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L104)

<a id="site-a4d87bc3270948"></a> `TestScatterToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L106)

<a id="site-c1cd2e7f4a635a"></a> `TestScatterToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L107)

<a id="site-5242ab24126b8d"></a> `TestScatterIfSimple`。用测试框架比较两个值相等。本处实参 `(dst, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L124)

<a id="site-3a12635edc2978"></a> `TestScatterIfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L136)

<a id="site-11fcfa0a92519d"></a> `TestScatterIfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L141)

<a id="site-57b0962db3b391"></a> `TestScatterIfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L153)

<a id="site-253fe29f0af64c"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L156)

<a id="site-9d607eb46e6d5e"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L156)

<a id="site-594f8b0199f39c"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L157)

<a id="site-28f14d161a3488"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L157)

<a id="site-e2d852b231c291"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L158)

<a id="site-5aca437ea717a4"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L158)

<a id="site-d3eefc06ae6ec4"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L159)

<a id="site-8d065cd7013bfd"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L159)

<a id="site-f844127754c415"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L160)

<a id="site-e20a4491be5ddd"></a> `TestScatterIfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L160)

<a id="site-57b58e103a66be"></a> `TestScatterIfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L162)

<a id="site-8824093b417004"></a> `TestScatterIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L181)

<a id="site-7f97d1ba2ee690"></a> `TestScatterIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L182)

<a id="site-313e0eb7d6e69a"></a> `TestScatterIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L184)

<a id="site-a550138a0102a2"></a> `TestScatterIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L191)

<a id="site-70f52362ad1045"></a> `TestScatterIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L193)

<a id="site-da17b37ee0424e"></a> `TestScatterIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L194)

<a id="site-3491f47ffab33d"></a> `TestScatterIf`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L201)

<a id="site-d9d848ccc4e35a"></a> `TestScatterIfToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L210)

<a id="site-271675c859321b"></a> `TestScatterIfToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L211)

<a id="site-ce1f87cf38ecbb"></a> `TestScatterIfToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L213)

<a id="site-44b047a3431fc1"></a> `TestScatterIfToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L220)

<a id="site-552bb077852996"></a> `TestScatterIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L227)

<a id="site-71148b51af9843"></a> `TestScatterIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L234)

<a id="site-c8b1a521cb99ef"></a> `TestScatterCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L254)

<a id="site-d6d08c8e8a3948"></a> `TestScatterCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L260)

<a id="site-965d19f96d3910"></a> `TestScatterCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L269)

<a id="site-15908a2fa427de"></a> `TestScatterIfCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L291)

<a id="site-6e7515cd4553c7"></a> `TestScatterIfCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L297)

<a id="site-5d24d584638150"></a> `TestScatterIfCountingIterator`。用测试框架比较两个值相等。本处实参 `(output, map)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scatter.cu#L308)

<a id="site-9323944c9d26bf"></a> `initialize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L15)

<a id="site-bb7d713fd7e22b"></a> `initialize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L19)

<a id="site-17bfec3ec81561"></a> `initialize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L27)

<a id="site-cafb0f896c10c7"></a> `initialize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L31)

<a id="site-582c96771b12a7"></a> `initialize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::pair<int, int>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L39)

<a id="site-a8e6e4656746df"></a> `initialize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<cuda::std::pair<int, int>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L43)

<a id="site-9a51a9f841073f"></a> `initialize`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L53)

<a id="site-12909cecda73f4"></a> `initialize`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L57)

<a id="site-ceb835f60d769b"></a> `print`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L66)

<a id="site-56c0c5ece873b0"></a> `print`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L75)

<a id="site-0fc27e4bb25224"></a> `print`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::pair<int, int>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L84)

<a id="site-d7056550c826e2"></a> `print`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L94)

<a id="site-e303ae88b3df0b"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L130)

<a id="site-ed93ea020e754e"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L139)

<a id="site-7be7861af21f75"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L148)

<a id="site-3a96bc1decd0e9"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L157)

<a id="site-5ef6002df576db"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::pair<int, int>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L166)

<a id="site-2d4499283aa824"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L175)

<a id="site-0f43ef53634882"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L176)

<a id="site-dcb76148256960"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L185)

<a id="site-ea848f697b0f72"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L186)

<a id="site-8d7aa1ec7539e7"></a> `OutputIterator transform`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L100)

<a id="site-be450f1642f149"></a> `OutputIterator transform`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L113)

<a id="site-8401737d5e9454"></a> `OutputIterator transform`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L113)

<a id="site-406c8b5626ca78"></a> `OutputIterator transform`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L124)

<a id="site-878a4e7242bf65"></a> `OutputIterator transform`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first1, first2, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L140)

<a id="site-c95777ba7a1820"></a> `OutputIterator transform`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last1, first2, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L141)

<a id="site-7047dade6ae9f3"></a> `ForwardIterator transform_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L153)

<a id="site-ded8a5e9e4f7d1"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L168)

<a id="site-28c5854c3a041d"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L169)

<a id="site-511737c3e7fd90"></a> `ForwardIterator transform_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L182)

<a id="site-82bad3d2064802"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, stencil, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L198)

<a id="site-f2a511bdae704b"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last, stencil, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L199)

<a id="site-60955216e0403c"></a> `ForwardIterator transform_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L213)

<a id="site-ed91b747af94ff"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first1, first2, stencil, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L230)

<a id="site-39b035d94ec55a"></a> `ForwardIterator transform_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last1, first2, stencil, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L231)

<a id="site-faa91574828f18"></a> `OutputIterator transform_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L239)

<a id="site-833ed5c11431b4"></a> `OutputIterator transform_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L261)

<a id="site-fb6d09d6c7a87a"></a> `ForwardIterator transform_if_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L288)

<a id="site-b4cb410e05083d"></a> `ForwardIterator transform_if_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L316)

<a id="site-3ce6bb16d5747d"></a> `ForwardIterator transform_if_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L351)

<a id="site-d834932aeca101"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/utility/driver_api.c2h.cu#L24)

<a id="site-35f1385a2752b5"></a> 回收已创建的流句柄。本处实参 `(stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/utility/driver_api.c2h.cu#L47)

<a id="site-8007fdec65a4a5"></a> 创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/utility/driver_api.c2h.cu#L72)

<a id="site-54a2f59ec25ad4"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_flag_test_and_set(t) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/atomic_flag_wait.pass.cpp#L34)

<a id="site-be8d1b66b2e4a6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_flag_test_and_set(vt) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/atomic_flag_wait.pass.cpp#L54)

<a id="site-8efe1136b42645"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY() , 0 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L222)

<a id="site-a037075b06dce2"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0 ) , 1 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L241)

<a id="site-529cf27267c4ba"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1 ) , 2 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L248)

<a id="site-af6f5aa81b1d2e"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2 ) , 3 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L255)

<a id="site-7bfa9d4557f792"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3 ) , 4 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L261)

<a id="site-9ccfc72d68e717"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4 ) , 5 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L268)

<a id="site-8ae340d23ae866"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5 ) , 6 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L275)

<a id="site-50ba4be06df882"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6 ) , 7 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L282)

<a id="site-c2f65c01c32226"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6,7 ) , 8 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L289)

<a id="site-01338cfe43ad53"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8 ) , 9 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L296)

<a id="site-123d9daee451e8"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9 ) , 10 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L303)

<a id="site-a342d5c7030b6c"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10 ) , 11 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L310)

<a id="site-583af9c8ad8f48"></a> `test_pp_arity`。用测试框架比较两个值相等。本处实参 `( THRUST_PP_ARITY( 0,1,2,3,4,5,6,7,8,9,10,11 ) , 12 )`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/preprocessor.cu#L317)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
