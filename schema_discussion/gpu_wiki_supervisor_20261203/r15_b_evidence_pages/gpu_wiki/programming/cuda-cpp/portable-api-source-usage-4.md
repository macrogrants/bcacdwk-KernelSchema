# PORTABLE · 库调用的实际操作数（4）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-46d47f654d6666"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L139)

<a id="site-2a823c568e9a8c"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L140)

<a id="site-d6d6b3831ce8c6"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L147)

<a id="site-c9d668a702d660"></a> `TestReduceIntoWithIndirection`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&table[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L179)

<a id="site-babc504b8925f6"></a> `TestReduceIntoWithIndirection`。用测试框架比较两个值相等。本处实参 `(result[0], T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L181)

<a id="site-0d3db570e42c49"></a> `TestReduceIntoCountingIterator`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L194)

<a id="site-eb47eafe3a770e"></a> `TestReduceIntoCountingIterator`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L195)

<a id="site-0f6c43cf203ccd"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L64)

<a id="site-0229a399c66b56"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L65)

<a id="site-306bbf568d559f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L66)

<a id="site-ad0b0e8ee40b6e"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L67)

<a id="site-4edd47b4d6e9d0"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.begin(), B.begin(), C.begin(), D1.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L70)

<a id="site-05615b4a6a3ab9"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.end(), B.end(), C.end(), D1.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L71)

<a id="site-b95b1c7bd0375f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L82)

<a id="site-d8578278bcaf5f"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.begin(), B.begin(), C.begin(), D2.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L83)

<a id="site-fcfeee0813054f"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(A.end(), B.end(), C.end(), D2.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L84)

<a id="site-46e4a80bc76b5c"></a> `setLocalGinType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState.ncclGin->getProperties(0, &props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L66)

<a id="site-160fe74d20d00f"></a> `setLocalGinType`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGinProxyInit(&ginState.ncclGin))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L75)

<a id="site-95654f93d435cc"></a> `ncclGinConnectOnce`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->devices(&ndev))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L138)

<a id="site-28b3d9a89ec8c5"></a> `ncclGinConnectOnce`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocalGinDevs(comm, localGinDevs, &nLocalGinDevs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L151)

<a id="site-7d30704989adf4"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&ginCommCountHandles, comm->nRanks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L157)

<a id="site-c29ea4313300e5"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(bootstrapAllGather(comm->bootstrap, ginCommCountHandles, sizeof(int)), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L169)

<a id="site-4334dc225ef19a"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&allHandles, (size_t)comm->nRanks * NCCL_NET_HANDLE_MAXSIZE), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L174)

<a id="site-893c7b9c5df9d3"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&handles, comm->nRanks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L175)

<a id="site-344ad96996d010"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `( ginState->ncclGin->listen(ginState->ginInstance, localGinDevs[n%nLocalGinDevs], allHandles + NCCL_NET_HANDLE_MAXSIZE * comm->rank, &listenComm), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L197)

<a id="site-2b46e5478b8690"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ginState->ncclGin->getProperties(localGinDevs[n%nLocalGinDevs], ginState->ginProps+n), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L202)

<a id="site-86620fea260a2a"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(bootstrapAllGather(comm->bootstrap, allHandles, NCCL_NET_HANDLE_MAXSIZE), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L205)

<a id="site-f039ab2c903dbf"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ginState->ncclGin->connect(comm->ginContext, handles, nGinRanks, myGinRank, listenComm, ginState->ginComms + n), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L208)

<a id="site-dc97e92aaf363d"></a> `ncclGinConnectOnce`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ginState->ncclGin->closeListen(listenComm), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L212)

<a id="site-31a7a6991aa21e"></a> `ncclGinDevCommSetup`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ginStateDevComm, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L259)

<a id="site-718691d97ad9e7"></a> `ncclGinDevCommSetup`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ginState->ncclGin->createContext( ginState->ginComms[n], &ginConfig, &ginStateDevComm->ginCtx[n], &ginStateDevComm->devHandles[n]), ret, end)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L272)

<a id="site-68e2ab63366102"></a> `ncclGinDevCommFree`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->destroyContext(dc->ginCtx[n]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L331)

<a id="site-bd1fa885702e71"></a> `ncclGinHostFinalize`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->closeColl(ginState->ginComms[n]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L352)

<a id="site-6d2af4604d4db3"></a> `ncclGinRegister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->regMrSym(ginState->ginComms[n], address, size, memType, mrFlags, &ginHostWins[n], &ginDevWins[n]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L376)

<a id="site-8e43c8aaa0deec"></a> `ncclGinDeregister`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->deregMrSym(ginState->ginComms[n], ginHostWins[n]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L389)

<a id="site-de7e3fa919f298"></a> `ncclGinQueryLastError`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ginState->ncclGin->queryLastError(dc->ginCtx[n], hasError))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L399)

<a id="site-132ac19aac0afe"></a> `append_paged_kv_cache`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/page.cu#L107)

