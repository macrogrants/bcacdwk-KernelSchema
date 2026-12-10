# PORTABLE · 库调用的实际操作数（40）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-ea27d4ee8aa4fc"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(PointerT(&v[0]), v.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L81)

<a id="site-84e871f58d1165"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(0, *c_v.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L85)

<a id="site-456a4629939558"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(1, *(c_v.data() + 1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L86)

<a id="site-914fc36e4fa5d3"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(2, *(c_v.data() + 2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L87)

<a id="site-9926cccaf09d56"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(PointerConstT(&c_v.front()), c_v.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L88)

<a id="site-6207507a4d6fc8"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(PointerConstT(&*c_v.begin()), c_v.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L89)

<a id="site-c9360f68d727a9"></a> `TestVectorData`。用测试框架比较两个值相等。本处实参 `(PointerConstT(&c_v[0]), c_v.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L90)

<a id="site-cb321d15c288fb"></a> `TestVectorElementAssignment`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L100)

<a id="site-21ad83ffbf9da3"></a> `TestVectorElementAssignment`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L104)

<a id="site-81a2f4fb337bb2"></a> `TestVectorElementAssignment`。用测试框架比较两个值相等。本处实参 `(v, w)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L107)

<a id="site-471a09d0325ae6"></a> `TestVectorFromSTLVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L118)

<a id="site-97470a5b55feec"></a> `TestVectorFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L120)

<a id="site-5aa7fa56324ddb"></a> `TestVectorFromSTLVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L121)

<a id="site-43278ead68a091"></a> `TestVectorFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L122)

<a id="site-4b6d12de6129b2"></a> `TestVectorFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L126)

<a id="site-bc4359efbbe35f"></a> `TestVectorFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L127)

<a id="site-32ba644cc7cbb9"></a> `TestVectorFillAssign`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L136)

<a id="site-805213c5f01a5e"></a> `TestVectorFillAssign`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L139)

<a id="site-f7a5e9b5213884"></a> `TestVectorFillAssign`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L140)

<a id="site-cf3cf62f92ab51"></a> `TestVectorFillAssign`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L141)

<a id="site-6d8b26b956cac3"></a> `TestVectorAssignFromSTLVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L152)

<a id="site-98c74d229be7e3"></a> `TestVectorAssignFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L155)

<a id="site-3b6989e1783ac8"></a> `TestVectorAssignFromSTLVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L156)

<a id="site-12615979dfbc03"></a> `TestVectorAssignFromSTLVector`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L157)

<a id="site-4d7e12f3d1b45c"></a> `TestVectorFromBiDirectionalIterator`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L173)

<a id="site-4cc37c5264edff"></a> `TestVectorFromBiDirectionalIterator`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L175)

<a id="site-877689ef32e2e7"></a> `TestVectorAssignFromBiDirectionalIterator`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L192)

<a id="site-fcc5dd0b0fc9d6"></a> `TestVectorAssignFromBiDirectionalIterator`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L194)

<a id="site-632fa5fe2a2887"></a> `TestVectorAssignFromHostVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L203)

<a id="site-b117c62801a88f"></a> `TestVectorAssignFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L208)

<a id="site-a082688994f935"></a> `TestVectorToAndFromHostVector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L220)

<a id="site-145b82d4302958"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L224)

<a id="site-b54ef9f0582957"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L228)

<a id="site-e243c62c3370ac"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, v_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L232)

<a id="site-a6496de9fcc9dc"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(h, h_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L235)

<a id="site-16905ebb3486e0"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L239)

<a id="site-057827dbde83ea"></a> `TestVectorToAndFromHostVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L245)

<a id="site-0cd2b72e229815"></a> 用测试框架比较两个值相等。本处实参 `(v, d)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L261)

<a id="site-e8479ee775fb4b"></a> `TestVectorToAndFromDeviceVector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L273)

<a id="site-035c2f2a855c7e"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L277)

<a id="site-c29b0f2503b0c7"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L281)

<a id="site-3514a0c4d4da97"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(v, v_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L285)

<a id="site-b6df841d60963e"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(h, h_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L288)

<a id="site-1c6e6f7d69819a"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L292)

<a id="site-420fc50977619f"></a> `TestVectorToAndFromDeviceVector`。用测试框架比较两个值相等。本处实参 `(v, h)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L298)

<a id="site-54d37a0e7d2a71"></a> `TestVectorSwap`。用测试框架比较两个值相等。本处实参 `(u, u_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L327)

<a id="site-9e42ed33ba5ef0"></a> `TestVectorSwap`。用测试框架比较两个值相等。本处实参 `(v, v_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L330)

<a id="site-56881f3d0f72d9"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v.size(), 4lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L341)

<a id="site-5ae161e7e970c9"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L343)

<a id="site-b58d4a757a9d5c"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v.size(), 3lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L347)

<a id="site-406be2913fb6a8"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L349)

<a id="site-9baade16aa4c9f"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v.size(), 2lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L353)

