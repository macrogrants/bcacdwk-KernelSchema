# PORTABLE · 库调用的实际操作数（55）

先在本版本定位相应函数和参数；仅作工程连接的检索结果未作为设备能力。

<a id="site-5e8a2564ec9199"></a> `~cublasLtGemmExDispatcher`。释放对应分配的设备指针。本处实参 `(workspace)`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/profiler/include/cutlass/profiler/cublas_helpers.h#L320)

<a id="site-2de10bd4f3a962"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L331)

<a id="site-e653ace96f267b"></a> `reduce_indices_`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/reduction/kernel/tensor_reduce_affine_strided.h#L345)

<a id="site-304e7f57350f21"></a> `fill`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fill.cu#L45)

<a id="site-8df412373f90fd"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(fill, NVBENCH_TYPE_AXES(integral_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fill.cu#L58)

<a id="site-3e6ba8e8845cf3"></a> `thrust::detail::it_difference_t<InputIterator> count`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/count.inl#L47)

<a id="site-7084ae00856809"></a> `thrust::detail::it_difference_t<InputIterator> count_if`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<DerivedPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/count.inl#L59)

<a id="site-8d21e2b28df710"></a> `OutputIterator transform_inclusive_scan`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L31)

<a id="site-39771cf7ec0a54"></a> `OutputIterator transform_inclusive_scan`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L56)

<a id="site-d12cc3413fcb83"></a> `OutputIterator transform_exclusive_scan`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<ExecutionPolicy>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L81)

<a id="site-ec2575182a7802"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(vec[0] == get_expected_value(fill_byte))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/algorithm/copy.cu#L102)

<a id="site-b4f6d883c9d9b0"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(vec[1] == 0xbeef)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/algorithm/copy.cu#L103)

<a id="site-66a1cdc554b35d"></a> 由 CUDAX 测试驱动核对该谓词。本处实参 `(!memcmp(mdspan_buffer.data(), buffer.data, mdspan_buffer.size()))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/algorithm/copy.cu#L168)

<a id="site-6e97be9556d000"></a> `typename detail::raw_reference<T>::type raw_reference_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/raw_reference_cast.h#L144)

<a id="site-bce6be5e970fb1"></a> `typename detail::raw_reference<const T>::type raw_reference_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&ref)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/raw_reference_cast.h#L150)

<a id="site-85052689208b68"></a> `TestCountSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.begin(), data.end(), 0), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L11)

<a id="site-18e8ca41e9c055"></a> `TestCountSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.begin(), data.end(), 1), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L12)

<a id="site-47fb80a2b31d22"></a> `TestCountSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.begin(), data.end(), 2), 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L13)

<a id="site-846e321f600e2f"></a> `TestCount`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L20)

<a id="site-dadbcf4e432840"></a> `TestCount`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L21)

<a id="site-bc304eb6100744"></a> `TestCount`。用测试框架比较两个值相等。本处实参 `(cpu_result, gpu_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L26)

<a id="site-283e0105966135"></a> `TestCountIfSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count_if(data.begin(), data.end(), greater_than_five<T>()), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L46)

<a id="site-418f84a7e2cbb9"></a> `TestCountIf`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L53)

<a id="site-0ad0a1ba6a5dac"></a> `TestCountIf`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L54)

<a id="site-06c1df56a5a432"></a> `TestCountIf`。用测试框架比较两个值相等。本处实参 `(cpu_result, gpu_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L59)

<a id="site-93f576b3b9aa6e"></a> `TestCountFromConstIteratorSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.cbegin(), data.cend(), 0), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L68)

<a id="site-0dde8292aa6644"></a> `TestCountFromConstIteratorSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.cbegin(), data.cend(), 1), 3)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L69)

<a id="site-813eb99e947841"></a> `TestCountFromConstIteratorSimple`。用测试框架比较两个值相等。本处实参 `(thrust::count(data.cbegin(), data.cend(), 2), 0)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L70)

<a id="site-162f83306cac5b"></a> `TestCountDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L83)

<a id="site-3994198e288f13"></a> `TestCountDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L88)

<a id="site-2a2434a8561d55"></a> `TestCountDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L100)

<a id="site-6b0f209429b2bc"></a> `TestCountDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L102)

<a id="site-dcf741825b573b"></a> `TestCountDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L102)

<a id="site-17a002c22594bf"></a> `TestCountDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L102)

<a id="site-fc27273be7b5d3"></a> `TestCountDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L104)

<a id="site-4fe2fa680d9e57"></a> `TestCountWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L112)

