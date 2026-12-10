# PORTABLE · 库调用的实际操作数（75）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-e7a6e121515cdc"></a> `main`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(x.begin(), y.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/remove_points2d.cu#L62)

<a id="site-6338ed92af50aa"></a> `main`。释放对应分配的设备指针。本处实参 `(0)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/03_visualize_layout/visualize_layout.cpp#L144)

<a id="site-6fb13c0263a2a0"></a> `Conv2dFprop`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1052)

<a id="site-da27933af3d001"></a> `Conv3dFprop`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1123)

<a id="site-e9f40366261ffe"></a> `Conv2dDgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1194)

<a id="site-c78cb30500a8ff"></a> `Conv3dDgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1265)

<a id="site-f593cfcb36f339"></a> `Conv2dWgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1336)

<a id="site-ba76c6e9d1b413"></a> `Conv3dWgrad`。读取上次错误而保留该状态。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/device/convolution.h#L1407)

<a id="site-6810f5392dcb01"></a> `saxpy_fast`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L33)

<a id="site-dcdcce71e4724b"></a> `saxpy_slow`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L39)

<a id="site-c0d6717fa06a10"></a> `saxpy_slow`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L41)

<a id="site-a48fe55c3b3415"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L56)

<a id="site-afb86e5d49386d"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L57)

<a id="site-3ac44a8625fc48"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L61)

<a id="site-7c137ced6bcc73"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L62)

<a id="site-739bf377b824e5"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L70)

<a id="site-e4f03fb3ee7f86"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/saxpy.cu#L71)

<a id="site-25c3dd27c9ee09"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L114)

<a id="site-03fa7edacc3a3e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L133)

<a id="site-ad270cb9fdcd07"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L133)

<a id="site-d222660e1abe4e"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(error.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L253)

<a id="site-7920763ecf2ae4"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L286)

<a id="site-bf22e85511cb66"></a> `BatchDecodeWithPagedKVCachePlanMLA`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_decode_mla_plan.cu#L43)

<a id="site-d7ca8c5b759b4e"></a> `all_of`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/logical.h#L25)

<a id="site-0d339b53049ea6"></a> `any_of`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/logical.h#L32)

<a id="site-4d2c3b70f6815a"></a> `none_of`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/logical.h#L39)

<a id="site-ba92856591bbd2"></a> `make_array(cuda::std::size_t n)`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(ptr != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/memory/discard_memory.pass.cpp#L20)

<a id="site-d7629e2c3a6a2e"></a> `dense_histogram`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L66)

<a id="site-f59acddf167617"></a> `sparse_histogram`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L105)

<a id="site-d19f76436f64e7"></a> `main`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L151)

<a id="site-cc416ca568c082"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L165)

<a id="site-2a2e1f9668c855"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L172)

<a id="site-a3aaa6d3f5b15f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L173)

<a id="site-7713ea54c1b565"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.h#L27)

<a id="site-fd2514393e96d1"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.h#L41)

<a id="site-0f9eac85e44bfe"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce_by_key.h#L57)

<a id="site-083141249c05dc"></a> `set_call`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(last_call_type == CT_None)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/callable_types.h#L198)

<a id="site-c9b229a47b295f"></a> `set_call`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(last_call_args == nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/callable_types.h#L199)

<a id="site-2b85f46a787375"></a> `::detail::it_difference_t<ForwardIt> _CCCL_HOST_DEVICE unique_count`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(first, ::cuda::std::next(first))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L255)

<a id="site-74f7ae4b8068a4"></a> `trtllm_moe_allreduce_fusion`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_moe_allreduce_fusion.cu#L83)

<a id="site-fa141bce6fbf35"></a> `trtllm_moe_finalize_allreduce_fusion`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_moe_allreduce_fusion.cu#L142)

<a id="site-afe99b33fb67c3"></a> `TestCudaMallocResultAligned`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&ptr, n * sizeof(T))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/cudart.cu#L11)

