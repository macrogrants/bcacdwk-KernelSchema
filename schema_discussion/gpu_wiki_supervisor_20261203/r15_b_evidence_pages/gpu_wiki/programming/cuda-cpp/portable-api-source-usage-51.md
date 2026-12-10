# PORTABLE · 库调用的实际操作数（51）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-fbcc251fbcaba9"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L349)

<a id="site-51883c008811ae"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L359)

<a id="site-5000cccb6d664d"></a> `operator()`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L420)

<a id="site-1033a5124c3954"></a> `operator()`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/reduction/kernel/tensor_reduce_affine_contiguous.h#L453)

<a id="site-587a885cabe3e5"></a> `test_suite`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(xname)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/rapid-cxx-test.h#L688)

<a id="site-b6af3441a52d33"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(i < m_size)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/rapid-cxx-test.h#L704)

<a id="site-752054c965f450"></a> `register_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(m_size < test_case_max)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/rapid-cxx-test.h#L722)

<a id="site-4ba43ac1811ad1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<data_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L49)

<a id="site-6bea699bf84c8a"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<data_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L50)

<a id="site-67d136617aaf44"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_output1.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L51)

<a id="site-6de05d338f4b4b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_output2.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L53)

<a id="site-ebbc0c0cf86bd6"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<data_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L55)

<a id="site-ec84c19928ad7b"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<data_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L69)

<a id="site-fe484facab7d2b"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<data_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_extents_api.cu#L70)

<a id="site-ef1d1da441429c"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_min(T(-5)) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L36)

<a id="site-85b090859ab86e"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L39)

<a id="site-6ee0a710a36490"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_min(T(-5)) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L46)

<a id="site-04cf7ca9a6ade0"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L47)

<a id="site-93af2c3c6eaf68"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_min(4) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L55)

<a id="site-b32b5bda85374b"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L56)

<a id="site-e1cba68dab60b9"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_min(4) == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L63)

<a id="site-58d546bc2912b4"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(-1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L64)

<a id="site-3f31bb40b689a6"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L72)

<a id="site-c6e310eafa5bca"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L73)

<a id="site-4e6538020f7177"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L80)

<a id="site-ed56a301813f67"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L81)

<a id="site-9a04f587073a05"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L89)

<a id="site-f327fc2328e835"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L90)

<a id="site-769ad5db7e8d87"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.fetch_max(2) == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L97)

<a id="site-f4e1891062f0ff"></a> `operator()`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(t.load() == T(3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.ext/atomic_fetch_half.fail.cpp#L98)

<a id="site-03e6b348209a1d"></a> `xmlAlloc`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&mem, xmlMemSize(maxNodes)))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L75)

<a id="site-e683250b49aac5"></a> `xmlGetAttr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L95)

<a id="site-e7ca992571b9c1"></a> `xmlGetAttrStr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(node, attrName, value))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L101)

<a id="site-44f9d7e909d45d"></a> `xmlGetAttrInt`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrStr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L110)

<a id="site-dbdcfed96dc7cf"></a> `xmlGetAttrIntDefault`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L117)

<a id="site-6cc38dfbd5a908"></a> `xmlGetAttrUint64`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrStr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L124)

<a id="site-89660c401c69cf"></a> `xmlGetAttrUint64Default`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L131)

<a id="site-998cb44eb2e3fd"></a> `xmlGetAttrLong`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrStr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L138)

<a id="site-a44a83170dd644"></a> `xmlGetAttrFloat`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrStr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L145)

<a id="site-aef6a85f34856e"></a> `xmlGetAttrFloatDefault`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(node, attrName, &str))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L152)

<a id="site-37c6c81a246cc9"></a> `xmlFindTagKv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(n, attrName, &value))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L187)

<a id="site-eaefeac761ac9e"></a> `xmlFindNode`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(n, searchNode->attrs[a].key, &val))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L207)

<a id="site-582481d776e5ca"></a> `xmlSetAttr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L222)

<a id="site-f2bed68cab6211"></a> `xmlSetAttrIfUnset`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L253)

<a id="site-41499a82985a6e"></a> `xmlSetAttrInt`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L265)

<a id="site-5b5bf974049752"></a> `xmlSetAttrFloat`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L277)

<a id="site-d2aff1bea2a033"></a> `xmlSetAttrLong`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L289)

<a id="site-b620162773e202"></a> `xmlUnsetAttr`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttrIndex(node, attrName, &index))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L301)

<a id="site-519bc01eb24a37"></a> `xmlGetSubKv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetAttr(subNode, attrName, &value))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L328)

<a id="site-a333fcd0467375"></a> `xmlGetSubKvInt`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlGetSubKv(node, subName, sub, attrName, strValue))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L340)

<a id="site-560499bfaf6077"></a> `xmlAddTree`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(xmlAddTree(dst, dstNode, srcNode->subs[i]))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L397)

<a id="site-19677edbdfdbf2"></a> `TestFillSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L23)

<a id="site-fc89b655ae6d7a"></a> `TestFillSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L28)

<a id="site-635652c272bfdd"></a> `TestFillSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L33)

<a id="site-f4759224e07727"></a> `TestFillSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L38)

<a id="site-a1686b6a1133a7"></a> `TestFillMixedTypes`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L61)

<a id="site-b40eacd6b78405"></a> `TestFillMixedTypes`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L66)

<a id="site-2c3b38945ad9bb"></a> `TestFill`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L73)

<a id="site-edb3fef2b6131f"></a> `TestFill`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L74)

