# PORTABLE · 库调用的实际操作数（54）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-cf9db60bd65e28"></a> `ncclGinIbConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbMalloc((void **)&cCommArray, sizeof(*cCommArray)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L222)

<a id="site-d1254aed4e9087"></a> `ncclGinIbConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.connect(ctx, lComm->dev, handles[next], &cComm->sendComm, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L233)

<a id="site-ecbb36731d593a"></a> `ncclGinIbConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.accept(lComm, &cComm->recvComm, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L236)

<a id="site-47742e27a8fc83"></a> `ncclGinIbCloseColl`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.closeRecv(cComm->recvComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L258)

<a id="site-ecb55e0ddd9add"></a> `ncclGinIbCloseColl`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.closeSend(cComm->sendComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L263)

<a id="site-824e51165de72c"></a> `ncclGinIbGdakiGetProperties`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetPhysProperties(ncclGinIbGdakiDevIndexes[dev], props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L291)

<a id="site-d0305ec2d08431"></a> `ncclGinIbGdakiConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbGdrGpuSupport(/*gdaki*/ true))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L306)

<a id="site-5a4b9785acb63f"></a> `ncclGinIbGdakiConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `( ncclGinIbConnect(ctx, handles, nranks, rank, listenComm, collComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L308)

<a id="site-cf170076cc7f90"></a> `ncclGinIbGdakiCreateContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinGdakiCreateContext(cComm, config->nSignals, config->nCounters, config->nContexts, config->queueDepth, config->trafficClass, ginCtx, devHandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L319)

<a id="site-edfc68df18bc09"></a> `ncclGinIbProxyGetProperties`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.getProperties(dev, props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L381)

<a id="site-5eb62ca9f7e566"></a> `ncclGinIbProxyConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinIbGdrGpuSupport(/*gdaki*/ false))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L389)

<a id="site-9746429c75bcf2"></a> `ncclGinIbProxyConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `( ncclGinIbConnect(ctx, handles, nranks, rank, listenComm, collComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L392)

<a id="site-bbd567cb77a47e"></a> `ncclGinIbProxyCreateContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ginProxyCtx, config->nContexts))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L419)

<a id="site-607f441a697223"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbMalloc((void**)&handles, NCCL_NET_HANDLE_MAXSIZE*cComm->nranks), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L425)

<a id="site-759cc1ac6042b5"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.listen(cComm->ctx, cComm->dev, handle, &lComm), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L428)

<a id="site-34c675c3156855"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(cComm->allGather(cComm, handle, handles, NCCL_NET_HANDLE_MAXSIZE), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L429)

<a id="site-432aba3325e4f6"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbMalloc((void**)&gc->fullSendComm, sizeof(void *) * nranks), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L433)

<a id="site-954a7feecda715"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbMalloc((void**)&gc->fullRecvComm, sizeof(void *) * nranks), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L434)

<a id="site-cc1369e5cb792c"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.connect(cComm->ctx, cComm->dev, handles+NCCL_NET_HANDLE_MAXSIZE*connectPeer, &gc->fullSendComm[connectPeer], NULL), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L442)

<a id="site-b983cf70a67668"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclNetIb.accept(lComm, &gc->fullRecvComm[acceptPeer], NULL), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L444)

<a id="site-64982276799e24"></a> `ncclGinIbProxyCreateContext`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclGinIbP2PBarrier(cComm), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L447)

<a id="site-e49ea174327b63"></a> `ncclGinIbProxyDestroyContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.closeRecv(gc[c].fullRecvComm[i]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L466)

<a id="site-298467b11cf6b8"></a> `ncclGinIbProxyDestroyContext`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.closeSend(gc[c].fullSendComm[i]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L474)

<a id="site-7ffb835e634928"></a> `ncclGinIbProxyRegMrSymDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ginMrHandle, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L486)

<a id="site-ca15a6487f01e8"></a> `ncclGinIbProxyRegMrSymDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ginMrHandle->base_vas, cComm->nranks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L490)

<a id="site-3948898e41bcde"></a> `ncclGinIbProxyRegMrSymDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ginMrHandle->rkeys, cComm->nranks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L491)

<a id="site-e9e4a1f3062b32"></a> `ncclGinIbProxyRegMrSymDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(cComm->allGather(cComm, &data, ginMrHandle->base_vas, sizeof(uintptr_t)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L493)

<a id="site-51299447b39a37"></a> `ncclGinIbProxyRegMrSymDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(cComm->allGather(cComm, &ginMrHandle->mrHandle->mrs[0]->rkey, ginMrHandle->rkeys, sizeof(uint32_t)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L494)

<a id="site-bfd32d369e7863"></a> `ncclGinIbProxyDeregMrSym`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNetIb.deregMr(cComm->recvComm, ginMrHandle->mrHandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L510)

<a id="site-1040a3f084a029"></a> `ncclGinIbProxyIPut`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L539)

<a id="site-3c9a88ceb9deaa"></a> `ncclGinIbProxyIPut`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(qp->qp, &wr, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L567)

