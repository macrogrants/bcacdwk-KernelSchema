# PORTABLE · 读具名调用的输入（41）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-ea950f037b5987"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::host_system_tag`。 [fill.cu 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L143)

<a id="read-fdc0fe15023b50"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::host_system_tag`。 [generate.cu 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L169)

<a id="read-64af2d4713f855"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, d_output_ptr, d_output_ptr + d_output.size(), d_reference_ptr`。 [catch2_test_block_radix_sort_keys.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L75)

<a id="read-a5033af0a1f907"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, d_output_ptr, d_output_ptr + d_output.size(), d_reference_ptr`。 [catch2_test_block_radix_sort_pairs.cu 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L78)

<a id="read-37e8ec70566b8b"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, key_ranks.cbegin(), key_ranks.cend(), values_expected_it`。 [catch2_test_device_merge_sort.cu 第 364 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L364)

<a id="read-ecbb50472fbf12"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [catch2_test_device_merge_sort.cu 第 245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L245)

<a id="read-dc6e1c04795b5c"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, keys_in_out.cbegin(), keys_in_out.cend(), keys_expected_it`。 [catch2_test_device_merge_sort.cu 第 363 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L363)

<a id="read-eea506fb1611a8"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, keys_out.cbegin(), keys_out.cend(), keys_expected_it`。 [catch2_test_device_merge_sort.cu 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L221)

<a id="read-e048004a98d06f"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, keys_out.cbegin(), keys_out.cend(), keys_expected_it`。 [catch2_test_device_merge_sort.cu 第 333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L333)

<a id="read-f98998e978f2c0"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `c2h::device_policy, values_out.cbegin(), values_out.cend(), values_expected_it`。 [catch2_test_device_merge_sort.cu 第 334 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L334)

<a id="read-dcc6e688a78987"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `d_data1.begin(), d_data1.begin() + 1, d_data2.begin(), ::cuda::std::greater<T>()`。 [equal.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L63)

<a id="read-9fc35ce76581ec"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `d_data1.begin(), d_data1.begin() + 1, d_data2.begin(), ::cuda::std::less<T>()`。 [equal.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L60)

<a id="read-25d19d86bff9e5"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `d_data1.begin(), d_data1.begin(), d_data1.begin()`。 [equal.cu 第 41 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L41)

<a id="read-a71732adbe99b2"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `d_data1.begin(), d_data1.end(), d_data1.begin()`。 [equal.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L45)

<a id="read-26564c4d381c35"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `d_data1.begin(), d_data1.end(), d_data2.begin()`。 [equal.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L56)

<a id="read-d93ad6667a916b"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `expected_result_it, expected_result_it + num_items, keys_in_out.begin()`。 [catch2_test_device_merge_sort.cu 第 459 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L459)

<a id="read-20ca50b32e2e20"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `expected_result_it, expected_result_it + num_items, keys_in_out.cbegin()`。 [catch2_test_device_merge_sort.cu 第 487 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L487)

<a id="read-4ce2a9a7cd03ba"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_data1.begin(), h_data1.begin() + 1, h_data2.begin(), ::cuda::std::greater<T>()`。 [equal.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L61)

<a id="read-12b6cf9969a518"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_data1.begin(), h_data1.begin() + 1, h_data2.begin(), ::cuda::std::less<T>()`。 [equal.cu 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L59)

<a id="read-c106cfa7ff3209"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_data1.begin(), h_data1.begin(), h_data1.begin()`。 [equal.cu 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L40)

<a id="read-9af2a10fe1aac0"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_data1.begin(), h_data1.end(), h_data1.begin()`。 [equal.cu 第 44 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L44)

<a id="read-243045ed5df2fa"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_data1.begin(), h_data1.end(), h_data2.begin()`。 [equal.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L55)

<a id="read-e464792e6d7853"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_output.begin(), h_output.end(), expected.begin()`。 [catch2_test_device_for_each_in_layout_api.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L68)

<a id="read-1ea7906809983f"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `h_output.begin(), h_output.end(), expected.begin()`。 [catch2_test_device_for_each_in_layout_api.cu 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L82)

<a id="read-80f40cf53c9a7c"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `permute_it, permute_it + 32, premute_vec.begin()`。 [shuffle.cu 第 228 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L228)

<a id="read-5c93ec8d63d858"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `thrust::device, begin, end, begin, fn`。 [equal.cu 第 132 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L132)

<a id="read-05a96083e32788"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `thrust::device, it, it + f.size(), it2`。 [shuffle.cu 第 209 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L209)

<a id="read-fc1dad37a0884c"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `thrust::device, it, it + f.size(), it3`。 [shuffle.cu 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L210)

<a id="read-2d8efad639c185"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `thrust::device, span.begin(), span.end(), expected.begin()`。 [test_stream_context.cu 第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/execution/test_stream_context.cu#L163)

<a id="read-8a81d837b3823e"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `unpermuted.begin(), unpermuted.end(), thrust::make_counting_iterator(T(0))`。 [shuffle.cu 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L162)

<a id="read-e7ee85745f869a"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.begin() + 0, v1.begin()`。 [equal.cu 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L21)

