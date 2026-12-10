# PORTABLE · 库调用的实际操作数（28）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-09524f8f155d0d"></a> `TestForEachNDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L130)

<a id="site-b37b4dacae13f4"></a> `TestForEachSimpleAnySystem`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L136)

<a id="site-97a447f8d1c5c8"></a> `TestForEachSimpleAnySystem`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(output.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L139)

<a id="site-f1f838be184eb4"></a> `TestForEachSimpleAnySystem`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L144)

<a id="site-e08559af6df805"></a> `TestForEachSimpleAnySystem`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L145)

<a id="site-75053f58615ad4"></a> `TestForEachSimpleAnySystem`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result, thrust::make_counting_iterator(5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L146)

<a id="site-774d73762a1522"></a> `TestForEachNSimpleAnySystem`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L152)

<a id="site-f53681350512c0"></a> `TestForEachNSimpleAnySystem`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(output.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L155)

<a id="site-f4154d569c65b1"></a> `TestForEachNSimpleAnySystem`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L159)

<a id="site-2763b6b252b330"></a> `TestForEachNSimpleAnySystem`。用测试框架比较两个值相等。本处实参 `(output, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L160)

<a id="site-696827157acdaf"></a> `TestForEachNSimpleAnySystem`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result, thrust::make_counting_iterator(5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L161)

<a id="site-aece353f1980f7"></a> `TestForEach`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L170)

<a id="site-1a42c79a184d2a"></a> `TestForEach`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L177)

<a id="site-0e6c6becc0687e"></a> `TestForEach`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L179)

<a id="site-0e97f1e64366bb"></a> `TestForEach`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L180)

<a id="site-c4d479cd8a324c"></a> `TestForEach`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L191)

<a id="site-75ad7fabe79440"></a> `TestForEach`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, h_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L192)

<a id="site-4e63b9209cb8c2"></a> `TestForEach`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(d_result, d_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L193)

<a id="site-5f375634464807"></a> `TestForEachN`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L202)

<a id="site-43b20d0102d9cf"></a> `TestForEachN`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L209)

<a id="site-e7c1cf141029ad"></a> `TestForEachN`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L211)

<a id="site-c3c7eab7bbfbb7"></a> `TestForEachN`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L212)

<a id="site-92f5733a66a19e"></a> `TestForEachN`。用测试框架比较两个值相等。本处实参 `(h_output, d_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L223)

<a id="site-c8bbc8655343e2"></a> `TestForEachN`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, h_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L224)

<a id="site-597085f85f4ef1"></a> `TestForEachN`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(d_result, d_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L225)

<a id="site-5b540cf2cadf25"></a> `_TestForEachWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L249)

<a id="site-c882ea6f6b6bc5"></a> `_TestForEachWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L256)

<a id="site-96f783b6a0c67a"></a> `_TestForEachWithLargeTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L263)

<a id="site-dc292787e517c5"></a> `_TestForEachNWithLargeTypes`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L290)

<a id="site-31b77eb8c78d17"></a> `_TestForEachNWithLargeTypes`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<FixedVector<T, N>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L297)

<a id="site-494d0c708a0dd6"></a> `_TestForEachNWithLargeTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L304)

<a id="site-cb5611d333d77b"></a> `TestForEachWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L346)

<a id="site-13848af2472f7a"></a> `TestForEachWithBigIndexesHelper`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L348)

<a id="site-1c644179f84c66"></a> `TestForEachWithBigIndexesHelper`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(has_executed)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L351)

<a id="site-708c96e39cfe26"></a> `TestForEachWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(has_executed_h, true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L358)

<a id="site-e36f2e74f4ebe9"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L43)

<a id="site-6286b6bb5818fd"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L51)

<a id="site-98af382acdcc08"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L51)

<a id="site-357b759c553993"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L79)

<a id="site-73e8a22e0bfdf4"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L80)

<a id="site-7c212567ec6eb7"></a> `select_system`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<Systems>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/select_system.h#L81)

<a id="site-ffb37fc935ffdf"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(expected == value)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/tiled_loops.cu#L76)

