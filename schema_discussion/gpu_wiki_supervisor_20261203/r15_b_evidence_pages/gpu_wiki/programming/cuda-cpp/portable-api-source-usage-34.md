# PORTABLE · 库调用的实际操作数（34）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-5d207cb8f5b622"></a> `proxyConnInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProxyNewConnection(connectionPool, &id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1459)

<a id="site-4b55c4924a0a77"></a> `proxyConnInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProxyGetConnection(connectionPool, id, connection))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1460)

<a id="site-c48b2fb31f98e2"></a> `proxyConnInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(proxyProgressInit(proxyState))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1476)

<a id="site-591d85d6229b3a"></a> `proxyQueryFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIpcSocketInit(&ipcSock, proxyState->tpRank, hash^1, proxyState->abortFlag), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1491)

<a id="site-759b42a8f147e2"></a> `proxyQueryFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIpcSocketSendMsg(&ipcSock, &rmtFd, sizeof(int), -1, rank, hash), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1492)

<a id="site-bb5048c1dc464e"></a> `proxyQueryFd`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIpcSocketClose(&ipcSock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1494)

<a id="site-814d4755fc2229"></a> `proxyGetFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIpcSocketInit(&ipcSock, proxyState->tpRank, hash^1, proxyState->abortFlag), ret, error)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1515)

<a id="site-8fe6fe1a506e15"></a> `proxyGetFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIpcSocketSendFd(&ipcSock, fd, rank, hash), ret, error)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1516)

<a id="site-30264f0d6fc701"></a> `proxyGetFd`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIpcSocketClose(&ipcSock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1518)

<a id="site-32af95e7abcbca"></a> `proxyProgressAsync`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketSend(op->connection->sock, &resp, sizeof(resp)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1567)

<a id="site-36ccbdef740f4e"></a> `proxyProgressAsync`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketSend(op->connection->sock, op->respBuff, op->respSize))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1571)

<a id="site-41670c414e4596"></a> `proxyServiceInitOp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&asyncOp, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1589)

<a id="site-454d0ed536b003"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketRecv(sock, &asyncOp->connection, sizeof(void*)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1592)

<a id="site-4c942e751d1e27"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketRecv(sock, &asyncOp->reqSize, sizeof(int)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1594)

<a id="site-0be166cb96f8a7"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketRecv(sock, &asyncOp->respSize, sizeof(int)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1595)

<a id="site-1771f254dc0589"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&asyncOp->reqBuff, asyncOp->reqSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1597)

<a id="site-4a09f422248835"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketRecv(sock, asyncOp->reqBuff, asyncOp->reqSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1598)

<a id="site-7407d97fde4f36"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketRecv(sock, &asyncOp->opId, sizeof(asyncOp->opId)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1602)

<a id="site-db2153560bd2af"></a> `proxyServiceInitOp`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&asyncOp->respBuff, asyncOp->respSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1604)

<a id="site-174a9d3cf87f9e"></a> `proxyServiceInitOp`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(proxyProgressAsync(asyncOp, proxyState, asyncOpCount, peer, connectionPool))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1609)

<a id="site-1ff833e4425501"></a> `ncclProxyService(void* _args)`。为当前 host 线程切换运行时 device 上下文。本处实参 `(proxyState->cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1649)

<a id="site-0c307e8efc0785"></a> `ncclProxyService(void* _args)`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&pollfds, maxProxyConnections + 1), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1668)

<a id="site-2a510e39d3fb5f"></a> `ncclProxyService(void* _args)`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&peers, maxProxyConnections), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1669)

<a id="site-23374938e22809"></a> `ncclProxyService(void* _args)`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketGetFd(proxyState->listenSock, &pollfds[maxProxyConnections].fd), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1674)

<a id="site-f2c5670ba3db4d"></a> `ncclProxyService(void* _args)`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketInit(&peers[s].sock), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1725)

<a id="site-7176c296ebb2c5"></a> `ncclProxyService(void* _args)`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclSocketGetFd(&peers[s].sock, &pollfds[s].fd), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1729)

<a id="site-7d5904e0ed2890"></a> `proxyUDSRecvReq`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIpcSocketRecvMsg(&proxyState->ipcSock, &hdr, sizeof(hdr), &rmtFd))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1839)

<a id="site-bf65f087088d2e"></a> `ncclProxyServiceUDS(void* _args)`。为当前 host 线程切换运行时 device 上下文。本处实参 `(proxyState->cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1871)

<a id="site-f928e3eca1ef5d"></a> `ncclProxyInit`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(comm->sharedRes->proxyState == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1926)

<a id="site-4388b3ec31ed80"></a> `ncclProxyInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIpcSocketInit(&comm->proxyState->ipcSock, comm->rank, peerAddressesUDS[comm->rank], comm->abortFlag))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1936)

