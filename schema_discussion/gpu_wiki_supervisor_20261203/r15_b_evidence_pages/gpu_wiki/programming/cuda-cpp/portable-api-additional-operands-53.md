# PORTABLE · 算法实参和分发对象（53）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-fac108cf09e3d8d"></a> `select`。统计满足谓词的输入数。实参 `in.cbegin(), in.cend(), select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/if.cu#L102)

<a id="operand-ffff58a70b982da"></a> `select_cluster_shape`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/cluster.hpp#L53)

<a id="operand-2c1a2007600466a"></a> `select_cluster_shape`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/cluster.hpp#L66)

<a id="operand-8a5b1a2f45632fc"></a> `select_cluster_shape`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/cluster.hpp#L53)

<a id="operand-ea5e155a3503e80"></a> `select_cluster_shape`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/cluster.hpp#L66)

<a id="operand-9a2398f0ecf84ff"></a> `select_tensor`。把给定指针/引擎和布局组成 view。实参 `std::forward<Tensor>(t).data(), select<Is...>(t.layout())`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/csrc/kerutils/include/kerutils/common/cute_ext.hpp#L67)

<a id="operand-9be7d4f36402679"></a> `selective_state_update`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `false, "x must have 3 dimensions (single-token) or 4 dimensions (multi-token), got ", x.dim()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L676)

<a id="operand-5d862959ddc5e66"></a> `sequence`。从 init 按步长填充序列。实参 `policy(alloc, launch), output.begin(), output.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L27)

<a id="operand-181f2f627f4043d"></a> `sequence`。从 init 按步长填充序列。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sequence.inl#L79)

<a id="operand-20a21ddf1415b78"></a> `sequence`。从 init 按步长填充序列。实参 `select_system(system), first, last, init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sequence.inl#L92)

<a id="operand-90059ee0927d94f"></a> `sequence`。从 init 按步长填充序列。实参 `select_system(system), first, last, init, step`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sequence.inl#L105)

<a id="operand-6a2247a9fee41c1"></a> `set_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L95)

<a id="operand-6f9171766d0864c"></a> `set_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L96)

<a id="operand-8509a56d04224a4"></a> `set_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L97)

<a id="operand-4b4382eb4d0d156"></a> `set_intersection_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L183)

<a id="operand-6c23d43582cbecb"></a> `set_intersection_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L184)

<a id="operand-12d05d4a6794741"></a> `set_intersection_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L185)

<a id="operand-6c00e131a892a16"></a> `set_symmetric_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L277)

<a id="operand-ff07c659b5abd17"></a> `set_symmetric_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L278)

<a id="operand-374d4791b8ad414"></a> `set_symmetric_difference_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L279)

<a id="operand-5cc1e70fb7064c0"></a> `set_union_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L368)

<a id="operand-63990d27db273a5"></a> `set_union_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L369)

<a id="operand-d91c189a2f4e45a"></a> `set_union_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/set_operations.inl#L370)

<a id="operand-702dd381683f80f"></a> `set_value`。在断言启用情况下检查传入布尔条件。实参 `__valid_args, "internal error: predecessor results are not stored in the bulk operation state"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/task_scheduler.cuh#L413)

<a id="operand-c4a51f7782568f2"></a> `shuffle_copy`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `std::uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L97)

<a id="operand-bd66d3587666be3"></a> `shuffle_copy`。按需对被解引用的底层值应用 unary 函子。实参 `construct_key_flag_op, decltype(indices), key_flag_tuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L98)

<a id="operand-86a466199c49dda"></a> `shuffle_copy`。接收并丢弃输出值，算法本身仍可返回计数。实参 `std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L102)

<a id="operand-f3494daacbf6b27"></a> `shuffle_copy`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `std::size_t`。 模板 `std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L102)

<a id="operand-4da1d0142eefe75"></a> `shuffle_copy`。做包含当前位置元素的前缀扫描。实参 `exec, key_flag_it, key_flag_it + n, gather_output_it, key_flag_scan_op()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L107)

<a id="operand-9c00b27f9a67c19"></a> `simple_moving_average`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `data.begin(), data.end(), temp.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/simple_moving_average.cu#L54)