<a id="site-fe9aa3ae2373ea"></a> `ncclGinIbProxyIGet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L586)

<a id="site-8efd76f2e2c560"></a> `ncclGinIbProxyIGet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(qp->qp, &wr, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L619)

<a id="site-fa94d42fe68efb"></a> `ncclGinIbProxyIPutSignal`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L646)

<a id="site-ea798d1646a1a0"></a> `ncclGinIbProxyIPutSignal`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(qp->qp, size > 0 ? &wr[0] : &wr[1], &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L702)

<a id="site-28255873f2bb16"></a> `ncclGinIbProxyTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbFreeRequest(req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L716)

<a id="site-86f20df2b5b98b"></a> `ncclGinIbProxyTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_poll_cq(devBase->cq, 4, wc, &wrDone))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L733)

<a id="site-e6d78c131aada4"></a> `ncclGinIbProxyTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbFreeRequest(wcReq))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L759)

<a id="site-4961b89ce43d2e"></a> `ncclGinIbProxyIFlush`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L772)

<a id="site-47a12f6f0f30b7"></a> `ncclGinIbProxyIFlush`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(qp->qp, &wr, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L793)

<a id="site-43e6b41990f5f5"></a> `main`。为当前 host 线程切换运行时 device 上下文。本处实参 `(dev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/param/ncclparam.cc#L38)

<a id="site-d4af6fb470fb77"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(diff == dist)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_input_output_iterator/host_stl.pass.cpp#L37)

<a id="site-65e778b8052296"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_input_output_iterator/host_stl.pass.cpp#L44)

<a id="site-a3cbc52b617f17"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter == iter1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_input_output_iterator/host_stl.pass.cpp#L51)

<a id="site-7096cf831edb90"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(iter1 == iter2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/transform_input_output_iterator/host_stl.pass.cpp#L57)

<a id="site-7680d50fe75495"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L18)

<a id="site-a92ee210d28be0"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L19)

<a id="site-427b03fe3a8a1b"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L20)

<a id="site-36d9d524fdc7ce"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L21)

<a id="site-c55e427ade3b22"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(key_types, value_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L54)

<a id="site-daba7f408ef891"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(device_accessor_test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/device_accessor/device_accessor.runfail.cpp#L26)

<a id="site-370ef5ef22fd85"></a> `allocate(size_t size, nixl_mem_t mem_type)`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&ptr, size)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cuh#L75)

<a id="site-474a3ec7539120"></a> `release`。释放对应分配的设备指针。本处实参 `(ptr)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/device_api/utils.cuh#L80)

<a id="site-96db022855c4d0"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L102)

<a id="site-46536f14d1d4e8"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L121)

<a id="site-8759da4c501469"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L135)

<a id="site-8f09d08f725900"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L150)

<a id="site-a52bd2859d0e92"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L167)

<a id="site-eb31567d7d4369"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_large_offsets.cu#L192)

<a id="site-c3f14361781696"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::__is_valid_address_range(smem, sizeof(int) * 4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L19)

<a id="site-7e292db194a3c1"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!cuda::__is_valid_address_range(smem, 0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L20)

<a id="site-a756c00f166e49"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::device::__is_smem_valid_address_range(smem, sizeof(smem)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L23)

<a id="site-cffe334d26d781"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!cuda::device::__is_smem_valid_address_range(&var, sizeof(var)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L25)

<a id="site-caa04fda1b14f5"></a> `device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!cuda::device::__is_smem_valid_address_range(&var, cuda::std::numeric_limits<size_t>::max()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L27)

<a id="site-358e02358a0c9f"></a> `host_device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::__is_valid_address_range(&var, sizeof(var)))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L33)

<a id="site-8c172ce971b8ee"></a> `host_device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!cuda::__is_valid_address_range(nullptr, 1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L35)

<a id="site-9e6372422d6c01"></a> `host_device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::__is_valid_address_range(nullptr, 1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L36)

<a id="site-19bb071f327a59"></a> `host_device_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!cuda::__is_valid_address_range(ptr2, 4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L38)

<a id="site-407a061f217424"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/check_address.pass.cpp#L49)

<a id="site-910d28d9d24dd6"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L22)

<a id="site-ca248d47da6df7"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L24)

<a id="site-9125bbaa9ae851"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/copy/if.cu#L39)

<a id="site-be39d4de7badd5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_alignment.cu#L49)

<a id="site-ea0681cf240fe7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_alignment.cu#L62)

<a id="site-9daec1d681afc2"></a> `OperationTable::append`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(block_scale_desc.kind == OperationKind::kBlockwiseGemm)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/operation_table.cu#L222)

<a id="site-c6d1df8912e3a2"></a> `ncclMnnvlCheck`。查询当前 host 线程所选 device。本处实参 `(&cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L22)

<a id="site-bec1bfd8e0e4b9"></a> `ncclMnnvlCheck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&comm->clique.ranks, comm->nRanks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L33)

<a id="site-4abd0024fcf5b7"></a> `ncclMnnvlCheck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCuMemFree(ptr, comm->memManager))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L82)

<a id="site-3fd9a859adb544"></a> `ncclMnnvlCheck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCuMemFree(ptr, comm->memManager))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L88)

