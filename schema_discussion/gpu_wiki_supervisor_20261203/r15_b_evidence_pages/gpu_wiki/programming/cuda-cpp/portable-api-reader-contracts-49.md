# PORTABLE · 读具名调用的输入（49）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-fa0e856f034fd2"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `sequence.begin(), sequence.end(), T(0)`。 [shuffle.cu 第 342 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L342)

<a id="read-e531138aa858b9"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `universal.begin(), universal.end(), 0`。 [universal_memory.cu 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L126)

<a id="read-2a3cb709194591"></a> `thrust::sequence`。从 init 按步长填充序列。实际传入 `universal.begin(), universal.end(), 0`。 [universal_memory.cu 第 144 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/universal_memory.cu#L144)

<a id="read-1c18d20bf59200"></a> `thrust::sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实际传入 `c2h::device_policy, keys1_d.begin(), keys1_d.end(), compare_op`。 [catch2_test_device_merge_no_unroll.cu 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L41)

<a id="read-c08c7ffe159b61"></a> `thrust::sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实际传入 `c2h::device_policy, keys2_d.begin(), keys2_d.end(), compare_op`。 [catch2_test_device_merge_no_unroll.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L42)

<a id="read-63ad4e06e76b7a"></a> `thrust::sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实际传入 `cvt_to_seq(derived_cast(policy)), first, last, compare_op`。 [sort.h 第 382 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L382)

<a id="read-f0f097190cc252"></a> `thrust::sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实际传入 `in.begin(), in.end(), less_t{}`。 [gen_entropy.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L49)

<a id="read-52ccdc309808ba"></a> `thrust::sort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实际传入 `shuffled.begin(), shuffled.end()`。 [shuffle.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L67)

<a id="read-b79abdf938ef9a"></a> `thrust::sort_by_key`。按 key 重排并同步移动配对 value。实际传入 `cvt_to_seq(derived_cast(policy)), keys_first, keys_last, values, compare_op`。 [sort.h 第 403 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L403)

<a id="read-1e3f4577f34d9f"></a> `thrust::stable_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实际传入 `cvt_to_seq(derived_cast(policy)), first, last, compare_op`。 [sort.h 第 392 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L392)

<a id="read-94b5561da07079"></a> `thrust::stable_sort_by_key`。保持等价 key 原序并同步重排 value。实际传入 `cvt_to_seq(derived_cast(policy)), keys_first, keys_last, values, compare_op`。 [sort.h 第 414 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L414)

<a id="read-f7396135a119db"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `A_begin, A_end, B_begin, C_begin, cuda::std::plus<ScaledInteger>{}`。 [transform_input_output_iterator.cu 第 93 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_input_output_iterator.cu#L93)

<a id="read-27c110cf4a70ee"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ lhs.begin(), lhs.end(), thrust::make_constant_iterator<T>(1), reference.begin(), reference_functor<T>()`。 [functional_placeholders_arithmetic.cu 第 31 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L31)

<a id="read-282b0e058ab81d"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ lhs.begin(), lhs.end(), thrust::make_constant_iterator<T>(1), reference.begin(), reference_functor<T>()`。 [functional_placeholders_bitwise.cu 第 54 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L54)

<a id="read-a2629b41f8ce9f"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ lhs_reference.begin(), \ lhs_reference.end(), \ thrust::make_constant_iterator<T>(1), \ reference.begin(), \ reference_functor<T>()`。 [functional_placeholders_compound_assignment.cu 第 30 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L30)

<a id="read-1e34c717123919"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ lhs_reference.begin(), lhs_reference.end(), rhs.begin(), reference.begin(), reference_functor<T>()`。 [functional_placeholders_compound_assignment.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L24)

<a id="read-33033686cc5b8a"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ thrust::make_constant_iterator<T>(1, ZERO), \ thrust::make_constant_iterator<T>(1, NUM_SAMPLES), \ rhs.begin(), \ reference.begin(), \ reference_functor<T>()`。 [functional_placeholders_bitwise.cu 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L59)

<a id="read-52e782f7bf9b57"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `\ thrust::make_constant_iterator<T>(1, zero), \ thrust::make_constant_iterator<T>(1, num_samples), \ rhs.begin(), \ reference.begin(), \ reference_functor<T>()`。 [functional_placeholders_arithmetic.cu 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L36)

<a id="read-e1a119fdee617f"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, d_samples.cbegin(), d_samples.cend(), tmp.cbegin(), d_samples.begin(), bit_and_anything{}`。 [catch2_test_device_histogram.cu 第 283 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L283)

<a id="read-ca02a1002759c6"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, in_keys.cbegin(), in_keys.cend(), tmp.cbegin(), in_keys.begin(), cuda::std::bit_and<key_t>{}`。 [catch2_test_device_radix_sort_keys.cu 第 306 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L306)

<a id="read-15cb6492709f6a"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, key_init_it, key_init_it + num_items, keys_in.begin(), tuple_to_custom_op_t<key_t>{}`。 [catch2_test_device_merge_sort.cu 第 265 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L265)

<a id="read-b32ff4d06cc81a"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, key_ranks.begin(), key_ranks.end(), keys_in.begin(), rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L210)

<a id="read-839942313ba37a"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, key_ranks.begin(), key_ranks.end(), keys_in.begin(), rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 315 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L315)