<a id="site-22da02322b2c4f"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(checked)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/tiled_loops.cu#L83)

<a id="site-a64cee102f322e"></a> `ncclRmaProxyPutDescFromTask`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(allocMemCPUAccessible(&desc->readySeq, &desc->readySeqDev, 1, 0, &desc->readySeqGdrHandle, comm->memManager), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L50)

<a id="site-7a4c8d3dd9ecb0"></a> `ncclRmaProxyPutDescFromTask`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(allocMemCPUAccessible(&desc->doneSeq, &desc->doneSeqDev, 1, 0, &desc->doneSeqGdrHandle, comm->memManager), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L51)

<a id="site-fffbbb38b7c13e"></a> `ncclRmaProxyWaitDescFromTask`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(allocMemCPUAccessible(&desc->readySeq, &desc->readySeqDev, 1, 0, &desc->readySeqGdrHandle, comm->memManager), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L94)

<a id="site-0d442e59f935cb"></a> `ncclRmaProxyWaitDescFromTask`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(allocMemCPUAccessible(&desc->doneSeq, &desc->doneSeqDev, 1, 0, &desc->doneSeqGdrHandle, comm->memManager), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L95)

<a id="site-e3b97f80773cfe"></a> `ncclRmaProxyPutLaunch`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&batchParams, opsPerTask * nRmaTasksProxy))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L178)

<a id="site-61e2b65da32dcb"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, batchIdx, batchParams), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L190)

<a id="site-c4f6fd61bafdb4"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, batchIdx, batchParams + nRmaTasksProxy), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L191)

<a id="site-68a7440dc24ae1"></a> `ncclRmaProxyPutLaunch`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(task->ctx == ctx)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L198)

<a id="site-6016e3d0feb849"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&desc, 1), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L200)

<a id="site-0d75e64be2db11"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRmaProxyPutDescFromTask(comm, rmaProxyCtx, plan, task, desc), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L201)

<a id="site-15bb962868e198"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRmaProxyEnqueueNonPersistentDesc(rmaProxyCtx, peer, desc), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L228)

<a id="site-df927916996c61"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRmaProxyEnqueuePersistentDesc(rmaProxyCtx, peer, desc), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L230)

<a id="site-275ef90b0af0f3"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, opsPerTask*nRmaTasksProxy, batchParams), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L242)

<a id="site-3b0b6f9c5799cf"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, batchIdx, batchParams), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L244)

