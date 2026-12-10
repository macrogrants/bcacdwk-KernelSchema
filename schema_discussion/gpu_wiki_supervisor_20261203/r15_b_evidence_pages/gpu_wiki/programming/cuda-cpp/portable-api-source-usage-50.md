# PORTABLE · 库调用的实际操作数（50）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-bf3eb484e7a090"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketClose(&comm->base.sock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1447)

<a id="site-82babc835a729c"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_destroy_qp(comm->base.qps[q].qp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1450)

<a id="site-8a08931b19aa3e"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbResiliencyClose(comm->base.resiliency))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1453)

<a id="site-dd92b303276555"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_destroy_qp(commDev->gpuFlush.qp.qp))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1459)

<a id="site-7195ce5eb3364f"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_dereg_mr(commDev->gpuFlush.hostMr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1460)

<a id="site-61a20f8b547458"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_dereg_mr(commDev->ctsFifoMr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1462)

<a id="site-2cd5f22485acd2"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(wrap_ibv_dereg_mr(commDev->cmplsRecordsMr))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1463)

<a id="site-99ade5fbe13858"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbDestroyBase(&commDev->base))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1467)

<a id="site-b4825cdf98ece6"></a> `ncclIbCloseRecv`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbResiliencyDestroy(&comm->base.resiliency))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1470)

<a id="site-c66e031a776138"></a> `ncclIbCloseListen`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclSocketClose(&comm->sock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1480)

<a id="site-fadc75ddc0f1cc"></a> `BatchDecodeWithPagedKVCachePlan`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_decode.cu#L75)

<a id="site-11cf8e4a6dae92"></a> `BatchDecodeWithPagedKVCacheRun`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/batch_decode.cu#L198)

<a id="site-c3ede38a67473a"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L18)

<a id="site-04c727521f1f94"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L19)

<a id="site-175d1f32b136ff"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L45)

<a id="site-c378ae16b28773"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<char>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L54)

<a id="site-564cbc1caba832"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in_items.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L110)

<a id="site-99d8780f711629"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L129)

<a id="site-e373d9f3fd4db1"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L158)

<a id="site-31868d2af2473f"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L193)

<a id="site-80dffc544f00df"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L224)

<a id="site-ed8e8c241be4e5"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L262)

<a id="site-1904fbe24cc2b8"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out_result.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L298)

<a id="site-af7a8b25cf1d0b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(d_initial_value.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan.cu#L302)

<a id="site-84c03fbcdcc703"></a> `ncclOsSocketResetFd`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclOsSocketSetFlags(sock), ret, exit)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/windows.cc#L267)

<a id="site-a1a6abf65cc274"></a> `socketConnectCheck`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclOsSocketResetFd(sock))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/windows.cc#L301)

<a id="site-3cdfdac7bae09b"></a> `ncclOsShmOpen`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(regRes)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/windows.cc#L880)

<a id="site-f714ee7b8a6b1b"></a> `verify_pairs_consistency`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L119)

<a id="site-ea430791877f40"></a> `verify_pairs_consistency`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L120)

<a id="site-a933f9c66526db"></a> `verify_unique_indices`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(sorted_values.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L139)

<a id="site-64ab66fdcf94a7"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in_buffer.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L205)

<a id="site-e8d33e8d99f372"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_out_buffer.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L206)

<a id="site-e2639666ebfd78"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_out_buffer.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L213)

<a id="site-42c1e8711df753"></a> `atomic_test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(alignof(this->__a_)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/atomics/atomics.align/align.pass.sh.cpp#L36)

<a id="site-3278b60708c0ea"></a> `TestTransformReduceDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L18)

<a id="site-298f98224d5402"></a> `TestTransformReduceDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L23)

<a id="site-26428be9630c02"></a> `TestTransformReduceDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L36)

<a id="site-a0d33d0c6dacb6"></a> `TestTransformReduceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L38)

<a id="site-465a1387422581"></a> `TestTransformReduceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L38)

<a id="site-bca49b6a254fac"></a> `TestTransformReduceDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, vec.front())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L40)

<a id="site-0bcab57ce65583"></a> `TestTransformReduceSimple`。用测试框架比较两个值相等。本处实参 `(result, 8)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L54)

<a id="site-6a4d8265db2b46"></a> `TestTransformReduce`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L61)