<a id="operand-708f31430e55716"></a> `simple_moving_average`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `temp.begin() + w, temp.end(), temp.begin(), output.begin(), minus_and_divide<T>(T(w))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/simple_moving_average.cu#L58)

<a id="operand-14285a7824d7d0e"></a> `smart_sort`。按原输入范围次序搬到目标起点。实参 `policy, values.begin(), values.end(), items_first`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L348)

<a id="operand-6970c1d70427a65"></a> `smart_sort`。按原输入范围次序搬到目标起点。实参 `policy, keys.begin(), keys.end(), keys_first`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L364)

<a id="operand-e08e2722990a32a"></a> `sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L207)

<a id="operand-20de9167fda654c"></a> `sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `select_system(system), first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L220)

<a id="operand-3adf2026dc81e70"></a> `sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `exec, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L35)

<a id="operand-cbcbc0ae2b7e6cb"></a> `sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `exec, first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L46)

<a id="operand-0e6eeb1f99e78b4"></a> `sort_by_key`。按 key 重排并同步移动配对 value。实参 `select_system(system1, system2), keys_first, keys_last, values_first`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L265)

<a id="operand-d4a524ee8a18b50"></a> `sort_by_key`。按 key 重排并同步移动配对 value。实参 `select_system(system1, system2), keys_first, keys_last, values_first, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L283)

<a id="operand-5156b9ff44ee695"></a> `sort_by_key`。按 key 重排并同步移动配对 value。实参 `exec, keys_first, keys_last, values_first, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L57)

<a id="operand-e1177908bad2d59"></a> `sort_by_key`。保持等价 key 原序并同步重排 value。实参 `exec, keys_first, keys_last, values_first, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L72)

<a id="operand-13839dc0e6c6b14"></a> `sort_keys_and_values`。按 key 重排并同步移动配对 value。实参 `values.begin(), values.begin() + num_items, keys.begin(), comperator_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L58)

<a id="operand-57f914e50ec15d9"></a> `sort_keys_and_values`。按 key 重排并同步移动配对 value。实参 `keys.begin(), keys.begin() + num_items, values.begin(), comperator_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_pairs.cu#L59)

<a id="operand-801417b395a5885"></a> `sort_on_device`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_vec.begin(), d_vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cpp_integration/device.cu#L13)

<a id="operand-e0e6d1f706b9ddc"></a> `sort_on_device`。按原输入范围次序搬到目标起点。实参 `d_vec.begin(), d_vec.end(), h_vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cpp_integration/device.cu#L16)

<a id="operand-93c3852cc05e2fd"></a> `sort_unordered_results`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_res_keys.begin(), h_res_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_keys.cu#L63)

<a id="operand-09b1bf097ace4d8"></a> `sort_unordered_results`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_pairs, h_pairs + h_res_keys.size()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/examples/device/example_device_topk_pairs.cu#L74)

<a id="operand-889f76cc4defb6e"></a> `sparse_histogram`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L111)

<a id="operand-2f43bb0ec51fc3e"></a> `sparse_histogram`。按所选算术组成内积。实参 `data.begin(), data.end() - 1, data.begin() + 1, IndexType(1), cuda::std::plus<IndexType>(), cuda::std::not_equal_to<ValueType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L117)

<a id="operand-5e07dba09f1005d"></a> `sparse_histogram`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `data.begin(), data.end(), thrust::constant_iterator<IndexType>(1), histogram_values.begin(), histogram_counts.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/histogram.cu#L130)

<a id="operand-72fe3d01fb6cb9c"></a> `splice`。在断言启用情况下检查传入布尔条件。实参 `first.__item_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L241)

<a id="operand-6af1f9ca0b7c849"></a> `splice`。在断言启用情况下检查传入布尔条件。实参 `last.__predecessor_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L242)

<a id="operand-8779e88c2d0eb2b"></a> `splice`。在断言启用情况下检查传入布尔条件。实参 `first.__predecessor_ != nullptr, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L253)

<a id="operand-ee052688591f6d0"></a> `split_varlen_input`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `seq_len_list, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L63)

