# PORTABLE · 库调用的实际操作数（52）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-1e06ea6fc0fef2"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).z, 30)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L339)

<a id="site-89d70b14eb384b"></a> `TestFillDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L351)

<a id="site-89cd30bcc86e0f"></a> `TestFillDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L356)

<a id="site-604b31d9997913"></a> `TestFillDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L368)

<a id="site-b4dc27eb67fafc"></a> `TestFillDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L370)

<a id="site-98749422cd6c55"></a> `TestFillDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L370)

<a id="site-d3ed8e810adfda"></a> `TestFillDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L370)

<a id="site-d88d48c671f715"></a> `TestFillDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L372)

<a id="site-5ed2c7be141a26"></a> `TestFillNDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L385)

<a id="site-a2daf5f40f2fbb"></a> `TestFillNDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L390)

<a id="site-448d2ecc575c0b"></a> `TestFillNDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L403)

<a id="site-d3e391178ea514"></a> `TestFillNDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L405)

<a id="site-25f628c2f48fd8"></a> `TestFillNDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L405)

<a id="site-bf978e95b8a56c"></a> `TestFillNDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L407)

<a id="site-c9f26e359a2690"></a> `InputIterator find`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L32)

<a id="site-e48641b02f24f4"></a> `InputIterator find_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L62)

<a id="site-3c7f714f176293"></a> `InputIterator find_if`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(iter_tuple)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L90)

<a id="site-cec4684c2415b7"></a> `InputIterator find_if_not`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L117)

<a id="site-026b45842d7043"></a> `ncclRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCuMemGetAddressRange((CUdeviceptr) data, size, (CUdeviceptr *)&base, &baseSize, &numSegments, &hasSysmemSegment))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L54)

<a id="site-27f0915386e546"></a> `ncclRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRealloc(&cache->slots, cache->population, cache->capacity))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L70)

<a id="site-48c6b363dfb422"></a> `ncclRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(cache->slots+slot, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L73)

<a id="site-f5c5df400484aa"></a> `regCleanup`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaFree(reg->regIpcAddrs.devPeerRmtAddrs, comm->memManager))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L131)

<a id="site-ae066eb866daca"></a> `ncclRegCleanup`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(regCleanup(comm, reg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L141)

<a id="site-592639540e1c61"></a> `ncclCommRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRegister(comm, buff, size, false, handle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L155)

<a id="site-0f545d66f2220f"></a> `ncclCommGraphRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRegister(comm, buff, size, true, handle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L166)

<a id="site-87db68ac82518c"></a> `commDeregister`。查询当前 host 线程所选 device。本处实参 `(&saveDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L177)

<a id="site-c4a01313501ab4"></a> `commDeregister`。为当前 host 线程切换运行时 device 上下文。本处实参 `(comm->cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L178)

<a id="site-09760bc65484fb"></a> `commDeregister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(regCleanup(comm, reg))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L187)

<a id="site-74fb3c96d0af8f"></a> `commDeregister`。为当前 host 线程切换运行时 device 上下文。本处实参 `(saveDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L191)

<a id="site-c660cd207592cf"></a> `ncclCommDeregister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(commDeregister(comm, false, (struct ncclReg*)handle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L198)

<a id="site-740151b353812e"></a> `ncclCommGraphDeregister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(commDeregister(comm, true, handle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/register/register.cc#L203)

<a id="site-4d5f8b683ea250"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L106)

<a id="site-8642150199ab9b"></a> `cub_partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L158)

<a id="site-9a69cadcd36dd9"></a> `cub_partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(result.first_part.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L159)

<a id="site-e471118301cd40"></a> `cub_partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(result.second_part.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L160)

<a id="site-1ba73681a96c56"></a> `cub_partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(result.unselected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L161)

<a id="site-4d2dd779b2230a"></a> `cub_partition`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L164)

<a id="site-ec02bde0a64dc9"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_three_way_partition.cu#L474)

<a id="site-2666c54e8ccd9f"></a> `ncclNetFinalize`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclNet->finalize(comm->netContext))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/windows_stubs.cc#L64)

<a id="site-99aced9cb046ae"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/set_operations.cu#L142)

<a id="site-e202503d1f15b1"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/set_operations.cu#L143)

<a id="site-5b27bcf3ab67cf"></a> `BatchDecodeWithPagedKVCacheRunMLA`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_decode_mla_run.cu#L82)

<a id="site-b5160cd45fff0e"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/counting_iterator.cu#L14)

<a id="site-29258a195fe85a"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/counting_iterator.cu#L17)

<a id="site-5b2df6520691ad"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(diff == dist)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/host_stl.pass.cpp#L30)

<a id="site-4804f69ec0ee95"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/host_stl.pass.cpp#L37)

<a id="site-42855e2d6d1ec3"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/host_stl.pass.cpp#L44)

<a id="site-b324984d525c79"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter1 == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/counting_iterator/host_stl.pass.cpp#L51)

<a id="site-0dee0beb5a0978"></a> `OutputIterator binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L106)

<a id="site-11765edd226166"></a> `OutputIterator binary_search`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(values_begin, output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L117)

<a id="site-b3639484af016d"></a> `OutputIterator binary_search`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(values_end, output + ::cuda::std::distance(values_begin, values_end))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L118)

<a id="site-b8fc446b2f811f"></a> `binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L132)

<a id="site-b9011d0fe19feb"></a> `ForwardIterator lower_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L182)

<a id="site-e60933b3a17c52"></a> `ForwardIterator lower_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L189)

<a id="site-e14ff56cbfe527"></a> `ForwardIterator upper_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L202)

