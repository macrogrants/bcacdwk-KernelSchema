# PORTABLE · 库调用的实际操作数（44）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-d286fde0eea274"></a> `TestSetIntersection`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L91)

<a id="site-d6e54e1622583e"></a> `TestSetIntersection`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L92)

<a id="site-76fec935d45fbe"></a> `TestSetIntersection`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L103)

<a id="site-be19ec890c772e"></a> `TestSetIntersectionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L111)

<a id="site-af850952256e87"></a> `TestSetIntersectionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L112)

<a id="site-23cfe2b4ecf2dc"></a> `TestSetIntersectionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L113)

<a id="site-453213ee485e35"></a> `TestSetIntersectionToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L118)

<a id="site-6196016a31f28a"></a> `TestSetIntersectionToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L119)

<a id="site-d28c2d17419799"></a> `TestSetIntersectionToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L124)

<a id="site-944b1d8e5c77f2"></a> `TestSetIntersectionToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L129)

<a id="site-31bff5bcb42ab1"></a> `TestSetIntersectionToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L131)

<a id="site-e2f769a6e706ec"></a> `TestSetIntersectionToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L135)

<a id="site-09149bc5a60973"></a> `TestSetIntersectionToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L136)

<a id="site-e4b2021ea271e8"></a> `TestSetIntersectionEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L143)

<a id="site-2e4cb816df4169"></a> `TestSetIntersectionEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L144)

<a id="site-736eb255496a2d"></a> `TestSetIntersectionEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L146)

<a id="site-ffe92072fb16a9"></a> `TestSetIntersectionEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L148)

<a id="site-4309a5091398ae"></a> `TestSetIntersectionEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L149)

<a id="site-d5ce666103dbcf"></a> `TestSetIntersectionEquivalentRanges`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L151)

<a id="site-d4ea8cc56b2ba3"></a> `TestSetIntersectionEquivalentRanges`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L152)

<a id="site-c0b2248a691314"></a> `TestSetIntersectionEquivalentRanges`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L164)

<a id="site-55aea307ce4e7f"></a> `TestSetIntersectionMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L171)

<a id="site-3c63185a0a9325"></a> `TestSetIntersectionMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L181)

<a id="site-c337ddc5518618"></a> `TestSetIntersectionMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L182)

<a id="site-6e7d65e84d39bc"></a> `TestSetIntersectionMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L187)

<a id="site-480b924bd2f7c0"></a> `TestSetIntersectionMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L188)

<a id="site-aa0cd55ff907d4"></a> `TestSetIntersectionMultiset`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L190)

<a id="site-1ff9b838c90842"></a> `TestSetIntersectionMultiset`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L191)

<a id="site-69d374df5b90a3"></a> `TestSetIntersectionMultiset`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L203)

<a id="site-13360752379570"></a> `TestSetDifferenceWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin2, end1), 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L216)

<a id="site-f7c985b1f14a1f"></a> `TestSetDifferenceWithBigIndexesHelper`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<long long>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L218)

<a id="site-42ad0b183432f0"></a> `TestSetDifferenceWithBigIndexesHelper`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<long long>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L222)

<a id="site-b2d55b26fc0f48"></a> `TestSetDifferenceWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(result, expected)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L225)

<a id="site-2607d2be73245f"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L33)

<a id="site-b55ffda315fdae"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L47)

<a id="site-b92ab184c56aba"></a> `TestExclusiveScanByKeySimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(iter, output.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L22)

<a id="site-9ef094f245bb4a"></a> `TestExclusiveScanByKeySimple`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L25)

<a id="site-823e0499ea288f"></a> `TestExclusiveScanByKeySimple`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L30)

<a id="site-f9f42ffc1f4a5f"></a> `TestExclusiveScanByKeySimple`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L42)

<a id="site-45951d9473611e"></a> `TestExclusiveScanByKeySimple`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L48)

<a id="site-7002ab4ff17c35"></a> `TestExclusiveScanByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L62)