<a id="site-50fb1ae41a3b4f"></a> `TestTransformReduce`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L62)

<a id="site-467f4d0fd2681d"></a> `TestTransformReduceFromConst`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L78)

<a id="site-3719b07ee7cf2b"></a> `TestTransformReduceFromConst`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L79)

<a id="site-cf17ef6db74ecc"></a> `TestTransformReduceCountingIterator`。用测试框架比较两个值相等。本处实参 `(result, -6)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L102)

<a id="site-d2293559eb5ee4"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L24)

<a id="site-d117879537c004"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L38)

<a id="site-fb3e343b731bcc"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/thrust_flexible_device_system/example.cpp#L26)

<a id="site-fa571cb7b2359e"></a> `hasCudaGpu`。查询运行时可见设备数。本处实参 `(&count)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/test/gtest/common.h#L47)

<a id="site-0455b58dae7796"></a> `TestOnStream`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L46)

<a id="site-2e1e87f9223222"></a> `TestOnStream`。创建 CUDA 流供后续提交。本处实参 `(&s)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L54)

<a id="site-8d938377c5a661"></a> `TestOnStream`。用测试框架比较两个值相等。本处实参 `(thrust::reduce(streampolicy, v.begin(), v.end()), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L60)

<a id="site-d2891b93aed7ff"></a> `TestOnStream`。回收已创建的流句柄。本处实参 `(s)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L62)

<a id="site-54d3f99993b061"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*source == 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L29)

<a id="site-63cf558ca7e4ff"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L30)

<a id="site-2eaaa5b6b52bd6"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*source == 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L37)

<a id="site-76a19ebb1a3ef7"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L38)

<a id="site-a2a415b0b51922"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*source == 24)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L49)

<a id="site-dc249cff725ecb"></a> `test_fully_specialized`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(*dest == 24)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/pipeline/pipeline_memcpy_async_thread_scope_thread.h#L50)

<a id="site-9d41ce8f680f66"></a> `test_exception_wrong_rank`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L49)

<a id="site-89f18ea8283ced"></a> `test_exception_wrong_dtype`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L74)

<a id="site-e795782b6ea641"></a> `test_exception_null_data`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L97)

<a id="site-db58e5f7a8cbff"></a> `test_exception_null_shape`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L118)

<a id="site-b4059cd74e59bd"></a> `test_exception_negative_shape`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L142)

<a id="site-db8776d6f6457b"></a> `test_exception_wrong_device_type_host`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L166)

<a id="site-a0b48e046574d3"></a> `test_exception_wrong_device_type_device`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L190)

<a id="site-c97fc5f7530f3d"></a> `test_exception_wrong_device_type_managed`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L214)

<a id="site-1737c418439886"></a> `test_exception_stride_mismatch_layout_right`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L238)

<a id="site-7444dc1652eba5"></a> `test_exception_stride_mismatch_layout_left`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L262)

<a id="site-4c9bfaa85a45a0"></a> `test_exception_zero_stride_layout_stride`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L286)

<a id="site-a1d11f5fb58387"></a> `test_exception_null_strides_dlpack_v12`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L309)

<a id="site-18bb78884d533a"></a> `test_exception_misaligned_data`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(caught)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L336)

<a id="site-1d1c57cabc1f29"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(test_exceptions())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/containers/views/mdspan/dlpack_to_mdspan/dlpack_to_mdspan.exceptions.pass.cpp#L361)

<a id="site-d6ccbc73a79449"></a> `cudaError_t doit`。按给定 key 类型及指定 bit 区域排序。本处实参 `( d_temp_storage, temp_storage_bytes, keys_buffer, count, 0, static_cast<int>(sizeof(Key) * 8), stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L170)

