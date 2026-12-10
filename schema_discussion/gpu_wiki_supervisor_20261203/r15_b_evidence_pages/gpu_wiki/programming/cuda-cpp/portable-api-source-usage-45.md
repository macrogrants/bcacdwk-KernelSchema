# PORTABLE · 库调用的实际操作数（45）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-25df2fca86c4fd"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L60)

<a id="site-f2006ea833262a"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node2.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L61)

<a id="site-6190fdecddc03d"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node3.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L62)

<a id="site-0b0f721e03a368"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1.type() == cuda::experimental::graph_node_type::empty)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L65)

<a id="site-a320baac63a33f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node2.type() == cuda::experimental::graph_node_type::empty)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L66)

<a id="site-da8999d1c2ab04"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node3.type() == cuda::experimental::graph_node_type::empty)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L67)

<a id="site-09df5e8841eeb1"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(exec.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L81)

<a id="site-3e293e3a7238c5"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1 == node1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L100)

<a id="site-2209d9f6797322"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1 != node2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L101)

<a id="site-bba30d72c539da"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1 != null_ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L108)

<a id="site-59b876795ef15c"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(null_ref != node1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L110)

<a id="site-19e4c6542b144f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1.get() == node2_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L129)

<a id="site-65d147d0780fcd"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node2.get() == node1_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L130)

<a id="site-96044256abc062"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node2.get() == node1_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L145)

<a id="site-531e72ebaffdbc"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node1.get() == node1_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L146)

<a id="site-ac978f104c91f4"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node3.get() == node1_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L153)

<a id="site-211fc81a9361d3"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(node2.get() == node1_handle)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L154)

<a id="site-05a6be8f27a159"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L186)

<a id="site-c5c757a0289412"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(path1.get_dependencies()[0] != path2.get_dependencies()[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L200)

<a id="site-5a202f6dcd3d49"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 43)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L208)

<a id="site-5a00d5755e6e4f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(join_path_builder.get_dependencies().size() == 7)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L234)

<a id="site-d833a76a5faa56"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(g.node_count() == 14)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L237)

<a id="site-599c2108424d44"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(join_path_builder.get_dependencies().size() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L238)

<a id="site-916211ec18927f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 54)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L243)

<a id="site-0b8518aaf23566"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L258)

<a id="site-8361037dbda91e"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(g.node_count() == 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L263)

<a id="site-d6816f3dd31e6f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 44)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L268)

<a id="site-ab76376be0eefa"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(g.node_count() == 7)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L296)

<a id="site-dd2087bd729a45"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(*ptr == 43)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/graph/graph_smoke.cu#L301)

<a id="site-c71247451123d4"></a> `thrust::detail::it_value_t<InputIterator> reduce`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L27)

<a id="site-e895337410698a"></a> `reduce`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L37)

<a id="site-da1443691b8c67"></a> `reduce`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L44)

<a id="site-2fa4cb98aae68f"></a> `reduce_into`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L52)

<a id="site-d56c57370a78ae"></a> `reduce_into`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L62)

<a id="site-dc41e069abc15e"></a> `reduce_into`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L74)

<a id="site-7f1048c712d265"></a> `TestMaxElementSimple`。用测试框架比较两个值相等。本处实参 `(*thrust::max_element(data.begin(), data.end()), 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L15)

<a id="site-947a61c253c9e6"></a> `TestMaxElementSimple`。用测试框架比较两个值相等。本处实参 `(thrust::max_element(data.begin(), data.end()) - data.begin(), 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L16)

<a id="site-76d9f0efb914d2"></a> `TestMaxElementSimple`。用测试框架比较两个值相等。本处实参 `(*thrust::max_element(data.begin(), data.end(), ::cuda::std::greater<T>()), 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L18)

<a id="site-2da25229d5331c"></a> `TestMaxElementSimple`。用测试框架比较两个值相等。本处实参 `(thrust::max_element(data.begin(), data.end(), ::cuda::std::greater<T>()) - data.begin(), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L19)

