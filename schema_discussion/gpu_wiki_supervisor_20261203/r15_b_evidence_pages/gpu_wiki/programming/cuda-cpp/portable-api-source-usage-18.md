# PORTABLE · 库调用的实际操作数（18）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-664f5188e2b6a8"></a> `TestReplaceCopyIfToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L452)

<a id="site-1c58329401b80e"></a> `TestReplaceCopyIfToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L453)

<a id="site-09498ab87f5caf"></a> `TestReplaceCopyIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L456)

<a id="site-488c1e93c6449c"></a> `TestReplaceCopyIfToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L459)

<a id="site-7ba667280246c7"></a> `TestReplaceCopyIfToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L463)

<a id="site-b54e42ac4cf027"></a> `TestReplaceCopyIfToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L464)

<a id="site-1086e4a01b8a51"></a> `TestReplaceCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L471)

<a id="site-183d342d0e599e"></a> `TestReplaceCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L472)

<a id="site-fa38da9741a8a6"></a> `TestReplaceCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L474)

<a id="site-f597e9de357322"></a> `TestReplaceCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L475)

<a id="site-8c07a05ded0a30"></a> `TestReplaceCopyIfStencil`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L477)

<a id="site-2be290d186af75"></a> `TestReplaceCopyIfStencil`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L478)

<a id="site-c80188d5aac409"></a> `TestReplaceCopyIfStencilToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L491)

<a id="site-0c8fdf20ec8f68"></a> `TestReplaceCopyIfStencilToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L492)

<a id="site-329191c12eda10"></a> `TestReplaceCopyIfStencilToDiscardIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L494)

<a id="site-25e69421da693c"></a> `TestReplaceCopyIfStencilToDiscardIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L495)

<a id="site-709c11e8d59ac7"></a> `TestReplaceCopyIfStencilToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L498)

<a id="site-09cea54908b05f"></a> `TestReplaceCopyIfStencilToDiscardIterator`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L501)

<a id="site-25a34381b7ae85"></a> `TestReplaceCopyIfStencilToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L505)

<a id="site-9fa9ebd76c7419"></a> `TestReplaceCopyIfStencilToDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L506)

<a id="site-4f306ef70bcea4"></a> `assign_value`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(dst)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L76)

<a id="site-d6659d966b0815"></a> `assign_value`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(src)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L76)

<a id="site-4d88b438669379"></a> `assign_value`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(dst)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L110)

<a id="site-810eaa08f4cf33"></a> `assign_value`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(src)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L110)

<a id="site-e9357e61468981"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamAcquire(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false, &deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L25)

<a id="site-18fb3e8719a6f4"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(sharedRes->peers + channelId, sharedRes->tpNRanks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L32)

<a id="site-523da5dd0d4849"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaCallocAsync(sharedRes->devPeers + channelId, sharedRes->tpNRanks, deviceStream, comm->memManager, ncclMemOffload))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L43)

<a id="site-654b0a9f764791"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaCallocAsync(&channel->devPeers, nPeers, deviceStream, comm->memManager, ncclMemOffload))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L46)

<a id="site-c984fa237c455e"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&channel->devPeersHostPtr, nPeers))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L48)

<a id="site-db370d1159b0e9"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaMemcpyAsync((uintptr_t*)(channel->devPeers + r), (uintptr_t*)&addr, 1, deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L51)

<a id="site-ec9626406a00b8"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaCallocAsync(&channel->devRingUserRanks, nRanks, deviceStream, comm->memManager, ncclMemOffload))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L58)

<a id="site-69818f985cde4b"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamRelease(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L62)

<a id="site-556d4e139436e7"></a> `initChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamSynchronize(&sharedRes->deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L63)

<a id="site-8a20195f91fe7c"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(initChannel(comm, channelId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L76)

<a id="site-0a3da8e63d1e55"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamAcquire(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false, &deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L78)

<a id="site-969cc60142c4cb"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaMemcpyAsync((uintptr_t*)(channel->devPeers + comm->nRanks + 1 + r), (uintptr_t*)&addr, 1, deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L89)

<a id="site-38aab41bee44c2"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&channel->nvlsPeers, nvlsRanks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L94)

<a id="site-3376e17293eccd"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaCallocAsync(&channel->nvlsDevPeers, nvlsRanks, deviceStream, comm->memManager))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L95)

<a id="site-3376d9908cf732"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaMemcpyAsync((uintptr_t*)(channel->devPeers + comm->nRanks + 1 + r), (uintptr_t*)&addr, 1, deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L99)

<a id="site-bcfaf320ff0351"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamRelease(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L105)

<a id="site-57a36125c851b4"></a> `initNvlsChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamSynchronize(&sharedRes->deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L106)

<a id="site-df54364ac7f0b0"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(initChannel(comm, channelId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L121)

<a id="site-6c23dd20fe9a68"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamAcquire(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false, &deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L123)

<a id="site-63f4f687a8f874"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaMemcpyAsync((uintptr_t*)(channel->devPeers + comm->nRanks), (uintptr_t*)&addr, 1, deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L130)

<a id="site-863bfb524bfcd3"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&channel->collnetPeers, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L134)

<a id="site-05c30ff4e0a717"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaCallocAsync(&channel->collnetDevPeers, 1, deviceStream, comm->memManager))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L135)

<a id="site-0844460fb2fa67"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCudaMemcpyAsync((uintptr_t*)(channel->devPeers + comm->nRanks), (uintptr_t*)&addr, 1, deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L138)

<a id="site-039097bbac2293"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamRelease(ncclCudaGraphNone(comm->config.graphUsageMode), &sharedRes->deviceStream, /*concurrent=*/false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L143)