<a id="site-47fcdf90b8ac82"></a> `TestCountWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(result, 1)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L116)

<a id="site-7dd5e38a2bc312"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(fabs(Y[ind] - (Y0(ind) + NITER * alpha * X0(ind))) < 0.0001)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/parallel_for_repeat.cu#L70)

<a id="site-c640172a1ae99d"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(fabs(X[ind] - X0(ind)) < 0.0001)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/parallel_for_repeat.cu#L73)

<a id="site-1d1b0cec2f275b"></a> `free`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/malloc_and_free.h#L32)

<a id="site-034211b03b2f59"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L67)

<a id="site-d9afda91145c09"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L79)

<a id="site-2409bbca2a13c2"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L92)

<a id="site-c5d5c71b6369d0"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L111)

<a id="site-391ff121304f46"></a> `dump_fragment`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L117)

<a id="site-b5a028203211c9"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L140)

<a id="site-d1e38eff39086b"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L148)

<a id="site-15ecfd2ce3e7a3"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L159)

<a id="site-99bb05f0b14cf4"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L164)

<a id="site-f050636fb9b7c1"></a> `dump_shmem`。CTA 的参与线程会合，并使同步点之前的共享/全局写对参与线程可见。条件分支内调用须保证全块的一致参与。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/device_dump.h#L182)

<a id="site-6fb5b5817ec0f0"></a> 容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float, uninitialized_allocator<float>>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/uninitialized_vector.cu#L52)

<a id="site-9acd6d8952dc38"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(thrust::all_of(vec.begin() + 20, vec.end(), _1 == 13))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/uninitialized_vector.cu#L70)

<a id="site-78af93255f34fe"></a> `get_temporary_buffer`。在实际流上按序申请显存，跨流消费时要建立依赖。本处实参 `(&ptr, sizeof(T) * n, nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L32)

<a id="site-4429898e1891ef"></a> `get_temporary_buffer`。读取并清除线程的上一 CUDA 错误；异步执行错误可能在较晚的同步点出现。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L36)

<a id="site-8a828833ef3091"></a> `get_temporary_buffer`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&ptr, sizeof(T) * n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L40)

<a id="site-5ab97914e4e745"></a> `return_temporary_buffer`。在传入流上把存储归还内存池。本处实参 `(void_ptr, nullptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L56)

<a id="site-18c462930c3525"></a> `return_temporary_buffer`。读取并清除线程的上一 CUDA 错误；异步执行错误可能在较晚的同步点出现。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L60)

<a id="site-904ebdd2e2bb69"></a> `return_temporary_buffer`。释放对应分配的设备指针。本处实参 `(void_ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L64)

<a id="site-1a317d475bf950"></a> `get_temporary_buffer`。在实际流上按序申请显存，跨流消费时要建立依赖。本处实参 `(&ptr, sizeof(T) * n, get_stream(system))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L78)

<a id="site-af24299237eb91"></a> `get_temporary_buffer`。读取并清除线程的上一 CUDA 错误；异步执行错误可能在较晚的同步点出现。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L82)

<a id="site-2597f9e5a356bf"></a> `get_temporary_buffer`。申请指定字节的设备存储，检查返回码和生命周期。本处实参 `(&ptr, sizeof(T) * n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L86)

<a id="site-033a7efbf2e589"></a> `return_temporary_buffer`。在传入流上把存储归还内存池。本处实参 `(void_ptr, get_stream(system))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L102)

<a id="site-6efc1165c34a72"></a> `return_temporary_buffer`。读取并清除线程的上一 CUDA 错误；异步执行错误可能在较晚的同步点出现。本处实参 `()`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L106)

<a id="site-e30d1c98eb901c"></a> `return_temporary_buffer`。释放对应分配的设备指针。本处实参 `(void_ptr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/temporary_buffer.h#L110)

<a id="site-6b6bac9bbfb162"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L16)

<a id="site-50e8e875614272"></a> `basic`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L18)

<a id="site-5a9b4d49f1262e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。本处实参 `(basic, NVBENCH_TYPE_AXES(fundamental_types))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L34)

<a id="site-18bdae14d6264d"></a> `TestReduceSimple`。用测试框架比较两个值相等。本处实参 `(thrust::reduce(v.begin(), v.end()), 2)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L27)

<a id="site-2b93937e870773"></a> `TestReduceSimple`。用测试框架比较两个值相等。本处实参 `(thrust::reduce(v.begin(), v.end(), (T) 10), 12)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L30)

<a id="site-7041ac39acaeae"></a> `TestReduceDispatchExplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L43)

<a id="site-f36ff1abf6c366"></a> `TestReduceDispatchExplicit`。用测试框架比较两个值相等。本处实参 `(true, sys.is_valid())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L48)

<a id="site-86a319c8aabaa5"></a> `TestReduceDispatchImplicit`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L60)

<a id="site-da0b969f82ce4c"></a> `TestReduceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。所选模板参数 `<my_tag>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L62)

<a id="site-734154ba582f8b"></a> `TestReduceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.begin())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L62)

<a id="site-45da4de8c29635"></a> `TestReduceDispatchImplicit`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。本处实参 `(vec.end())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L62)

