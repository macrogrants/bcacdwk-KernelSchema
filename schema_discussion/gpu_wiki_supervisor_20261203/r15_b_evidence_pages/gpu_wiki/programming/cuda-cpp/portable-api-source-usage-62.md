# PORTABLE · 库调用的实际操作数（62）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-a86d5de91c1069"></a> `TestRemoveIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L398)

<a id="site-198f4aa0a73459"></a> `TestRemoveIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L399)

<a id="site-6a812572f7587f"></a> `TestRemoveIfStencil`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L404)

<a id="site-228fee682e521d"></a> `TestRemoveIfStencil`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L409)

<a id="site-8c9921739bb43c"></a> `TestRemoveCopy`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L416)

<a id="site-e81f803c359f3a"></a> `TestRemoveCopy`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L417)

<a id="site-e5246a5df61c26"></a> `TestRemoveCopy`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L419)

<a id="site-6bb69c88d9827d"></a> `TestRemoveCopy`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L420)

<a id="site-a406fcd7f52670"></a> `TestRemoveCopy`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L425)

<a id="site-e2ffeb652b7cd9"></a> `TestRemoveCopy`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L430)

<a id="site-63e5b314c12c63"></a> `TestRemoveCopyToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L437)

<a id="site-04000bfec3c57b"></a> `TestRemoveCopyToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L438)

<a id="site-032b76329fa07a"></a> `TestRemoveCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L444)

<a id="site-9dbc9d5b3fd784"></a> `TestRemoveCopyToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L447)

<a id="site-2924fd221f4e85"></a> `TestRemoveCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L451)

<a id="site-8941c37506dd79"></a> `TestRemoveCopyToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L452)

<a id="site-f4fcff8e8a76c7"></a> `TestRemoveCopyToDiscardIteratorZipped`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L459)

<a id="site-bc5f905560b774"></a> `TestRemoveCopyToDiscardIteratorZipped`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L460)

<a id="site-f3defb7d1801f3"></a> `TestRemoveCopyToDiscardIteratorZipped`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L462)

<a id="site-023b653750e965"></a> `TestRemoveCopyToDiscardIteratorZipped`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L463)

<a id="site-4b88ed5825dc42"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data.begin(), h_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L475)

<a id="site-14d1dd88f6ed12"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_data.end(), h_data.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L476)

<a id="site-c39806cfcecb74"></a> `TestRemoveCopyToDiscardIteratorZipped`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L477)

<a id="site-794c738c118126"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_output.begin(), thrust::make_discard_iterator())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L477)

<a id="site-5c756995e96abf"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data.begin(), d_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L481)

<a id="site-ed9c899e02ac96"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_data.end(), d_data.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L482)

<a id="site-4adf5472f52fa4"></a> `TestRemoveCopyToDiscardIteratorZipped`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L483)

<a id="site-1297f9739f662b"></a> `TestRemoveCopyToDiscardIteratorZipped`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d_output.begin(), thrust::make_discard_iterator())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L483)

<a id="site-ef1a0a6ca7396f"></a> `TestRemoveCopyToDiscardIteratorZipped`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L488)

<a id="site-734e667c44b088"></a> `TestRemoveCopyToDiscardIteratorZipped`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, cuda::std::get<1>(h_result.get_iterator_tuple()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L489)

<a id="site-9570324d0ca1fe"></a> `TestRemoveCopyToDiscardIteratorZipped`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, cuda::std::get<1>(d_result.get_iterator_tuple()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L490)

<a id="site-46be4cbde45481"></a> `TestRemoveCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L497)

<a id="site-7684e40cdf2ba9"></a> `TestRemoveCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L498)

<a id="site-81201cc888c0e5"></a> `TestRemoveCopyIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L500)

<a id="site-e84547d7838e2d"></a> `TestRemoveCopyIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L501)

<a id="site-190720e8d220d0"></a> `TestRemoveCopyIf`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L508)

<a id="site-86d9eb8f155019"></a> `TestRemoveCopyIf`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L513)

<a id="site-12a5efe43eb2ad"></a> `TestRemoveCopyIfToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L520)

<a id="site-c30f635babd264"></a> `TestRemoveCopyIfToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L521)

<a id="site-84979c53c5943b"></a> `TestRemoveCopyIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L526)

<a id="site-a33c7b94b635f7"></a> `TestRemoveCopyIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L529)

<a id="site-862212cedf54e8"></a> `TestRemoveCopyIfToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L533)

<a id="site-5dcc5dfea7ae4a"></a> `TestRemoveCopyIfToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L534)

<a id="site-6fa46a0353022a"></a> `TestRemoveCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L541)

<a id="site-7e91a2cdd80675"></a> `TestRemoveCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L542)

<a id="site-3034eed3752c3d"></a> `TestRemoveCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L544)

<a id="site-7d3eced68bcf16"></a> `TestRemoveCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L545)

<a id="site-ab4dae696e54d4"></a> `TestRemoveCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L547)

<a id="site-459d86103fdd41"></a> `TestRemoveCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L548)

<a id="site-5d322417d0a0d8"></a> `TestRemoveCopyIfStencil`。用测试框架比较两个值相等。本处实参 `(h_size, d_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L557)

<a id="site-56a730ac3c34ee"></a> `TestRemoveCopyIfStencil`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L562)

<a id="site-34428905682f79"></a> `TestRemoveCopyIfStencilToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L569)

<a id="site-1442d745a7d57a"></a> `TestRemoveCopyIfStencilToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L570)