<a id="site-0e676e62c515c8"></a> `TestExclusiveScanByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L67)

<a id="site-154713fb02bf40"></a> `TestExclusiveScanByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L80)

<a id="site-8e24334615b00a"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L83)

<a id="site-91acb9872de14c"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L83)

<a id="site-bb9f0f590c88f2"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L84)

<a id="site-a6fd76e2c959eb"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L84)

<a id="site-6dc0844fdf98f3"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L85)

<a id="site-084be0f354dd19"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L85)

<a id="site-08a1b73c973673"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L86)

<a id="site-14c3c0c09c983a"></a> `TestExclusiveScanByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L86)

<a id="site-afa4a3187699f5"></a> `TestExclusiveScanByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L88)

<a id="site-ea97c321a7b143"></a> `TestScanByKeyHeadFlags`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L114)

<a id="site-f004645b2bde9f"></a> `TestScanByKeyReusedKeys`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L128)

<a id="site-331909eafd5439"></a> `TestExclusiveScanByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L135)

<a id="site-5a299387372425"></a> `TestExclusiveScanByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L145)

<a id="site-5973ad6adfd225"></a> `TestExclusiveScanByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L147)

<a id="site-6e8b9c04581506"></a> `TestExclusiveScanByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L152)

<a id="site-de02a40d624550"></a> `TestExclusiveScanByKey`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L154)

<a id="site-fb6b77d7c77e61"></a> `TestExclusiveScanByKey`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L155)

<a id="site-5bff8e86cfaf60"></a> `TestExclusiveScanByKey`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L160)

<a id="site-f20a2ce2757005"></a> `TestExclusiveScanByKey`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L165)

<a id="site-b085f133dade69"></a> `TestExclusiveScanByKeyInPlace`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L172)

<a id="site-c97b06a40a11ec"></a> `TestExclusiveScanByKeyInPlace`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L182)

<a id="site-6d9ceb04c812b2"></a> `TestExclusiveScanByKeyInPlace`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L184)

<a id="site-cec3f677ffe17f"></a> `TestExclusiveScanByKeyInPlace`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L189)

<a id="site-01a4dd90f6691a"></a> `TestExclusiveScanByKeyInPlace`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L192)

<a id="site-fd59dc2ea7db0f"></a> `TestExclusiveScanByKeyInPlace`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L193)

<a id="site-1c1be130991067"></a> `TestExclusiveScanByKeyInPlace`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L196)

<a id="site-3f1ad37e812d37"></a> `TestExclusiveScanByKeyInPlace`。用测试框架比较两个值相等。本处实参 `(d_keys, h_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L201)

<a id="site-c660c07d005b28"></a> `TestScanByKeyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L209)

<a id="site-3060505121c0ad"></a> `TestScanByKeyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L219)

<a id="site-69725b653a8acf"></a> `TestScanByKeyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L221)

<a id="site-a24000dc67dd01"></a> `TestScanByKeyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L226)

<a id="site-06eea1069c9a3c"></a> `TestScanByKeyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L228)

<a id="site-469e977e05f73d"></a> `TestScanByKeyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L229)

<a id="site-da0a076fdfdfe5"></a> `TestScanByKeyMixedTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L230)

<a id="site-d214033cccf5df"></a> `TestScanByKeyMixedTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L231)

<a id="site-200451923bd204"></a> `TestScanByKeyMixedTypes`。用测试框架比较两个值相等。本处实参 `(d_float_output, h_float_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L236)

<a id="site-b706a7b4c75af1"></a> `TestScanByKeyMixedTypes`。用测试框架比较两个值相等。本处实参 `(d_float_output, h_float_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L240)

<a id="site-d9781decb88b14"></a> `TestScanByKeyMixedTypes`。用测试框架比较两个值相等。本处实参 `(d_int_output, h_int_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L244)

