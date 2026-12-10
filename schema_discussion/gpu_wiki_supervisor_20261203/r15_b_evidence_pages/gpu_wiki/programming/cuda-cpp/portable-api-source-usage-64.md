# PORTABLE · 库调用的实际操作数（64）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-f83738343cff7b"></a> `ncclGroupEndInternal`。为当前 host 线程切换运行时 device 上下文。本处实参 `(savedDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L850)

<a id="site-a377887bd50248"></a> `ncclGroupEndInternal`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerStopGroupApiEvent())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L863)

<a id="site-acba6e67a1b512"></a> `malloc`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L26)

<a id="site-069e91a2ce8c0d"></a> `thrust::pointer<T, DerivedPolicy> malloc`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L32)

<a id="site-74ac3f8008fbcc"></a> `free`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L47)

<a id="site-9658e0966744d7"></a> `assign_value`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L53)

<a id="site-17293290834625"></a> `get_value`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L59)

<a id="site-5153d30a6147ec"></a> `iter_swap`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/memory.inl#L65)

<a id="site-b8559372a1ed22"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub(&t, T(2)) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L49)

<a id="site-b3b43e5499f5bd"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub(&t, T(2)) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L57)

<a id="site-7dfe9fc15596fa"></a> `testp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub(&t, 2) == T(3 * sizeof(X)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L72)

<a id="site-13f3641708b01b"></a> `testp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_sub(&t, 2) == T(3 * sizeof(X)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_sub.pass.cpp#L81)

<a id="site-64b3631e6fabef"></a> `query_device_multiprocessor_count`。查询当前 host 线程所选 device。本处实参 `(&device_id)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L65)

<a id="site-5520fed6926e7c"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L69)

<a id="site-1d697fd12dc1c1"></a> `query_device_multiprocessor_count`。按属性和目标 device 查询实例能力。本处实参 `(&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_id)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L73)

<a id="site-179d22ea71edb3"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L78)

<a id="site-1a2a8e4b4ea212"></a> `fptest_close`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(eps >= zero)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/fp_compare.h#L22)

<a id="site-a890bf44b734de"></a> `fptest_close_pct`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(percent >= zero)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/fp_compare.h#L45)

<a id="site-d16446877c9e99"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L11)

<a id="site-0a1044ef31b4fe"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L12)

<a id="site-e698aae36fea74"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L14)

<a id="site-e05b82df18fc55"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L15)

<a id="site-48d164afcf0c46"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h1.begin(), h2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L18)

<a id="site-5ae25af9b1dcb8"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h1.end(), h2.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L19)

<a id="site-d7c35b64cbf4f2"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d1.begin(), d2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L22)

<a id="site-23d4ab9135c718"></a> `operator()`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(d1.end(), d2.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L23)

<a id="site-36ce8ef793eb8a"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h1, d1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L25)

<a id="site-a0e13a103ad818"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h2, d2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L26)

<a id="site-478002be4da898"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<vec2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L43)

<a id="site-30963b0bc3830a"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<vec2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L45)

<a id="site-a65981f928cf07"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<vec2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L59)

<a id="site-47d6f2ca6a5f6d"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<unsigned int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L60)

<a id="site-8cd4423bd05755"></a> `validate_not_lock_free`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!test.is_lock_free())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_generic.pass.cpp#L21)

<a id="site-d89c82592de072"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L55)

<a id="site-111eb41b2f1bd0"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L57)

<a id="site-3e7bb0f671ab12"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L60)

<a id="site-56dc52d955a888"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L63)

<a id="site-c17070cf4ff323"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L67)

<a id="site-4b080e2cd2a8f8"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<InputSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L68)

<a id="site-7753eda174d877"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L73)

<a id="site-5cdb462082d5f4"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L77)

<a id="site-2b4cdaaf64484a"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<InputSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L78)

<a id="site-a2a9aae7b2b435"></a> `move_to_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<FromSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L127)

<a id="site-c35777aa3b7b14"></a> `move_to_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ToSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.h#L128)

<a id="site-38c82790d90547"></a> `rasClientInitSocket`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketGetAddrFromString(&addr, clientAddr), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L173)

<a id="site-93b306f058cf8a"></a> `rasClientAcceptNewSocket`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(getNewClientEntry(&client), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L204)

<a id="site-5163ab078b1604"></a> `rasClientAcceptNewSocket`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasGetNewPollEntry(&client->pfd), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L211)

<a id="site-c7db583bd6623f"></a> `getNewClientEntry`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&client, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L227)

<a id="site-ae6f1576df83bd"></a> `rasClientResume`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasClientRun(client))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L312)

<a id="site-41be2dd8d5e913"></a> `rasClientRun`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientRunInit(client), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L534)

<a id="site-28fb248cf47352"></a> `rasClientRun`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientRunConns(client), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L543)

<a id="site-31a12695c7449f"></a> `rasClientRun`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientRunComms(client), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L551)

<a id="site-18e37c194e7242"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L593)

<a id="site-0ebba783f91be1"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&auxRasPeers, nRasPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L658)

<a id="site-23d4ba65b021db"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L808)

<a id="site-2378b635a90544"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasNetSendCollReq(&collReq, &allDone, &client->coll), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L818)

<a id="site-776155d6911914"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L827)