<a id="read-10979816f83c3c"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, key_ranks.begin(), key_ranks.end(), keys_in_out.begin(), rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L236)

<a id="read-bb7b958e333488"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `c2h::device_policy, key_ranks.begin(), key_ranks.end(), keys_in_out.begin(), rank_to_key_op_t<offset_t, key_t>{}`。 [catch2_test_device_merge_sort.cu 第 350 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L350)

<a id="read-8a74e8b8404074"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `in_1_begin, in_1_begin + n, in_2_begin, d_out.begin(), ::cuda::std::plus<>{}`。 [namespace_wrapped.cu 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/namespace_wrapped.cu#L28)

<a id="read-57326ba4d2d4b2"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), reference.begin(), ::cuda::std::logical_not<T>{}`。 [catch2_test_functional_placeholders_logical.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L74)

<a id="read-b01e9d010e378f"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), reference.begin(), bit_negate_reference<T>()`。 [functional_placeholders_bitwise.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L98)

<a id="read-48dbd6b00823de"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), reference.begin(), functor<T>()`。 [functional_placeholders_compound_assignment.cu 第 206 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L206)

<a id="read-bdfa23cd0ed4d2"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), reference.begin(), functor<T>()`。 [functional_placeholders_compound_assignment.cu 第 230 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L230)

<a id="read-5e88bf61719a0b"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), reference.begin(), functor<T>()`。 [functional_placeholders_arithmetic.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L66)

<a id="read-464d4a549351c5"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), result.begin(), !_1`。 [catch2_test_functional_placeholders_logical.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L75)

<a id="read-7cbb4b32e922f3"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), result.begin(), reference_operator _1`。 [functional_placeholders_arithmetic.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L70)

<a id="read-208da1da7ed759"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input.begin(), input.end(), result.begin(), ~_1`。 [functional_placeholders_bitwise.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L102)

<a id="read-8893ce1a5ab3b5"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input_reference.begin(), input_reference.end(), result.begin(), _1 reference_operator`。 [functional_placeholders_compound_assignment.cu 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L234)

<a id="read-b4be0b3685d023"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `input_reference.begin(), input_reference.end(), result.begin(), reference_operator _1`。 [functional_placeholders_compound_assignment.cu 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L210)

<a id="read-bfbf604d4752a1"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), result.begin(), _1 op T(1)`。 [functional_placeholders_arithmetic.cu 第 33 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L33)

<a id="read-05abb27082a021"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), result.begin(), _1 op T(1)`。 [functional_placeholders_bitwise.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L56)

<a id="read-1b54c7601bc3b1"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), reference.begin(), ::cuda::std::logical_and<T>{}`。 [catch2_test_functional_placeholders_logical.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L45)

<a id="read-e01b03aaf2091a"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), reference.begin(), ::cuda::std::logical_or<T>{}`。 [catch2_test_functional_placeholders_logical.cu 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L51)

<a id="read-7175e818988cee"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), reference.begin(), functor<T>()`。 [functional_placeholders_relational.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L42)

