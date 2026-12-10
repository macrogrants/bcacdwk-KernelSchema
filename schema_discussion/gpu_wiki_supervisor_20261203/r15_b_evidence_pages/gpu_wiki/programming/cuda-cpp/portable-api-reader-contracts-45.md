# PORTABLE · 读具名调用的输入（45）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-c67a07d34f91cb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in.data()`。 [catch2_test_device_topk_keys.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_keys.cu#L100)

<a id="read-182b271a903e28"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 240 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L240)

<a id="read-43af3aa5b6462b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 293 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L293)

<a id="read-b4b532f626dc5f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 354 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L354)

<a id="read-65010ca0614013"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 395 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L395)

<a id="read-0419b10b18d6ec"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 454 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L454)

<a id="read-2f640ad7d29ec7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_in_out.data()`。 [catch2_test_device_merge_sort.cu 第 482 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L482)

<a id="read-c163b0c6139bed"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `keys_out.data()`。 [catch2_test_device_merge_sort.cu 第 324 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L324)

<a id="read-8d94b73a1f4ef2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `level_ptrs.data()`。 [catch2_test_device_histogram.cu 第 482 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram.cu#L482)

<a id="read-1735d9b0603812"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `levels.data()`。 [range.cu 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L60)

<a id="read-3a71f2d0e56203"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `levels_b.data()`。 [range.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L67)

<a id="read-d49319178e216b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `levels_g.data()`。 [range.cu 第 66 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L66)

<a id="read-bdea62c1c7a74f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `levels_r.data()`。 [range.cu 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/multi/range.cu#L65)

<a id="read-6519f4d9504e32"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `map.data()`。 [memcpy.cu 第 137 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L137)

<a id="read-6ce80565ae51e9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `num_runs.data()`。 [gen_entropy.cu 第 58 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L58)

<a id="read-1131b3f79397e0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L70)

<a id="read-a10e7088ed1fce"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L71)

<a id="read-0ee85c33551b24"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L82)

<a id="read-14f49d5a7602b0"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L83)

<a id="read-398e6a01b6352d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 135 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L135)

<a id="read-9b2bd844cbe7f7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 136 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L136)

<a id="read-cf6ca70479b2a8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L149)

<a id="read-839c604a742fd9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 150 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L150)

<a id="read-f47c0883f676e3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [catch2_test_device_segmented_scan_noncommutative.cu 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L91)

<a id="read-2eeb116ef5057c"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [keys.cu 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L153)

<a id="read-2acd7c418ba0a9"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [memcpy.cu 第 125 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L125)

<a id="read-129b0687a5082a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `offsets.data()`。 [memcpy.cu 第 182 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L182)

<a id="read-c6f5384b9a5500"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [arg_extrema.cu 第 87 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L87)

<a id="read-525a96efea51d2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [catch2_test_device_transform_reduce.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_reduce.cu#L50)

<a id="read-95bec0e0bf9150"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [catch2_test_device_transform_reduce.cu 第 204 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_reduce.cu#L204)

<a id="read-078a581ccde7af"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [base.cuh 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L81)

<a id="read-a77f230dd16599"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [base.cuh 第 39 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/base.cuh#L39)

<a id="read-112b746c66c7be"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [sum.cu 第 73 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform_reduce/sum.cu#L73)

<a id="read-68e2ce9d1c6c6e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out.data()`。 [sum.cu 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform_reduce/sum.cu#L115)

<a id="read-bf0ba580962645"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [pairs.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L89)

<a id="read-8d38bfe754b537"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L98)

<a id="read-4f60af1b3517b5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 106 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L106)

<a id="read-d3180a222ee106"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L146)

<a id="read-415ee20db4766f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L154)

<a id="read-6d0f0091ca7c5f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 203 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L203)

<a id="read-e74bb97639bbf8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 211 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L211)

<a id="read-a2507283086ca1"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 268 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L268)

<a id="read-44fc69c8fa1a3b"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 276 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L276)

<a id="read-d080fad3157cf8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 325 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L325)

<a id="read-0a7ddcb30f459f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 333 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L333)

<a id="read-f65de05a419aad"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 359 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L359)

<a id="read-70a825706b6a23"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 367 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L367)

<a id="read-615f1c6aa2e86e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 400 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L400)

<a id="read-13119599fdecba"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [catch2_test_device_radix_sort_keys.cu 第 408 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_keys.cu#L408)

<a id="read-9d32a432555324"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys.data()`。 [keys.cu 第 85 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/keys.cu#L85)

<a id="read-c03d5cee80a729"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_keys_buffer.data()`。 [keys.cu 第 109 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_topk/keys.cu#L109)

<a id="read-46a57c4a20b47d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L68)

<a id="read-5e3ce9cde2de8e"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L80)

<a id="read-923179699d2466"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_find_if.cu 第 124 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L124)

