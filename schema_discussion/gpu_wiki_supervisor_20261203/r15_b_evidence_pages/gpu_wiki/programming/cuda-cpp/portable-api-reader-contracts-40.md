# PORTABLE · 读具名调用的输入（40）

固定源码中实际传入的参数会影响布局、范围和执行参与者；同名 API 的模板选择与真实运行另有各自证据。

<a id="read-582e59dfdcd154"></a> `thrust::copy`。按原输入范围次序搬到目标起点。实际传入 `rev_sorted_it, rev_sorted_it + num_items, keys_in_out.begin()`。 [catch2_test_device_merge_sort.cu 第 479 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_merge_sort.cu#L479)

<a id="read-1696881057af7a"></a> `thrust::copy_n`。复制从源起点开始的指定数量元素。实际传入 `select_system(thrust::detail::derived_cast(thrust::detail::strip_const(value_in_system)), thrust::detail::derived_cast(thrust::detail::strip_const(exec))), &value, 1, d_value.begin()`。 [binary_search.inl 第 149 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L149)

<a id="read-a7467ab910c68e"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.begin(), data.end(), 0`。 [count.cu 第 11 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L11)

<a id="read-a62a1434c31295"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.begin(), data.end(), 1`。 [count.cu 第 12 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L12)

<a id="read-c369c6e8ea489a"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.begin(), data.end(), 2`。 [count.cu 第 13 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L13)

<a id="read-07873c554bc7ec"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.begin(), data.end(), true`。 [gen_entropy.cu 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/nvbench_helper/test/gen_entropy.cu#L152)

<a id="read-6f36b4c1f170ca"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.cbegin(), data.cend(), 0`。 [count.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L68)

<a id="read-fb0cb56c53b281"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.cbegin(), data.cend(), 1`。 [count.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L69)

<a id="read-0473d1fbf3ef0f"></a> `thrust::count`。计算与给定值相等的元素数。实际传入 `data.cbegin(), data.cend(), 2`。 [count.cu 第 70 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L70)

<a id="read-da939899e9c8aa"></a> `thrust::count_if`。统计满足谓词的输入数。实际传入 `d_output.begin(), d_output.end(), thrust::detail::equal_to_value<int>{42}`。 [catch2_test_device_copy_mdspan.cu 第 118 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_copy_mdspan.cu#L118)

<a id="read-2e2c65279488db"></a> `thrust::count_if`。统计满足谓词的输入数。实际传入 `data.begin(), data.end(), greater_than_five<T>()`。 [count.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L46)

<a id="read-c0a4d16b294e50"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L162)

<a id="read-cd226247b6e64d"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 163 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L163)

<a id="read-e5e68c2cd0f088"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 193 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L193)

<a id="read-b1db8895d010f2"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L194)

<a id="read-167100e14954f3"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 225 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L225)

<a id="read-b040b693f0e453"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [extrema.inl 第 226 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L226)

<a id="read-19e1c91521feb3"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [head_flags.h 第 60 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L60)

<a id="read-538eaffb2d8c44"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [tail_flags.h 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L68)

<a id="read-7573457dd84a67"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `IndexType`。 [tail_flags.h 第 75 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L75)

<a id="read-3eace93cb23953"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `difference_type`。 [expand.cu 第 35 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L35)

<a id="read-475a0524eb3a31"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `difference_type`。 [find.inl 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L88)

