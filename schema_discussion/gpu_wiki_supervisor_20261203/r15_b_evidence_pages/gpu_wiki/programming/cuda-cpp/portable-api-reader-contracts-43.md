# PORTABLE · 读具名调用的输入（43）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-004c05c88fcb13"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `a`。 [iter_swap.h 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/iter_swap.h#L64)

<a id="read-3c6eb827874ebb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `a`。 [iter_swap.h 第 27 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/iter_swap.h#L27)

<a id="read-65fd1fd99dd316"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `arrays.keys_in.data()`。 [catch2_test_device_merge_sort.cu 第 430 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L430)

<a id="read-ff86307bdfbad8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `b.data()`。 [babelstream.cu 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/babelstream.cu#L154)

<a id="read-026e8c35e37f51"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `bins_in.data()`。 [catch2_test_memcpy_bitpacked_counter.cu 第 99 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_bitpacked_counter.cu#L99)

<a id="read-184b9a9a3fec01"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `buffer_1.data()`。 [keys.cu 第 147 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L147)

<a id="read-604b08669bca57"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `buffer_2.data()`。 [keys.cu 第 148 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L148)

<a id="read-1e49db0478dfd0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `buffer_sizes.data()`。 [memcpy.cu 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L202)

<a id="read-634dd50752109f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `c.data()`。 [babelstream.cu 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/babelstream.cu#L155)

<a id="read-51190d36f8fa50"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `counts.data()`。 [gen_entropy.cu 第 57 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L57)

<a id="read-7988dbcd27865e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `counts_out.data()`。 [catch2_test_memcpy_bitpacked_counter.cu 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_bitpacked_counter.cu#L101)

<a id="read-be2a4ccc2b06f5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_aggregates_out.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L73)

<a id="read-3155ab7ae3340f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_aggregates_out.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L86)

<a id="read-62d7d396e17b01"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_block_size.data()`。 [catch2_test_device_scan_env.cu 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L81)

<a id="read-d63096d6b4694c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_block_size.data()`。 [catch2_test_device_scan_env.cu 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L170)

<a id="read-43e3f1a1021203"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_buffer_dst_offsets.data()`。 [catch2_test_device_memcpy_batched.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L97)

<a id="read-8c65a1badedd38"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_buffer_src_offsets.data()`。 [catch2_test_device_memcpy_batched.cu 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L92)

<a id="read-44a446f4ef1bbd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_buffer_src_offsets.data()`。 [catch2_test_device_memcpy_batched.cu 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_memcpy_batched.cu#L188)

<a id="read-7f9a0a0fc085ea"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram.data()`。 [catch2_test_device_histogram.cu 第 641 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L641)

<a id="read-314edf45cad6bd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram.data()`。 [catch2_test_device_histogram.cu 第 783 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L783)

<a id="read-1c06fba10061d6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram.data()`。 [catch2_test_device_histogram_custom_policy_hub.cu 第 53 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L53)

<a id="read-1fc1432582340d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram[0].data()`。 [catch2_test_device_histogram.cu 第 365 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L365)

<a id="read-3a50e265fdbd47"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram[0].data()`。 [catch2_test_device_histogram.cu 第 454 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L454)

<a id="read-af00bc5d1e5ea2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram_ptrs.data()`。 [catch2_test_device_histogram.cu 第 398 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L398)

<a id="read-135a279aedadcf"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_histogram_ptrs.data()`。 [catch2_test_device_histogram.cu 第 480 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L480)

<a id="read-882c75a241bec2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_in.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L72)

<a id="read-3d05ba9377e2fd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_in.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L84)

<a id="read-cd74d697b2f957"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_block_radix_sort_keys.cu 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L110)

<a id="read-f15a387e364b6d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_block_radix_sort_keys.cu 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L154)

<a id="read-c5f9a692e5670c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 42 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L42)

<a id="read-d986cd95a47ae9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L49)

<a id="read-b70f149712f305"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L55)

<a id="read-c9842a3b12039d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L75)

<a id="read-cdaf18a201fb97"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 101 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L101)

<a id="read-6ab398a5e14345"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 134 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L134)

<a id="read-4c7f781b160721"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [catch2_test_device_copy_mdspan_api.cu 第 34 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan_api.cu#L34)

<a id="read-4a594d5f49b39b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [test_namespace_wrapped.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L49)

<a id="read-c14e9f9ea52302"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input.data()`。 [test_namespace_wrapped.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L61)

<a id="read-ccc04ea586c359"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 117 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L117)