<a id="site-69eee40feaa726"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L355)

<a id="site-31e9588a5f87f3"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v.size(), 1lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L359)

<a id="site-b88e1be1c5fb99"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v[0], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L360)

<a id="site-f42dce18b9feeb"></a> `TestVectorErasePosition`。用测试框架比较两个值相等。本处实参 `(v.size(), 0lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L364)

<a id="site-7d4f19d35b6bc6"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v.size(), 4lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L375)

<a id="site-479ada078c1369"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L377)

<a id="site-08f8ef26e23688"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v.size(), 2lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L381)

<a id="site-1c291c1f276607"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L383)

<a id="site-f3e3bf37c5cb7b"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v.size(), 1lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L387)

<a id="site-6d97d00360a0ac"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v[0], 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L388)

<a id="site-7fd6f0d6e39288"></a> `TestVectorEraseRange`。用测试框架比较两个值相等。本处实参 `(v.size(), 0lu)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L392)

<a id="site-e1277f40dfbfce"></a> `TestVectorEquality`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L398)

<a id="site-4efc895038af0d"></a> `TestVectorEquality`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L399)

<a id="site-ceee1a723c11d9"></a> `TestVectorEquality`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L400)

<a id="site-3049d447d58668"></a> `TestVectorEquality`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L402)

<a id="site-8d8f9a2f630912"></a> `TestVectorEquality`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L403)

<a id="site-d27fa2a4c46e84"></a> `TestVectorEquality`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L404)

<a id="site-dfc4f2261e5458"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == h_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L410)

<a id="site-1598a099a16948"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == d_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L411)

<a id="site-6fb74233f79710"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == h_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L412)

<a id="site-3a09bbd5b1c713"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == d_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L413)

<a id="site-2ed3eeeb7193c5"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == h_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L414)

<a id="site-b6921568ba13b2"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == d_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L415)

<a id="site-9a4ae2a025d569"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == h_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L416)

<a id="site-dad0008f63a7f5"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == d_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L417)

<a id="site-4809a6d2d480e9"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == h_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L418)

<a id="site-8f942183835e59"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == d_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L419)

<a id="site-8ca9f515517f02"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == h_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L420)

<a id="site-c92c43012953e8"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == d_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L421)

<a id="site-1d7ee75b5c90c3"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_a == d_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L424)

<a id="site-5c673ed5c7ce61"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == s_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L425)

<a id="site-a86e2ea4bd54c4"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_b == d_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L426)

<a id="site-44d9ff16d46c67"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == s_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L427)

<a id="site-c2bade7576ed99"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_c == d_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L428)

<a id="site-499655bbee979b"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == s_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L429)

<a id="site-d13b07966178c3"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_a == h_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L432)

<a id="site-3f40275530d3c0"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == s_a), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L433)

<a id="site-26a9805530a060"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_b == h_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L434)

<a id="site-3aaa2e6ca0cac4"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == s_b), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L435)

<a id="site-35a2b639767d3a"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_c == h_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L436)

<a id="site-a53989f0a478a7"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == s_c), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L437)

<a id="site-207c92f2eaabc6"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == h_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L439)

<a id="site-8245cd0d14cd23"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == d_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L440)

<a id="site-c7f04eabde67b5"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == h_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L441)

<a id="site-0ef85a066bff3f"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == d_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L442)

<a id="site-a9de4e99518ad0"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == h_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L443)

<a id="site-e476bc515712a2"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == d_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L444)

<a id="site-c7b9bef7e30f73"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == h_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L445)

<a id="site-1283b56502c6a7"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == d_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L446)

<a id="site-74fa0b4739ef2f"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == h_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L447)

<a id="site-41c3213ba11031"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_a == d_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L448)

<a id="site-11cbd520da8bd3"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == h_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L449)

<a id="site-0ff0ef0bcaa3f7"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == d_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L450)

<a id="site-78b0d8032a7da6"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == h_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L451)

<a id="site-13055898483c7d"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == d_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L452)

<a id="site-e37a4827450513"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == h_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L453)

<a id="site-554615ebe3d4ab"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == d_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L454)

<a id="site-13beb4a628b282"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == h_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L455)

<a id="site-73649baea6a054"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_b == d_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L456)

<a id="site-d3d6061264d4a8"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == h_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L457)

<a id="site-7e34fba2fff250"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_b == d_c), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L458)

<a id="site-9e5bb8391de127"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == h_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L459)

<a id="site-84c3500b923a97"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((h_c == d_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L460)

<a id="site-b2ac9edd0bbdc9"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == h_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L461)

<a id="site-0679bbdb603c47"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_c == d_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L462)

<a id="site-21e766f09da30b"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_a == d_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L465)

<a id="site-f3ee048f05c5c0"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((d_a == s_b), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L466)

<a id="site-87d6c23ef60015"></a> `TestVectorEquality`。用测试框架比较两个值相等。本处实参 `((s_b == d_a), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector.cu#L467)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