<a id="read-b4b3093c65afcd"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), reference.begin(), reference_functor<T>()`。 [functional_placeholders_arithmetic.cu 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L27)

<a id="read-424f527fec7d1b"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), reference.begin(), reference_functor<T>()`。 [functional_placeholders_bitwise.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L50)

<a id="read-d8f0a0a46d742c"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 &#124;&#124; _2`。 [catch2_test_functional_placeholders_logical.cu 第 52 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L52)

<a id="read-c9961215bc5045"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 && _2`。 [catch2_test_functional_placeholders_logical.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_functional_placeholders_logical.cu#L46)

<a id="read-78c8032f12aea0"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 op T(1)`。 [functional_placeholders_compound_assignment.cu 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L36)

<a id="read-b2a21aefc371e4"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 op _2`。 [functional_placeholders_compound_assignment.cu 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_compound_assignment.cu#L26)

<a id="read-85a1c4c351fba6"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 op _2`。 [functional_placeholders_arithmetic.cu 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L28)

<a id="read-d94b463edb7676"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 op _2`。 [functional_placeholders_bitwise.cu 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L51)

<a id="read-7d6bcc7140b6e4"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `lhs.begin(), lhs.end(), rhs.begin(), result.begin(), _1 reference_operator _2`。 [functional_placeholders_relational.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_relational.cu#L46)

<a id="read-3e083a4776a537"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `policy(alloc, launch), ::cuda::std::forward<Args>(args)...`。 [babelstream.cu 第 32 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/babelstream.cu#L32)

<a id="read-c74ff409e08578"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `rhs.begin(), rhs.end(), result.begin(), T(1) op _1`。 [functional_placeholders_arithmetic.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_arithmetic.cu#L42)

<a id="read-83f6835f61f0ba"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `rhs.begin(), rhs.end(), result.begin(), T(1) op _1`。 [functional_placeholders_bitwise.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_bitwise.cu#L65)

<a id="read-865b8eaf50f65d"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `thrust::make_transform_iterator(x.begin(), a * _1), thrust::make_transform_iterator(x.end(), a * _1), y.begin(), result.begin(), _1 + _2`。 [functional_placeholders_miscellaneous.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_miscellaneous.cu#L65)

<a id="read-10559e4dae526e"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `x.begin(), x.end(), y.begin(), reference.begin(), saxpy_reference<T>(a)`。 [functional_placeholders_miscellaneous.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_miscellaneous.cu#L35)

<a id="read-61f1f4c0eb9af6"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `x.begin(), x.end(), y.begin(), reference.begin(), saxpy_reference<T>(a)`。 [functional_placeholders_miscellaneous.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_miscellaneous.cu#L62)

<a id="read-025e6ededefe2f"></a> `thrust::transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实际传入 `x.begin(), x.end(), y.begin(), result.begin(), a * _1 + _2`。 [functional_placeholders_miscellaneous.cu 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional_placeholders_miscellaneous.cu#L38)

<a id="read-0221da20da9f3a"></a> `thrust::unique`。将相邻相等的元素压缩成一项。实际传入 `cvt_to_seq(derived_cast(policy)), first, last, binary_pred`。 [unique.h 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L223)

<a id="read-f3deac8f62d57b"></a> `thrust::unique`。将相邻相等的元素压缩成一项。实际传入 `h_unique_keys.begin(), h_unique_keys.end()`。 [unique_by_key.cu 第 333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L333)

<a id="read-251926e2039f38"></a> `thrust::unique`。将相邻相等的元素压缩成一项。实际传入 `unique_keys.begin(), unique_keys.end()`。 [reduce_by_key.cu 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L172)

<a id="read-dff72384cd66f4"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{0}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L39)

<a id="read-4048ff99a8fe28"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{1}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L40)

<a id="read-353418ec54b354"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{2}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L41)

<a id="read-32dca519697ab2"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{3}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L42)

<a id="read-9736f55745a8de"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{4}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L43)

<a id="read-12ca4a305f15a9"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{5}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L44)

<a id="read-afe6a9ba9264e4"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{6}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L45)

<a id="read-a7cf410e27fc8f"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{7}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L46)

<a id="read-acda795c492aa6"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{8}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 47 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L47)