<a id="site-ce77c3250de653"></a> `collNetDevices`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->devices(ndev))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L19)

<a id="site-ab9c22fc0cf2ad"></a> `collNetGetProperties`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->getProperties(dev, props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L20)

<a id="site-32fca382be1c61"></a> `collNetListen`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->listen(comm->collNetContext, dev, handle, listenComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L21)

<a id="site-b6c16d47aa9df5"></a> `collNetConnect`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->connect(handles, nranks, rank, listenComm, collComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L22)

<a id="site-1ca443231187f8"></a> `collNetReduceSupport`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->reduceSupport(dataType, redOp, supported))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L23)

<a id="site-8360e149af723e"></a> `collNetRegMr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->regMr(collComm, data, size, type, mhandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L24)

<a id="site-601029646c5d82"></a> `collNetRegMrDmaBuf`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->regMrDmaBuf(collComm, data, size, type, offset, fd, mhandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L26)

<a id="site-1901de1527d2ec"></a> `collNetDeregMr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->deregMr(collComm, mhandle))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L27)

<a id="site-26d7da1415d8d2"></a> `collNetIallreduce`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->iallreduce(collComm, sendData, recvData, count, dataType, redOp, sendMhandle, recvMhandle, request))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L29)

<a id="site-19fa30a013b54a"></a> `collNetIflush`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->iflush(collComm, data, size, mhandle, request))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L30)

<a id="site-638bca81e48906"></a> `collNetTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->test(request, done, size))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L31)

<a id="site-9255b25241d77b"></a> `collNetCloseColl`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->closeColl(collComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L32)

<a id="site-6fe14c237bf964"></a> `collNetCloseListen`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->closeListen(listenComm))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L33)

<a id="site-53e207e0992846"></a> `collNetFinalize`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(comm->ncclCollNet->finalize(ctx))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/coll_net.h#L34)

<a id="site-84268f31bbba13"></a> `main`。查询运行时可见设备数。本处实参 `(&device_count)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L22)

<a id="site-1eb8dada6bbb9f"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&current_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L30)

<a id="site-281735bea518d1"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&initial_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L116)

<a id="site-ef085e0092d37d"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&after_activate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L123)

<a id="site-919902bde47690"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&initial_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L135)

<a id="site-d91119e1a42507"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&new_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L143)

<a id="site-6170cb5c439a91"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&restored_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L151)

<a id="site-62c5a4ec812117"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&new_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L158)

<a id="site-021e83e1fa7c25"></a> `main`。查询当前 host 线程所选 device。本处实参 `(&restored_device)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream.cu#L164)

<a id="site-56e3529ae4c0bf"></a> `TestMinElementSimple`。用测试框架比较两个值相等。本处实参 `(*thrust::min_element(data.begin(), data.end()), 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L13)

<a id="site-5abea061d11b6d"></a> `TestMinElementSimple`。用测试框架比较两个值相等。本处实参 `(thrust::min_element(data.begin(), data.end()) - data.begin(), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L14)

<a id="site-64628096500b34"></a> `TestMinElementSimple`。用测试框架比较两个值相等。本处实参 `(*thrust::min_element(data.begin(), data.end(), ::cuda::std::greater<T>()), 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L16)

<a id="site-61ff7d97afcf1e"></a> `TestMinElementSimple`。用测试框架比较两个值相等。本处实参 `(thrust::min_element(data.begin(), data.end(), ::cuda::std::greater<T>()) - data.begin(), 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L17)

<a id="site-91824ff366eee8"></a> `TestMinElementWithTransform`。用测试框架比较两个值相等。本处实参 `(*thrust::min_element(thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>())), -5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L28)

<a id="site-6d5dfc9125f99e"></a> `TestMinElement`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L41)

<a id="site-bc33b282baef6c"></a> `TestMinElement`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L42)

<a id="site-9ffc92235ba00e"></a> `TestMinElement`。用测试框架比较两个值相等。本处实参 `(h_min - h_data.begin(), d_min - d_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L47)

<a id="site-f63c65d043b0ca"></a> `TestMinElement`。用测试框架比较两个值相等。本处实参 `(h_max - h_data.begin(), d_max - d_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L54)

<a id="site-edbe8b0e835896"></a> `TestMinElementDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L67)

<a id="site-f74c35b833b0ff"></a> `TestMinElementDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L72)

<a id="site-1db93f28dc751c"></a> `TestMinElementDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L85)

<a id="site-78e05d1bf9e141"></a> `TestMinElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L87)

<a id="site-bd494babb6d2c8"></a> `TestMinElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L87)

<a id="site-370daaa2d97671"></a> `TestMinElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L87)

<a id="site-f284e7932e00c8"></a> `TestMinElementDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L89)

<a id="site-0d7f89f753c08a"></a> `TestMinElementWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L97)

<a id="site-f40ace90780ae6"></a> `TestMinElementWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(*thrust::min_element(thrust::device, begin, end, ::cuda::std::greater<long long>()), (1ll << magnitude))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L99)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