<a id="site-578939ee044f8b"></a> `TestScanByKeyMixedTypes`。用测试框架比较两个值相等。本处实参 `(d_int_output, h_int_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L248)

<a id="site-d8fe7f54ba3c56"></a> `TestScanByKeyDiscardOutput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L255)

<a id="site-355cab4b3537de"></a> `TestScanByKeyDiscardOutput`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L266)

<a id="site-a6d55e1a85ece8"></a> `TestScanByKeyDiscardOutput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L268)

<a id="site-b2d49b8243d028"></a> `TestScanByKeyDiscardOutput`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L273)

<a id="site-0ce50e800dcd6b"></a> `TestScanByKeyDiscardOutput`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L275)

<a id="site-7e6dbc9078e572"></a> `TestScanByKeyLargeInput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L290)

<a id="site-2c26b6f42ef517"></a> `TestScanByKeyLargeInput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L292)

<a id="site-71d2b81febf5bc"></a> `TestScanByKeyLargeInput`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L293)

<a id="site-e46a42be9f4ccf"></a> `TestScanByKeyLargeInput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L295)

<a id="site-ef7c57dc96aa16"></a> `TestScanByKeyLargeInput`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L296)

<a id="site-e72dc73f331921"></a> `TestScanByKeyLargeInput`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L303)

<a id="site-1733bd2c18376f"></a> `TestScanByKeyLargeInput`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L313)

<a id="site-5218fe209267c3"></a> `TestScanByKeyLargeInput`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L317)

<a id="site-3f6ffaef43e42b"></a> `_TestScanByKeyWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L327)

<a id="site-d31065a4b04f27"></a> `_TestScanByKeyWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L328)

<a id="site-821dbd8d99f2b5"></a> `_TestScanByKeyWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L329)

<a id="site-f524e80c1b83cf"></a> `_TestScanByKeyWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L342)

<a id="site-a4f3222bc24ee0"></a> `_TestScanByKeyWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L343)

<a id="site-ed0cc20a6a9715"></a> `_TestScanByKeyWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L344)

<a id="site-324456d68ababe"></a> `_TestScanByKeyWithLargeTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan_by_key.exclusive.cu#L349)

<a id="site-23ad004b4a1ee7"></a> `call_cublaslt_api`。取得当前 device 的 PyTorch CUDA stream；提交到别的 stream 时要显式同步。本处实参 `()`。 [真实调用或声明](https://github.com/deepseek-ai/DeepGEMM/blob/54e22612409371d6364144b69086735beb54e98b/csrc/jit_kernels/impls/smxx_cublaslt.hpp#L63)

<a id="site-ab2a00c70708ff"></a> `sort`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L32)

<a id="site-7299550173c649"></a> `sort`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L40)

<a id="site-9e4df03f61e0a8"></a> `sort_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L51)

<a id="site-fc50ddca5cbdde"></a> `sort_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L65)

<a id="site-404c90d3fe8a66"></a> `stable_sort`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L77)

<a id="site-f3280c3316a3ff"></a> `stable_sort_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L85)

<a id="site-b2ae4135d2db0e"></a> `is_sorted`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L96)

<a id="site-e4fa6f32276b33"></a> `is_sorted`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L103)

<a id="site-918db3db295801"></a> `ForwardIterator is_sorted_until`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L110)

<a id="site-8c3c5d8c95fa09"></a> `ForwardIterator is_sorted_until`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L119)

<a id="site-febab6250dede8"></a> `ForwardIterator is_sorted_until`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first_plus_one, first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L132)

<a id="site-f76eb2dd70e228"></a> `ForwardIterator is_sorted_until`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(last, first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L133)

<a id="site-d010139b1570f3"></a> `stable_sort`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L142)

<a id="site-f71d5d0833e4f2"></a> `stable_sort_by_key`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L153)

<a id="site-3a216b626aa0d3"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(g.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L36)

<a id="site-7e4c9bf64777a7"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L43)

<a id="site-edd294fd62db77"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node.type() == cuda::experimental::graph_node_type::empty)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L44)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