<a id="site-a06fc02f3bd64e"></a> `ncclRmaProxyPutLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, batchIdx, batchParams+nRmaTasksProxy), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L245)

<a id="site-25b6531009a294"></a> `ncclRmaProxyWaitLaunch`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(task->func == ncclFuncWaitSignal)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L273)

<a id="site-c4440a1a010623"></a> `ncclRmaProxyWaitLaunch`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(task->ctx == ctx)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L274)

<a id="site-3ff3cb95b17bb9"></a> `ncclRmaProxyWaitLaunch`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(plan->rmaArgs->nRmaTasksProxy == 1)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L275)

<a id="site-4b3676cef297c0"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&batchParams, task->npeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L284)

<a id="site-f00bd06ad613c2"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, opIdx, batchParams), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L296)

<a id="site-c0361c9f8152cc"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&batchParams, 3), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L300)

<a id="site-373bef2e041f15"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&desc, 1), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L301)

<a id="site-ae08fed9005a54"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRmaProxyWaitDescFromTask(comm, rmaProxyCtx, plan, task, desc), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L302)

<a id="site-c3c5604ca592d1"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclRmaProxyEnqueuePersistentDesc(rmaProxyCtx, comm->rank, desc), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L323)

<a id="site-7bb339a395745b"></a> `ncclRmaProxyWaitLaunch`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCuStreamBatchMemOp(stream, opIdx, batchParams), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L326)

<a id="site-a37cf7852bc41a"></a> `ncclRmaProxyReclaimPersistDescs`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyDestroyDescPersistent(comm, desc))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L366)

<a id="site-3a1c190f7f6661"></a> `ncclRmaProxyReclaimPlan`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRmaProxyReclaimPersistDescs(proxyState, plan))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/rma/rma_proxy_launch.cc#L394)

<a id="site-51259724c2662f"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!default_constructed.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L24)

<a id="site-f093f4360e4b9e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_zero_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L30)

<a id="site-085f2961218f83"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*in_place_zero_initialization == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L31)

<a id="site-260c078c905bbd"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(in_place_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L37)

<a id="site-03103ce8aa3545"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*in_place_initialization == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L38)

<a id="site-9d89aa8e7a7a86"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value_initialization.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L43)

<a id="site-350b5af85f5180"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*value_initialization == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L44)

<a id="site-5785f5e937d613"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L50)

<a id="site-ba7cf6c524b635"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L51)

<a id="site-4626262233106d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L57)

<a id="site-449308c6c0e811"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L58)

<a id="site-e72ebf2ae923e6"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L66)

<a id="site-21a90d7420c884"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L67)

<a id="site-48def69a6064ed"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L74)

<a id="site-4b9394528c579f"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L75)

<a id="site-31d02ebc0c217d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L82)

<a id="site-8c5e6936fda7dc"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!dest.has_value())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L89)

<a id="site-8dcb00ad0bd124"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs == rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L95)

<a id="site-7e87def65fb2af"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs != rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L96)

<a id="site-2bda9b3886ba81"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs < rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L97)

<a id="site-07ed0cb609076d"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(lhs <= rhs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L98)

<a id="site-50f3d521a2c2d2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs > rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L99)

<a id="site-ba226b3d0d8a92"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!(lhs >= rhs))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L100)

<a id="site-5eb5d2195a7dca"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt == host_only_type{val})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L105)

<a id="site-a983c30c949f6c"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{val} == opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L106)

<a id="site-df39ded7be7ba2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt != host_only_type{other_val})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L107)

<a id="site-e8619ea94d48a2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{other_val} != opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L108)

<a id="site-13deae264db881"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt < host_only_type{other_val})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L110)

<a id="site-c738f02f960e12"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{7} < opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L111)

<a id="site-ff3390b7a06ce9"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt <= host_only_type{other_val})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L112)

<a id="site-1bdb41d257ac43"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{7} <= opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L113)

<a id="site-081b55b01d2742"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt > host_only_type{7})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L115)

<a id="site-71a96523732855"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{other_val} > opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L116)

<a id="site-66e3e39063452b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(opt >= host_only_type{7})`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L117)

<a id="site-1060908a404418"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(host_only_type{other_val} >= opt)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L118)

<a id="site-5bcffa5a19fcc8"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*lhs == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L125)

<a id="site-ab93c78e7ad544"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*rhs == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L126)

<a id="site-ae18aec8e4b3e4"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*lhs == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L129)

<a id="site-238f0da590e4da"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*rhs == 1337)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/utilities/optional/host_only_types.pass.cpp#L130)

<a id="site-a05963505e759b"></a> `contiguous_storage<T, Alloc>::uninitialized_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/contiguous_storage.inl#L187)

<a id="site-7c257073e086e6"></a> `contiguous_storage<T, Alloc>::uninitialized_copy_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/contiguous_storage.inl#L206)

<a id="site-1007c3a2cdc59a"></a> `TestMergeKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L35)

<a id="site-c97e941ffa153c"></a> `TestMergeKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L55)

<a id="site-ff15c31e370233"></a> `TestMergeKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L56)

<a id="site-b186a0807a26a0"></a> `TestMergeKeyValue`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L58)

<a id="site-f81887c39ca714"></a> `TestMergeKeyValue`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L59)

<a id="site-07a47db74b8671"></a> `TestMergeKeyValue`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L64)

<a id="site-56cce0bf91694a"></a> `TestMergeKeyValue`。用测试框架比较两个值相等。本处实参 `(true, h_end == h_result.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L65)

<a id="site-1d3758380e8b2e"></a> `TestMergeKeyValue`。用测试框架比较两个值相等。本处实参 `(true, d_end == d_result.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L66)

<a id="site-98162ae09eb15f"></a> `is_normal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<double>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_power_law_distribution.cu#L17)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
