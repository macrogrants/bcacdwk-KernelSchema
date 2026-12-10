# PORTABLE · 库调用的实际操作数（3）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-be8b9cef457007"></a> `rasCollConnsMerge`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclRealloc(&coll->data, coll->nData, nData))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L588)

<a id="site-3244d5f137508f"></a> `rasCollCommsInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc((char**)&req, newSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L653)

<a id="site-28d8974340bbd3"></a> `rasCollCommsInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(pData, *pNData), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L678)

<a id="site-5b7dade78e6013"></a> `rasCollCommsInit`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclCalloc(&peersReSorted, nRasPeers), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L742)

<a id="site-c93c563d9710ab"></a> `rasCollCommsMerge`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc((char**)&newData, nNewData))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/ras/collectives.cc#L824)

<a id="site-0400a55c53e814"></a> `test_deduction_guide`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(hier == ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy/deduct.pass.cpp#L26)

<a id="site-f46b3e2acf136c"></a> `test_deduction_guide`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(hier == ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy/deduct.pass.cpp#L33)

<a id="site-5ef3d6feb0e8db"></a> `test_deduction_guide_with_bottom_unit`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(hier == ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy/deduct.pass.cpp#L46)

<a id="site-1f6b0e25019ddc"></a> `test_deduction_guide_with_bottom_unit`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(hier == ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/hierarchy/hierarchy/deduct.pass.cpp#L53)

<a id="site-6351bd2699abbf"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L45)

<a id="site-c535c26bad7786"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L46)

<a id="site-62bba672b46c9f"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L48)

<a id="site-4b02135bee1ef3"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L49)

<a id="site-30fa17bf871689"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L84)

<a id="site-9351ae1e553353"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L85)

<a id="site-c501c34b36882a"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L87)

<a id="site-d8147ab6f39fcf"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L88)

<a id="site-68f964afb90dbf"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L112)

<a id="site-c9fbf148d7455c"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L113)

<a id="site-1f0980d097e0b1"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L116)

<a id="site-6d2a6c033550ea"></a> 构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L118)

<a id="site-3e88951d671dbb"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L136)

<a id="site-99618eee0a270b"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L153)

<a id="site-7436470e92a31f"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L155)

<a id="site-e41b65789483cc"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(d_input.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L155)

<a id="site-b326f627c280fa"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L156)

<a id="site-f34a013a40fff3"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(d_input.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L156)

<a id="site-ab1928521bb149"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L157)

<a id="site-8d639b46323b2a"></a> 改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(d_input.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L157)

<a id="site-e04fdafa2504ad"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.h#L27)

<a id="site-846cd544ea479b"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.h#L37)

<a id="site-ce6553fb164986"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.h#L53)

<a id="site-25ccf192437c8b"></a> 通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.h#L72)

<a id="site-3b08cd1f7823dc"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin(), v.end(), ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L14)

<a id="site-4eff1b37ccda39"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin(), v.end(), ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L18)

<a id="site-9c9f0dd99b19dd"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin() + 0, v.begin() + 0, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L20)

<a id="site-886a68c415a7b8"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin() + 0, v.begin() + 1, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L21)

<a id="site-5366e6ccad2962"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin() + 0, v.begin() + 2, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L22)

<a id="site-b26fda25fe0f65"></a> `TestAllOf`。用测试框架比较两个值相等。本处实参 `(thrust::all_of(v.begin() + 1, v.begin() + 2, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L23)

<a id="site-23bd8d3ede3ccb"></a> `TestAllOfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L36)

<a id="site-65724a837a405d"></a> `TestAllOfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L41)

<a id="site-4fcd598b55a330"></a> `TestAllOfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L54)

<a id="site-e47892ea9171c2"></a> `TestAllOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L56)

<a id="site-2ff2ca20a56cf6"></a> `TestAllOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L56)

<a id="site-74e3a1c83f5cd7"></a> `TestAllOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L56)

<a id="site-3030138ee78a02"></a> `TestAllOfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L58)

<a id="site-dd5195376f9a83"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin(), v.end(), ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L69)

<a id="site-cfe21f9b3927a1"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin(), v.end(), ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L73)

<a id="site-8940771e5d7f88"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin() + 0, v.begin() + 0, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L75)

<a id="site-3a87a18f93c58e"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin() + 0, v.begin() + 1, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L76)

<a id="site-bb2e2cbfbe1aa2"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin() + 0, v.begin() + 2, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L77)

<a id="site-4d17a303d34396"></a> `TestAnyOf`。用测试框架比较两个值相等。本处实参 `(thrust::any_of(v.begin() + 1, v.begin() + 2, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L78)

<a id="site-01f91ce04d9164"></a> `TestAnyOfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L91)

<a id="site-c86557d61250a6"></a> `TestAnyOfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L96)

<a id="site-e9de1b96ec7074"></a> `TestAnyOfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L109)

<a id="site-00005551228891"></a> `TestAnyOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L111)

<a id="site-8d228bc4ed5076"></a> `TestAnyOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L111)

<a id="site-ea7d62f72a32b5"></a> `TestAnyOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L111)

<a id="site-47753a66944ed3"></a> `TestAnyOfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L113)

<a id="site-cdaf1536d5bf10"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin(), v.end(), ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L124)

<a id="site-5934ff85949501"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin(), v.end(), ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L128)

<a id="site-7e7090c8ade68f"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin() + 0, v.begin() + 0, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L130)

<a id="site-94e780019612c1"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin() + 0, v.begin() + 1, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L131)