<a id="site-c0b6f6d2c4521b"></a> `TestCudaMallocResultAligned`。释放对应分配的设备指针。本处实参 `(ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/cudart.cu#L12)

<a id="site-84292d69bd1b34"></a> `TestCudaMallocResultAligned`。用测试框架比较两个值相等。本处实参 `(true, ::cuda::std::is_sufficiently_aligned<alignof(T)>(ptr))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/cudart.cu#L14)

<a id="site-614543eb1d34da"></a> `rasLocalHandleAddRanks`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasRanksConvertToPeers(ranks, nranks, &rankPeers, &nRankPeers, &newNRasPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L82)

<a id="site-2cee9e49406d60"></a> `rasLocalHandleAddRanks`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasPeersUpdate(rankPeers, &nRankPeers, newNRasPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L85)

<a id="site-c703030966cb88"></a> `rasLocalHandleAddRanks`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasNetUpdatePeers(rankPeers, nRankPeers, /*updateDeadPeers*/false, ranks, nranks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L94)

<a id="site-a4c08938d72891"></a> `rasRanksConvertToPeers`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(rankPeers, nranks), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L123)

<a id="site-65754314e3c16a"></a> `rasPeersUpdate`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&newRasPeers, newNRasPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L238)

<a id="site-be8c7d3ac31c23"></a> `rasNetUpdatePeers`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasLinkReinitConns(&rasNextLink), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L436)

<a id="site-62b2ef74ff0405"></a> `rasNetUpdatePeers`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasLinkReinitConns(&rasPrevLink), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L437)

<a id="site-08b3da18536808"></a> `rasConnPropagateUpdate`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasConnSendPeersUpdate(conn, newPeers, nNewPeers))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L478)

<a id="site-74eb6afd028555"></a> `rasConnSendPeersUpdate`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasMsgAlloc(&msg, msgLen))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L514)

<a id="site-a1df21e2d9aa3c"></a> `rasMsgHandlePeersUpdate`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasMsgAlloc(&newMsg, newMsgLen), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L575)

<a id="site-8ab2b04a0d6fee"></a> `rasMsgHandlePeersUpdate`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasPeersUpdate(msg->peersUpdate.peers, &msg->peersUpdate.nPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L589)

<a id="site-a4f0b3fd727a00"></a> `rasMsgHandlePeersUpdate`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasDeadPeersUpdate((union ncclSocketAddress*)(((char*)msg)+deadPeersOffset), &msg->peersUpdate.nDeadPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L593)

<a id="site-9d81974806d072"></a> `rasMsgHandlePeersUpdate`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(rasNetUpdatePeers(msg->peersUpdate.peers, msg->peersUpdate.nPeers, updateDeadPeers, nullptr, 0, sock->conn), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L655)

<a id="site-45b4425c0abb22"></a> `rasLinkReinitConns`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&link->conns, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L693)

<a id="site-90f85817809889"></a> `rasLinkReinitConns`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasConnCreate(&rasPeers[linkConn->peerIdx].addr, &linkConn->conn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L710)

<a id="site-b6eb3d6955f585"></a> `rasLinkReinitConns`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(rasLinkAddFallback(link, linkConn->conn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L725)

<a id="site-eb46980a1a9e9e"></a> `rasPeerDeclareDead`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(getNewDeadEntry(&deadAddr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L797)

<a id="site-684e513f4e5dfa"></a> `rasDeadPeersUpdate`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&newPeers, nNewPeers))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L858)

<a id="site-762ef625c15135"></a> `getNewDeadEntry`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRealloc(&rasDeadPeers, rasDeadPeersSize, rasDeadPeersSize+RAS_INCREMENT))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/peers.cc#L911)

<a id="site-167f490ae01ca2"></a> `TestTabulateDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L16)

<a id="site-4ea22703525c67"></a> `TestTabulateDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L21)

<a id="site-8671e35a7d4f7d"></a> `TestTabulateDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L33)

<a id="site-590263fa939bcf"></a> `TestTabulateDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L35)