<a id="site-45de878ebc5f3b"></a> `cudaError_t doit`。按 key 排序并使 value 跟随同一置换。本处实参 `( d_temp_storage, temp_storage_bytes, keys_buffer, items_buffer, count, 0, static_cast<int>(sizeof(Key) * 8), stream)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L206)

<a id="site-3818338ebdd66e"></a> `smart_sort`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*keys.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L341)

<a id="site-e11043629aabf6"></a> `smart_sort`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*values.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L342)

<a id="site-8cd5a7f05849ac"></a> `smart_sort`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*keys.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L355)

<a id="site-8c960beca43999"></a> `smart_sort`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&*keys.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L356)

<a id="site-db529384eb51bd"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union.cu#L27)

<a id="site-37ee95b3d34fb5"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(x == 42)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/utilities/function.objects/abi_bug_cxx03_cxx11_example.sh.cpp#L35)

<a id="site-34d31f677edd59"></a> `left`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L56)

<a id="site-e32841fedc3d47"></a> `left`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L57)

<a id="site-6a5f8829b4e23f"></a> `left`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(in.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L59)

<a id="site-7891bea305c4f0"></a> `left`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L60)

<a id="site-4ca6880ea1128f"></a> `left`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<std::uint8_t>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L69)

<a id="site-61d27f1ad0e7f6"></a> `left`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(temp_storage.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L70)

<a id="site-cab6bb04e39eb3"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(left, NVBENCH_TYPE_AXES(types, offset_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L86)

<a id="site-e6080199b54b54"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_vsmem.cu#L41)

<a id="site-ce2f488b3e2ce9"></a> 组合多个底层迭代器，对同一位置形成一组引用；算法访问仍沿各底层范围。本处实参 `(keys_expected.begin(), values_expected.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_vsmem.cu#L63)

<a id="site-f9ebc0319b925d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(keys_in_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_vsmem.cu#L67)

<a id="site-3fa07d698b4c1c"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(values_in_out.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort_vsmem.cu#L68)

<a id="site-26f9df3c84e791"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference.cu#L27)

<a id="site-d6d01958b202fe"></a> `recursive_check_device_setter`。查询当前 host 线程所选 device。本处实参 `(&cudart_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/utility/ensure_current_context.c2h.cu#L24)

<a id="site-7059364ea1645e"></a> `recursive_check_device_setter`。查询当前 host 线程所选 device。本处实参 `(&cudart_id)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/utility/ensure_current_context.c2h.cu#L33)

<a id="site-a4908474ab0cc0"></a> `ncclNet_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclNet_v6->init(logfn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v6.cc#L159)

<a id="site-6780889aa38c2c"></a> `ncclCollNet_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCollNet_v6->init(logfn))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v6.cc#L203)

<a id="site-96b00f001d1557"></a> `makeContainer`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(C.size() == static_cast<std::size_t>(size))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L189)

<a id="site-ac5566f8cf63bd"></a> `DecrementBegin`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(i == C.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L228)

<a id="site-f9f0064a3bae49"></a> `IncrementEnd`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(i == C.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L243)

<a id="site-c24280e328d971"></a> `DerefEndIterator`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(i == C.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/container_debug_tests.h#L264)

<a id="site-6d618cc5bae521"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L148)

<a id="site-bafb80c0959b49"></a> `Tensor4DPermute0213RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L149)

<a id="site-5a9e2bec6bab30"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L223)

<a id="site-c8557abcf31a1c"></a> `Tensor4DPermute0213ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D2 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L224)

<a id="site-2303324c46879c"></a> `Tensor4DPermuteBMM0213RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % D1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L364)

<a id="site-192dcf1308c83a"></a> `Tensor4DPermuteBMM0321ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % D1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L499)

<a id="site-0c54ea3b246022"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L576)

<a id="site-be61302f245938"></a> `Tensor5DPermute20314RowMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L577)

<a id="site-a591d47bb9976e"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L641)

<a id="site-202316ce451913"></a> `Tensor5DPermute20314RowMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L642)

<a id="site-8ffa484dad2a60"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T1 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L715)

<a id="site-4a71ee5fc0c3c5"></a> `Tensor5DPermute02413ColumnMajor`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T2 * T3) == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L716)

<a id="site-3725d2e7da82c3"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.row() % T2 == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L779)

<a id="site-1816ecdb8659c1"></a> `Tensor5DPermute02413ColumnMajorInverse`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(extent.column() % (T1 * T3) == 0)`。 [真实调用或声明](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/layout/permute.h#L780)

<a id="site-07ee594731f95d"></a> `random_integers`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L67)

<a id="site-9d7427f82a0315"></a> `random_integers`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L69)

<a id="site-d16fe36a3a16b7"></a> `random_samples`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L86)

<a id="site-8b6c03aec0e1b4"></a> `random_samples`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/random.h#L88)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
