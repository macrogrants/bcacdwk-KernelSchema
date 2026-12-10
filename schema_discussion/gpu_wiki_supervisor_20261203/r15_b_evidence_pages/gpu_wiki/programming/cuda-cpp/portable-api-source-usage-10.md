# PORTABLE · 库调用的实际操作数（10）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-7a5bb59773f7c7"></a> `TestUninitializedFillNDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L69)

<a id="site-dfdc8119574a06"></a> `TestUninitializedFillNDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L74)

<a id="site-44bdb22c48094b"></a> `TestUninitializedFillPOD`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L90)

<a id="site-5388d43877c60f"></a> `TestUninitializedFillPOD`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L97)

<a id="site-ba34c977468060"></a> `TestUninitializedFillPOD`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L104)

<a id="site-eb2511de83739d"></a> `TestUninitializedFillPOD`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L111)

<a id="site-061559b2526107"></a> `operator()`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L145)

<a id="site-a7605503fc9757"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L148)

<a id="site-3866be8bcdc120"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L149)

<a id="site-59617ccf376cc8"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L152)

<a id="site-59db7b65581e9c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, exemplar.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L153)

<a id="site-5616e3a374bf37"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L159)

<a id="site-45c9cdebf67c15"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L160)

<a id="site-d78cecb0698dbb"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L163)

<a id="site-9c6729e3baafcf"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L164)

<a id="site-4e90af78750552"></a> `TestUninitializedFillNPOD`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.begin() + 4, iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L183)

<a id="site-09336ef85063f1"></a> `TestUninitializedFillNPOD`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.begin() + 3, iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L190)

<a id="site-b81b0302a4c4c2"></a> `TestUninitializedFillNPOD`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L197)

<a id="site-cd7cbedf9e0209"></a> `TestUninitializedFillNPOD`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L204)

<a id="site-4afad5a578fc41"></a> `operator()`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L213)

<a id="site-a688e9e3f0ee95"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L216)

<a id="site-5e8276d22854e3"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L217)

<a id="site-5e7058d3171dde"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, exemplar.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L220)

<a id="site-57bca86c47db11"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, exemplar.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L221)

<a id="site-90f213d4b298a8"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L227)

<a id="site-772d5fea35d97e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L228)

<a id="site-fea23fd61034d0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(true, x.copy_constructed_on_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L231)

<a id="site-6fe70756b0e33a"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(false, x.copy_constructed_on_host)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L232)

<a id="site-fed53268725832"></a> `TestSequenceDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L15)

<a id="site-399e2e55234a35"></a> `TestSequenceDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L20)

<a id="site-65514faf3da2ae"></a> `TestSequenceDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L32)

<a id="site-8e01b6e067c2ed"></a> `TestSequenceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L34)

<a id="site-573d125996a3a0"></a> `TestSequenceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L34)

<a id="site-1fdeee145623b8"></a> `TestSequenceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L34)

<a id="site-9ffdbde54f443d"></a> `TestSequenceDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L36)

<a id="site-77afccf80e3afa"></a> `TestSequenceSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L49)

<a id="site-35f5d44a56e88e"></a> `TestSequenceSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L54)

<a id="site-7cbf574521c028"></a> `TestSequenceSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L59)

<a id="site-d9cdc28643520e"></a> `TestSequence`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L66)

<a id="site-d35703d132e7b6"></a> `TestSequence`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L67)

<a id="site-972f744fc793db"></a> `TestSequence`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L72)

<a id="site-1f418d2132a76f"></a> `TestSequence`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L77)

<a id="site-08baad256d5a2f"></a> `TestSequence`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L82)

<a id="site-a2e9642d4f2471"></a> `TestSequence`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L87)

<a id="site-bcdbb879ab472b"></a> `TestSequenceToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L94)

<a id="site-691dd0171f11d0"></a> `TestSequenceToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L95)

<a id="site-a2d228d64986d1"></a> `TestSequenceComplex`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<thrust::complex<double>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L108)

<a id="site-476b242011951f"></a> `TestSequenceNoSizeTConversion`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<Vector>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L148)

<a id="site-47e99e8b9708e4"></a> `TestSequenceNoSizeTConversion`。用测试框架比较两个值相等。本处实参 `(static_cast<std::size_t>(v.x), i)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L154)

