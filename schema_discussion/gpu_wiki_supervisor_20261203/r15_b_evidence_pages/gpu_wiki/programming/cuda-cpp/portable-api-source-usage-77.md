# PORTABLE · 库调用的实际操作数（77）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-4adffedc39f0cc"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&treeToParent, nNodes*MAXCHANNELS), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L388)

<a id="site-96ba961735f92c"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&treeToChild0, nNodes*MAXCHANNELS), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L389)

<a id="site-8abf22832364bb"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&treeToChild1, nNodes*MAXCHANNELS), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L390)

<a id="site-7f4c24d3e84f22"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&nvlsHeads, nNodes*MAXCHANNELS), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L391)

<a id="site-ebdab9e9e9129a"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(connectRings(comm, ringRecv, ringSend, ringPrev, ringNext), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L437)

<a id="site-ffe589ae1a2200"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(connectTrees(comm, treeToParent, treeToChild0, treeToChild1, treePatterns), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L438)

<a id="site-26aa9fb347e9e7"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(connectCollNet(comm, graphs[NCCL_ALGO_COLLNET_DIRECT]), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L469)

<a id="site-4806fcbc5b19eb"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(connectNvls(comm, nvlsHeads, minHeadNum), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L501)

<a id="site-47ece8beddf541"></a> `ncclTopoPostset`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclBuildRings(nChannels, rings, comm->rank, comm->nRanks, ringPrev, ringNext), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/connect.cc#L509)

<a id="site-faa943eeb3584a"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L22)

<a id="site-d50973fa6f94ae"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L23)

<a id="site-c277687172d21f"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L25)

<a id="site-eec7de3e3ae9b8"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/by_key.cuh#L26)

<a id="site-ed5a1191ed7296"></a> `device_accessor_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMalloc(&device_ptr, 4) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_accessor/device_accessor.pass.cpp#L21)

<a id="site-848de90ac2ea0b"></a> `device_accessor_test`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&device_ptr, 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_accessor/device_accessor.pass.cpp#L21)

<a id="site-9570ab5484afb7"></a> `device_accessor_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaMallocManaged(&managed_ptr, 4) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_accessor/device_accessor.pass.cpp#L22)

<a id="site-fab9b6c39df7e7"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(device_accessor_test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_accessor/device_accessor.pass.cpp#L32)

<a id="site-b4db1a6708ff43"></a> `ncclProfilerPluginLoad`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclClosePluginLib(profilerPluginLib, ncclPluginTypeProfiler))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L108)

<a id="site-db320bb19078a2"></a> `ncclProfilerPluginUnload`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclClosePluginLib(profilerPluginLib, ncclPluginTypeProfiler))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L120)

<a id="site-ee895465d48add"></a> `proxyProfilerConnect`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclProxyConnect(comm, TRANSPORT_PROFILER, 0, comm->rank, &comm->profiler.sendProxyConn[c]), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L708)

<a id="site-10b6bd84d41f6f"></a> `proxyProfilerConnect`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclProxyCallBlocking(comm, &comm->profiler.sendProxyConn[c], ncclProxyMsgConnect, NULL, 0, NULL, 0), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L709)

<a id="site-e3939759b17a3d"></a> `proxyProfilerConnect`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclProxyConnect(comm, TRANSPORT_PROFILER, 0, comm->rank, &comm->profiler.recvProxyConn[c]), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L710)

<a id="site-2696b6f1b50e9a"></a> `proxyProfilerConnect`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclProxyCallBlocking(comm, &comm->profiler.recvProxyConn[c], ncclProxyMsgConnect, NULL, 0, NULL, 0), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler.cc#L711)

<a id="site-520c6e75a7d65a"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_and_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L40)

<a id="site-61145f2e4e9eaf"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_and_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_and_explicit.pass.cpp#L48)

<a id="site-b2917a7b1a7870"></a> `select`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L95)

<a id="site-2672a39d9108ab"></a> `select`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L96)

<a id="site-b282893637aed7"></a> `select`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<offset_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L97)

<a id="site-409c227faf2af1"></a> `select`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L101)

<a id="site-746af05fd21ae4"></a> `select`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L103)

<a id="site-8c0ec20dcd7eca"></a> `select`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L104)

<a id="site-d235d358031060"></a> `select`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(flags.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L105)

<a id="site-b5e804d29ff48d"></a> `select`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(num_selected.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L106)

<a id="site-bdc23470e2da58"></a> `select`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L118)

<a id="site-bfc8a3d050e938"></a> `select`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L119)

<a id="site-04df8b75c48959"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(select, NVBENCH_TYPE_AXES(fundamental_types, select_offset_types, is_in_place))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L148)

<a id="site-d79f48c7aa9d12"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(source[0] == 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L39)