<a id="site-b330a9c744aba6"></a> `TestMaxElementWithTransform`。用测试框架比较两个值相等。本处实参 `(*thrust::max_element(thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>())), -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L30)

<a id="site-5325f17e822087"></a> `TestMaxElement`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L43)

<a id="site-b12a71b2391561"></a> `TestMaxElement`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L44)

<a id="site-352b671d788ecb"></a> `TestMaxElement`。用测试框架比较两个值相等。本处实参 `(h_max - h_data.begin(), d_max - d_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L49)

<a id="site-9a4f952647eb53"></a> `TestMaxElement`。用测试框架比较两个值相等。本处实参 `(h_min - h_data.begin(), d_min - d_data.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L56)

<a id="site-fb3dbfbf211af8"></a> `TestMaxElementDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L69)

<a id="site-5e0048d234ff1e"></a> `TestMaxElementDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L74)

<a id="site-f86fe6a287bbdb"></a> `TestMaxElementDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L87)

<a id="site-682eaf99300173"></a> `TestMaxElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L89)

<a id="site-2b2758a98d901f"></a> `TestMaxElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L89)

<a id="site-c5f971f115858b"></a> `TestMaxElementDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L89)

<a id="site-b348664d9073c5"></a> `TestMaxElementDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L91)

<a id="site-a624752ef01b00"></a> `TestMaxElementWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L99)

<a id="site-d396fd86a1359d"></a> `TestMaxElementWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(*thrust::max_element(thrust::device, begin, end), (1ll << magnitude))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L101)

<a id="site-fdf8c582159ae9"></a> `ncclIbMultiSend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbCommBaseGetQpForRequest(&comm->base, reqs[0]->id, i, &qp, &qpIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L160)

<a id="site-187c6661db3884"></a> `ncclIbMultiSend`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(nEventHandles < MAX_QPS_PER_REQ)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L209)

<a id="site-59cb5418a3379f"></a> `ncclIbMultiSend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&reqs[r]->pInfo[0].qpEventHandles[nEventHandles], ncclProfilerNetEventStart, pHandle, pluginId, &reqs[r]->pInfo[0].data))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L220)

<a id="site-fa8a3640600a35"></a> `ncclIbMultiSend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPrintWr(currWr, wrStr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L232)

<a id="site-4d947fa31ad966"></a> `ncclIbMultiSend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(qp->qp, comm->wrs, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L238)

<a id="site-1b2a899b7dc792"></a> `ncclIbIsend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbStatsCheckFatalCount(&comm->base.stats,__func__))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L263)

<a id="site-3909090a85493c"></a> `ncclIbIsend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L295)

<a id="site-8d407d0736f4af"></a> `ncclIbIsend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbCommBaseGetQpForRequest(&comm->base, req->id, i, &qp, &qpIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L315)

<a id="site-5005976b83865a"></a> `ncclIbIsend`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbMultiSend(comm, slot))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L338)

<a id="site-027af5740dadb0"></a> `ncclIbPostFifo`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbRecvCommGetQpForCts(comm, req->id, &ctsQp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L351)

<a id="site-af42c2067ea29c"></a> `ncclIbPostFifo`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(ctsQp->qp, &wr, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L402)

<a id="site-faa1b644687d07"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbStatsCheckFatalCount(&comm->base.stats,__func__))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L417)

<a id="site-8ac4846293a48d"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L420)

<a id="site-c0d44d3c9841f2"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbCommBaseGetQpForRequest(&comm->base, req->id, i, &qp, &qpIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L446)

<a id="site-fd80684c551ef1"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPostRecvWorkRequest(qp->qp, &comm->ibRecvWorkRequest))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L453)

<a id="site-00342f3dfe7ae5"></a> `ncclIbIrecv`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(nEventHandles < MAX_QPS_PER_REQ)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L458)

<a id="site-d5bdebaa493f7e"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&req->pInfo[r].qpEventHandles[nEventHandles], ncclProfilerNetEventStart, phandles[r], pluginId, &req->pInfo[r].data))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L466)

<a id="site-33a5c916d7e9bd"></a> `ncclIbIrecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPostFifo(comm, req, slot))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L493)

