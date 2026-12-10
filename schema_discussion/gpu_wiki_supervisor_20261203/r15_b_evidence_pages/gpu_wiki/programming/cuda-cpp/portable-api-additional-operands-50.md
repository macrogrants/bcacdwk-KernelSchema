# PORTABLE · 算法实参和分发对象（50）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-ecb51d1f67c85f0"></a> `operator()`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `idAndSegIt, idAndSegIt + SS.size(), isMH.begin(), NestedFunctionCall{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L144)

<a id="operand-6a4165672b8155b"></a> `operator()`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `nestedTupleIt, nestedTupleIt + n, SortPred{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_function.cu#L170)

<a id="operand-c193d063c715f6c"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin()), thrust::make_zip_iterator(h_data0.end(), h_data1.end()), cuda::std::make_tuple<T, T>(0, 0), TuplePlus<Tuple>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce.cu#L32)

<a id="operand-e8c79023a188370"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin()), thrust::make_zip_iterator(d_data0.end(), d_data1.end()), ::cuda::std::make_tuple<T, T>(0, 0), TuplePlus<Tuple>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce.cu#L39)

<a id="operand-ca544c16758b8c1"></a> `operator()`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::host, thrust::make_zip_iterator(h_begin1, h_begin2), thrust::make_zip_iterator(h_begin1, h_begin2) + n, h_begin3, thrust::make_zip_iterator(h_begin4, h_begin5), h_begin6`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L138)

<a id="operand-4f202ec7a5eec2c"></a> `operator()`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::device, thrust::make_zip_iterator(d_begin1, d_begin2), thrust::make_zip_iterator(d_begin1, d_begin2) + n, d_begin3, thrust::make_zip_iterator(d_begin4, d_begin5), d_begin6`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_reduce_by_key.cu#L153)

<a id="operand-a40458cb4dde23b"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `thrust::make_zip_iterator(h_data0.begin(), h_data1.begin()), thrust::make_zip_iterator(h_data0.end(), h_data1.end()), h_result.begin(), TuplePlus<Tuple>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L39)

<a id="operand-24d0f81c987ca5e"></a> `operator()`。做包含当前位置元素的前缀扫描。实参 `thrust::make_zip_iterator(d_data0.begin(), d_data1.begin()), thrust::make_zip_iterator(d_data0.end(), d_data1.end()), d_result.begin(), TuplePlus<Tuple>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_scan.cu#L44)

<a id="operand-92e0eedf9e08e8e"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `thrust::make_zip_iterator(h1.begin(), h2.begin()), thrust::make_zip_iterator(h1.end(), h2.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L18)

<a id="operand-8f21750859c0719"></a> `operator()`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `thrust::make_zip_iterator(d1.begin(), d2.begin()), thrust::make_zip_iterator(d1.end(), d2.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort.cu#L22)

<a id="operand-2cb45680159ac50"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `thrust::make_zip_iterator(h1.begin(), h2.begin()), thrust::make_zip_iterator(h1.end(), h2.end()), h3.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L22)

<a id="operand-c9dc6b14554e1d6"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `thrust::make_zip_iterator(d1.begin(), d2.begin()), thrust::make_zip_iterator(d1.end(), d2.end()), d3.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L24)

<a id="operand-4e637f1cd26ae3e"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `h1.begin(), h1.end(), thrust::make_zip_iterator(h3.begin(), h4.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L33)

<a id="operand-7339d87d476d913"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `d1.begin(), d1.end(), thrust::make_zip_iterator(d3.begin(), d4.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L34)

<a id="operand-16ad7dc90a2f345"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `thrust::make_zip_iterator(h1.begin(), h2.begin()), thrust::make_zip_iterator(h1.end(), h2.end()), thrust::make_zip_iterator(h3.begin(), h4.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L37)

<a id="operand-2f853c8b57a2b9f"></a> `operator()`。保持等价 key 原序并同步重排 value。实参 `thrust::make_zip_iterator(d1.begin(), d2.begin()), thrust::make_zip_iterator(d1.end(), d2.end()), thrust::make_zip_iterator(d3.begin(), d4.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/zip_iterator_sort_by_key.cu#L40)

<a id="operand-66c92c2221eb590"></a> `operator()`。在断言启用情况下检查传入布尔条件。实参 `false, "index out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/random_bijection.h#L121)