<a id="site-1dd3f35833a9b3"></a> `TestRemoveCopyIfStencilToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L572)

<a id="site-c0d8fa025de0e3"></a> `TestRemoveCopyIfStencilToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L573)

<a id="site-620c0af351386c"></a> `TestRemoveCopyIfStencilToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L578)

<a id="site-49e59ea3255a81"></a> `TestRemoveCopyIfStencilToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L581)

<a id="site-33ed4d3829b397"></a> `TestRemoveCopyIfStencilToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L585)

<a id="site-3430dbca6196f0"></a> `TestRemoveCopyIfStencilToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L586)

<a id="site-23f0c40dc30f39"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L146)

<a id="site-092a6afa984094"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L147)

<a id="site-0341d3e21c9a98"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L221)

<a id="site-f5e070172a8ae3"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L222)

<a id="site-b05657a301445f"></a> `Tensor4DPermuteBMM0213RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L362)

<a id="site-cf35f63729bbe2"></a> `Tensor4DPermuteBMM0321ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L497)

<a id="site-afcb3ede1a20ee"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L574)

<a id="site-bd902e93041b12"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L575)

<a id="site-4cb51be0dd4db3"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L639)

<a id="site-3eb3dcdf1b9c27"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L640)

<a id="site-49cc681d3a0716"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L713)

<a id="site-da3217661dda35"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L714)

<a id="site-0c4c1250af4e22"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L777)

<a id="site-26736dd5c520b9"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/layout/permute.h#L778)

<a id="site-717ba9a536ffbd"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L36)

<a id="site-98da21a0fb0813"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L37)

<a id="site-c487f4622317ba"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L44)

<a id="site-117e95e6210051"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L45)

<a id="site-3ceee4b64c1a8b"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L53)

<a id="site-e43c67844bae9d"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L54)

<a id="site-1cccc373c435e7"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L61)

<a id="site-73f438cbc5e182"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L62)

<a id="site-b5bf90fb91b49b"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(-1) == T(-5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L80)

<a id="site-537ed2d8c16f67"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L81)

<a id="site-6446dc4c40d960"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(-1) == T(-5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L88)

<a id="site-2eba4fc8021938"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L89)

<a id="site-e3309449a5ceec"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(-5) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L97)

<a id="site-b91d42a9fb1e9d"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L98)

<a id="site-2b3a021a117d32"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(-5) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L105)

<a id="site-401db772149536"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_max.pass.cpp#L106)

<a id="site-8e198121f137bd"></a> `BatchPagedAttentionPlan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_attention.cu#L62)

<a id="site-3164729e2387c4"></a> `BatchPagedAttentionRun`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_attention.cu#L184)

<a id="site-090b17de540c61"></a> `is_uniform`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L20)

<a id="site-bf1d803e072b63"></a> `is_uniform`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L25)

<a id="site-d710425d1b0d32"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L71)

<a id="site-6687703c59ec9e"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<complex>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L97)

<a id="site-5d8e0054b9522a"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L99)

<a id="site-0c0c2df41b61b9"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L109)

<a id="site-036907880befc6"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L129)

<a id="site-ce37e8c720d8e7"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L131)

<a id="site-efb82f3cd8901b"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L135)

<a id="site-1643cc7fe32771"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L160)

<a id="site-41b1bcb7c69f01"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L164)

<a id="site-46733c6749095d"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<std::size_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_uniform_distribution.cu#L166)

<a id="site-e0d60a9ec66e57"></a> `allocate(std::size_t n)`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(is_max_aligned(aligned_ptr))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/controlled_allocators.h#L421)

<a id="site-526623f0211007"></a> `allocate(std::size_t n)`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(is_min_aligned(unaligned_ptr))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/controlled_allocators.h#L424)

<a id="site-279dc88bcc8347"></a> `deallocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(is_min_aligned(p))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/controlled_allocators.h#L433)

<a id="site-f382beb464f068"></a> `deallocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(is_max_aligned(aligned_ptr))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/controlled_allocators.h#L436)

<a id="site-54e2af3cfbbd6e"></a> `alloc_size`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(bytes % BlockSize == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/controlled_allocators.h#L469)

<a id="site-15a5bfef7ee515"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.h#L24)

<a id="site-dd81029527f200"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.h#L31)

<a id="site-0f5cb6782a57cc"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.h#L43)

<a id="site-638945f66830b0"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.h#L57)

<a id="site-9cd5599c88883a"></a> `main`。按初值和二元运算归约实际输入范围。本处实参 `(d_in.begin(), d_out.begin(), num_items, cuda::std::plus{}, 0, env)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/cub_reduce.cu#L37)

<a id="site-50f4b18867229f"></a> `main`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(error)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/cub_reduce.cu#L40)

<a id="site-97f2caee686bfd"></a> `validate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt == OperandGenerator()())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/optional.pass.cpp#L47)

<a id="site-bbc7bb0ae7985c"></a> `validate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!opt.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/optional.pass.cpp#L62)

<a id="site-bceb7eac11e5d3"></a> `initialize`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(val == original)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/optional.pass.cpp#L75)

<a id="site-6896a3945a1c64"></a> `validate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt == val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/optional.pass.cpp#L82)

<a id="site-c30e3a9208e93f"></a> `_CCCL_CATCH`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(e.value == exception_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/exceptions/try_catch.pass.cpp#L57)

<a id="site-a07c9c4fdfb4a5"></a> `_CCCL_CATCH`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/exceptions/try_catch.pass.cpp#L58)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