<a id="read-0084a63b7e0b21"></a> `thrust::upper_bound`。定位首个大于目标值的元素。实际传入 `vec.begin(), vec.end(), T{9}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L48)

<a id="read-ab56b70bf0441c"></a> `tile_size`。此处 `tile_size` 的定义为 `1024`。常数只在当前模板、文件和编译条件中有效。 [barrier.rst 第 183 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier.rst#L183)

<a id="read-73483145ce79e9"></a> `tile_size`。此处 `tile_size` 的定义为 `1024`。常数只在当前模板、文件和编译条件中有效。 [barrier.rst 第 245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/synchronization_primitives/barrier.rst#L245)

<a id="read-5fea89e1854a0b"></a> `tile_size`。此处 `tile_size` 的定义为 `1024`。常数只在当前模板、文件和编译条件中有效。 [memcpy_async.rst 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/docs/libcudacxx/extended_api/asynchronous_operations/memcpy_async.rst#L217)

<a id="read-79dfc100f6b1bb"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench_dcp_alltoall.py 第 154 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L154)

<a id="read-0199f14ce0f4ba"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench_dcp_alltoall.py 第 155 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L155)

<a id="read-030388558bc7a4"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench_dcp_alltoall.py 第 201 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L201)

<a id="read-e5fec3eb6dee2e"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench_dcp_alltoall.py 第 202 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_dcp_alltoall.py#L202)

<a id="read-1f9bcdb8180c95"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [_runner_bwd.py 第 333 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L333)

<a id="read-2322ac15abf7ea"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [_runner_bwd.py 第 334 行](https://github.com/xlite-dev/ffpa-attn/blob/3f960c618b80a447061039c6397b095b311b8e0d/src/ffpa_attn/cli/_runner_bwd.py#L334)

<a id="read-c4a0f8aad08768"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench.py 第 185 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/kernelkit/bench.py#L185)

<a id="read-27f80909b1c05c"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [bench.py 第 186 行](https://github.com/deepseek-ai/FlashMLA/blob/9241ae3ef9bac614dd25e45e507e089f888280e0/tests/kernelkit/bench.py#L186)

<a id="read-f9f05d1217ffce"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [utils.py 第 129 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/utils.py#L129)

<a id="read-855a1d364a7e5c"></a> `torch.cuda.Event`。构造事件以作跨流依赖或配对计时；计时需要启用 timing。实际传入 `enable_timing=True`。 [utils.py 第 130 行](https://github.com/ai-dynamo/nixl/blob/05e4243f5ed305a245912361ace20ba354ec0808/examples/device/ep/tests/utils.py#L130)

<a id="read-0775b733cc1948"></a> `torch.cuda.device`。选择库的 device 系统策略。实际传入 `device`。 [nccl_wrapper.py 第 698 行](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/contrib/nccl_ep/python/nccl_ep/nccl_wrapper.py#L698)

<a id="read-6d2a26f4def9b2"></a> `torch.cuda.device`。选择库的 device 系统策略。实际传入 `query.device.index`。 [parallel_wrapper.py 第 473 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/parallel_wrapper.py#L473)

<a id="read-a72441db2e105f"></a> `torch.cuda.device`。选择库的 device 系统策略。实际传入 `self.device`。 [decode.py 第 3232 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/decode.py#L3232)

<a id="read-3f048fa14167f0"></a> `torch.cuda.nvtx.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `f'append model={model_name}, seqlens={seqlens}'`。 [bench_append_paged_kv_cache.py 第 115 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_kv_cache.py#L115)

<a id="read-07fb1d3d0e567d"></a> `torch.cuda.nvtx.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `f'append model={model_name}, seqlens={seqlens}'`。 [bench_append_paged_mla_kv_cache.py 第 99 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_mla_kv_cache.py#L99)

<a id="read-c2fafe5d9b0221"></a> `torch.cuda.nvtx.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `f'convert model={model_name}, seqlens={seqlens}'`。 [bench_append_paged_kv_cache.py 第 103 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_kv_cache.py#L103)

<a id="read-aadfb45470f8af"></a> `torch.cuda.nvtx.range`。指定 benchmark 扫描轴的上下限、步长或取值集合。实际传入 `f'convert model={model_name}, seqlens={seqlens}'`。 [bench_append_paged_mla_kv_cache.py 第 87 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_append_paged_mla_kv_cache.py#L87)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