<a id="operand-816d6952342fe46"></a> `operator()`。定位首个不小于目标值的元素。实参 `begin, end, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L67)

<a id="operand-674d4cceeb574ce"></a> `operator()`。合并两段已排序范围。实参 `thrust::seq, r.first1, r.last1, r.first2, r.last2, r.result, r.comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/merge.h#L108)

<a id="operand-9efca8cd7df8b14"></a> `operator()`。以当前初始值和运算归约输入范围。实参 `thrust::seq, my_first + 1, my_last, sum_type(thrust::raw_reference_cast(*my_first)), binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/reduce_intervals.h#L69)

<a id="operand-4c2fdfd3b0e60be"></a> `operator*`。在断言启用情况下检查传入布尔条件。实参 `__item_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L182)

<a id="operand-ef76283a22508cf"></a> `operator*`。在断言启用情况下检查传入布尔条件。实参 `__get() != nullptr, "dereference of null annotated_ptr"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L133)

<a id="operand-ed0d91208ad7f67"></a> `operator*`。在断言启用情况下检查传入布尔条件。实参 `__current_ < static_cast<value_type>(__bijection_.size()), "shuffle_iterator::operator*: Trying to dereference a shuffle_iterator past the end!"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/shuffle_iterator.h#L134)

<a id="operand-1b27f3126bc0a90"></a> `operator++`。在断言启用情况下检查传入布尔条件。实参 `__item_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L195)

<a id="operand-aba75076f36c31f"></a> `operator-`。在断言启用情况下检查传入布尔条件。实参 `__x.stride() == __y.stride(), "Taking the difference of two strided_iterators with different stride"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/strided_iterator.h#L300)

<a id="operand-e9f23fb80d340bf"></a> `operator-`。在断言启用情况下检查传入布尔条件。实参 `__diff % __x.stride() == 0, "Underlying iterator difference must be divisible by the stride"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/strided_iterator.h#L301)

<a id="operand-55d80e4e438df41"></a> `operator-`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L148)

<a id="operand-221f5ebb221bf80"></a> `operator->`。在断言启用情况下检查传入布尔条件。实参 `__item_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L189)

<a id="operand-3151946401a9b07"></a> `operator<<`。在断言启用情况下检查传入布尔条件。实参 `__shift >= 0 && __shift < 32, "shift must be in range [0, 32)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/lane_mask.h#L242)

<a id="operand-e64cbf25224e75d"></a> `operator==`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `_value >= 0 && "Reading a dead uniwue_id is not allowed."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L67)

<a id="operand-cd4287f3e218b2d"></a> `operator==`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `this == &rhs && "Distinct unique_id objects may not contain the same value."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L70)

<a id="operand-6eaebe819c9dc01"></a> `operator==`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `rhs._value >= 0 && "Reading a dead uniwue_id is not allowed."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L73)

<a id="operand-4fe34784a41f9cd"></a> `operator==`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/ptr__funcs.h#L153)

<a id="operand-738d6a1c8cfda91"></a> `operator>>`。在断言启用情况下检查传入布尔条件。实参 `__shift >= 0 && __shift < 32, "shift must be in range [0, 32)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/lane_mask.h#L268)

<a id="operand-4e5d3eee45e2c20"></a> `operator[]`。在断言启用情况下检查传入布尔条件。实参 `__offset(__n) != nullptr, "dereference of null annotated_ptr"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L139)

<a id="operand-1b6529e2fcf0f84"></a> `partition`。按谓词划分输入范围。实参 `select_system(system), first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/partition.inl#L209)

<a id="operand-4d476b269c70ae6"></a> `partition`。按谓词划分输入范围。实参 `select_system(system1, system2), first, last, stencil, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/partition.inl#L224)

<a id="operand-9f023e3d5527f0a"></a> `persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `kv_lens, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L120)

<a id="operand-eca5bfbc3e33e5e"></a> `persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `qo_lens, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L121)

<a id="operand-75eebad13a59337"></a> `persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L125)

<a id="operand-904d5ec2959dc23"></a> `persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L127)

<a id="operand-50e103b45902fc7"></a> `place_partition`。在断言启用情况下检查传入布尔条件。实参 `scope != place_partition_scope::green_context, "Green contexts unsupported."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/place_partition.cuh#L84)

<a id="operand-5024a7c63b2bc8e"></a> `pop_front`。在断言启用情况下检查传入布尔条件。实参 `!empty(), ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L109)