<a id="read-66421615018dc2"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int, System`。 [raw_reference_cast.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L97)

<a id="read-1ad77810e9a35c"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [padded_grid_reduction.cu 第 114 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L114)

<a id="read-4047d1e8ebeca4"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [padded_grid_reduction.cu 第 115 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L115)

<a id="read-4b2e0d24acf223"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [discrete_voronoi.cu 第 188 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/discrete_voronoi.cu#L188)

<a id="read-16220effd1783d"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [discrete_voronoi.cu 第 199 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/discrete_voronoi.cu#L199)

<a id="read-be85b3f33cabb0"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [monte_carlo_disjoint_sequences.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo_disjoint_sequences.cu#L76)

<a id="read-200cc1432e6e56"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `0`。模板选择 `int`。 [monte_carlo.cu 第 69 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo.cu#L69)

<a id="read-122ce2b480afa0"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `1`。模板选择 `int`。 [run_length_decoding.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L49)

<a id="read-639d8e10cdf81e"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `5`。模板选择 `int, System`。 [raw_reference_cast.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L98)

<a id="read-c08b3d727a3568"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `N + 1`。模板选择 `int`。 [run_length_decoding.cu 第 50 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L50)

<a id="read-f8e63f0f612079"></a> `thrust::counting_iterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实际传入 `input_size`。模板选择 `difference_type`。 [expand.cu 第 36 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L36)

<a id="read-f325f0e8c01bd8"></a> `thrust::device_ptr`。包装设备指针并携带后端分发信息，不能仅凭包装认定已分配或拷贝。实际传入 `thrust::malloc<T>(s, n).get()`。模板选择 `T`。 [device_malloc.h 第 65 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/device_malloc.h#L65)

<a id="read-3e828f87717ce1"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `100`。模板选择 `int> input = unittest::random_integers<int`。 [dereference.cu 第 37 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L37)

<a id="read-edd339b298b8a4"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `100`。模板选择 `int> input = unittest::random_integers<int`。 [dereference.cu 第 48 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L48)

<a id="read-b8441327f99c37"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `100`。模板选择 `int> input = unittest::random_integers<int`。 [dereference.cu 第 63 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L63)

<a id="read-7bd25c4c83e5b2"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `100`。模板选择 `int> input = unittest::random_integers<int`。 [dereference.cu 第 76 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L76)

<a id="read-4c67c1b325395b"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `100`。模板选择 `int> input = unittest::random_integers<int`。 [dereference.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/dereference.cu#L89)

<a id="read-36ff6b76d90813"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `cuda::std::int64_t`。 [catch2_test_device_reduce_env_api.cu 第 261 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L261)

<a id="read-bffc2ad8691c36"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `cuda::std::int64_t`。 [catch2_test_device_reduce_env_api.cu 第 285 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L285)

<a id="read-6998551961938f"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `cuda::std::int64_t`。 [catch2_test_device_reduce_env_api.cu 第 311 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L311)

<a id="read-33d9fed2ce63e0"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `cuda::std::int64_t`。 [catch2_test_device_reduce_env_api.cu 第 335 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L335)

<a id="read-3059028756861e"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 22 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L22)

<a id="read-f054e2acc2e4f9"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 45 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L45)

<a id="read-2e189ee44643ed"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 68 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L68)

<a id="read-e4360629bb137a"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 91 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L91)

<a id="read-d5ceaba73febc8"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 110 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L110)

<a id="read-946569948e76a1"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 131 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L131)

<a id="read-51f55e9154f82f"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 152 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L152)

<a id="read-b7b6d3c2ffec64"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L174)

<a id="read-11978b815a0287"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 195 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L195)

<a id="read-9c73ade7fe6666"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 217 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L217)

<a id="read-34c513fbe16654"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 238 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L238)

<a id="read-1a53097e477288"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 260 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L260)

<a id="read-7584a5936f7d9a"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 284 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L284)

<a id="read-a59c4065307816"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 310 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L310)