<a id="site-6231703e30ab8d"></a> `ncclIbIflush`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetRequest(&comm->base, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L509)

<a id="site-d77ebe14602e54"></a> `ncclIbIflush`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_post_send(comm->devs[i].gpuFlush.qp.qp, &wr, &bad_wr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L530)

<a id="site-00074670336608"></a> `ncclIbRequestRetrieveFromCompletion`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(req != NULL)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L555)

<a id="site-d446ceece2d846"></a> `ncclIbRequestRetrieveFromCompletion`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(wc != NULL)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L556)

<a id="site-2fb631ed169c56"></a> `ncclIbRequestRetrieveFromCompletion`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(wc->status == IBV_WC_SUCCESS)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L560)

<a id="site-f3ace4740ed013"></a> `ncclIbRequestRetrieveFromCompletion`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbRequestRetrieveAsIndex(base->reqs, (wc->wr_id - NCCL_IB_FLUSH_REQ_WR_ID_OFFSET), req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L569)

<a id="site-13a4c8e713f0ad"></a> `ncclIbRequestIsComplete`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbResiliencyRequestIsComplete(request, &complete))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L587)

<a id="site-b3f284becdfa98"></a> `ncclIbRequestComplete`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&r->pInfo[i].qpEventHandles[j], ncclProfilerNetEventStop, NULL, 0, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L602)

<a id="site-3f93477fbb03e2"></a> `ncclIbRequestComplete`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&r->pInfo[0].qpEventHandles[j], ncclProfilerNetEventStop, NULL, 0, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L613)

<a id="site-e3b0d4b6927b59"></a> `ncclIbRequestComplete`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbFreeRequest(r))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L627)

<a id="site-9f6b796ec49f09"></a> `ncclIbCompletionEventProcess`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbRequestRetrieveFromCompletion(commBase, wc, &req))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L660)

<a id="site-b4c57abf9d37ea"></a> `ncclIbCompletionEventProcess`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&sendReq->pInfo[j].qpEventHandles[qpIndex], ncclProfilerNetEventStop, NULL, 0, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L691)

<a id="site-789f5a14e0028b"></a> `ncclIbCompletionEventProcess`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbCommBaseGetQpByQpNum(commBase, devIndex, wc->qp_num, &qp, &qpIndex))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L717)

<a id="site-bab76c8ad7768e"></a> `ncclIbCompletionEventProcess`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfilerFunction(&req->pInfo[j].qpEventHandles[qpIndex], ncclProfilerNetEventStop, NULL, 0, NULL))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L740)

<a id="site-e160d08deb2006"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbResiliencyProgress(r->base->resiliency))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L752)

<a id="site-4b62ab0c43e257"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbStatsCheckFatalCount(&r->base->stats,__func__))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L759)

<a id="site-f5338d35918724"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbRequestComplete(r, done, sizes))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L761)

<a id="site-f06d9cc47e2bb0"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_poll_cq(r->devBases[i]->cq, 4, wcs, &wrDone))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L775)

<a id="site-588c39571a4060"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbResiliencyHandleCompletionError(r->base->resiliency, wc, i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L788)

<a id="site-985cbd61136699"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbCompletionEventProcess(r->base, wc, i))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L791)

<a id="site-2950fc4fb31c41"></a> `ncclIbTest`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbStatsCheckFatalCount(&ncclIbDevs[r->devBases[i]->ibDevN].stats,__func__))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/p2p.cc#L796)

<a id="site-20b0123d8317e2"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load(&t) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load.pass.cpp#L40)

<a id="site-9bdb18808432e0"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load(&vt) == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_load.pass.cpp#L44)