<a id="site-6ffb775d8996e4"></a> `TestSequenceNoSizeTConversion`。用测试框架比较两个值相等。本处实参 `(static_cast<std::size_t>(v.y), 2 * i)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L155)

<a id="site-7186d45b0e817f"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_real.real() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L30)

<a id="site-73e1bd3164f024"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_real.imag() == static_cast<T>(0.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L31)

<a id="site-db45bc3d3c71f6"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_imag.real() == static_cast<T>(0.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L32)

<a id="site-0e980333e6813b"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_imag.imag() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L33)

<a id="site-4a308b01bb7f40"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_real_imag.real() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L34)

<a id="site-eb1b75d10e946c"></a> `test_assignment`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_real_imag.imag() == static_cast<T>(112.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.assign.pass.cpp#L35)

<a id="site-722616c5c9b47c"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L43)

<a id="site-a8255f6fbd6971"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L44)

<a id="site-707916807779aa"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L51)

<a id="site-37fb1aa213b242"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file1.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L69)

<a id="site-328594665ad418"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file1.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L70)

<a id="site-5f839327e3c6d9"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file2.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L71)

<a id="site-9b03a07b41498e"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file1.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L89)

<a id="site-fec6d913096c7a"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file1.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L95)

<a id="site-78a920565c0d40"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file1.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L96)

<a id="site-cd392095d23430"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file2.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L97)

<a id="site-052fc22762dd43"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(!file.is_open())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L113)

<a id="site-e819bdbf078882"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.is_open())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L118)

<a id="site-b2191e8dc60b8b"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.open_mode() == cudax::cufile_open_mode{})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L128)

<a id="site-39bd60effe4280"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.open_mode() == cudax::cufile_open_mode::out)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L133)

<a id="site-aaaab3f1250920"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(!file.is_open())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L148)

<a id="site-884a2bca4687c7"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L151)

<a id="site-d5b43ff493d7a7"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.is_open())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L154)

<a id="site-0489ac9182a62b"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L167)

<a id="site-15ad53c65ccbf7"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L168)

<a id="site-3ead03eca4d1be"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L171)

<a id="site-9612b510b203c2"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L176)

<a id="site-67a1ad8252a84f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L177)

<a id="site-0c2b58b62228f6"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L180)

<a id="site-3c3572158218b6"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L181)

<a id="site-e5b4f13d85a273"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.release() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L194)

<a id="site-291b33d0ce8790"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L197)

<a id="site-828f5ce31d4f9b"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L201)

<a id="site-7c463fb98d6977"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L202)

<a id="site-5a20f00bacafac"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(close(fd) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L204)

<a id="site-0ae7f591d5ca64"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(fd != -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L217)

<a id="site-617f4e1f1bd86e"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L220)

<a id="site-2cc77e923693a6"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file.native_handle() == fd)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile.cu#L221)

<a id="site-1fdb2fe0dc63ff"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_strong_explicit( &a, &t, T(2), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L45)

<a id="site-1899c08e782ca1"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_strong_explicit( &a, &t, T(3), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L50)

<a id="site-c0cabe5a29a20a"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_strong_explicit( &a, &t, T(2), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L62)

<a id="site-22cc853dc51c35"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_compare_exchange_strong_explicit( &a, &t, T(3), cuda::std::memory_order_seq_cst, cuda::std::memory_order_seq_cst) == false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_compare_exchange_strong_explicit.pass.cpp#L67)

<a id="site-4288b2f5d49284"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_range.cu#L30)

<a id="site-8bcf7af5988800"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L88)

<a id="site-0c4c89594cab32"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L211)

<a id="site-f307025882ba06"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L212)

<a id="site-d813b372cc65b2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L254)

<a id="site-af895ca3b65ccb"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L255)

<a id="site-9df7daa7f280da"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_keys.cu#L258)

<a id="site-e45cabe764b7ea"></a> `test_hash_enabled`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(h(key) == h(key))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/poisoned_hash_helper.h#L193)

<a id="site-5e0914fd23f425"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(vec.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L55)

<a id="site-ebf8ca458e9bc6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L64)

<a id="site-e71735617e734d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(vec.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L79)

<a id="site-3f71a8aa18a972"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L102)

<a id="site-456928b3c25443"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L140)

<a id="site-b8e8a831a80314"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(count.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L170)

<a id="site-f8c87119c4109f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L179)

<a id="site-d67ec0c7e644b2"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(count.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L195)

<a id="site-2758218274ec81"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(count.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L210)

<a id="site-f9fa7313dbf268"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L219)

<a id="site-95156e738cea2f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(count.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_api.cu#L235)

<a id="site-a63cc234fe0dd5"></a> `AND`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(x.shape().size() == y.shape().size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/logical_gates_composition.cu#L23)

<a id="site-dc18fd539d4aad"></a> `malloc`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(malloc(thrust::detail::derived_cast(thrust::detail::strip_const(exec)), n))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/malloc_and_free.h#L46)

<a id="site-84b1513969db0d"></a> `template <typename T, typename DerivedPolicy> _CCCL_HOST_DEVICE pointer<T, DerivedPolicy> malloc`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(malloc<T>(thrust::detail::derived_cast(thrust::detail::strip_const(exec)), n))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/malloc_and_free.h#L59)

<a id="site-203af4bde436d4"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L331)

<a id="site-b2485199ed7853"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L345)

<a id="site-3ddd682506136f"></a> `EventHandle`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/event.hpp#L35)

<a id="site-6f01581c1d21e8"></a> `current_stream_wait`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/csrc/event.hpp#L46)

<a id="site-3fac68e06ced48"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(arr[i] == i)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/associate_access_property.pass.cpp#L23)

<a id="site-b276671e4176b4"></a> `test_shared`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(arr[i] == i)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/associate_access_property.pass.cpp#L38)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