<a id="operand-0a12aa07d2c1f90"></a> `predicate_k`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tXcX[(0, rest_v), 0, rest_k][1], limit`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L602)

<a id="operand-2425fea925d9e95"></a> `predicate_k_3d`。对逻辑坐标/界限做逐分量比较，供边缘谓词使用。实参 `tXcX[(0, rest_v), 0, rest_k][2], limit`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/utils.py#L628)

<a id="operand-0ae4a18650489cf"></a> `preferred_cluster_can_implement`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/cluster.hpp#L78)

<a id="operand-cc59930c637e98d"></a> `preferred_cluster_can_implement`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `AtomThrShapeMNK{}`。 模板 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/cluster.hpp#L78)

<a id="operand-6bebc6674f436da"></a> `preferred_cluster_can_implement`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/cluster.hpp#L78)

<a id="operand-321f8c1dacda9ab"></a> `preferred_cluster_can_implement`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `AtomThrShapeMNK{}`。 模板 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/cluster.hpp#L78)

<a id="operand-4eb7e12d199b592"></a> `prev_power_of_two`。在断言启用情况下检查传入布尔条件。实参 `__t >= _Tp{0}, "cuda::is_power_of_two requires non-negative input"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/pow2.h#L64)

<a id="operand-f8886ac63251ad3"></a> `print`。按原输入范围次序搬到目标起点。实参 `v.begin(), v.end(), std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L59)

<a id="operand-18ab3720ceb2f75"></a> `print`。按原输入范围次序搬到目标起点。实参 `v.begin(), v.end(), std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L74)

<a id="operand-ab054851bd01729"></a> `print_range`。按原输入范围次序搬到目标起点。实参 `first, last, std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L27)

<a id="operand-5f9021a647b5ae9"></a> `print_range`。按原输入范围次序搬到目标起点。实参 `first, last, std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summary_statistics.cu#L127)

<a id="operand-716152eb7987283"></a> `print_range`。按原输入范围次序搬到目标起点。实参 `first, last, std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L54)

<a id="operand-32e8ae63a871785"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- tensor [%d x %d] ----------\n', rows, cols`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L173)

<a id="operand-69f5ce3d8b655d9"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'['`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L176)

<a id="operand-f466e77ff3a6ea9"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `', '`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L179)

<a id="operand-928ad411d9930d7"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'%10.6f', tensor[i, j].to(cutlass.Float32)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L180)

<a id="operand-1bc60e6564e0c81"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `']\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L181)

<a id="operand-2801898b18271dd"></a> `print_tensor`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'----------------------------------\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L183)

<a id="operand-e1f8aed4b18c2f9"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- tensor [%d x %d] ----------\n', rows, cols`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L148)

<a id="operand-d9ad03f6d0089a9"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'['`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L151)

<a id="operand-ccd572f5cc0318a"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `', '`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L154)

<a id="operand-86d7ff68d0e76c9"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'%10.6f', tensor[i, j].to(cutlass.Float32)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L155)

<a id="operand-45860dbc2125b0c"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `']\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L156)

<a id="operand-1397a7ef8f69fcc"></a> `print_tensor_2d`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'----------------------------------\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L158)

<a id="operand-9754fb702226b8b"></a> `print_tensor_flat`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- tensor [flat, size=%d] ----------\n', total_size`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L196)

<a id="operand-8b4be0d12ac0b48"></a> `print_tensor_flat`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'[%d] = %10.6f\n', i, tensor.flat_ref(i).to(cutlass.Float32)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L199)

<a id="operand-ca17c0ae827d8a0"></a> `print_tensor_flat`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'----------------------------------\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L201)

<a id="operand-737aa2598fb2e59"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'---------- tensor [%d x %d] (showing %d x %d) ----------\n', rows, cols, print_rows, print_cols`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L221)

<a id="operand-bbd8856989b8edc"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'['`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L224)

<a id="operand-2d159078e3f6e00"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `', '`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L227)

<a id="operand-268c586268ad413"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'%10.6f', tensor[i, j].to(cutlass.Float32)`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L228)

<a id="operand-8d7344dbf5922b0"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `', ...'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L230)

