# PORTABLE · 库调用的实际操作数（80）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-d0ceb1a672156d"></a> `test_ctor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!a)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/annotated_ptr_ctor.fail.cpp#L24)

<a id="site-561b368dfebf88"></a> `CudaBuffer`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&d_ptr_, size_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/util.h#L233)

<a id="site-e9716546f8ace7"></a> `CudaBuffer`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(err)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/util.h#L235)

<a id="site-2c25cd655f3a25"></a> `~CudaBuffer`。释放对应分配的设备指针。本处实参 `(d_ptr_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/util.h#L241)

<a id="site-b7d5997a2e8ac4"></a> 释放对应分配的设备指针。本处实参 `(d_ptr_)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/util.h#L256)

<a id="site-dce2c8eec49209"></a> `ncclCudaCompCap`。查询当前 host 线程所选 device。本处实参 `(&cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L20)

<a id="site-7b516d1ca76d58"></a> `ncclCudaCompCap`。按属性和目标 device 查询实例能力。本处实参 `(&ccMajor, cudaDevAttrComputeCapabilityMajor, cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L22)

<a id="site-13292189b1f1e2"></a> `ncclCudaCompCap`。按属性和目标 device 查询实例能力。本处实参 `(&ccMinor, cudaDevAttrComputeCapabilityMinor, cudaDev)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L23)

<a id="site-9515b8728d89df"></a> `pciPathToInt64`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(str, id))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L59)

<a id="site-c13e1b77dbfe27"></a> `getBusId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(busIdToInt64(busIdStr, busId))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/misc/utils.cc#L70)

<a id="site-f1e98f976973fd"></a> `ncclNet_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNet_v7->init(logfn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v7.cc#L155)

<a id="site-79cc4c23a04e85"></a> `ncclCollNet_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCollNet_v7->init(logfn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v7.cc#L199)

<a id="site-e70d83d2cfe0e1"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L25)

<a id="site-2641794255aab3"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L26)

<a id="site-1bf01677106f9b"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<P>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L27)

<a id="site-bfebbaa88568db"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L29)

<a id="site-db723e04c756fc"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<P>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L36)

<a id="site-c1ad69fcdb32fb"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L37)

<a id="site-aee3f2ae6fdaee"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_pairs, d_pairs)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L45)

<a id="site-6a913cc8631900"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_values, d_values)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/pair_sort.cu#L46)

<a id="site-df65e958289673"></a> `single_decode_with_kv_cache`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/single_decode.cu#L102)

<a id="site-d4f4e5d91a2c2c"></a> `TestAssertEqual`。用测试框架比较两个值相等。本处实参 `(0, 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L5)

<a id="site-825e2843c41168"></a> `TestAssertEqual`。用测试框架比较两个值相等。本处实参 `(1, 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L6)

<a id="site-73089181e51706"></a> `TestAssertEqual`。用测试框架比较两个值相等。本处实参 `(-15.0f, -15.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L7)

<a id="site-4ecc71450f48d5"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L35)

<a id="site-9f75a3e252faa8"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L36)

<a id="site-5fb413fb9599d3"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L37)

<a id="site-cbdff486886fca"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L42)

<a id="site-239865bf3a4fab"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L43)

<a id="site-49ad13cb0142bb"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L44)

<a id="site-28aacbbd5f07ef"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L49)

<a id="site-a67db6f47fbb3d"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L50)

<a id="site-f894903d954784"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L51)

<a id="site-03b06f910672ab"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L56)

<a id="site-b1574daf7e0ed3"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L57)

<a id="site-a289600d0e3c3a"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L58)

<a id="site-01e21e309b1544"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L63)

<a id="site-bdeed205ef628f"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L64)

<a id="site-795832209471ab"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L65)

<a id="site-82767922b51f6f"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - output.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L70)

<a id="site-d7deac52a232ac"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, input_copy)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L71)

<a id="site-1c3d428a276c8c"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(output, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L72)

<a id="site-a0bb7ccbef208c"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - input.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L78)

<a id="site-782349f4e0e4b4"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L79)

<a id="site-252df13e1f0dcb"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - input.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L85)

<a id="site-79fd24417ec4af"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L86)

<a id="site-95f61d0d267e85"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - input.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L92)

<a id="site-731b8d89b67a20"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L93)

<a id="site-e7587c54ff6a81"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(std::size_t(iter - input.begin()), input.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L99)

<a id="site-09e9dd914261f8"></a> `TestScanSimple`。用测试框架比较两个值相等。本处实参 `(input, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L100)

<a id="site-e9739de9c6b316"></a> `TestInclusiveScanDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L113)

<a id="site-0800f2ba1d65f9"></a> `TestInclusiveScanDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L118)

<a id="site-f525a1c4f97d65"></a> `TestInclusiveScanDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L131)

<a id="site-78a364bf0d9ec0"></a> `TestInclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L134)

<a id="site-e7ba084ab75079"></a> `TestInclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L134)

<a id="site-bd5ceca910a6d9"></a> `TestInclusiveScanDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L136)