<a id="site-1dbf0c32f183ea"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load(t) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.wait/atomic_wait.pass.cpp#L34)

<a id="site-0105f302241816"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_load(vt) == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.wait/atomic_wait.pass.cpp#L55)

<a id="site-196597c105da32"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ref.get() == stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/stream_ref/stream_ref.get.pass.cpp#L20)

<a id="site-e30060d7371a7f"></a> `ncclTopoTuneModel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(parseList(protoStr, ncclFuncStr, NCCL_NUM_FUNCTIONS, ncclProtoStr, NCCL_NUM_PROTOCOLS, protoEnable))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L430)

<a id="site-4a9a278e1c3be0"></a> `ncclTopoTuneModel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(parseList(algoStr, ncclFuncStr, NCCL_NUM_FUNCTIONS, ncclAlgoStr, NCCL_NUM_ALGORITHMS, algoEnable))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L435)

<a id="site-61cc433e6f85b1"></a> `ncclTopoTuneModel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclTopoGetNvsCount(comm->topo, &nvsCount))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/tuning.cc#L468)

<a id="site-c6fdf7a07c5b2b"></a> `outstanding_alloc`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(malloc_allocator_base_alloc_count >= malloc_allocator_base_dealloc_count)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/min_allocator.h#L103)

<a id="site-acd5e0c911cd3d"></a> `reset`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(outstanding_alloc() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/min_allocator.h#L109)

<a id="site-eb9862a75436bb"></a> `malloc_allocator`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!malloc_allocator_base_disable_default_constructor)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/min_allocator.h#L125)

<a id="site-a589c7d62bc9cc"></a> `~dummy_resource`。用测试框架比较两个值相等。本处实参 `(id_to_allocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L61)

<a id="site-d9efbfafe4b772"></a> `~dummy_resource`。用测试框架比较两个值相等。本处实参 `(id_to_deallocate, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L62)

<a id="site-cade54ce6abdeb"></a> `~dummy_resource`。用测试框架比较两个值相等。本处实参 `(used_bytes, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L63)

<a id="site-34f743be91df47"></a> `~dummy_resource`。用测试框架比较两个值相等。本处实参 `(allocation_ids.size(), 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L64)

<a id="site-0c239f1197fdf1"></a> `assert_empty_and_reset`。用测试框架比较两个值相等。本处实参 `(used_bytes, 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L69)

<a id="site-a510ceff1e6ef5"></a> `assert_empty_and_reset`。用测试框架比较两个值相等。本处实参 `(allocation_ids.size(), 0u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L70)

<a id="site-d3340d74f0bc1c"></a> `do_allocate`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(find(allocation_ids.begin(), allocation_ids.end(), id_to_allocate), allocation_ids.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L85)

<a id="site-8b3eda51945ece"></a> `do_deallocate`。用测试框架比较两个值相等。本处实参 `(p.size, bytes)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L103)

<a id="site-87517f22abd1f1"></a> `do_deallocate`。用测试框架比较两个值相等。本处实参 `(p.alignment, alignment)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L104)

<a id="site-45f833dcb280df"></a> `do_deallocate`。用测试框架比较两个值相等。本处实参 `(p.id, id_to_deallocate)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L115)

<a id="site-7a0281cdbd3453"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a1.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L148)

<a id="site-b711b0301cc1a2"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a2.id, 1u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L152)

<a id="site-c7df5b19f1d414"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a1.id, a3.id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L157)

<a id="site-5a10d5f26b64a8"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a1.size, a3.size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L158)

<a id="site-aa9f07126e8eef"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a1.alignment, a3.alignment)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L159)

<a id="site-f8dc77569c2e4a"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a1.offset, a3.offset)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L160)

<a id="site-2dea975e3d7235"></a> `TestDisjointPool`。用测试框架比较两个值相等。本处实参 `(a4.id, 2u)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/mr_disjoint_pool.cu#L165)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