<a id="operand-7d4cb2d1b694d1d"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `']\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L231)

<a id="operand-221a69b6b1742eb"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'... (%d more rows)\n', rows - print_rows`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L234)

<a id="operand-c782d8228bc5e21"></a> `print_tensor_partial`。向设备调试输出格式化数据，留意调试代码改变时序。实参 `'----------------------------------\n'`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/utils.py#L236)

<a id="operand-d659484b426e722"></a> `print_vector`。按原输入范围次序搬到目标起点。实参 `v.begin(), v.end(), std::ostream_iterator<T>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L54)

<a id="operand-fa4ca745598c221"></a> `profile_persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `kv_lens, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L38)

<a id="operand-f4bae027557d0ad"></a> `profile_persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `qo_lens, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L39)

<a id="operand-e288685ed3468a5"></a> `profile_persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L43)

<a id="operand-ed7250f5399a949"></a> `profile_persistent_batch_attention`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0]`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/profiler/batch_attention.py#L45)

<a id="operand-941cd3cf901c45f"></a> `proxyServiceInitOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&asyncOp, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1589)

<a id="operand-bc33b2f05addc2b"></a> `proxyServiceInitOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&asyncOp->reqBuff, asyncOp->reqSize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1597)

<a id="operand-39e180c1d8d2c34"></a> `proxyServiceInitOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&asyncOp->respBuff, asyncOp->respSize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1604)

<a id="operand-0b94187594dd1ef"></a> `ptr_in_range`。在断言启用情况下检查传入布尔条件。实参 `__end >= __start, "ptr_in_range: __end must be greater than __start"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ptr_in_range.h#L77)

<a id="operand-80bc89eee560a5b"></a> `push`。在断言启用情况下检查传入布尔条件。实参 `__node != nullptr, "Cannot push a null pointer to the queue"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/atomic_intrusive_queue.cuh#L42)

<a id="operand-0a3662ee9c53012"></a> `push_back`。在断言启用情况下检查传入布尔条件。实参 `__item != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L134)

<a id="operand-c9acadabfefc596"></a> `push_front`。在断言启用情况下检查传入布尔条件。实参 `__item != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L123)

<a id="operand-4a383661b4a8c2d"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L115)

<a id="operand-d9ee960a5391b02"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L116)

<a id="operand-43f08a27a079013"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/kernel_hardware_info.h#L117)

<a id="operand-e7fdb3b10c94fac"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L115)

<a id="operand-94cd390f97ffe5d"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L116)

<a id="operand-6370c23388acdcb"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/kernel_hardware_info.h#L117)

<a id="operand-6419161cf5fa575"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_hardware_info.h#L121)

<a id="operand-2dce444084d0725"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_hardware_info.h#L122)

<a id="operand-84eababfb59d0a7"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/kernel_hardware_info.h#L123)

<a id="operand-87776cb2623f809"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L115)

<a id="operand-c04ed037662e25d"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L116)

<a id="operand-6efa3f788ea1103"></a> `query_device_max_active_clusters`。读取所选逻辑 mode 的元素数；带 padding 时它与存储跨度可不同。实参 `2`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/kernel_hardware_info.h#L117)

<a id="operand-2ec7a15a3b950b9"></a> `radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Key`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L235)

<a id="operand-2f8130d5c8bfdd8"></a> `radix_sort`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `Item`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L236)

<a id="operand-57576f4e6d1b0e2"></a> `radix_sort`。向上对齐到给定粒度后再分配或切块。实参 `sizeof(Key) * keys_count, 128`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L247)

<a id="operand-5c5dad2098e0777"></a> `radix_sort`。向上对齐到给定粒度后再分配或切块。实参 `sizeof(Item) * items_count, 128`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L248)

<a id="operand-01db5522ffbcdcb"></a> `radix_sort`。复制从源起点开始的指定数量元素。实参 `policy, temp_ptr, keys_count, keys`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L266)

<a id="operand-ca8db360976ad9e"></a> `radix_sort`。复制从源起点开始的指定数量元素。实参 `policy, temp_ptr, items_count, items`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L273)

<a id="operand-9c59b8c22fb98bb"></a> `radix_sort_keys`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `key_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L42)

<a id="operand-c5f317d04908e24"></a> `radix_sort_keys`。用 selector 标识两个交替缓冲中的当前结果；排序后应读当前指针。实参 `value_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L43)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
