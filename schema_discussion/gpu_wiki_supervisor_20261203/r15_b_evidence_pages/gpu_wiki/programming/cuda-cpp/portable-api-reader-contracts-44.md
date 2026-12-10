# PORTABLE · 读具名调用的输入（44）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-93b770f6da62ad"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_temp_storage.data()`。 [test_device_batch_copy.cu 第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L225)

<a id="read-09851b488c5885"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_tmp.data()`。 [catch2_test_block_radix_sort_keys.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_keys.cu#L73)

<a id="read-dc70010eed7673"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_tmp.data()`。 [catch2_test_block_radix_sort_pairs.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_block_radix_sort_pairs.cu#L76)

<a id="read-88e4962d940cdd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_upper_level.data()`。 [catch2_test_device_histogram.cu 第 401 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L401)

<a id="read-6a685eb4fbbcef"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_values_in.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 72 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L72)

<a id="read-95c49cda8eface"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_values_in.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L85)

<a id="read-bcf871457ba399"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_vec.data()`。 [catch2_test_device_find_if.cu 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L268)

<a id="read-e7a86ddc21453d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_warp_aggregates.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 234 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L234)

<a id="read-410be4ce1d317c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_warp_aggregates.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 346 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L346)

<a id="read-8e075a8f58e21d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_warp_aggregates.data()`。 [catch2_test_warp_scan_partial.cu 第 327 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L327)

<a id="read-b54040a3ba033c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_warp_aggregates.data()`。 [catch2_test_warp_scan_partial.cu 第 421 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L421)

<a id="read-11fd363f171fb6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `d_warp_aggregates.data()`。 [catch2_test_warp_scan_partial.cu 第 519 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial.cu#L519)

<a id="read-c75da68a4eced3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `dst`。 [assign_value.h 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/assign_value.h#L110)

<a id="read-97fe527cf8984a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `error_flag.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L176)

<a id="read-d2d12362f443d6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `error_flag.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 296 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L296)

<a id="read-56dcc3dc357e45"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `error_flag.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 347 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L347)

<a id="read-ee89d3dc63017c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `error_flag.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 394 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L394)

<a id="read-41b718f3595215"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `error_flag.data()`。 [catch2_test_warp_scan_partial_invalid.cu 第 457 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_warp_scan_partial_invalid.cu#L457)

<a id="read-890cdff908ffba"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `h_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L107)

<a id="read-9eedff97a95809"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `h_input.data()`。 [catch2_test_device_copy_mdspan.cu 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L140)

<a id="read-ded2597415f7fd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `h_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L108)

<a id="read-d34c0227d00f3f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `h_output.data()`。 [catch2_test_device_copy_mdspan.cu 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L141)

<a id="read-ccf24483b7ab01"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist.data()`。 [range.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L66)

<a id="read-3946a823c38ee7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist.data()`。 [even.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/even.cu#L67)

<a id="read-9399171a0f66e5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_b.data()`。 [even.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L77)

<a id="read-cc546a80a732d2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_b.data()`。 [range.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L77)

<a id="read-51dff4d13ec992"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_g.data()`。 [even.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L76)

<a id="read-f4d71a9ce70a03"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_g.data()`。 [range.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L76)

<a id="read-5480da17b21cfd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_r.data()`。 [even.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L75)

<a id="read-35f44cf32889db"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `hist_r.data()`。 [range.cu 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L75)

<a id="read-1dce6a84389b3d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [catch2_test_device_select_unique.cu 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_unique.cu#L202)

<a id="read-dffbe37f046e5f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [gen_entropy.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L55)

<a id="read-239e4889d3895b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [arg_extrema.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L86)

<a id="read-81bb32bca4e2df"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [catch2_test_device_transform_reduce.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_reduce.cu#L49)

<a id="read-239a8d962e20cf"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [catch2_test_device_transform_reduce.cu 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_reduce.cu#L203)

<a id="read-e7d3984501d016"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [catch2_test_device_select_if.cu 第 236 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if.cu#L236)

<a id="read-435a0b27869229"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [base.cuh 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L80)

<a id="read-b1ccaa6c95c13b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [base.cuh 第 38 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/base.cuh#L38)

<a id="read-0e348556225eff"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [sum.cu 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform_reduce/sum.cu#L114)

<a id="read-b3992ce9ba8c03"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in.data()`。 [catch2_test_device_partition_if.cu 第 243 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_if.cu#L243)

<a id="read-6cb2ce8e0900d0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in[i].data()`。 [catch2_test_device_histogram.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L105)

<a id="read-4cd8d12c6c41b1"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in[i].data()`。 [catch2_test_device_histogram.cu 第 116 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L116)

<a id="read-e5290f918a81f9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in[i].data()`。 [catch2_test_device_histogram.cu 第 127 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L127)

<a id="read-adda1b3be3e936"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_items.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L67)

<a id="read-b6db06108d41ae"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_items.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 79 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L79)

<a id="read-71279d17caef1f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_items.data()`。 [catch2_test_device_find_if.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L97)

<a id="read-3748396754e680"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_pairs.cu 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L110)

<a id="read-5f354533439080"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_custom.cu 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom.cu#L162)

<a id="read-0f15aa1ff78c09"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L111)

<a id="read-c92b723d5885ec"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_segmented_radix_sort_pairs.cu 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_pairs.cu#L140)

<a id="read-295e1ba4468929"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [pairs.cu 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L88)

<a id="read-3dc563d64f07a6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L97)

<a id="read-f62cae41864e20"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L105)