<a id="site-907031d95e2267"></a> `initCollnetChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrongStreamSynchronize(&sharedRes->deviceStream))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L144)

<a id="site-f8ae23e142b54a"></a> `freeChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(peer->send[b].transportComm->free(comm, peer->send+b))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L163)

<a id="site-abe2bc22e7c775"></a> `freeChannel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(peer->recv[b].transportComm->free(comm, peer->recv+b))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L164)

<a id="site-c50de65a48142d"></a> `TestSetSymmetricDifferenceByKeyDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_key.end(), end.first)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L30)

<a id="site-d2bf79fe320196"></a> `TestSetSymmetricDifferenceByKeyDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result_val.end(), end.second)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L31)

<a id="site-f473dba2b91686"></a> `TestSetSymmetricDifferenceByKeyDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref_key, result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L32)

<a id="site-caceca0c1abf22"></a> `TestSetSymmetricDifferenceByKeyDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref_val, result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L33)

<a id="site-329138c35d15f0"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L40)

<a id="site-ce4ea34ed8e071"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L41)

<a id="site-32630689d543d3"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L42)

<a id="site-4db1c6144a41fe"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L47)

<a id="site-57cb96c865cc98"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L48)

<a id="site-d61b4c4902c8e0"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L50)

<a id="site-27d64669bd64dc"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L51)

<a id="site-594cd135b9496b"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L53)

<a id="site-149fbfc3099f96"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L54)

<a id="site-f0c2a46d197ede"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L57)

<a id="site-5a462aafb38245"></a> `TestSetSymmetricDifferenceByKeyDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L58)

<a id="site-e761dbe7c3b8bc"></a> `TestSetSymmetricDifferenceByKeyDescending`。用测试框架比较两个值相等。本处实参 `(h_result_key, d_result_key)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L90)

<a id="site-b7cffe9d8adfe2"></a> `TestSetSymmetricDifferenceByKeyDescending`。用测试框架比较两个值相等。本处实参 `(h_result_val, d_result_val)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L91)

<a id="site-f5afa399827640"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L161)

<a id="site-363738a5566640"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_range_offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L267)

<a id="site-69829d3c96e252"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_or(&t, T(2)) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L40)

<a id="site-0bbd7f9ce26d97"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_or(&t, T(2)) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_or.pass.cpp#L48)

<a id="site-fbd777b497e911"></a> `TestSetUnionDescendingSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(result.end(), end)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L20)

<a id="site-13417507391779"></a> `TestSetUnionDescendingSimple`。用测试框架比较两个值相等。本处实参 `(ref, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L21)

<a id="site-3023abe262c6bc"></a> `TestSetUnionDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L28)

<a id="site-defa6dca52d416"></a> `TestSetUnionDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L29)

<a id="site-9778e77d8b00cf"></a> `TestSetUnionDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L30)

<a id="site-480c6df21efb2c"></a> `TestSetUnionDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L35)

<a id="site-4b1445e7effd4e"></a> `TestSetUnionDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L36)

<a id="site-f4dfda4695c8a3"></a> `TestSetUnionDescending`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L38)

<a id="site-3ef6f3e7b0151b"></a> `TestSetUnionDescending`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L39)

<a id="site-f0200a623ad932"></a> `TestSetUnionDescending`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L53)

<a id="site-cb23656b8c80ed"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L506)

<a id="site-3c65dce1b92710"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L507)

<a id="site-f0b65abf9c28cf"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L515)

<a id="site-afd2dbf1aee8fc"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L516)

<a id="site-9d73990b20317e"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L520)

<a id="site-f2e6c4978d5bae"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L525)

<a id="site-1cbf748f586401"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L526)

<a id="site-8778232d407df9"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L530)

<a id="site-eeb4c722a389d3"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L535)

<a id="site-91405b7466ef98"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L536)

<a id="site-ca7ad17d5ed0e9"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L540)

<a id="site-e2b190aac11f33"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L541)

<a id="site-70dd20d651cf35"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L555)

<a id="site-8cd9f8af9c8f16"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L565)

<a id="site-6d2723dab099ec"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L573)

<a id="site-4b3b04454b5e7f"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L578)

<a id="site-35f456b1a32391"></a> `assert_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L584)

<a id="site-bb1120e720636b"></a> `assert_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L588)

<a id="site-560eaf670540be"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L603)

<a id="site-f61363286e9c66"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L604)

<a id="site-ea71adafb82525"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L615)

<a id="site-36e98e5889de3f"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L616)

<a id="site-49a9ee94109c33"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L622)

<a id="site-3a1e7ef1fc3f1b"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L628)

<a id="site-01cc35e9823f46"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L629)

<a id="site-a992330800f780"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L635)

<a id="site-00d3184fcda6a8"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L641)

<a id="site-aebe29483d1e5a"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L642)

<a id="site-1a3db3743b5bda"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L648)

<a id="site-27162a7de8cae2"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L649)

<a id="site-5053a44731c348"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L667)

<a id="site-41773db5bfdee7"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L680)

<a id="site-ce20d8d4860a0f"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L691)

<a id="site-c9a70c7daf6cbb"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L698)

<a id="site-7d512af81ce3d7"></a> `assert_almost_equal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T, Alloc2>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L705)

<a id="site-685999166de310"></a> `assert_almost_equal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T, Alloc1>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L711)

<a id="site-21462c7b8b68ef"></a> `test`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `((ValueType) ts.begin()[0], ValueType(0, 11))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L15)

<a id="site-c3aa38dccc3d84"></a> `test`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `((ValueType) ts.begin()[1], ValueType(2, 11))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/trivial_sequence.cu#L16)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
