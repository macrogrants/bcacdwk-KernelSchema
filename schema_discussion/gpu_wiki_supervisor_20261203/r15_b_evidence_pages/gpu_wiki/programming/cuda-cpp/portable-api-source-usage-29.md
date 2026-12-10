# PORTABLE · 库调用的实际操作数（29）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-685a9d820c33b1"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_power_law_distribution.cu#L30)

<a id="site-3ad7b6df7da11f"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<double>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_power_law_distribution.cu#L34)

<a id="site-ce4a13b0d2b9cd"></a> 容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<TestType>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_power_law_distribution.cu#L35)

<a id="site-556207b8cacb65"></a> `ForwardIterator unique`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L33)

<a id="site-4175ecfa1078d1"></a> `ForwardIterator unique`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L42)

<a id="site-1c69bb559885a3"></a> `OutputIterator unique_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L56)

<a id="site-d4c910d86560da"></a> `OutputIterator unique_copy`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L64)

<a id="site-b4ba15be743519"></a> `thrust::detail::it_difference_t<ForwardIterator> unique_count`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L79)

<a id="site-921bb6a342db01"></a> `thrust::detail::it_difference_t<ForwardIterator> unique_count`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L93)

<a id="site-e284d3c2e8d98c"></a> `ncclMlx5dvDmaBufCapable`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(wrap_ibv_alloc_pd(&pd, context), res, failure)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L134)

<a id="site-528e17ae3af0b8"></a> `ncclMlx5dvDmaBufCapable`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(wrap_ibv_dealloc_pd(pd), res, failure)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L141)

<a id="site-09fc3168d94eb8"></a> `ncclIbQueryOooRqSize`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(wrap_mlx5dv_query_device(ibvCtx, &dvCtx), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L163)

<a id="site-0b534bd76cdc23"></a> `ncclIbInitDevices`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclFindInterfaces(ncclIbIfName, &ncclIbIfAddr, MAX_IF_NAME_SIZE, 1, &nIpIfs))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L269)

<a id="site-dea7af0aab9490"></a> `ncclIbInitDevices`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbQueryOooRqSize(context, devices[d]->name, &oooRqSize), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L304)

<a id="site-42e137d6e4f2eb"></a> `ncclIbInitDevices`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbGetPciPath(ncclIbDevs[ncclNIbDevs].devName, (dev == 1) ? NULL : &ncclIbDevs[ncclNIbDevs].pciPath, ncclIbDevs[ncclNIbDevs].fullPciPath), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L368)

<a id="site-247d73c699bf98"></a> `ncclIbInitDevices`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&ncclIbDevs[ncclNIbDevs].pciPath, PATH_MAX))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L371)

<a id="site-6f8763fb73e656"></a> `ncclIbInitDevices`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbStatsInit(&ncclIbDevs[ncclNIbDevs].stats))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L381)

<a id="site-46020fd435eb08"></a> `ncclIbInitDevices`。检查 NCCL 返回并按错误分支跳转，不能由状态宏推出链路吞吐。本处实参 `(ncclIbGetRealPort(ncclIbDevs[d].pciPath, &ncclIbDevs[d].realPort, d), ret, fail)`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L426)

<a id="site-81b8e01f681c6d"></a> `ncclIbInitDevices`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbMakeVDeviceInternal(&vDev, &vProps))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L434)

<a id="site-e3c5898e258c5d"></a> `ncclIbInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbInitDevices(logFunction, profFunction))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L448)

<a id="site-078c4646d6d98d"></a> `ncclIbInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryThreadStart())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L449)

<a id="site-ad13bf171baeab"></a> `ncclIbInit`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclCalloc(&netCommConfig, 1))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L450)

<a id="site-297bb9cccec2f2"></a> `ncclIbGetProperties`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbGetPhysProperties(mergedDev->vProps.devs[0], props))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L501)

<a id="site-e460b450b8acb4"></a> `ncclIbFinalize`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclIbPortRecoveryThreadStop())`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L510)

<a id="site-90549fe4bd619c"></a> `write_output_file`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!!ostr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/nvrtcc_common.h#L58)

<a id="site-fdf881a754fdc1"></a> `load_input_file`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(!!istr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/utils/nvidia/nvrtc/nvrtcc_common.h#L73)

<a id="site-2929931d7ed502"></a> `test_register_native_handle`。由 CUDAX 测试驱动核对该谓词。本处实参 `(fd != -1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/driver_register.cu#L43)

<a id="site-cf6db3fe7776b7"></a> `test_register_native_handle`。由 CUDAX 测试驱动核对该谓词。本处实参 `(file.get() != nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/cufile/driver_register.cu#L47)

<a id="site-8229f138ae6385"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_real.real() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L26)

<a id="site-ee4943daaf5a86"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_real.imag() == static_cast<T>(0.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L27)

<a id="site-2bf718b8119128"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_imag.real() == static_cast<T>(0.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L28)

<a id="site-9dccfa87dc46a5"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_only_imag.imag() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L29)

<a id="site-e0819b7b11c04a"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_real_imag.real() == static_cast<T>(42.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L30)

<a id="site-ec9c960a655bfa"></a> `test_construction`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(from_real_imag.imag() == static_cast<T>(112.0))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/complex/half_bfloat/complex.cons.pass.cpp#L31)

<a id="site-57ac11eaaa3ae7"></a> `seq_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/seq.h#L28)

<a id="site-1430f73ce1f247"></a> `query_device_multiprocessor_count`。查询当前 host 线程所选 device。本处实参 `(&device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L64)

<a id="site-8310ebf86b1894"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L68)