<a id="site-b6d8585e033c58"></a> `TestFill`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L79)

<a id="site-df829058c1baf7"></a> `TestFill`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L84)

<a id="site-f47160d405f96a"></a> `TestFill`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L89)

<a id="site-7324b367e018f5"></a> `TestFill`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L94)

<a id="site-ce88988bf2584c"></a> `TestFill`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L99)

<a id="site-fe5be3cb0e18c7"></a> `TestFillNSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L113)

<a id="site-2fc6c49f8cec0d"></a> `TestFillNSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.begin() + 4, iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L115)

<a id="site-d21432ac926b9e"></a> `TestFillNSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L120)

<a id="site-6d2e7605731d13"></a> `TestFillNSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.begin() + 3, iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L122)

<a id="site-d20822f9c87d50"></a> `TestFillNSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L127)

<a id="site-a462a9565934ec"></a> `TestFillNSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L129)

<a id="site-9c0a6213705b7d"></a> `TestFillNSimple`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L134)

<a id="site-7a6730c45e0284"></a> `TestFillNSimple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L136)

<a id="site-35fc1ebc49682a"></a> `TestFillNDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L150)

<a id="site-651ddaa0445557"></a> `TestFillNDiscardIterator`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L151)

<a id="site-66228197c0ca33"></a> `TestFillNMixedTypes`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L163)

<a id="site-3ebf6dacaf32d3"></a> `TestFillNMixedTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L164)

<a id="site-971bc741507d67"></a> `TestFillNMixedTypes`。用测试框架比较两个值相等。本处实参 `(v, ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L169)

<a id="site-23b074e0a84124"></a> `TestFillNMixedTypes`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(v.end(), iter)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L170)

<a id="site-fb82756ef33b06"></a> `TestFillN`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L177)

<a id="site-f2f953259ba7cf"></a> `TestFillN`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L178)

<a id="site-e5e8bd1fdbc5d2"></a> `TestFillN`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L184)

<a id="site-b1b35f1ffcc412"></a> `TestFillN`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L190)

<a id="site-da49b556ccd1f4"></a> `TestFillN`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L196)

<a id="site-fa66fe5ddee029"></a> `TestFillN`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L202)

<a id="site-d5cbd9dbb299f4"></a> `TestFillN`。用测试框架比较两个值相等。本处实参 `(h_data, d_data)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L207)

<a id="site-621386dc695a18"></a> `TestFillZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v1.begin(), v2.begin(), v3.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L220)

<a id="site-53bd7294b8f747"></a> `TestFillZipIterator`。组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(v1.end(), v2.end(), v3.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L221)

<a id="site-caa4e52c2a3993"></a> `TestFillZipIterator`。用测试框架比较两个值相等。本处实参 `(ref1, v1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L225)

<a id="site-aebfd08c538af9"></a> `TestFillZipIterator`。用测试框架比较两个值相等。本处实参 `(ref2, v2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L228)

<a id="site-7234672493ff80"></a> `TestFillZipIterator`。用测试框架比较两个值相等。本处实参 `(ref3, v3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L231)

<a id="site-5e9072b16438fb"></a> `TestFillTuple`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<Tuple>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L240)

<a id="site-bd62312c65bb1b"></a> `TestFillTuple`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<Tuple>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L241)

<a id="site-463f4635b6b5df"></a> `TestFillTuple`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h, d)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L246)

<a id="site-7cfaefb43093ad"></a> `TestFillWithTrivialAssignment`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L259)

<a id="site-ba26844718debd"></a> `TestFillWithTrivialAssignment`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L260)

<a id="site-079640debe1733"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].x, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L262)

<a id="site-4a73232a098cd3"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].y, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L263)

<a id="site-489960690f6e83"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].z, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L264)

<a id="site-bf58f9ec22a1d2"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).x, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L265)

<a id="site-8cf53e22383d52"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).y, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L266)

<a id="site-f73d8441c506ea"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).z, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L267)

<a id="site-13cd98d94e83a9"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].x, 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L277)

<a id="site-3e7034be521817"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].y, 20)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L278)

<a id="site-72e8ce83dfa53d"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].z, -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L279)

<a id="site-be765cee2573e0"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).x, 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L280)

<a id="site-8fe8e0d1f39a46"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).y, 20)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L281)

<a id="site-06da540712e940"></a> `TestFillWithTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).z, -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L282)

<a id="site-104d30a0a08ce3"></a> `TestFillWithNonTrivialAssignment`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L316)

<a id="site-279b615a69ca72"></a> `TestFillWithNonTrivialAssignment`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L317)

<a id="site-c2eb182ad9c449"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].x, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L319)

<a id="site-f4f49b9fbe8ff6"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].y, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L320)

<a id="site-b84fc6c76ac1f0"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].z, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L321)

<a id="site-5c1ab908b16c03"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).x, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L322)

<a id="site-219e96bf741687"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).y, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L323)

<a id="site-950e10bff6e202"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).z, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L324)

<a id="site-baf1e444c92270"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].x, 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L334)

<a id="site-d45b6071290d72"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].y, 20)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L335)

<a id="site-ecbedbc76164ed"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(h[0].z, 30)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L336)

<a id="site-c5359d3252cd3f"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).x, 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L337)

<a id="site-a5cac4eee087e7"></a> `TestFillWithNonTrivialAssignment`。用测试框架比较两个值相等。本处实参 `(static_cast<T>(d[0]).y, 20)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L338)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
