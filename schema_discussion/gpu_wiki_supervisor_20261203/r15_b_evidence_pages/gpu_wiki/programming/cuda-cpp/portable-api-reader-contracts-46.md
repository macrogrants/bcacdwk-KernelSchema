# PORTABLE · 读具名调用的输入（46）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-0e6d348455c5df"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [even.cu 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L106)

<a id="read-357412670e68b0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [even.cu 第 96 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/even.cu#L96)

<a id="read-9e36469bce781b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [catch2_test_device_segmented_scan_noncommutative.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L102)

<a id="read-05534d1166164e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [range.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L105)

<a id="read-5a655f3db5b9ec"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `unique.data()`。 [gen_entropy.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L56)

<a id="read-8e708f5f78f227"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `v.data()`。 [offset_iterator.cu 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/offset_iterator.cu#L120)

<a id="read-d0504293cec170"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `values_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 396 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L396)

<a id="read-b32e939fcd0480"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `values_out.data()`。 [catch2_test_device_merge_sort.cu 第 325 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L325)

<a id="read-f0bbdcf3a830c0"></a> `thrust::reduce`。以当前初始值和运算归约输入范围。实际传入 `float_input.begin(), float_input.end(), (int) 0`。 [reduce.cu 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L95)

<a id="read-e7b60b26e155a6"></a> `thrust::reduce`。以当前初始值和运算归约输入范围。实际传入 `int_input.begin(), int_input.end(), (float) 0.5`。 [reduce.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L98)

<a id="read-6e42798885138e"></a> `thrust::reduce`。以当前初始值和运算归约输入范围。实际传入 `streampolicy, v.begin(), v.end()`。 [stream_wrapper.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L60)

<a id="read-a1bf65e7fc47a1"></a> `thrust::reduce`。以当前初始值和运算归约输入范围。实际传入 `v.begin(), v.end(), (T) 10`。 [reduce.cu 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L30)

<a id="read-e69d174eff1d39"></a> `thrust::reduce`。以当前初始值和运算归约输入范围。实际传入 `v.begin(), v.end()`。 [reduce.cu 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L27)

<a id="read-e632081f81c100"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `d_keys.begin(), d_keys.end(), d_vals.begin(), d_keys_output.begin(), d_vals_output.begin()`。 [reduce_by_key.cu 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L136)

<a id="read-ad3270daafbc51"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `d_keys.begin(), d_keys.end(), d_vals.begin(), thrust::make_discard_iterator(), d_vals_output.begin()`。 [reduce_by_key.cu 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L182)

<a id="read-3cd3fe821f4977"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `h_keys.begin(), h_keys.end(), h_vals.begin(), h_keys_output.begin(), h_vals_output.begin()`。 [reduce_by_key.cu 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L134)

<a id="read-0e6e189f5698c4"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `h_keys.begin(), h_keys.end(), h_vals.begin(), thrust::make_discard_iterator(), h_vals_output.begin()`。 [reduce_by_key.cu 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L176)

<a id="read-a347e4709794f5"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `keys.begin(), keys.end(), values.begin(), output_keys.begin(), output_values.begin(), ::cuda::std::equal_to<T>(), ::cuda::std::plus<T>()`。 [reduce_by_key.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L86)

<a id="read-f257f19ab8b8af"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `keys.begin(), keys.end(), values.begin(), output_keys.begin(), output_values.begin(), is_equal_div_10_reduce<T>()`。 [reduce_by_key.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L65)

<a id="read-9fb3a0fe41123d"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `keys.begin(), keys.end(), values.begin(), output_keys.begin(), output_values.begin()`。 [reduce_by_key.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L49)

<a id="read-8ce968d5a08ab5"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `sys, vec.begin(), vec.begin(), vec.begin(), vec.begin(), vec.begin()`。 [reduce_by_key.cu 第 215 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L215)

<a id="read-8140039175491f"></a> `thrust::reduce_by_key`。将连续相等 key 的 value 分段归约并写出结果 key/value。实际传入 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [reduce_by_key.cu 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L233)

<a id="read-8b52155f1dcc0d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `A.begin()`。模板选择 `thrust::cpp::tag`。 [swap_ranges.cu 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L87)

<a id="read-cef43aa218f0a2"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `A.end()`。模板选择 `thrust::cpp::tag`。 [swap_ranges.cu 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L88)

<a id="read-35e4d0d0e737df"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `B.begin()`。模板选择 `thrust::cpp::tag`。 [swap_ranges.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/swap_ranges.cu#L89)

<a id="read-9f0cc70002ed22"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `d_input.begin()`。模板选择 `my_tag`。 [catch2_test_adjacent_difference.cu 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L155)

<a id="read-0dc909df5d540d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `d_input.begin()`。模板选择 `my_tag`。 [catch2_test_adjacent_difference.cu 第 157 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L157)

<a id="read-961e88867fda7b"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `d_input.end()`。模板选择 `my_tag`。 [catch2_test_adjacent_difference.cu 第 156 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L156)

<a id="read-a75a618764f06f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `i.begin()`。模板选择 `my_tag`。 [reduce_into.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L69)

<a id="read-384a7aa320ac58"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [logical.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L56)

<a id="read-5034263ff2ebca"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [logical.cu 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L111)

<a id="read-e3a403d5f5d915"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [logical.cu 第 166 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/logical.cu#L166)

<a id="read-7cad1ef56cda9e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [transform_scan.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L65)

<a id="read-8addae0d7bf1a4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [transform_scan.cu 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L103)

<a id="read-b3033399b0bb2d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L55)

<a id="read-c0a4035d96ebfc"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L56)

<a id="read-1aa87c7e885a5c"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L57)

<a id="read-0eec2031d80e54"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge.cu 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L58)

<a id="read-2bd526d1e8cfb9"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [merge.cu 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L59)

<a id="read-13795bfdc644e7"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L63)

<a id="read-ca56ae23ee1fa1"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L64)

<a id="read-991737a4cae937"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L65)

<a id="read-d55a9144d9c87e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L66)

<a id="read-3b7d4ecd117223"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L67)

<a id="read-bfa5b3fffacc87"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L68)

<a id="read-a8bee9712e944f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [set_intersection_by_key.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L69)

<a id="read-9b5db919899aab"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [uninitialized_fill.cu 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_fill.cu#L36)

<a id="read-15a5ab92cb8dac"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [sequence.cu 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L34)

<a id="read-cd01ab3902d324"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [sort.cu 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L34)

<a id="read-77ebe764248565"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [uninitialized_copy.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L39)

<a id="read-f79a79cb50fe9d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [uninitialized_copy.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/uninitialized_copy.cu#L74)

<a id="read-297f204a527c24"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L57)

<a id="read-67ac0c73410b34"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L100)

<a id="read-240d60c408f982"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L101)

<a id="read-4f65c5509aa80f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L102)

<a id="read-9606d81ec0de80"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 103 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L103)

<a id="read-7589397a3bfc1e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [unique_by_key.cu 第 104 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L104)

<a id="read-a14a665673f30e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce_by_key.cu 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L234)

<a id="read-3473ca3cb837c2"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce_by_key.cu 第 235 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L235)

<a id="read-553ae6d99c24ef"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce_by_key.cu 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L236)

<a id="read-1f4d744264c365"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce_by_key.cu 第 237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L237)

<a id="read-690000134bb28d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reduce_by_key.cu 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L238)

<a id="read-5daa9a7e7098cf"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [is_sorted.cu 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L94)

<a id="read-e615d2fd7318db"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [is_sorted_until.cu 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted_until.cu#L117)

<a id="read-3a08e02dade985"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [equal.cu 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L99)

<a id="read-fb527e4599c99a"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L63)

<a id="read-5574baa4d34bc7"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L134)

<a id="read-2e1aa311b7c088"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 233 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L233)

<a id="read-37205f402963b4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L283)

<a id="read-d84073bed85249"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 365 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L365)

<a id="read-78c6ec633272da"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 421 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L421)

<a id="read-6e7d890142d345"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 422 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L422)

<a id="read-46c7d1e3d16a51"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 423 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L423)

<a id="read-9bf42204a0da72"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [replace.cu 第 424 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/replace.cu#L424)

<a id="read-d73501ed915df6"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [stable_sort.cu 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L34)

<a id="read-a6d9a5e146f3ef"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reverse.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L49)

<a id="read-87e2b898a84c1e"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [reverse.cu 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L110)

<a id="read-eec47ef3e71bd5"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 974 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L974)

<a id="read-d7fc00bdfbcb94"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 992 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L992)

<a id="read-7d65d7ab75f5ec"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1059 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1059)

<a id="read-3513e08c7e78fe"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1060 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1060)

<a id="read-0672fd0b2139bd"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1061 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1061)

<a id="read-5ae63b367f3cdb"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1062 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1062)

<a id="read-6ccc5dc4270c60"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1092 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1092)

<a id="read-587e7bf8d994df"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1093 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1093)

<a id="read-399dc46d83f57f"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1094 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1094)

<a id="read-87bad2b5342224"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1095 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1095)

<a id="read-a46b26e4c3976d"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1096 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1096)

<a id="read-15df31f1100b77"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1150)

<a id="read-cff91f5956dea4"></a> `thrust::retag`。改变 iterator 的调度标签以触发相应后端，底层存储本身不移动。实际传入 `vec.begin()`。模板选择 `my_tag`。 [partition.cu 第 1168 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L1168)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