<a id="read-de4a1b0113a85d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_find_if.cu 第 153 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L153)

<a id="read-00f73373c4ba8f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_find_if.cu 第 186 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L186)

<a id="read-5f4a53472f9d73"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_result.data()`。 [catch2_test_device_find_if.cu 第 271 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_find_if.cu#L271)

<a id="read-2120d702b5e6bb"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `out_values.data()`。 [pairs.cu 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L91)

<a id="read-d7aecfc6a11168"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `output.data()`。 [non-commutative-bicyclic-monoid.cu 第 142 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L142)

<a id="read-ee854c3b788379"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `output.data()`。 [catch2_test_device_scan_noncommutative.cu 第 61 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L61)

<a id="read-8a052981e87715"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `output.data()`。 [catch2_test_device_segmented_scan_noncommutative.cu 第 90 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_scan_noncommutative.cu#L90)

<a id="read-9afb9da0c01194"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `output_buffer.data()`。 [memcpy.cu 第 181 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L181)

<a id="read-49b3ee6f303305"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `output_buffers.data()`。 [memcpy.cu 第 201 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L201)

<a id="read-65a04f0c6da2a7"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `reference.data()`。 [catch2_test_device_partition_flagged.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_partition_flagged.cu#L46)

<a id="read-b80e67c90b6508"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `reference.data()`。 [catch2_test_device_select_flagged.cu 第 43 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_flagged.cu#L43)

<a id="read-9b97484de4589d"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `result_d.data()`。 [catch2_test_device_merge_no_unroll.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L50)

<a id="read-7957243e8a62ac"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [keys.cu 第 140 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_topk/keys.cu#L140)

<a id="read-548c32592002a6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [arg_extrema.cu 第 100 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/arg_extrema.cu#L100)

<a id="read-aedaae4b78aa33"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [pairs.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/pairs.cu#L105)

<a id="read-5967e666910bb6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [base.cuh 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_reduce/base.cuh#L131)

<a id="read-e11f0f42c09762"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [base.cuh 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/base.cuh#L92)

<a id="read-fdc91ebc720620"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [sum.cu 第 86 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform_reduce/sum.cu#L86)

<a id="read-f01a1a0b0d80aa"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [sum.cu 第 141 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform_reduce/sum.cu#L141)

<a id="read-1d21df74b99c85"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp.data()`。 [keys.cu 第 105 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/topk/keys.cu#L105)

<a id="read-92424d98e24526"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_segmented_reduce_custom_policy_hub.cu 第 77 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_reduce_custom_policy_hub.cu#L77)

<a id="read-1c76e3b622d05f"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [gen_entropy.cu 第 64 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L64)

<a id="read-1ff8b56405a0a2"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_merge_no_unroll.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_no_unroll.cu#L108)

<a id="read-71ff52cf1e48b3"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_segmented_radix_sort_custom_policy_hub.cu 第 143 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_radix_sort_custom_policy_hub.cu#L143)

<a id="read-3ce3893c9ae102"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_copy_mdspan_api.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan_api.cu#L45)

<a id="read-6b78e726353ae8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_select_if_custom_policy_hub.cu 第 82 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_select_if_custom_policy_hub.cu#L82)

<a id="read-43d113bd74e99a"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [keys.cu 第 176 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_sort/keys.cu#L176)

<a id="read-f32817fd795f22"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_reduce_by_key_custom_policy_hub.cu 第 81 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_by_key_custom_policy_hub.cu#L81)

<a id="read-12f8015d609448"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [test_device_batch_copy.cu 第 311 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_device_batch_copy.cu#L311)

<a id="read-18226fe983abe6"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_radix_sort_custom_policy_hub.cu 第 126 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_radix_sort_custom_policy_hub.cu#L126)

<a id="read-80de8959a61f72"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [memcpy.cu 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/copy/memcpy.cu#L217)

<a id="read-36e24cd10c0198"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [catch2_test_device_histogram_custom_policy_hub.cu 第 78 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_histogram_custom_policy_hub.cu#L78)

<a id="read-a138bab0978df5"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `temp_storage.data()`。 [test_namespace_wrapped.cu 第 59 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/test_namespace_wrapped.cu#L59)

<a id="read-db883b2ce4ae34"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [non-commutative-bicyclic-monoid.cu 第 154 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/non-commutative-bicyclic-monoid.cu#L154)

<a id="read-2f798029bc3cf8"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [range.cu 第 94 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/histogram/range.cu#L94)

<a id="read-54127e81a6b3bd"></a> `thrust::raw_pointer_cast`。将 fancy pointer 转为原始指针；单凭类型转换不建立主机可访问性或同步。实际传入 `tmp.data()`。 [catch2_test_device_scan_noncommutative.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_noncommutative.cu#L71)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