<a id="site-84898f09803ddc"></a> `append_paged_mla_kv_cache`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/page.cu#L183)

<a id="site-bb678474e2ff9f"></a> `findLocalCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(findLocalCpu(node->links[l].remNode, cpu, node))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L51)

<a id="site-0b27648a1f941f"></a> `ncclTopoFlattenBcmSwitches`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&subSwIds, pciSwitch->nlinks))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L212)

<a id="site-c63c3f33c52b32"></a> `ncclTopoFlattenBcmSwitches`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoIdToIndex(system, PCI, subSwIds[s], &index), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L230)

<a id="site-3bd6a11395e28b"></a> `ncclTopoFlattenBcmSwitches`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclTopoRemoveNode(system, PCI, index), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L252)

<a id="site-9216bdc7826185"></a> `ncclTopoConnectCpus`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetInterCpuBw(cpu1, &bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L276)

<a id="site-611b40d3be44ce"></a> `ncclTopoConnectCpus`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(cpu1, cpu2, LINK_SYS, bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L277)

<a id="site-cdf4e5dec0c7ef"></a> `ncclTopoPrintRec`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoPrintRec(link->remNode, node, line, nextOffset))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L307)

<a id="site-eaf11c7f1f8686"></a> `ncclTopoPrint`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoPrintRec(s->nodes[CPU].nodes+n, NULL, line, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L324)

<a id="site-910a0324db9a24"></a> `ncclTopoPrint`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoPrintPaths(s))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L326)

<a id="site-673e4676b58440"></a> `ncclTopoSort`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoSort(link->remNode, node))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L347)

<a id="site-0f9e1666a82274"></a> `ncclTopoSortSystem`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoSort(system->nodes[CPU].nodes+n, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L358)

<a id="site-c1cebabfc4170e"></a> `ncclTopoGetMinNetBw`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetLocalNet(system, rank, c, &netId, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L374)

<a id="site-60141f66c9a0f7"></a> `ncclTopoGetMinNetBw`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoIdToIndex(system, NET, netId, &net))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L375)

<a id="site-31a34bd9334fda"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &net, NET, netId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L392)

<a id="site-a31df202447147"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(nic, net, LINK_NET, net->net.bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L423)

<a id="site-bb07f180f12b98"></a> `ncclTopoAddNet`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(net, nic, LINK_NET, net->net.bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L424)

<a id="site-e8a9fe6fa0b8d1"></a> `ncclTopoAddGin`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &net, GIN, netId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L434)

<a id="site-c883753b845176"></a> `ncclTopoAddGin`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(nic, net, LINK_NET, net->net.bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L442)

<a id="site-541b8e71b6ba87"></a> `ncclTopoAddGin`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(net, nic, LINK_NET, net->net.bw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L443)

<a id="site-4503cf946d9a54"></a> `ncclTopoAddNic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddNet(xmlNet, system, nic, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L461)

<a id="site-92e53290e6c576"></a> `ncclTopoAddNic`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddGin(xmlNet, system, nic, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L462)

<a id="site-46f05691fffde9"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(kvConvertToInt(str, &type, kvDictPciClass))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L503)

<a id="site-6eb0e6acd23588"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(str, &busId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L507)

<a id="site-9d9ca74525a142"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &gpudeviceNode, DEV, NCCL_TOPO_ID(systemId, busId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L524)

<a id="site-352b84655db663"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &gpudeviceNode, DEV, NCCL_TOPO_ID(systemId, busId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L527)

<a id="site-f95c689522d512"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetIntDevice(xmlPci, &gpudeviceNode->dev.device))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L528)

<a id="site-16a6e2fabf2185"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &node, GPU, NCCL_TOPO_ID(systemId, NCCL_TOPO_GPU_LOCAL_ID(busId, localRankOnDev))))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L535)

<a id="site-328a83dd819eee"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddGpu(xmlGpu, system, node))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L536)

<a id="site-f9aff0c8c40ee2"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(gpudeviceNode, node, LINK_LOC, LOC_BW))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L538)

<a id="site-e54de98365afdc"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(node, gpudeviceNode, LINK_LOC, LOC_BW))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L539)

<a id="site-fb6d6a861dc827"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &nicNode, type, id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L552)

<a id="site-9443797ffdaca9"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &nicNode, type, id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L554)

<a id="site-bfb7f3063602f6"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddNic(xmlNic, system, nicNode, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L557)

<a id="site-e7fbdc71d62fa7"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &node, type, NCCL_TOPO_ID(systemId, busId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L559)

<a id="site-e12b83ce1961a3"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetIntDevice(xmlPci, &node->pci.device))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L560)

<a id="site-1605c074f92b8a"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddPci(xmlSubPci, system, node, systemId, numaId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L565)

<a id="site-30c6d4d05c4c67"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(kvConvertToInt(str, &speed, kvDictPciGen))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L577)