<a id="site-4dd756fe6bc697"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin() + 0, v.begin() + 2, ::cuda::std::identity{}), false)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L132)

<a id="site-d101919f127150"></a> `TestNoneOf`。用测试框架比较两个值相等。本处实参 `(thrust::none_of(v.begin() + 1, v.begin() + 2, ::cuda::std::identity{}), true)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L133)

<a id="site-5d866f904e3220"></a> `TestNoneOfDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L146)

<a id="site-62a6c0c4fc9832"></a> `TestNoneOfDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L151)

<a id="site-4ab9e5ab2b40cc"></a> `TestNoneOfDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L164)

<a id="site-be865453bd5db1"></a> `TestNoneOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L166)

<a id="site-f8c25340c2f8b8"></a> `TestNoneOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L166)

<a id="site-831735e0964588"></a> `TestNoneOfDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L166)

<a id="site-e4e834e1a1e656"></a> `TestNoneOfDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L168)

<a id="site-f42f893e54f1d7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_custom_policy_hub.cu#L53)

<a id="site-37298e1e24b10b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_custom_policy_hub.cu#L54)

<a id="site-126e67a2da8891"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_custom_policy_hub.cu#L61)

<a id="site-ec33d895ece0be"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_custom_policy_hub.cu#L63)

<a id="site-43b703dd693111"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_custom_policy_hub.cu#L64)

<a id="site-33b6bbba38fdde"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_xor_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor_explicit.pass.cpp#L40)

<a id="site-92fcfb6d73ad03"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(cuda::std::atomic_fetch_xor_explicit(&t, T(2), cuda::std::memory_order_seq_cst) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.operations/atomics.types.operations.req/atomic_fetch_xor_explicit.pass.cpp#L48)

<a id="site-9b79382c2e7371"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L83)

<a id="site-420f08040d6c42"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<ValueT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L84)

<a id="site-a2f4ff531381c9"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<KeyT>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L85)

<a id="site-d4801705268ed1"></a> `scan`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L87)

<a id="site-74dd223802a476"></a> `scan`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_vals.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L88)

<a id="site-82fee921e8b7fb"></a> `scan`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_vals.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L89)

<a id="site-0695d5842718bf"></a> `scan`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<nvbench::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L109)

<a id="site-9726a08d8d50d1"></a> `scan`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(tmp.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L110)

<a id="site-b3292954c3fa61"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(scan, NVBENCH_TYPE_AXES(key_types, value_types, some_offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L150)

<a id="site-dfdcae6a0d7fe7"></a> `TestReduceIntoSimple`。用测试框架比较两个值相等。本处实参 `(o[0], 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L29)

<a id="site-6df7c82cc92e39"></a> `TestReduceIntoSimple`。用测试框架比较两个值相等。本处实参 `(o[0], 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L33)

<a id="site-4b55cab709f0c6"></a> `TestReduceIntoDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L46)

<a id="site-9557875c2d0a46"></a> `TestReduceIntoDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L47)

<a id="site-c64b272a3eb8e6"></a> `TestReduceIntoDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L52)

<a id="site-12b73586f39b2b"></a> `TestReduceIntoDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(o[0], 13)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L53)

<a id="site-0461e062fc0968"></a> `TestReduceIntoDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L65)

<a id="site-d46c49b74738d1"></a> `TestReduceIntoDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L66)

<a id="site-2395037950a620"></a> `TestReduceIntoDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L69)

<a id="site-d507cfc40fb4d4"></a> `TestReduceIntoDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(i.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L69)

<a id="site-bedef7d9624377"></a> `TestReduceIntoDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(i.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L69)

<a id="site-ffe3591fbc2ffe"></a> `TestReduceIntoDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(o.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L69)

<a id="site-3af80e9c0a821d"></a> `TestReduceIntoDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(o[0], 13)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L71)

<a id="site-a164e61a95865f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L80)

<a id="site-f9f17c8b4f5830"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L81)

<a id="site-183548309e748a"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L82)

<a id="site-095f91786999ad"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L83)

<a id="site-525f8df79c1cf0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L90)

<a id="site-d07c355a961bd5"></a> `TestReduceIntoMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L98)

<a id="site-e3b9ce7a4707c9"></a> `TestReduceIntoMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L100)

<a id="site-7a8819daecf2fa"></a> `TestReduceIntoMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L103)

<a id="site-7657f2fb47d3a1"></a> `TestReduceIntoMixedTypesHost`。用测试框架比较两个值相等。本处实参 `(int_output[0], 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L105)

<a id="site-9459b43fe24de2"></a> `TestReduceIntoMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L108)

<a id="site-aad3f99f7f9f44"></a> `TestReduceIntoMixedTypesHost`。用测试框架比较两个值相等。本处实参 `(float_output[0], 10.5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L110)

<a id="site-ba4f5f3b70defb"></a> `TestReduceIntoMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L116)

<a id="site-12252f7e6f0845"></a> `TestReduceIntoMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L118)

<a id="site-d34afc3c96b3e8"></a> `TestReduceIntoMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L121)

<a id="site-968506748be94e"></a> `TestReduceIntoMixedTypesDevice`。用测试框架比较两个值相等。本处实参 `(int_output[0], 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L123)

<a id="site-b67da4f394263a"></a> `TestReduceIntoMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L126)

<a id="site-943be8fc2ed938"></a> `TestReduceIntoMixedTypesDevice`。用测试框架比较两个值相等。本处实参 `(float_output[0], 10.5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L128)

<a id="site-02d425f45bb330"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L137)

<a id="site-9de23931f9b978"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L138)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