<a id="read-a6ca2cf4db2227"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 169 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L169)

<a id="read-5b9da9f8c6dfdf"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 221 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L221)

<a id="read-ee557199669b29"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 273 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L273)

<a id="read-6b971edd359fe6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L118)

<a id="read-196f0c57dbd9c2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 170 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L170)

<a id="read-7d9a9f665e0369"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 222 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L222)

<a id="read-ed1f24d09222f7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_input_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 274 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L274)

<a id="read-9c4461b9d0ef03"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_keys_in.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L70)

<a id="read-a5b552242f7ed9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_keys_in.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L83)

<a id="read-1764b317c9853b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_keys_out.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L71)

<a id="read-79fdde424d601d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_keys_out.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L84)

<a id="read-f603376f8b58b4"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_levels[0].data()`。 [catch2_test_device_histogram.cu 第 456 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L456)

<a id="read-ab56b8a2078858"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_lower_level.data()`。 [catch2_test_device_histogram.cu 第 400 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L400)

<a id="read-b21c9565f01e69"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_levels.data()`。 [catch2_test_device_histogram.cu 第 399 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L399)

<a id="read-d1cf9d300f7371"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_levels.data()`。 [catch2_test_device_histogram.cu 第 481 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L481)

<a id="read-d1006911249678"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_runs.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L74)

<a id="read-81793db7e9f73b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_runs.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L87)

<a id="read-4813627c265dc3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_selected.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L75)

<a id="read-8549bb792b6034"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_num_selected.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L87)

<a id="read-c4cd35de341961"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_out.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L74)

<a id="read-abe3648b9eaea9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_out.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L86)

<a id="read-682ed0c0d64927"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_block_radix_sort_keys.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L72)

<a id="read-e35eecb59d5c2a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_block_radix_sort_keys.cu 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L111)

<a id="read-e1f4d192fbd55f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_block_radix_sort_keys.cu 第 155 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L155)

<a id="read-92150d3732e6a4"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L43)

<a id="read-460d7c8999bc39"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L50)

<a id="read-fc68e9a8115419"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 56 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L56)

<a id="read-64f045e1160253"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L76)

<a id="read-55344a42403f88"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L102)

<a id="read-2a836e0be249da"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L135)

<a id="read-75091ba3d43208"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_copy_mdspan_api.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan_api.cu#L35)

<a id="read-c242da0290fcbb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [test_namespace_wrapped.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L50)

<a id="read-470392fe25404b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [test_namespace_wrapped.cu 第 62 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L62)

<a id="read-57f86246eca355"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L75)

<a id="read-bef2ed74872ea5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output.data()`。 [catch2_test_device_for_each_in_layout_api.cu 第 51 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_for_each_in_layout_api.cu#L51)

<a id="read-23c7de1327c16d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 119 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L119)

<a id="read-18fc0a8982ab51"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 171 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L171)

<a id="read-848cf8d2524f5d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 223 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L223)

<a id="read-13cadb19ad278d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_keys.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L275)

<a id="read-eb093ae61457a8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 120 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L120)

<a id="read-a6c95025377b35"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L172)

<a id="read-1b2a90011beae5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 224 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L224)

<a id="read-8b59f67ebc19bb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_output_values.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 276 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L276)

<a id="read-02f4d67d7c7d91"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_range_offsets.data()`。 [catch2_test_device_copy_batched.cu 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_batched.cu#L267)

<a id="read-ec63c55e7347ba"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram.cu 第 344 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L344)

<a id="read-64c9628809ef7f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram.cu 第 432 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L432)

<a id="read-668e5d5fbccb51"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram.cu 第 640 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L640)

<a id="read-330932a4b78bdc"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram.cu 第 643 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L643)

<a id="read-55f69ea03890ae"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram.cu 第 782 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L782)

<a id="read-723682f4deb7df"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram_custom_policy_hub.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L66)

<a id="read-4754ce74b2ac8d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_samples.data()`。 [catch2_test_device_histogram_custom_policy_hub.cu 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L80)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