<a id="site-35c05d014c798d"></a> `ncclProxyStop`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketInit(&sock, sharedProxyState->peerAddresses + comm->topParentRanks[comm->rank], comm->sharedRes->magic, ncclSocketTypeProxy, comm->abortFlag))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1987)

<a id="site-26414ab6bb9974"></a> `ncclProxyStop`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketGetFd(sharedProxyState->peerSocks + i, &fd))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1998)

<a id="site-399038d9c4bd8c"></a> `ncclProxyStop`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclShmClose(sharedProxyState->proxyOps[i].handle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L2001)

<a id="site-859d8dfcc333e3"></a> `ncclProxyStop`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketClose(sharedProxyState->peerSocks + i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L2010)

<a id="site-94c9c2c032cf26"></a> `ncclProxyDestroy`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(sharedProxyState->refCount == 0)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L2026)

<a id="site-6f6f6c6ee65501"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_items_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_by_key_large_offsets.cu#L99)

<a id="site-63fb2a3220bf1e"></a> `apply_rope`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L66)

<a id="site-85a9533fa50d7c"></a> `apply_rope_pos_ids`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L110)

<a id="site-6222bdf6cd5d4a"></a> `apply_rope_pos_ids_cos_sin_cache`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L161)

<a id="site-62f44259cf8097"></a> `apply_llama31_rope`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L213)

<a id="site-f61d921379f10d"></a> `apply_llama31_rope_pos_ids`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L259)

<a id="site-062717d702f324"></a> `rope_quantize`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L417)

<a id="site-ce8e1826ba3adc"></a> `rope_quantize_append_paged_kv_cache`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/rope.cu#L618)

<a id="site-e2005b843dd758"></a> `nixlGdsEngine::registerMem`。为当前 host 线程切换运行时 device 上下文。本处实参 `(mem.devId)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/cuda_gds/gds_backend.cpp#L123)

<a id="site-7e6514508a2da5"></a> `nixlGdsEngine::registerMem`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(error_id)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/cuda_gds/gds_backend.cpp#L125)

<a id="site-3f174ff4fc67c3"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(this->state.ginContextId_plus_1 == 0 &#124;&#124; this->state.ginContextId_plus_1 == gin.contextId + 1)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L128)

<a id="site-c978167bb03a28"></a> `test_allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L28)

<a id="site-5e5088e982f793"></a> `test_allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L32)

<a id="site-121f6450c9a2f5"></a> `test_allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate_sync(0, 0) == ref.allocate_sync(0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L40)

<a id="site-b63b1076a3bcc3"></a> `test_allocate`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L44)

<a id="site-0922464950720e"></a> `test_allocate_async`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate(::cudaStream_t{}, 0, 0) == ref.allocate(::cudaStream_t{}, 0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L55)

<a id="site-6e3d7d6fe8e131"></a> `test_allocate_async`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L59)

<a id="site-9be16b1b4086ee"></a> `test_allocate_async`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input.allocate(::cudaStream_t{}, 0, 0) == ref.allocate(::cudaStream_t{}, 0, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L67)

<a id="site-885b11a08de71c"></a> `test_allocate_async`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(input._val == expected_after_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory_resource/async_resource_ref/allocate.pass.cpp#L71)

<a id="site-5603e594105d8b"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load_explicit(&t, cuda::std::memory_order_seq_cst) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load_explicit.pass.cpp#L40)

<a id="site-eab03808685b7b"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load_explicit(&vt, cuda::std::memory_order_seq_cst) == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load_explicit.pass.cpp#L44)

<a id="site-3a4f13cf153966"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res1 == 2 && pred1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L25)

<a id="site-90a4bc8151b849"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x && !pred2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L30)

<a id="site-9de3cbb7ec141d"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x - 2 && pred2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L34)

<a id="site-00cc94f195e752"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x && !pred3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L40)

<a id="site-fad95efa943309"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x + 2 && pred3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L44)