<a id="read-64df2ee4efd989"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `float`。 [catch2_test_device_reduce_env_api.cu 第 334 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_reduce_env_api.cu#L334)

<a id="read-d076cf3ee2633a"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `value_t`。 [catch2_test_device_scan_env.cu 第 83 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L83)

<a id="read-0a0686676189bd"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `1`。模板选择 `value_t`。 [catch2_test_device_scan_env.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L108)

<a id="read-67b084376ae365"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `4`。模板选择 `float`。 [catch2_test_device_scan_env_api.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env_api.cu#L46)

<a id="read-ebd76f3fca5728"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `4`。模板选择 `float`。 [catch2_test_device_scan_env_api.cu 第 92 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env_api.cu#L92)

<a id="read-200e0fd443c694"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `4`。模板选择 `int`。 [catch2_test_device_scan_env_api.cu 第 23 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env_api.cu#L23)

<a id="read-241b6d7d967108"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `4`。模板选择 `int`。 [catch2_test_device_scan_env_api.cu 第 71 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env_api.cu#L71)

<a id="read-18f7c9de94404f"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `input.size()`。模板选择 `int`。 [catch2_test_device_transform_api.cu 第 80 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L80)

<a id="read-c88b05c2607c31"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `input1.size(), thrust::no_init`。模板选择 `bool`。 [catch2_test_device_transform_api.cu 第 25 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L25)

<a id="read-8ce096354ea2e5"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `input1.size(), thrust::no_init`。模板选择 `double`。 [catch2_test_device_transform_api.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L24)

<a id="read-4fe2615286ed0c"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `input1.size(), thrust::no_init`。模板选择 `int`。 [catch2_test_device_transform_api.cu 第 55 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L55)

<a id="read-0cdc4f88434eb4"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `input1.size(), thrust::no_init`。模板选择 `int`。 [catch2_test_device_transform_api.cu 第 108 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_transform_api.cu#L108)

<a id="read-d237d7cca51357"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 24 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L24)

<a id="read-8a0e6a223ac841"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 67 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L67)

<a id="read-2702ee27e6107b"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 111 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L111)

<a id="read-b664599c39ce86"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 112 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L112)

<a id="read-6f8b029c26b364"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 161 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L161)

<a id="read-c0e46d1d4aae5e"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `k, thrust::no_init`。模板选择 `int`。 [catch2_test_device_topk_api.cu 第 162 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_topk_api.cu#L162)

<a id="read-88a3f4932ac157"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `num_items`。模板选择 `float`。 [catch2_test_device_scan_env.cu 第 216 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L216)

<a id="read-16ce65f21c95b1"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `num_items`。模板选择 `float`。 [catch2_test_device_scan_env.cu 第 245 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L245)

<a id="read-90739b7f12cc69"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `num_items`。模板选择 `int`。 [catch2_test_device_scan_env.cu 第 174 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L174)

<a id="read-7f53694aedc4ad"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。实际传入 `num_items`。模板选择 `int`。 [catch2_test_device_scan_env.cu 第 194 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_scan_env.cu#L194)

<a id="read-9bb4dc4e526993"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本调用没有显式数据实参。模板选择 `int>, thrust::device_vector<float>`。 [reduce.cu 第 107 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L107)

<a id="read-1d9ebe5cee18d1"></a> `thrust::device_vector`。容器使用指定 device allocator/系统，取得原指针时保留所有权与重分配边界。本调用没有显式数据实参。模板选择 `int>, thrust::device_vector<float>`。 [scan.cu 第 272 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L272)

<a id="read-425119aa806019"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。实际传入 `13`。模板选择 `thrust::device_system_tag`。 [sequence.cu 第 98 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L98)

<a id="read-016c06eafaaae7"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。实际传入 `n`。模板选择 `thrust::device_system_tag`。 [tabulate.cu 第 89 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L89)

<a id="read-97a237a1403aec"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `std::size_t`。 [shuffle.inl 第 102 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/shuffle.inl#L102)

<a id="read-cc731d09ce2773"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::device_system_tag`。 [sequence.cu 第 97 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sequence.cu#L97)

<a id="read-e906f5214cf227"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::device_system_tag`。 [fill.cu 第 49 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L49)

<a id="read-898d41cae3aa62"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::device_system_tag`。 [fill.cu 第 146 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L146)

<a id="read-75e475aef313bd"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::device_system_tag`。 [tabulate.cu 第 88 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L88)

<a id="read-e23cbb6f247619"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::device_system_tag`。 [generate.cu 第 172 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L172)

<a id="read-c89f07b6d09b29"></a> `thrust::discard_iterator`。接收并丢弃输出值，算法本身仍可返回计数。本调用没有显式数据实参。模板选择 `thrust::host_system_tag`。 [fill.cu 第 46 行](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L46)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)