<a id="operand-3b39310615e5363"></a> `stable_partition`。将范围内元素按逆序排列。实参 `policy, ret, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L347)

<a id="operand-b6dbac51e95bd41"></a> `stable_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L233)

<a id="operand-6627d83dfa890a9"></a> `stable_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `select_system(system), first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L246)

<a id="operand-ddd3e4696fbd8b0"></a> `stable_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `exec, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L80)

<a id="operand-5a26bb8cf39b250"></a> `stable_sort`。将范围内元素按逆序排列。实参 `exec, first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/sort.h#L61)

<a id="operand-45e26cb8d6c2cfd"></a> `stable_sort_by_key`。保持等价 key 原序并同步重排 value。实参 `select_system(system1, system2), keys_first, keys_last, values_first`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L299)

<a id="operand-399d49432c5416c"></a> `stable_sort_by_key`。保持等价 key 原序并同步重排 value。实参 `select_system(system1, system2), keys_first, keys_last, values_first, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/sort.inl#L317)

<a id="operand-1a6a1eac0bfdf6a"></a> `stable_sort_by_key`。保持等价 key 原序并同步重排 value。实参 `exec, keys_first, keys_last, values_first, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L91)

<a id="operand-2dcf9a6973cb334"></a> `stable_sort_by_key`。将范围内元素按逆序排列。实参 `exec, first1, last1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/sort.h#L92)

<a id="operand-ad4bf87c300e365"></a> `stable_sort_by_key`。将范围内元素按逆序排列。实参 `exec, first2, first2 + (last1 - first1)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/sort.h#L93)

<a id="operand-8e1d18d095bdf87"></a> `stable_sort_by_key`。将范围内元素按逆序排列。实参 `exec, first1, last1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/sort.h#L98)

<a id="operand-5414106e6fc11e6"></a> `stable_sort_by_key`。将范围内元素按逆序排列。实参 `exec, first2, first2 + (last1 - first1)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/sort.h#L99)

<a id="operand-900c5ccb171fdac"></a> `store`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic.local.pass.cpp#L17)

<a id="operand-e8b31fd11815f87"></a> `store_relaxed_device_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_store_non_volatile.cu#L5)

<a id="operand-4c8765441a52bd3"></a> `sub_relaxed_device_non_volatile`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/atomic_codegen/atomic_sub_non_volatile.cu#L5)

<a id="operand-643a32042885b7e"></a> `sum_sparse_vectors`。按所选算术组成内积。实参 `temp_index.begin(), temp_index.end() - 1, temp_index.begin() + 1, size_t(0), cuda::std::plus<size_t>(), cuda::std::not_equal_to<IndexType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L62)

<a id="operand-ffc654f88b93887"></a> `sum_sparse_vectors`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `temp_index.begin(), temp_index.end(), temp_value.begin(), C_index.begin(), C_value.begin(), cuda::std::equal_to<IndexType>(), cuda::std::plus<ValueType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sparse_vector.cu#L76)

<a id="operand-b2d6a4f5dd21d44"></a> `swap_ranges`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, first1, last1, first2, zip_iterator{first1, first2}, ::cuda::proclaim_copyable_arguments(__swap_f{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/swap_ranges.h#L63)

<a id="operand-90562ed0a1e23c1"></a> `sync`。在断言启用情况下检查传入布尔条件。实参 `__event_ != nullptr, "cuda::event_ref::sync no event set"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__event/event_ref.h#L81)

<a id="operand-8b680b1cff7c16c"></a> `sync_workers`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/flash-attention/blob/6f644f9eb89c0572887986187cb0efca285a50f5/training/src/utils/distributed.py#L111)

<a id="operand-b33109365b98e57"></a> `tabulate`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type, thrust::use_default, thrust::use_default, difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/tabulate.inl#L36)

<a id="operand-5e279ebc18918df"></a> `tabulate`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, iter, iter + ::cuda::std::distance(first, last), first, unary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/tabulate.inl#L38)

<a id="operand-87ace046c1631ec"></a> `tail_flags`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L68)

<a id="operand-713138f4f7d19a8"></a> `tail_flags`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L68)

<a id="operand-c8e18e5ea94bdd3"></a> `tail_flags`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L75)

<a id="operand-a0daddb8cee7fd3"></a> `tail_flags`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L75)

<a id="operand-d17b0b1fd548e2c"></a> `task::acquire`。在断言启用情况下检查传入布尔条件。实参 `eplace != exec_place::device_auto(), ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/internal/acquire_release.cuh#L64)

<a id="operand-746656d296c1d24"></a> `test`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetFuncBySymbol(&axpy_fun, (void*) axpy)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L77)

<a id="operand-09e8ec49a5cd46c"></a> `test`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetKernel(&axpy_kernel, (void*) axpy)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L87)