<a id="site-ec59b570b3f75d"></a> `ForwardIterator upper_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L209)

<a id="site-086a6640879442"></a> `binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L222)

<a id="site-d03cdf70eab4d0"></a> `binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L229)

<a id="site-c3b5ec7b196a77"></a> `OutputIterator lower_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L244)

<a id="site-e9dd581ca82d60"></a> `OutputIterator lower_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L260)

<a id="site-bf8dacb25e89e8"></a> `OutputIterator upper_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L273)

<a id="site-b0e62fb2fbf469"></a> `OutputIterator upper_bound`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L289)

<a id="site-e017febbaf42b6"></a> `OutputIterator binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L302)

<a id="site-ffe989fb3706d9"></a> `OutputIterator binary_search`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L318)

<a id="site-23c9fd42a76e6d"></a> `equal_range`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L331)

<a id="site-3a26cc7b9f6688"></a> `equal_range`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L341)

<a id="site-fb6743e52582b5"></a> `test_conversion_from_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L31)

<a id="site-6c6f45b6d39239"></a> `test_conversion_from_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L36)

<a id="site-f145069b57c0b5"></a> `test_conversion_from_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L44)

<a id="site-27c4899686e2d9"></a> `test_conversion_from_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L49)

<a id="site-6905159a111f30"></a> `test_conversion_from_async_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L63)

<a id="site-3ba0c259642195"></a> `test_conversion_from_async_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L68)

<a id="site-7d4f2cad9779ae"></a> `test_conversion_from_async_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L76)

<a id="site-fd5d36576c6710"></a> `test_conversion_from_async_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/conversion.pass.cpp#L81)

<a id="site-bcae39c153838f"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L81)

<a id="site-bdef32dd8f64a4"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L90)

<a id="site-b0dbb269a8e196"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<offset_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L110)

<a id="site-b1c6d076330ab0"></a> `generate_lhs_rhs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(pivot_point.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L117)

<a id="site-c35570c3c4220d"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L120)

<a id="site-9e6296a0680078"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L121)

<a id="site-a3eea114726bb1"></a> `generate_lhs_rhs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/merge_common.cuh#L123)

<a id="site-88c7e7299be6b1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(diff == dist)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_output_iterator/host_stl.pass.cpp#L34)

<a id="site-60e63796b69538"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_output_iterator/host_stl.pass.cpp#L41)

<a id="site-1e192926736215"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_output_iterator/host_stl.pass.cpp#L48)

<a id="site-b8aa7046a54477"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter1 == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_output_iterator/host_stl.pass.cpp#L54)

<a id="site-fa2635b44a6003"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/difference.cu#L27)

<a id="site-48953c63aa28d3"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/permutation_iterator.cu#L13)

<a id="site-1f13bf03a21fd9"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/permutation_iterator.cu#L16)

<a id="site-a868afd477ea17"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L58)

<a id="site-f3f62f53b8c072"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L59)

<a id="site-4aec8bb9818053"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_lengths.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L60)

<a id="site-c1f7de820368a5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_runs.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L61)

<a id="site-66acbc45199193"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L67)

<a id="site-46f10d8fb43ae5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L69)

<a id="site-14cd232501869e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L70)

<a id="site-242c0450e0555a"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_lengths.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L71)

<a id="site-fea49c478fefd3"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_runs.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_rle_custom_policy_hub.cu#L72)

<a id="site-2d3a56f0061c71"></a> `assertEmpty`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(a.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L49)

<a id="site-ff1f57bc3da84b"></a> `assertEmpty`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(std::experimental::any_cast<LastType const>(&a) == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L51)

<a id="site-e64b8967fd3da4"></a> `assertContains`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!a.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L58)

<a id="site-6015e793a79cfd"></a> `assertContains`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(std::experimental::any_cast<Type const&>(a).value == value)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L60)

<a id="site-605d3abe1dabc4"></a> `modifyValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!a.empty())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/experimental_any_helpers.h#L68)

<a id="site-7c8b8f106831c7"></a> `TestSortByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L15)

<a id="site-1fdbc824fc79fc"></a> `TestSortByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L20)

<a id="site-cbd97d05bed0d7"></a> `TestSortByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L32)

<a id="site-c9e72054af0862"></a> `TestSortByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L35)

<a id="site-03e330e43dbd3c"></a> `TestSortByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L35)

<a id="site-d9f3d1a54599ee"></a> `TestSortByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L37)

<a id="site-e1ab329d5bbd14"></a> `TestSortByKeySimple`。用测试框架比较两个值相等。本处实参 `(unsorted_keys, sorted_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L66)

<a id="site-7873a851644799"></a> `TestSortByKeySimple`。用测试框架比较两个值相等。本处实参 `(unsorted_values, sorted_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L67)

<a id="site-79c0db15be3cde"></a> `TestSortAscendingKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L74)

<a id="site-ddfabd5a4c9208"></a> `TestSortAscendingKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L75)

<a id="site-655d321d41e1b1"></a> `TestSortAscendingKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L77)

<a id="site-dc0155f3eb3eed"></a> `TestSortAscendingKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L78)

<a id="site-eaf2a0b5659544"></a> `TestSortAscendingKeyValue`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L83)

<a id="site-b5343503de8710"></a> `TestSortAscendingKeyValue`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L84)

<a id="site-adca78d7b53ff9"></a> `TestSortDescendingKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L91)

<a id="site-e59f195bc103b2"></a> `TestSortDescendingKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L92)

<a id="site-5bf3fd359cd781"></a> `TestSortDescendingKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L94)

<a id="site-b55153b002f7c9"></a> `TestSortDescendingKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L95)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