<a id="site-3637baa3aa159f"></a> `TestReduceDispatchImplicit`。用测试框架比较两个值相等。本处实参 `(13, result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L64)

<a id="site-fc46b5d44a62f0"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L73)

<a id="site-b23aa1e074533b"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L74)

<a id="site-f8f6383dfbc153"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(h_result, d_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L81)

<a id="site-edf02cd1f009d7"></a> `TestReduceMixedTypes`。用测试框架比较两个值相等。本处实参 `(thrust::reduce(float_input.begin(), float_input.end(), (int) 0), 10)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L95)

<a id="site-305be1cad9a218"></a> `TestReduceMixedTypes`。用测试框架比较两个值相等。本处实参 `(thrust::reduce(int_input.begin(), int_input.end(), (float) 0.5), 10.5)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L98)

<a id="site-582fe37bb2251f"></a> `TestReduceMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L102)

<a id="site-5446cefee0cd1c"></a> `TestReduceMixedTypesHost`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L102)

<a id="site-750f3e162bf87d"></a> `TestReduceMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<float>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L107)

<a id="site-69ad6875ac9aa5"></a> `TestReduceMixedTypesDevice`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<int>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L107)

<a id="site-67c71cbef253b8"></a> `operator()`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L116)

<a id="site-3ea101373fff41"></a> `operator()`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L117)

<a id="site-adb862646dd603"></a> `operator()`。用测试框架比较两个值相等。本处实参 `(cpu_result, gpu_result)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L124)

<a id="site-280083d706045b"></a> `TestReduceWithIndirection`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(&table[0])`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L154)

<a id="site-7504a5fefb4bc2"></a> `TestReduceWithIndirection`。用测试框架比较两个值相等。本处实参 `(result, T(1))`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L156)

<a id="site-7dc4738144c0e7"></a> `TestReduceWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(::cuda::std::distance(begin, end), 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L184)

<a id="site-25eba7b75ea0b9"></a> `TestReduceWithBigIndexesHelper`。用测试框架比较两个值相等。本处实参 `(result, 1ll << magnitude)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L188)

<a id="site-68f3ac597645a2"></a> `trtllm_allreduce_fusion`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(status)`。 [真实调用或声明](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_allreduce_fusion.cu#L91)

<a id="site-ddf5e027a1f52b"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L83)

<a id="site-36eff6dc5c7e67"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L107)

<a id="site-617bb743f8aebe"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L132)

<a id="site-4f929b0cd71d93"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L133)

<a id="site-1de7e3f2bb346d"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L163)

<a id="site-3a85f9f1f2ccac"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L189)

<a id="site-a3d4ab0727576c"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L216)

<a id="site-1571699f2a4c00"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(input.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L217)

<a id="site-d957f2703b3d0c"></a> 将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。本处实参 `(counts.data())`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for.cu#L241)

<a id="site-ebc3b9bcc2bf45"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L28)

<a id="site-822d6bcc0af903"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L33)

<a id="site-eb4a39e230455b"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L43)

<a id="site-e66465d2623b93"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L53)

<a id="site-4f13c7acf51d31"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L64)

<a id="site-132cae6d42efc6"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<InputSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L65)

<a id="site-263fe5999da00a"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L78)

<a id="site-39cb2ba6d6d9ec"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<System>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L89)

<a id="site-73dfb90d2e72f8"></a> `super_t`。通过执行策略选择后端；输出次序及同步状态要由具体算法合同决定。所选模板参数 `<InputSystem>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/temporary_array.inl#L90)

<a id="site-4959a9539e9a67"></a> `ncclProfiler_init`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。本处实参 `(ncclProfiler_v1->init(context, eActivationMask))`。 [真实调用或声明](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/profiler/profiler_v1.cc#L141)

<a id="site-aad98633219dce"></a> `assert_rt_wrap`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(code)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/utils.h#L38)

<a id="site-c7ae187967fc17"></a> `assert_rt_wrap`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。本处实参 `(code == cudaSuccess)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/utils.h#L41)

<a id="site-2bb0970dcdbef3"></a> 释放对应分配的设备指针。本处实参 `(arr)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/annotated_ptr/utils.h#L79)

<a id="site-62b2a578809c00"></a> `nixlLibfabricEngine::registerMem`。为当前 host 线程切换运行时 device 上下文。本处实参 `(mem.devId)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.cpp#L727)

<a id="site-c9c3dc43001040"></a> `nixlLibfabricEngine::registerMem`。将错误码格式化成文本，原错误来自返回码或同步点。本处实参 `(cuda_ret)`。 [真实调用或声明](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/src/plugins/libfabric/libfabric_backend.cpp#L730)

<a id="site-1214fdb7231c86"></a> `TestVectorManipulation`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。所选模板参数 `<T>`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_manipulation.cu#L13)

<a id="site-fca13b4b7c3539"></a> `TestVectorManipulation`。用测试框架比较两个值相等。本处实参 `(src.size(), n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_manipulation.cu#L14)

<a id="site-b376dea09bd5e0"></a> `TestVectorManipulation`。用测试框架比较两个值相等。本处实参 `(test0.size(), n)`。 [真实调用或声明](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/vector_manipulation.cu#L19)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-827dc408d)