<a id="read-8d3a8e2e89c86d"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.begin() + 1, v1.begin()`。 [equal.cu 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L22)

<a id="read-cd4c3f5938b9d1"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.begin() + 3, v2.begin()`。 [equal.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L23)

<a id="read-3203cacdf1c0d2"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.begin() + 4, v2.begin()`。 [equal.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L24)

<a id="read-5613955b892c3e"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.end(), v1.begin()`。 [equal.cu 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L17)

<a id="read-2e40cbe7ffb0ba"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.end(), v2.begin(), ::cuda::std::greater<T>()`。 [equal.cu 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L27)

<a id="read-51c2528fd8a4cc"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.end(), v2.begin(), ::cuda::std::less_equal<T>()`。 [equal.cu 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L26)

<a id="read-285476fd114292"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v1.begin(), v1.end(), v2.begin()`。 [equal.cu 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L18)

<a id="read-d1d4946d49be2d"></a> `thrust::equal`。按元素比较给定的两个范围。实际传入 `v2.begin(), v2.end(), v2.begin()`。 [equal.cu 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L19)

<a id="read-e5f82c5165c991"></a> `thrust::exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实际传入 `offsets.begin(), offsets.end(), offsets.begin()`。 [memcpy.cu 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L136)

<a id="read-7b134f9d7742c7"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `c2h::device_policy, in_items.begin(), in_items.end(), default_constant`。 [catch2_test_device_find_if.cu 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L95)

<a id="read-80e5a3b3ed58b2"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 40 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L40)

<a id="read-c89754b7c8e8fc"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L46)

<a id="read-e9a523836bce8b"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L53)

<a id="read-6590e12cd528e7"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L67)

<a id="read-d8488c5e76fde7"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 95 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L95)

<a id="read-cf1513d17f364d"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), 42`。 [catch2_test_device_copy_mdspan.cu 第 129 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L129)

<a id="read-f764b9a1bec4d3"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `d_output.begin(), d_output.end(), data_t{}`。 [catch2_test_device_for_each_in_layout_api.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L74)

<a id="read-031b0e2a3f46b1"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `h_exclusive_out.begin() + i + bounded_valid_items, h_exclusive_out.begin() + i + logical_warp_threads, filler`。 [catch2_test_warp_scan_partial.cu 第 569 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L569)

<a id="read-d834b1143b9754"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `h_exclusive_out.begin() + i + bounded_valid_items, h_exclusive_out.begin() + i + logical_warp_threads, filler`。 [catch2_test_warp_scan_partial.cu 第 640 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L640)

<a id="read-b937d0710dc0b3"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `h_inclusive_out.begin() + i + bounded_valid_items, h_inclusive_out.begin() + i + logical_warp_threads, filler`。 [catch2_test_warp_scan_partial.cu 第 571 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L571)

<a id="read-1c8e7132431378"></a> `thrust::fill`。用给定值填充整个目标范围。实际传入 `h_inclusive_out.begin() + i + bounded_valid_items, h_inclusive_out.begin() + i + logical_warp_threads, filler`。 [catch2_test_warp_scan_partial.cu 第 642 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L642)

<a id="read-71c0cf601b4ea1"></a> `thrust::fill_n`。从目标起点填充指定数量。实际传入 `cvt_to_seq(derived_cast(policy)), first, count, value`。 [fill.h 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/fill.h#L59)

<a id="read-3b9ae311e5af24"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 0`。 [find.cu 第 15 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L15)

<a id="read-87117dda3798f9"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 1`。 [find.cu 第 16 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L16)

<a id="read-8d34975202a336"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 2`。 [find.cu 第 17 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L17)

<a id="read-05bb42b648158c"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 3`。 [find.cu 第 18 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L18)

<a id="read-deafcaa07ecb8e"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 4`。 [find.cu 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L19)

<a id="read-fcc7a3e94181b6"></a> `thrust::find`。在范围中查找首个匹配元素。实际传入 `vec.begin(), vec.end(), 5`。 [find.cu 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L20)

