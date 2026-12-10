# PORTABLE · 库调用的实际操作数（68）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-1a0981db1af27b"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_two, ::cuda::std::max(two_and_two, two_and_three))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L59)

<a id="site-44faae9117499a"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_three, ::cuda::std::max(two_and_three, two_and_two))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L60)

<a id="site-e0a4a3730a2ab3"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_two, ::cuda::std::max(two_and_two, two_and_three, ::cuda::std::less<KV>()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L62)

<a id="site-b42b3b077ea700"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_three, ::cuda::std::max(two_and_three, two_and_two, ::cuda::std::less<KV>()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L63)

<a id="site-44bf89f65be3ed"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_two, ::cuda::std::max(two_and_two, two_and_three, ::cuda::std::greater<KV>()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L65)

<a id="site-283423ce594734"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(two_and_three, ::cuda::std::max(two_and_three, two_and_two, ::cuda::std::greater<KV>()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_and_max.cu#L66)

<a id="site-8faedc5c4ca641"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[0] == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L36)

<a id="site-d5efee39427f71"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[1] == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L37)

<a id="site-cb1d642618ca07"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[2] == 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L38)

<a id="site-53e5be1e6e134e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[3] == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L39)

<a id="site-53ab450eff153f"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[4] == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L40)

<a id="site-2b6cd32f80601d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(mdC[5] == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/default_accessor/accessor.restrict.functional.pass.cpp#L41)

<a id="site-46a7baf7ca2e92"></a> `initialize`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_keys, h_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L62)

<a id="site-37dc77cce3cd3d"></a> `initialize`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_reference_keys, h_reference_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L63)

<a id="site-4fa4bd639131a5"></a> `sort_unordered_results`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L70)

<a id="site-3a59d235705214"></a> `sort_unordered_results`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L70)

<a id="site-a88f4b93f3f6d3"></a> `sort_unordered_results`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L71)

<a id="site-6d05e1f9a4aaec"></a> `sort_unordered_results`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L71)

<a id="site-5522715f51499e"></a> `sort_unordered_results`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(h_res_keys.begin(), h_res_values.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L73)

<a id="site-4cf948555e72f0"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L106)

<a id="site-b227e27ebab594"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L107)

<a id="site-61f1b6cb8f969d"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L108)

<a id="site-ff0ec6a243bf5c"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L109)

<a id="site-bbf228be51c4c4"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L110)

<a id="site-97caeb0c5d10b2"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L111)

<a id="site-b3903526f0ff86"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L122)

<a id="site-1fe66cc4b33c3f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L123)

<a id="site-adeb00bd183354"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L124)

<a id="site-bc5125b494347b"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L125)

<a id="site-e57e2402e2f3d6"></a> `main`。创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L136)

<a id="site-a139d7665dd944"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L155)

<a id="site-e609ee17a0ee51"></a> `main`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L156)

<a id="site-f61ca032b62342"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minimal_custom_backend.cu#L41)

<a id="site-37c816c2ccc2c8"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L186)

<a id="site-c01ed9ff59400c"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L187)

<a id="site-5d326a142fea20"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/range_view.cu#L188)

<a id="site-9b23eed6168604"></a> `ncclDebugLog`。查询当前 host 线程所选 device。本处实参 `(&cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/debug.cc#L383)

<a id="site-3a32c50cc64dd3"></a> `ncclRmaProxyPollNonPersistCompletion`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin->test(ctx->ginCollComm, inProgressDesc->putSignal.request, &done))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L22)

<a id="site-35749b59c8e613"></a> `ncclRmaProxyPollNonPersistCompletion`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyDestroyDescNonPersistent(inProgressDesc))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L31)

<a id="site-a49b3ab0cf9e82"></a> `ncclRmaProxyFlushNicGpuPath`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin->iput(ctx->ginCtx, 0, flushOff, ctx->flushBufMhandle, sizeof(uint64_t), flushOff, ctx->flushBufMhandle, ctx->comm->rank, &request))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L92)

<a id="site-8f1ecb2b02967a"></a> `ncclRmaProxyFlushNicGpuPath`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin->test(ctx->ginCollComm, request, &done))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L96)

<a id="site-2eb800ba857ff7"></a> `ncclRmaProxyPollPersistDesc`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGin->test(ctx->ginCollComm, desc->putSignal.request, &done))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L135)

<a id="site-9ea7fb629a0300"></a> `ncclRmaProxyPollPersistDesc`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyFlushNicGpuPath(ncclGin, ctx))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L168)

<a id="site-cbe2d091745b78"></a> `ncclRmaProxyProgress`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyPollNonPersistCompletion(ncclGin, ctx, i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L196)

<a id="site-506cff45da3e4b"></a> `ncclRmaProxyProgress`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyPollNonPersistDesc(ncclGin, ctx, i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L199)

<a id="site-28c132730d6804"></a> `ncclRmaProxyProgress`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyPollPersistDesc(ncclGin, ctx, i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_progress.cc#L202)

<a id="site-948b4d606a65f6"></a> `pairs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<key_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L77)