<a id="site-d3dbafb5878794"></a> `TestTabulateDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L35)

<a id="site-c337f2a9e714d2"></a> `TestTabulateDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L35)

<a id="site-a10754e2f68318"></a> `TestTabulateDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L37)

<a id="site-aca3cf44a0cd30"></a> `TestTabulateSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L51)

<a id="site-db02b2e6acfdd8"></a> `TestTabulateSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L56)

<a id="site-10a9c669b861d5"></a> `TestTabulateSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L61)

<a id="site-c3cedab3ec7a61"></a> `TestTabulate`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L70)

<a id="site-57bf89cf04539e"></a> `TestTabulate`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L71)

<a id="site-1582d4637bdabd"></a> `TestTabulate`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L76)

<a id="site-d2553d189475db"></a> `TestTabulate`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L81)

<a id="site-2b6905b368fcf4"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L67)

<a id="site-0ebfb7b61a8a28"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L79)

<a id="site-2e3b9599755a51"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L92)

<a id="site-11e4df1abb67b0"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L111)

<a id="site-4ee7d3fed4968f"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L117)

<a id="site-f035529ea0345e"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L140)

<a id="site-2c4aefa09a096a"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L148)

<a id="site-7129ddd4f51744"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L159)

<a id="site-3b1330bcc58b00"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L164)

<a id="site-4ce973ceaf8994"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/device_dump.h#L182)

<a id="site-873d72bbe4538b"></a> 将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(error)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/core_io.h#L70)

<a id="site-7534f5be4c3a45"></a> `uninitialized_fill`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L28)

<a id="site-51870984307c70"></a> `uninitialized_fill`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L39)

<a id="site-43cc27c2439569"></a> `ForwardIterator uninitialized_fill_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L52)

<a id="site-03a8becf058ff2"></a> `ForwardIterator uninitialized_fill_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L63)

<a id="site-64749c3efc18de"></a> `uninitialized_fill`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L77)

<a id="site-d8ad67eec07890"></a> `ForwardIterator uninitialized_fill_n`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L89)

<a id="site-9d752e29d2b588"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L84)

<a id="site-49c622b1715778"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L229)

<a id="site-bfafeac3311ab6"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L230)

<a id="site-e3a3ad7308a5ae"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L231)

<a id="site-f7b7b7d3d65c51"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L232)

<a id="site-1ac1f0f898b3e7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L281)

<a id="site-69dede5317c130"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L282)

<a id="site-5eb8a0808860d0"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L283)

<a id="site-7119093053286f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L284)

<a id="site-10ac35f91c42cd"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(offsets.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_sort_pairs.cu#L287)

<a id="site-19397e68d705ba"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream_under_green_ctx.device() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L45)

<a id="site-561159db8be635"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(stream_dev1.device() == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L50)

<a id="site-16b8d5b17f5648"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ldev1.kind() == cudax::logical_device::kinds::green_context)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L56)

<a id="site-121e52f29bf296"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(side_stream.device() == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L58)

<a id="site-39fd3922dac61f"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ldev2.kind() == cudax::logical_device::kinds::green_context)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L60)

<a id="site-4fd176476d13e6"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ldev1 == ldev2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L61)

<a id="site-dd9428ca636799"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(id1 != id2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L83)

<a id="site-58922af9ace922"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ctx1.id() == id1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L86)

<a id="site-8800a70fcbd9f5"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(ctx2.id() == id2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L87)

<a id="site-fc7e096a8316ee"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(1 == 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/green_context/green_ctx_smoke.cu#L96)

<a id="site-87df738ff21350"></a> `TestGenerateSimple`。用测试框架比较两个值相等。本处实参 `(result, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L40)

<a id="site-585f32ccbe128a"></a> `TestGenerateDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L52)

<a id="site-441705e5c8b083"></a> `TestGenerateDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L57)

<a id="site-48f69c1a93be93"></a> `TestGenerateDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L69)

<a id="site-30b842765057f9"></a> `TestGenerateDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L71)

<a id="site-d1720906835c1f"></a> `TestGenerateDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L71)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