<a id="read-6754d59344c3de"></a> `thrust::for_each`。把给定操作应用到范围内每个输入。实际传入 `\ device_policy, thrust::counting_iterator<size_t>{0}, thrust::counting_iterator<size_t>{data.size()}, op`。 [generators_vector.cu 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/generators_vector.cu#L58)

<a id="read-13644a8ed3eb40"></a> `thrust::for_each`。把给定操作应用到范围内每个输入。实际传入 `thrust::make_zip_iterator(A.begin(), B.begin(), C.begin(), D2.begin()), thrust::make_zip_iterator(A.end(), B.end(), C.end(), D2.end()), thrust::make_zip_function(arbitrary_functor2())`。 [arbitrary_transformation.cu 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/arbitrary_transformation.cu#L83)

<a id="read-06baafb5890274"></a> `thrust::gather`。按索引从源范围收集并依次写出。实际传入 `it, it + 32, data.begin(), premute_vec.begin()`。 [shuffle.cu 第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L226)

<a id="read-9817b60889a9ce"></a> `thrust::gather`。按索引从源范围收集并依次写出。实际传入 `shuffle_iter, shuffle_iter + (last - first), first, result`。 [shuffle.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/shuffle.cu#L23)

<a id="read-a11a9d9e65e18f"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `0`。模板选择 `type> reference_keys{static_cast<type`。 [unique_by_key.cu 第 405 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L405)

<a id="read-15aa58eafe48b4"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `K> h_keys   = unittest::random_integers<bool`。 [unique_by_key.cu 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L236)

<a id="read-cfcb9aab276521"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `K> h_keys   = unittest::random_integers<bool`。 [unique_by_key.cu 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L275)

<a id="read-7e5d8d0abf6c30"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `K> h_keys   = unittest::random_integers<bool`。 [unique_by_key.cu 第 321 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L321)

<a id="read-0c14466f727231"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `K> h_keys   = unittest::random_integers<bool`。 [reduce_by_key.cu 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L115)

<a id="read-96819c4219ae01"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `K> h_keys   = unittest::random_integers<bool`。 [reduce_by_key.cu 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L161)

<a id="read-3dab1d0f912fad"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `V> h_vals   = unittest::random_integers<V`。 [unique_by_key.cu 第 237 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L237)

<a id="read-e27d01f491a3c1"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `V> h_vals   = unittest::random_integers<V`。 [unique_by_key.cu 第 276 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L276)

<a id="read-02346e22fcb4fc"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `V> h_vals   = unittest::random_integers<V`。 [unique_by_key.cu 第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L322)

<a id="read-33b1d962a62247"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `V> h_vals   = unittest::random_integers<V`。 [reduce_by_key.cu 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L116)

<a id="read-828d3d2500e74e"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `n`。模板选择 `V> h_vals   = unittest::random_integers<V`。 [reduce_by_key.cu 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_by_key.cu#L162)

<a id="read-74f3b548962a82"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `unique_data`。模板选择 `Entry`。 [unique_by_key.cu 第 497 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L497)

<a id="read-68d12861877a28"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。实际传入 `unique_keys`。模板选择 `Key`。 [unique_by_key.cu 第 496 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique_by_key.cu#L496)

<a id="read-4d6e2e0b3f9d6a"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。本调用没有显式数据实参。模板选择 `int>, thrust::host_vector<float>`。 [reduce.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L102)

<a id="read-05414126286485"></a> `thrust::host_vector`。容器存储在 host 侧；把它传进 GPU 运算需要合适的数据搬运或设备可访问存储。本调用没有显式数据实参。模板选择 `int>, thrust::host_vector<float>`。 [scan.cu 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L267)

<a id="read-2f4a63694338ff"></a> `thrust::inner_product`。按所选算术组成内积。实际传入 `thrust::device, begin, end, begin, 0ll, ::cuda::std::plus<long long>(), fn`。 [inner_product.cu 第 123 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L123)

<a id="read-90d1c4769f17c3"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `thrust::seq, m_cached_oversized.begin(), m_cached_oversized.end(), oversized`。 [disjoint_pool.h 第 373 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/mr/disjoint_pool.h#L373)

<a id="read-f29737d03f73cb"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{0}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 19 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L19)

<a id="read-f8322cb6f95473"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{1}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 20 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L20)

<a id="read-783a5a86603c1f"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{2}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 21 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L21)

<a id="read-c9049592bc4cd3"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{3}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L22)

<a id="read-5120768406efd3"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{4}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L23)

<a id="read-8290fdbc01368e"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{5}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L24)

<a id="read-9b6f508596d1d6"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{6}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L25)

<a id="read-1d7ce64a4180af"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{7}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 26 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L26)

<a id="read-18b0ff96f4fbab"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{8}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L27)

<a id="read-fe917558e7f0d0"></a> `thrust::lower_bound`。定位首个不小于目标值的元素。实际传入 `vec.begin(), vec.end(), T{9}, ::cuda::std::greater<T>()`。 [binary_search_descending.cu 第 28 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L28)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