<a id="site-21155e8ce443a9"></a> `pairs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<key_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L78)

<a id="site-2ff555945c98fc"></a> `pairs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<value_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L79)

<a id="site-40aa88c99fb5d8"></a> `pairs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<value_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L80)

<a id="site-be1acb7a76fa7a"></a> `pairs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_buffer_1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L82)

<a id="site-403d596181ed14"></a> `pairs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_buffer_2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L83)

<a id="site-db02ab5cafe17d"></a> `pairs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_buffer_1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L84)

<a id="site-66eb508e532768"></a> `pairs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_buffer_2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L85)

<a id="site-f3d95e23d7c471"></a> `pairs`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L107)

<a id="site-9b3e89f75dd77b"></a> `pairs`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L108)

<a id="site-5d4b83c4270693"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(pairs, NVBENCH_TYPE_AXES(key_types, value_types, offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L142)

<a id="site-220baf7212157d"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_or_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L40)

<a id="site-d5b2a2631dcb1f"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_or_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or_explicit.pass.cpp#L48)

<a id="site-34d8c7ad707395"></a> `test_is_done`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref.is_done())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L27)

<a id="site-ae23c915bcb43c"></a> `test_is_done`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref.is_done())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L34)

<a id="site-d5dae84adae05c"></a> `test`。创建 CUDA 流供后续提交。本处实参 `(&stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L41)

<a id="site-c3dc8c369f8c9b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaStreamCreate(&stream) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L41)

<a id="site-a9cb228aa73963"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cudaStreamDestroy(stream) == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L44)

<a id="site-dced33193408ae"></a> `test`。回收已创建的流句柄。本处实参 `(stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.is_done.pass.cpp#L44)

<a id="site-3d7ed32c755e5d"></a> `TestSetDifferenceDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result.end(), end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L21)

<a id="site-53a803426a1d57"></a> `TestSetDifferenceDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L22)

<a id="site-b2904fcf0d263c"></a> `TestSetDifferenceDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L29)

<a id="site-a63dcf9d88d8a7"></a> `TestSetDifferenceDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L30)

<a id="site-ab5663485d7bb6"></a> `TestSetDifferenceDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L31)

<a id="site-3a994681a82d51"></a> `TestSetDifferenceDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L36)

<a id="site-e27de07fb0c1f5"></a> `TestSetDifferenceDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L37)

<a id="site-b4edc084c3d69a"></a> `TestSetDifferenceDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L39)

<a id="site-240c2429ce534e"></a> `TestSetDifferenceDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L40)

<a id="site-72f0de8dbee0fa"></a> `TestSetDifferenceDescending`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L54)

<a id="site-6f8060adccc64b"></a> `TestEqualRangeOnStream`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/binary_search.cu#L12)

<a id="site-0025cdaf87dc59"></a> `TestEqualRangeOnStream`。用测试框架比较两个值相等。本处实参 `(5, ::cuda::std::distance(input.begin(), result.first))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/binary_search.cu#L21)

<a id="site-97a4e972e28836"></a> `TestEqualRangeOnStream`。用测试框架比较两个值相等。本处实参 `(6, ::cuda::std::distance(input.begin(), result.second))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/binary_search.cu#L22)