<a id="site-5873f4ac913286"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(node, parent, LINK_PCI, width*speed/80.0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L579)

<a id="site-a8c0e4ef384830"></a> `ncclTopoAddPci`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(parent, node, LINK_PCI, width*speed/80.0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L580)

<a id="site-908c56093b9bda"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetSystemId(system, xmlCpu, &systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L604)

<a id="site-6cdfda780d3a79"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &cpu, CPU, NCCL_TOPO_ID(systemId, numaId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L606)

<a id="site-6019570890b234"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclStrToCpuset(str, &cpu->cpu.affinity))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L610)

<a id="site-cb655503732e61"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(kvConvertToInt(str, &cpu->cpu.arch, kvDictCpuArch))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L614)

<a id="site-aa0f68b58e05d1"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(kvConvertToInt(str, &cpu->cpu.vendor, kvDictCpuVendor))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L617)

<a id="site-7836c32237fc95"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddPci(node, system, cpu, systemId, numaId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L636)

<a id="site-37ea22c2c48666"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &nic, NIC, id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L641)

<a id="site-347c4205372765"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &nic, NIC, id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L643)

<a id="site-25778255d91d2c"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(cpu, nic, LINK_PCI, LOC_BW))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L644)

<a id="site-83e6a16a377d64"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(nic, cpu, LINK_PCI, LOC_BW))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L645)

<a id="site-242bf156f8e053"></a> `ncclTopoAddCpu`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddNic(node, system, nic, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L647)

<a id="site-a7c1faf29125a0"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(parentBusId, &pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L668)

<a id="site-685332cf712f26"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &devNode, DEV, pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L670)

<a id="site-2854825a9fc1cd"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(kvConvertToInt(targetClass, &targetType, kvDictPciClass))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L680)

<a id="site-163a24216c3f75"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(target, &busId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L687)

<a id="site-340992e365c8ec"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &remote, DEV, NCCL_TOPO_ID(systemId, busId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L688)

<a id="site-1ef216281c5bf5"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(findLocalCpu(devNode, &remote, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L691)

<a id="site-242ffbf8593b2e"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoCreateNode(system, &remote, NVS, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L694)

<a id="site-fbbe97642cde45"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(devNode, remote, LINK_NVL, count*nvlBw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L701)

<a id="site-d4bb21ba0daa43"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(remote, devNode, LINK_NVL, count*nvlBw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L703)

<a id="site-835b359718abfd"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetSystemId(system, node, &systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L708)

<a id="site-a60fd7ff53498a"></a> `ncclTopoAddNvLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddNvLinks(node->subs[s], system, busId ? busId : parentBusId, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L713)

<a id="site-4a725610334db7"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(parentBusId, &pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L723)

<a id="site-d264ad16cb4df0"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &pci, PCI, pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L725)

<a id="site-7eba2576b1ccc2"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(target, &busId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L734)

<a id="site-21221676212d1b"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &remote, PCI, NCCL_TOPO_ID(systemId, busId)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L735)

<a id="site-575ce7c87df324"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(pci, remote, LINK_LOC, LOC_BW))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L736)

<a id="site-ae93da26d8652c"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetSystemId(system, node, &systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L739)

<a id="site-96ce76b963ef56"></a> `ncclTopoAddPciLinks`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddPciLinks(node->subs[s], system, busId ? busId : parentBusId, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L744)

<a id="site-a96dbfb7b2e50f"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(parentBusId, &pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L756)

<a id="site-b152e915db0298"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNode(system, &gpu, DEV, pBusId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L758)

<a id="site-8eee37fd25a559"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(findLocalCpu(gpu, &cpu, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L769)

<a id="site-2970d8cd16bf68"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(gpu, cpu, LINK_C2C, c2cBw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L771)

<a id="site-9f4a8274ff8878"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectNodes(cpu, gpu, LINK_C2C, c2cBw))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L772)

<a id="site-d7fc2eb641d63f"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclGetSystemId(system, node, &systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L775)

<a id="site-4284ee6f70d764"></a> `ncclTopoAddC2c`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddC2c(node->subs[s], system, busId ? busId : parentBusId, systemId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L780)

<a id="site-58bb7e0d07b250"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(topoSystem, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L787)

<a id="site-4d21ae388b68e7"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddCpu(node, *topoSystem))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L793)

<a id="site-7ccbbbf39eeb2e"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddNvLinks(topNode, *topoSystem, NULL, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L804)

<a id="site-d9b093f607e90c"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddC2c(topNode, *topoSystem, NULL, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L805)

<a id="site-467b1b740a2140"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoAddPciLinks(topNode, *topoSystem, NULL, 0))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L806)

<a id="site-6e9d1f2ef0e27a"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoFlattenBcmSwitches(*topoSystem))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L808)

<a id="site-0070d996da0943"></a> `ncclTopoGetSystemFromXml`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoConnectCpus(*topoSystem))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L809)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