<a id="read-48e11fe4563d06"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 145 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L145)

<a id="read-8de1f31e9fd153"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L153)

<a id="read-ca567ed8702e27"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 202 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L202)

<a id="read-4670f66121250f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 210 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L210)

<a id="read-5a6088602855b5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 267 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L267)

<a id="read-426be1b19b3ddb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 275 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L275)

<a id="read-3cf90c629ba18a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 324 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L324)

<a id="read-c5ae7d9dffef61"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 332 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L332)

<a id="read-e7359360429eb0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 358 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L358)

<a id="read-21ff68e5a8bbc3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 366 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L366)

<a id="read-15999787455558"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 399 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L399)

<a id="read-98044f775ff7af"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 407 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L407)

<a id="read-3da195516d013d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 434 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L434)

<a id="read-1bcb374feb34b1"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_radix_sort_custom_policy_hub.cu 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom_policy_hub.cu#L107)

<a id="read-43db6954452b27"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [keys.cu 第 84 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/keys.cu#L84)

<a id="read-7890936356386e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys.data()`。 [catch2_test_device_segmented_radix_sort_keys.cu 第 350 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_keys.cu#L350)

<a id="read-fabe6f75a157f3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_keys_buffer.data()`。 [keys.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_topk/keys.cu#L108)

<a id="read-1048524d1f4d3c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_values.data()`。 [catch2_test_device_radix_sort_pairs.cu 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_pairs.cu#L112)

<a id="read-5d35476f4d230d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_values.data()`。 [catch2_test_device_segmented_radix_sort_pairs.cu 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_pairs.cu#L142)

<a id="read-6c5c4ce30dad81"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `in_values.data()`。 [pairs.cu 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L90)

<a id="read-818e94cc830d16"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `increments_in.data()`。 [catch2_test_memcpy_bitpacked_counter.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_memcpy_bitpacked_counter.cu#L100)

<a id="read-989dcaefafd1a0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [non-commutative-bicyclic-monoid.cu 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L141)

<a id="read-e78e497db11255"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [range.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L65)

<a id="read-bbbc667a0c6f1b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [catch2_test_device_scan_noncommutative.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L60)

<a id="read-1301647c2060f7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [even.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/even.cu#L74)

<a id="read-da67142384f4ea"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [even.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/even.cu#L66)

<a id="read-218ff820647e1e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [catch2_test_device_segmented_scan_noncommutative.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L89)

<a id="read-7dfec18ba9a23a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input.data()`。 [range.cu 第 74 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L74)

<a id="read-42fac3f4ab0c52"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input_buffer.data()`。 [memcpy.cu 第 180 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L180)

<a id="read-9f348bfc001381"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `input_buffers.data()`。 [memcpy.cu 第 200 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L200)

<a id="read-19ae666a8a44bf"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `key_ranks.data()`。 [catch2_test_device_merge_sort.cu 第 323 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L323)

<a id="read-a64a12c5ffa5e1"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `key_ranks.data()`。 [catch2_test_device_merge_sort.cu 第 355 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L355)

<a id="read-c7e6e515d2bfc1"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys1_d.data()`。 [catch2_test_device_merge_no_unroll.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L46)

<a id="read-8c7d9127ebb3e4"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys2_d.data()`。 [catch2_test_device_merge_no_unroll.cu 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L48)

<a id="read-81247ec43ac4bb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in.data()`。 [catch2_test_device_merge_sort.cu 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L216)

<a id="read-80a379b149a6f6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in.data()`。 [catch2_test_device_merge_sort.cu 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L271)

<a id="read-e912fb4ad8ee8e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in.data()`。 [catch2_test_device_merge_sort.cu 第 322 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L322)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