<a id="site-caef95286c9cb2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(atomic_flag_test_and_set(&f) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/atomic_flag_test_and_set.pass.cpp#L32)

<a id="site-5d3a5f237d03f2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(atomic_flag_test_and_set(&f) == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.flag/atomic_flag_test_and_set.pass.cpp#L39)

<a id="site-ecb60fcbebcff3"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(properties_with_value[i] == expected_with_value[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L99)

<a id="site-f683d348edf150"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(properties_without_value[i] == expected_without_value[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L106)

<a id="site-67c6b23e1bb277"></a> `test_resource_ref`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(properties_with_value2[i] == expected_with_value2[i])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L117)

<a id="site-88f448eab7495e"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(try_get_property(ref, property_with_value<int>{}).value() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L144)

<a id="site-88b5bb05389435"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(try_get_property(ref_empty, property_with_value<int>{}).value() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L145)

<a id="site-b5da3ce6dafe7e"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!try_get_property(ref, property_without_value<int>{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L146)

<a id="site-383cb3225d2114"></a> `test_empty_property_set`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!try_get_property(ref_empty, property_without_value<int>{}))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/resource_ref/properties.pass.cpp#L147)

<a id="site-4606ab52ce824d"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union_by_key.cu#L39)

<a id="site-72dd28d203e0bd"></a> `ncclOsInitialize`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(setCpuStackSize())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux.cc#L145)

<a id="site-f0fa02474bf11d"></a> `ncclOsSocketResetFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclOsSocketSetFlags(sock), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux.cc#L253)

<a id="site-53c04efdc9a2fb"></a> `socketConnectCheck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclOsSocketResetFd(sock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux.cc#L285)

<a id="site-a99182824d4c1b"></a> `TestStableSortByKeyDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L15)

<a id="site-ed84b91984a6a1"></a> `TestStableSortByKeyDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L20)

<a id="site-c6fde7fc10cf93"></a> `TestStableSortByKeyDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L32)

<a id="site-c04bf6592a8b0f"></a> `TestStableSortByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L35)

<a id="site-9b65d25d79c16a"></a> `TestStableSortByKeyDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L35)

<a id="site-da2515abde3a17"></a> `TestStableSortByKeyDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L37)

<a id="site-799e76816fcee2"></a> `TestStableSortByKeySimple`。用测试框架比较两个值相等。本处实参 `(unsorted_keys, sorted_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L77)

<a id="site-2ca9c68e54eb3c"></a> `TestStableSortByKeySimple`。用测试框架比较两个值相等。本处实参 `(unsorted_values, sorted_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L78)

<a id="site-5bb91493f0ae46"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L87)

<a id="site-c3898f8ce1bfc2"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L88)

<a id="site-6c93f7123ce23b"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L90)

<a id="site-e427dcef3bd9ea"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L91)

<a id="site-8d768da127a415"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L96)

<a id="site-0c9bd2507a149b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L97)

<a id="site-982d647e2a23ac"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L107)

<a id="site-e49da4094c5811"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L108)

<a id="site-b662abb346e677"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L110)

<a id="site-905e0cf6e513fd"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L111)

<a id="site-c6c3ca1bcc85f4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_keys, d_keys)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L116)

<a id="site-01d4a393bc742f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L117)

<a id="site-352f38614a0971"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(diff == dist)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/zip_iterator/host_stl.pass.cpp#L32)

<a id="site-62c75ae32d782b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/zip_iterator/host_stl.pass.cpp#L38)

<a id="site-4a1fd1b6121292"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/zip_iterator/host_stl.pass.cpp#L44)

<a id="site-3efc64053f031f"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter1 == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/zip_iterator/host_stl.pass.cpp#L50)

<a id="site-dc7053ff250e60"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_zero_initialization.error() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/host_only_types.pass.cpp#L24)

<a id="site-5dcc6ef8d91561"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/host_only_types.pass.cpp#L29)

<a id="site-5b28db577e56a6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/host_only_types.pass.cpp#L34)

<a id="site-572fb34e12d224"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(init_list_initialization.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/host_only_types.pass.cpp#L39)

<a id="site-1dcd2bdc201022"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.error() == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/unexpected/host_only_types.pass.cpp#L45)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