<a id="site-140efa51d3c5fa"></a> `rasClientRunInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasNetSendCollReq(&collReq, &allDone, &client->coll), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L838)

<a id="site-7332f4e6bb3461"></a> `rasClientRunConns`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&peersBuf, missing), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L885)

<a id="site-2ea22b439ee609"></a> `rasClientRunConns`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L957)

<a id="site-bdb2d75ba8a8a8"></a> `rasClientRunConns`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasNetSendCollReq(&collReq, &allDone, &client->coll), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L967)

<a id="site-5f4f92286a9b99"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&auxComms, commsData->nComms), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1031)

<a id="site-2b635e29946657"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&auxCommRanks, maxCommSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1043)

<a id="site-85f8534f4c3ca8"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&peerIdxConv, coll->nPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1047)

<a id="site-9ebc831eaddd9d"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1059)

<a id="site-456468643cd6fe"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&valCounts, commsData->nComms), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1200)

<a id="site-d4b76a5daf6a03"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&peerNvmlDevs, coll->nPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1229)

<a id="site-7de894d657d360"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1268)

<a id="site-a39cd1181620ed"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&auxPeersBuf, nPeersMissing), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1287)

<a id="site-7487cde03d9134"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&auxPeersBuf, nRasDeadPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1350)

<a id="site-041339b652dc95"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1439)

<a id="site-93073ba9729225"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&collOpCounts, comm->commNRanks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1467)

<a id="site-cb6f8b71916c1e"></a> `rasClientRunComms`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasClientAllocMsg(&msg, msgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1681)

<a id="site-b0b6bb028b2878"></a> `rasOutAppend`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRealloc(&rasOutBuffer, rasOutBufferSize, newBufferSize), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1770)

<a id="site-d563d784de0a22"></a> `rasOutReset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&rasOutBuffer, RAS_OUT_INCREMENT), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/client_support.cc#L1808)

<a id="site-f98a1ca8d20c24"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_keys_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L69)

<a id="site-4840c520ded350"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_vals_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L70)

<a id="site-8b85b58e1da318"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_keys_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L71)

<a id="site-8fc56f94c611a3"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_vals_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L72)

<a id="site-bcb8be8875bc3b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L73)

<a id="site-2e20e97c9bd37d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L79)

<a id="site-3ec9249507a226"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_keys_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L81)

<a id="site-32777b2b3fd4fc"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_vals_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L82)

<a id="site-6c6bb99e0cebb9"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_keys_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L83)

<a id="site-df883f6f9a4f15"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_vals_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L84)

<a id="site-969a5c5eefb83d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique_by_key_custom_policy_hub.cu#L85)

<a id="site-76bf606f02c7f2"></a> `test_with_default_type_traits`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda_sv.data() == host_sv.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.deduct.pass.cpp#L37)

<a id="site-07fc0a63e543f2"></a> `test_with_default_type_traits`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda_sv.size() == host_sv.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.deduct.pass.cpp#L38)

<a id="site-91427db96f197e"></a> `test_with_custom_type_traits`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda_sv.data() == host_sv.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.deduct.pass.cpp#L78)

<a id="site-2aad1e0440a179"></a> `test_with_custom_type_traits`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda_sv.size() == host_sv.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/strings/std_interop/string.view.deduct.pass.cpp#L79)

<a id="site-eba8b3f8147499"></a> `_TestStableSortWithLargeKeys`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_large.cu#L11)

<a id="site-95763a7c1b6d57"></a> `_TestStableSortWithLargeKeys`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_large.cu#L19)

<a id="site-0ba585f75eb7b7"></a> `_TestStableSortWithLargeKeys`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_large.cu#L24)

<a id="site-e8c1d2027d6036"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(file_ref.get() == file.get())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile_ref.cu#L38)

<a id="site-4db7d414c81556"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(cudax::cufile_ref{file}.get() == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile_ref.cu#L62)

<a id="site-0834e78dcf4054"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(cudax::cufile_ref{file}.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/cufile_ref.cu#L66)

<a id="site-6587c7394e8f4b"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L18)

<a id="site-8bf549dea4902e"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L19)

<a id="site-cc91509867080b"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L39)

<a id="site-4c52706da273f5"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(default_constructed.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L26)

<a id="site-a5673f7475f284"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*default_constructed == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L27)

<a id="site-833d27aec7744d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_zero_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L32)

<a id="site-7c713e11c225e6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*in_place_zero_initialization == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L33)

<a id="site-ce89e1a0902138"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L38)

<a id="site-64d63223ab3024"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*in_place_initialization == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L39)

<a id="site-f63edd80225ccd"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(init_list_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L44)

<a id="site-35d8acec171029"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*init_list_initialization == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L45)

<a id="site-726ed38ad189bf"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!in_place_zero_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L50)

<a id="site-6334226f895da9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_zero_initialization.error() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L51)

<a id="site-d98fe734fdd903"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!in_place_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L56)

<a id="site-a36d48ee1063ff"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L57)

<a id="site-1ccdd0ec9638de"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!init_list_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L62)

<a id="site-0984cbffff8c24"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(init_list_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L63)

<a id="site-98a65a9f43dfc2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L68)

<a id="site-7946dfe49d4f8b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*value_initialization == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L69)

<a id="site-07abb24a017c3b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L75)

<a id="site-22de348010bc17"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L76)

<a id="site-25041e31e4c936"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L82)

<a id="site-3f897528d71e12"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L83)

<a id="site-ae540765bf71e7"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/expected/device_only_types.pass.cpp#L90)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