<a id="site-8256ec4fb00ef8"></a> `query_device_multiprocessor_count`。按属性和目标 device 查询实例能力。本处实参 `(&multiprocessor_count, cudaDevAttrMultiProcessorCount, device_id)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L72)

<a id="site-c70c55799b0f02"></a> `query_device_multiprocessor_count`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L77)

<a id="site-da6eb3946f9678"></a> `query_device_max_active_clusters`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(result)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L99)

<a id="site-9a01424601da54"></a> `benchmark`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L14)

<a id="site-d6f44ba5db59df"></a> `benchmark`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L15)

<a id="site-676ae29646012f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(benchmark, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/equal/basic.cu#L33)

<a id="site-c30c2faf96e213"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L35)

<a id="site-d49ced3f3f4d41"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L36)

<a id="site-33e9f4625b6f55"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L39)

<a id="site-ad22242c557477"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<cuda::std::tuple<T, T>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L43)

<a id="site-920b334a95a2c8"></a> `operator()`。用测试框架比较相等；关闭部分报告不改变预期关系。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple_reduce.cu#L53)

<a id="site-067fc661aadac3"></a> `print_sparse_vector`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(A_index.size() == A_value.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L13)

<a id="site-4c21324636c70e"></a> `sum_sparse_vectors`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(A_index.size() == A_value.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L39)

<a id="site-4d2ffa9f4b7bee"></a> `sum_sparse_vectors`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(B_index.size() == B_value.size())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L40)

<a id="site-7ae0e1c0963da0"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L89)

<a id="site-c1ad8786d23aa1"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L90)

<a id="site-36ca26d787795f"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L100)

<a id="site-571ea638a62d3c"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L101)

<a id="site-2a79c9453a24e3"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L113)

<a id="site-c5f1d1d374e763"></a> `main`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L114)

<a id="site-fc666c9a8284f4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L19)

<a id="site-2ceabbd0a2585e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L22)

<a id="site-343346720d73ed"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L23)

<a id="site-bef26fb415f4a4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L26)

<a id="site-f1a005b167411c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L27)

<a id="site-f527dcaec478f8"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L28)

<a id="site-6718431f01e517"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L31)

<a id="site-7d3809775e0846"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L32)

<a id="site-ecde27636ad2d1"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L33)

<a id="site-1953d21229ac4a"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L34)

<a id="site-c9bd3a473285f8"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L37)

<a id="site-3da02c804c0de7"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L38)

<a id="site-c439bf6bfb282e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L39)

<a id="site-24906134302690"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L40)

<a id="site-e603d80181044b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t5))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L41)

<a id="site-7e218dd219f26a"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L44)

<a id="site-72a4951ce4e97f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L45)

<a id="site-87adf99c74b02f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L46)

<a id="site-f2b6eaf8a12e87"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L47)

<a id="site-306e7f914238b4"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L48)

<a id="site-23f321c25ee6cc"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[5], get<5>(t6))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L49)

<a id="site-b18bc61b105984"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L52)

<a id="site-3e2cb5efde4b6e"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L53)

<a id="site-abd7c6372d5124"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L54)

<a id="site-20e8b002602113"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L55)

<a id="site-77588e4335a824"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L56)

<a id="site-4bd3fb2506f156"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[5], get<5>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L57)

<a id="site-c921b6a64ee712"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[6], get<6>(t7))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L58)

<a id="site-210760c025d6d9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L61)

<a id="site-095e959b42ccdd"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L62)

<a id="site-efef5ef25332c9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L63)

<a id="site-ea5ae67fd9cd0b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L64)

<a id="site-81cb919bc20a9b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L65)

<a id="site-4d0eb7b143ddda"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[5], get<5>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L66)

<a id="site-86b2b3ea5a68da"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[6], get<6>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L67)

<a id="site-efcfae23e8bc82"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[7], get<7>(t8))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L68)

<a id="site-fdcd2cccf3b495"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L71)

<a id="site-55032a6545c305"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L72)

<a id="site-9d54687d7135a5"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L73)

<a id="site-8bee29cfceaaea"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L74)

<a id="site-81c903ba53a234"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L75)

<a id="site-fc8bb1b2cfce62"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[5], get<5>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L76)

<a id="site-8c18251b36e485"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[6], get<6>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L77)

<a id="site-5662ffe4f36523"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[7], get<7>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L78)

<a id="site-3aaad5ecb55165"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[8], get<8>(t9))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L79)

<a id="site-42c3d31ba7fcc6"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L83)

<a id="site-241dacab740d70"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L84)

<a id="site-833855dc88515f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L85)

<a id="site-e5d0c9f1e8987b"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[3], get<3>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L86)

<a id="site-2bb9484e087c1c"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[4], get<4>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L87)

<a id="site-32b03ea74f28ff"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[5], get<5>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L88)

<a id="site-10face742ae7a1"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[6], get<6>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L89)

<a id="site-cd70da345a36da"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[7], get<7>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L90)

<a id="site-2e4a802459cf47"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[8], get<8>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L91)

<a id="site-8b11498662f3cb"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[9], get<9>(t10))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L92)

<a id="site-4492c897789919"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L107)

<a id="site-352739ea4242a5"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L110)

<a id="site-5082ea91b81081"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t2))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L111)

<a id="site-6173276df0e21f"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L114)

<a id="site-d35748b82bf7d0"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L115)

<a id="site-4eadbfaaf68163"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[2], get<2>(t3))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L116)

<a id="site-6929edaa371657"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[0], get<0>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L119)

<a id="site-a407501cb657c9"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(data[1], get<1>(t4))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tuple.cu#L120)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