<a id="site-e9ff278508afc2"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest[0] == 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L40)

<a id="site-46e903481b1a10"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(source[1] == 24)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L44)

<a id="site-dc6c39d07c2f74"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest[1] == 24)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L45)

<a id="site-00776598c52308"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(source[2] == 36)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L49)

<a id="site-6f3daa2677d61a"></a> `test_consumer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest[2] == 36)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_producer_consumer.pass.cpp#L50)

<a id="site-6dd18d51fd0442"></a> `main`。释放对应分配的设备指针。本处实参 `(0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/03_visualize_layout/visualize_layout.cpp#L144)

<a id="site-0ec0b0e91dde1a"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L18)

<a id="site-f1338250d19da3"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L19)

<a id="site-05bf991ebd4615"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L39)

<a id="site-f4bcbaa9f3e59b"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L40)

<a id="site-a1e7dc55db820d"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L57)

<a id="site-a00a0100a81978"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L60)

<a id="site-3a2356855071c7"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L60)

<a id="site-b003e96dc133e5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L93)

<a id="site-e0e45887087ef4"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L110)

<a id="site-79b87848841b43"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L113)

<a id="site-2ec00c703c1c24"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L113)

<a id="site-008a5e6df07abe"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L114)

<a id="site-ab6fef5faf66b3"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L114)

<a id="site-1617024880e605"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L115)

<a id="site-f67a8960ea7804"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L115)

<a id="site-e0ea4dc3f2ad72"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L116)

<a id="site-759f4539d66ed5"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L116)

<a id="site-f37597d33e75b4"></a> `TestTransformIfUnaryDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L155)

<a id="site-bdf9a840949bb7"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L176)

<a id="site-4f1e17da0c02be"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L179)

<a id="site-5e39776faf8a99"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L179)

<a id="site-8e0653f8b133d5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L215)

<a id="site-94149ed204c067"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L232)

<a id="site-b9d5b404a5be54"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L235)

<a id="site-490d8176c7d107"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L235)

<a id="site-37f3ecf59ee341"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L236)

<a id="site-6678f65d525712"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L236)

<a id="site-2e4bdcd9fb33b0"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L237)

<a id="site-66b5d3fa97ad64"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L237)

<a id="site-98b5a3418849ad"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L238)

<a id="site-afee14cd488fa0"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L238)

<a id="site-84ab91909de159"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L294)

<a id="site-8e516248623ed2"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L324)

<a id="site-33760a7177e6ef"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L327)

<a id="site-85a3ee4bea8c9e"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L327)

<a id="site-bae3ec43ca8fd3"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L328)

<a id="site-89d60b2a35921f"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L328)

<a id="site-4e198e72270973"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L329)

<a id="site-97a98f80ec671f"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L329)

<a id="site-0d4602b69e4af2"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L330)

<a id="site-f7aed6123fdfef"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L330)

<a id="site-b897b93cc06694"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L331)

<a id="site-44c492166d026a"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L331)

<a id="site-96d0ea151e8d19"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L343)

<a id="site-0b7b641bc5e9d7"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L344)

<a id="site-6f1b5701be84c9"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L346)

<a id="site-b3207d7d7c0f7a"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L347)

<a id="site-93730fa3588ec6"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L361)

<a id="site-af3fa96898dba2"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L362)

<a id="site-76b2097e333abf"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L365)

<a id="site-1888fe2e355222"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L368)

<a id="site-d5274d780a6306"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L391)

<a id="site-9310343a5744e4"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L392)

<a id="site-20f9ff66955dc4"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L394)

<a id="site-55e98fa22f5431"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L395)

<a id="site-fada9163bcc2c3"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L406)

<a id="site-21cc6bdf253b77"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L407)

<a id="site-907f58823c24ab"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L436)

<a id="site-d0d6092f4ef0f5"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L437)

<a id="site-604c663cfeb9a1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L439)

<a id="site-2e4772d16279c5"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L440)

<a id="site-d8263504102112"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L454)

<a id="site-ce86ec724edd8c"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L455)

<a id="site-2712ebdaa409f9"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L456)

<a id="site-54b1e0c879d8c4"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L458)

<a id="site-c85d73f0add2de"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L459)

<a id="site-7f2dfda3ae1372"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L460)

<a id="site-ff28c46e61b7a6"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L477)

<a id="site-392d3551139d2f"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L478)

<a id="site-53568826477992"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L480)

<a id="site-c2da1acff9eec0"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L481)

<a id="site-88c4418a47eca9"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L487)

<a id="site-64b362efb29ea1"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L495)

<a id="site-ff2f6fe7774a6c"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L511)

<a id="site-a4efe77a98f3f8"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L512)

<a id="site-489135e234e5e2"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L513)

<a id="site-0df27b6355f9fc"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L514)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