<a id="operand-c1f7a17f9fafd90"></a> `test`。在断言启用情况下检查传入布尔条件。实参 `nregs == nregs_fun, "invalid value"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L100)

<a id="operand-3a41b9988668982"></a> `test`。在断言启用情况下检查传入布尔条件。实参 `nregs == nregs_kernel, "invalid value"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L104)

<a id="operand-775d7096269053d"></a> `test`。在断言启用情况下检查传入布尔条件。实参 `fabs(Y[i] - (Y0(i) + num_axpy * alpha * X0(i))) < 0.0001, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L112)

<a id="operand-d248d673f2fb130"></a> `test`。在断言启用情况下检查传入布尔条件。实参 `fabs(X[i] - X0(i)) < 0.0001, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/cuda_kernels_driver.cu#L113)

<a id="operand-4ed30f2970bb9c1"></a> `test`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L32)

<a id="operand-a7c3f5cfdb2d36b"></a> `test`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `T, ThreadScope`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L43)

<a id="operand-5843d564d5cedde"></a> `test`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `Sco`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/init.pass.cpp#L20)

<a id="operand-e1ddf86767b7103"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_60) == TEST_STRLIT(C, "sm_60")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L23)

<a id="operand-dcc3b701a494c8b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_61) == TEST_STRLIT(C, "sm_61")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L24)

<a id="operand-027eafb7857c473"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_62) == TEST_STRLIT(C, "sm_62")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L25)

<a id="operand-064ed6eb8f10062"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_70) == TEST_STRLIT(C, "sm_70")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L26)

<a id="operand-f7e6263c39e7971"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_75) == TEST_STRLIT(C, "sm_75")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L27)

<a id="operand-9ad5525497cb304"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_80) == TEST_STRLIT(C, "sm_80")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L28)

<a id="operand-b4ad4d9a19349e1"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_86) == TEST_STRLIT(C, "sm_86")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L29)

<a id="operand-c01a7b8744081d7"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_87) == TEST_STRLIT(C, "sm_87")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L30)

<a id="operand-5fad55c1f2a66b2"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_88) == TEST_STRLIT(C, "sm_88")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L31)

<a id="operand-7c176b920641d27"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_89) == TEST_STRLIT(C, "sm_89")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L32)

<a id="operand-bf270a9f84d5843"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_90) == TEST_STRLIT(C, "sm_90")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L33)

<a id="operand-0ff9e56fa758a5e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_100) == TEST_STRLIT(C, "sm_100")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L34)

<a id="operand-df262d2d0d98f07"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_103) == TEST_STRLIT(C, "sm_103")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L35)

<a id="operand-de298eb834ed03b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_110) == TEST_STRLIT(C, "sm_110")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L36)

<a id="operand-d2db36d9f5a59a5"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_120) == TEST_STRLIT(C, "sm_120")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L37)

<a id="operand-d6179aae1a69a04"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_121) == TEST_STRLIT(C, "sm_121")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L38)

<a id="operand-3fd23103d5e346e"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_90a) == TEST_STRLIT(C, "sm_90a")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L39)

<a id="operand-e116e8049234b00"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_100a) == TEST_STRLIT(C, "sm_100a")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L40)

<a id="operand-c3c63d3a5298fdf"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_103a) == TEST_STRLIT(C, "sm_103a")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L41)

<a id="operand-3cd18333c4f9b9b"></a> `test`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `std::format(TEST_STRLIT(C, "{}"), cuda::arch_id::sm_110a) == TEST_STRLIT(C, "sm_110a")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/device/arch_id_fmt.pass.cpp#L42)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