<a id="site-731b52d0dee374"></a> `TestExclusiveScanDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L149)

<a id="site-cb9e32460d836e"></a> `TestExclusiveScanDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L154)

<a id="site-6a9e1180a3d2af"></a> `TestExclusiveScanDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L167)

<a id="site-9023a73fb6f465"></a> `TestExclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L170)

<a id="site-353664531e56aa"></a> `TestExclusiveScanDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L170)

<a id="site-9873effc9999c7"></a> `TestExclusiveScanDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L172)

<a id="site-179aae1a8f281f"></a> `TestInclusiveScan32`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L181)

<a id="site-a2d6acbf9dd8f4"></a> `TestInclusiveScan32`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L182)

<a id="site-c0b6f257b7c168"></a> `TestInclusiveScan32`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L184)

<a id="site-8fe06eb9d63cca"></a> `TestInclusiveScan32`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L185)

<a id="site-72f3629e8adf7e"></a> `TestInclusiveScan32`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L190)

<a id="site-5e43fe55d4d6b0"></a> `TestExclusiveScan32`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L200)

<a id="site-a40793fe15b651"></a> `TestExclusiveScan32`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L201)

<a id="site-1126d533bfdb06"></a> `TestExclusiveScan32`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L203)

<a id="site-2c841a16067ea4"></a> `TestExclusiveScan32`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L204)

<a id="site-7bc07f68e65a8d"></a> `TestExclusiveScan32`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L209)

<a id="site-b2b21183a88e5f"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[0], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L224)

<a id="site-bb7b78645d0c87"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[1], 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L225)

<a id="site-94059489c62199"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[2], 7)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L226)

<a id="site-59980c280cc32e"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[3], 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L227)

<a id="site-21fddce8495ff0"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[0], 1.5f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L231)

<a id="site-2e1527b97839f7"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[1], 3.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L232)

<a id="site-8eaf76d982dce4"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[2], 6.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L233)

<a id="site-f1856caed8a70c"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[3], 10.0f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L234)

<a id="site-48ab0efcdb6970"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[0], 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L238)

<a id="site-38f01273f14ba5"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[1], 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L239)

<a id="site-6b53077c9b16e6"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[2], 4)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L240)

<a id="site-4673ecbf1d4156"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[3], 7)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L241)

<a id="site-16ba9182c4fc71"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[0], 5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L245)

<a id="site-a04c42cc665cf4"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[1], 7)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L246)

<a id="site-03489dc9cc826c"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[2], 9)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L247)

<a id="site-f70fdfcfd7752c"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(int_output[3], 13)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L248)

<a id="site-9586e1b6777352"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[0], 1.f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L252)

<a id="site-5b6e89e15a76c1"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[1], 3.f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L253)

<a id="site-7e1998d72b4ff9"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[2], 6.f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L254)

<a id="site-f117102a9351b2"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[3], 10.f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L255)

<a id="site-69e4fe0882a447"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[0], 5.5f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L260)

<a id="site-79ac607cf2192b"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[1], 6.5f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L261)

<a id="site-b519c4d1749a5a"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[2], 8.5f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L262)

<a id="site-dedf4b3aa46420"></a> `TestScanMixedTypes`。用测试框架比较两个值相等。本处实参 `(float_output[3], 11.5f)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L263)

<a id="site-ec73d1a84be2bc"></a> `TestScanMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L267)

<a id="site-355ae0ddbb613e"></a> `TestScanMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L267)

<a id="site-d647d059cebeab"></a> `TestScanMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L272)

<a id="site-e7d09b213a1fa9"></a> `TestScanMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L272)

<a id="site-1a8c9d929872f0"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L281)

<a id="site-7600bf5af1a8c5"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L282)

<a id="site-f1383628d2657b"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L284)

<a id="site-23bb84e36ae0a6"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L285)

<a id="site-5dca6fd351c220"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L289)

<a id="site-e81105069fd462"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(d_output, h_output)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L293)

<a id="site-9c83aea059d67d"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L303)

<a id="site-cd28ff3fd1ca57"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L304)

<a id="site-c0d7e89868df74"></a> `operator()`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L309)

<a id="site-8d92b584991b2e"></a> `operator()`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L312)

<a id="site-84df01dcded248"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L314)

<a id="site-dc4fc5ba327608"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L315)

<a id="site-165dce99eabaac"></a> `operator()`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L318)

<a id="site-0730da4c7d4bd6"></a> `operator()`。构造丢弃输出的 iterator，算法可保留计数或其他副作用。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L321)

<a id="site-e5b0b656ee86a7"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, h_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L323)

<a id="site-27cc0a74c9245a"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(reference, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L324)

<a id="site-bd5bd9482d6dfc"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L336)

<a id="site-11d07521fa3f97"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L337)

<a id="site-bb02ce61078f3f"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L339)

<a id="site-8cfa721eb14f9b"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L340)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