<a id="site-5101a03cfd5084"></a> `test_shfl_full_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res4 == (threadIdx.x ^ 2) && pred4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L48)

<a id="site-2552f88fe4a9c3"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res1 == 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L58)

<a id="site-2ce225cf221fc3"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L63)

<a id="site-3661b56ca27b22"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x - 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L67)

<a id="site-c8eb285d82b018"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L73)

<a id="site-b048075fdf5f8a"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x + 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L77)

<a id="site-f402b8f571749b"></a> `test_shfl_full_mask_no_pred`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res4 == (threadIdx.x ^ 2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L81)

<a id="site-2261026736ff7c"></a> `test_shfl_partial_mask`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res1 == 2 && pred1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L94)

<a id="site-0e10f6b99a7228"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res1 == 2 && pred1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L111)

<a id="site-8eb4c2e3369e8f"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res1 == 16 + 2 && pred1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L115)

<a id="site-aa540c9b65fc09"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x && !pred2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L121)

<a id="site-b70a8809732d62"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res2 == threadIdx.x - 2 && pred2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L125)

<a id="site-063ccb9ebcc2df"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x && !pred3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L131)

<a id="site-c61909ec35973e"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res3 == threadIdx.x + 2 && pred3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L135)

<a id="site-2f35198b9a7276"></a> `test_shfl_partial_warp`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(res4 == (threadIdx.x ^ 2) && pred4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L139)

<a id="site-fb2ccf4eb62523"></a> `test_shfl_divergence`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(value == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ptx/ptx.shfl.compile.pass.cpp#L151)

<a id="site-14ffc6558d278f"></a> `TestEngineValidation`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L220)

<a id="site-99ebfe49fcdbca"></a> `TestEngineValidation`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L223)

<a id="site-39e191cc6d4d85"></a> `TestEngineValidation`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L226)

<a id="site-7580073d6ab7f3"></a> `TestEngineValidation`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L229)

<a id="site-2c598ef1f0fdb2"></a> `TestEngineMax`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L236)

<a id="site-b5ce45c3fdc091"></a> `TestEngineMax`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L239)

<a id="site-a82afe4a16b58b"></a> `TestEngineMax`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L242)

<a id="site-4cc727ddfd67a6"></a> `TestEngineMax`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L245)

<a id="site-55cbdf2d0ff1dd"></a> `TestEngineMin`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L252)

<a id="site-a2886ef5702185"></a> `TestEngineMin`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L255)

<a id="site-35ec0f185075c4"></a> `TestEngineMin`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L258)

<a id="site-1adabcca9c4f21"></a> `TestEngineMin`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L261)

<a id="site-ed76e794e4e048"></a> `TestEngineSaveRestore`。用测试框架比较两个值相等。本处实参 `(e0(), e1())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L289)

<a id="site-4ed911af7edfc1"></a> `TestEngineEqual`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L298)

<a id="site-aeee89df7b5e25"></a> `TestEngineEqual`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L301)

<a id="site-689ed463ae6832"></a> `TestEngineEqual`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L304)

<a id="site-843743692758f1"></a> `TestEngineEqual`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L307)

<a id="site-044315cd822260"></a> `TestEngineUnequal`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L316)

<a id="site-461bc9d514f7d6"></a> `TestEngineUnequal`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L319)

<a id="site-1c12f3b51f5f5d"></a> `TestEngineUnequal`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L322)

<a id="site-bf148bce47c00a"></a> `TestEngineUnequal`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L325)

<a id="site-6a11e19ada4edf"></a> `ValidateDistributionCharacteristic`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L683)

<a id="site-c63cb9205a9eec"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L686)

<a id="site-4ba84bdd64b0a8"></a> `ValidateDistributionCharacteristic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L689)

<a id="site-60737bdcf5d73e"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L692)

<a id="site-4a6a2eeabe26ab"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L703)

<a id="site-4e085b1cec7388"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L708)

<a id="site-2c64b665039a21"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L716)

<a id="site-143fb9e94506d6"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L721)

<a id="site-25e36bcc2f306c"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, h[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L729)

<a id="site-b36dd6cacf8c88"></a> `ValidateDistributionCharacteristic`。用测试框架比较两个值相等。本处实参 `(true, d[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L734)

<a id="site-af0a280b877501"></a> 用测试框架比较两个值相等。本处实参 `(d0, d1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L752)

<a id="site-473564b6a48260"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L15)

<a id="site-f80a00f075625f"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L16)

<a id="site-fc4495d0743496"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L17)

<a id="site-990505b3c0b6de"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(scan, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/scan/inclusive/by_key.cu#L44)

<a id="site-4af7ee23e1aeb5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L59)

<a id="site-7cf71c1d94c460"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L60)

<a id="site-38a70b3156d518"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L66)

<a id="site-66e4845d7716c9"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L68)

<a id="site-8f2bc0fb357af4"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L69)

<a id="site-3bee1ea6f326db"></a> `flagged`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L104)

<a id="site-cc3ae0333964c5"></a> `flagged`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<bool>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L105)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
