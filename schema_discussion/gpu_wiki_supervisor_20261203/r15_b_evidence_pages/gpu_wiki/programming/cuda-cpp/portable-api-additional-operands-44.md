# PORTABLE · 算法实参和分发对象（44）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-2b6a3c8ebfe6636"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/counting_iterator.cu#L21)

<a id="operand-370e480af6b09e8"></a> `main`。只将满足谓词的元素转入输出范围。实参 `first, last, stencil.begin(), indices.begin(), cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/counting_iterator.cu#L26)

<a id="operand-1bc4a72faedc001"></a> `main`。按原输入范围次序搬到目标起点。实参 `indices.begin(), indices_end, std::ostream_iterator<int>(std::cout, "\n")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/counting_iterator.cu#L31)

<a id="operand-01af2951b404f03"></a> `main`。按给定生成器填入输出范围。实参 `h_vec.begin(), h_vec.end(), rng`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cpp_integration/host.cpp#L18)

<a id="operand-6a52e9969862efd"></a> `main`。按原输入范围次序搬到目标起点。实参 `h_vec.begin(), h_vec.end(), std::ostream_iterator<int>(std::cout, "\n")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cpp_integration/host.cpp#L24)

<a id="operand-e5cf054aca10b21"></a> `main`。按给定生成器填入输出范围。实参 `h_input.begin(), h_input.end(), rand`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/custom_temporary_allocation.cu#L133)

<a id="operand-dd709f2e02578f3"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `thrust::cuda::par(alloc), d_result.begin(), d_result.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/custom_temporary_allocation.cu#L147)

<a id="operand-376f7636bffc837"></a> `main`。从 init 按步长填充序列。实参 `nosync_exec_policy, d_vec.begin(), d_vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/explicit_cuda_stream.cu#L50)

<a id="operand-75ef6e4887e2de1"></a> `main`。做包含当前位置元素的前缀扫描。实参 `sync_exec_policy, d_vec.cbegin(), d_vec.cend(), d_vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/explicit_cuda_stream.cu#L60)

<a id="operand-6440b1681267440"></a> `main`。用给定值填充整个目标范围。实参 `dev_ptr, dev_ptr + N, (int) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/cuda/wrap_pointer.cu#L18)

<a id="operand-98d9cb601e47843"></a> `main`。从 init 按步长填充序列。实参 `first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L21)

<a id="operand-c3647650f9a04f6"></a> `main`。以当前初始值和运算归约输入范围。实参 `first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/device_ptr.cu#L22)

<a id="operand-2b1d8a359016fe9"></a> `main`。按同一逻辑下标组成多个底层元素的引用元组。实参 `FloatIteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/dot_products_with_zip.cu#L77)

<a id="operand-5de4638e1cad800"></a> `main`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `A_first, A_last, B_first, result.begin(), DotProduct()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/dot_products_with_zip.cu#L86)

<a id="operand-bfeae171e7cb519"></a> `main`。以当前初始值和运算归约输入范围。实参 `d_counts.begin(), d_counts.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/expand.cu#L68)

<a id="operand-dd4accdd09d8917"></a> `main`。用给定值填充整个目标范围。实参 `D.begin(), D.begin() + 7, 9`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/fill_copy_sequence.cu#L15)

<a id="operand-99b83a9497986e7"></a> `main`。从 init 按步长填充序列。实参 `H.begin(), H.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/fill_copy_sequence.cu#L21)

<a id="operand-42de4ea2c034c60"></a> `main`。按原输入范围次序搬到目标起点。实参 `H.begin(), H.end(), D.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/fill_copy_sequence.cu#L24)

<a id="operand-ce82efd1ac888c7"></a> `main`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `X.begin(), X.end(), Y.begin(), Y.begin(), saxpy_functor(a)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lambda.cu#L51)

<a id="operand-d96641dc252f3a4"></a> `main`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `X.begin(), X.end(), Y.begin(), Y.begin(), a * _1 + _2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lambda.cu#L70)

<a id="operand-207cf52f21f2c62"></a> `main`。从 init 按步长填充序列。实参 `permutation.begin(), permutation.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lexicographical_sort.cu#L69)

<a id="operand-a6faf3510d8d9dd"></a> `main`。按所选算术组成内积。实参 `d_a.begin(), d_a.end(), d_b.begin(), init, binary_op1, binary_op2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/max_abs_diff.cu#L33)

<a id="operand-387ae010b035ce8"></a> `main`。把给定操作应用到范围内每个输入。实参 `sys, vec.begin(), vec.end(), cuda::std::negate{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minimal_custom_backend.cu#L47)

<a id="operand-f3c0d1ff6dd04b0"></a> `main`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `sys, vec.begin(), vec.end(), vec.begin(), cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minimal_custom_backend.cu#L53)

<a id="operand-098699ff4138632"></a> `main`。把给定操作应用到范围内每个输入。实参 `vec.begin(), vec.end(), cuda::std::negate{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minimal_custom_backend.cu#L56)

<a id="operand-86125654555604d"></a> `main`。先映射各输入，再用指定初值与二元运算归约。实参 `data.begin(), data.end(), unary_op, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/minmax.cu#L75)

<a id="operand-3ebfe0ab5c2d80e"></a> `main`。按原输入范围次序搬到目标起点。实参 `d_data.begin(), d_data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L39)

<a id="operand-54f87b9d5bb4030"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L43)

<a id="operand-abc4459ddfaa65e"></a> `main`。按原输入范围次序搬到目标起点。实参 `d_data.begin(), d_data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L47)

<a id="operand-ad801081c7f0811"></a> `main`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `d_data.begin(), d_data.end(), thrust::constant_iterator<int>(1), d_output_keys.begin(), d_output_counts.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L56)

<a id="operand-a62311b452eea15"></a> `main`。按原输入范围次序搬到目标起点。实参 `d_output_keys.begin(), d_output_keys.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L61)

<a id="operand-cbf9183789844ad"></a> `main`。按原输入范围次序搬到目标起点。实参 `d_output_counts.begin(), d_output_counts.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L66)

<a id="operand-98fae6a3d72234e"></a> `main`。返回最大元素的迭代器。实参 `d_output_counts.begin(), d_output_counts.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/mode.cu#L71)

<a id="operand-907786310db5454"></a> `main`。先映射各输入，再用指定初值与二元运算归约。实参 `thrust::counting_iterator<int>(0), thrust::counting_iterator<int>(M), estimate_pi(), 0.0f, cuda::std::plus<float>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo.cu#L68)

<a id="operand-82415bf2147c721"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo.cu#L69)

<a id="operand-86e770d19c1f8b5"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo.cu#L69)

<a id="operand-8925fdde649f3e6"></a> `main`。先映射各输入，再用指定初值与二元运算归约。实参 `thrust::counting_iterator<int>(0), thrust::counting_iterator<int>(M), estimate_pi(), 0.0f, cuda::std::plus<float>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo_disjoint_sequences.cu#L75)

<a id="operand-651378608a16e80"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo_disjoint_sequences.cu#L76)

<a id="operand-7704c1b44634ea4"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/monte_carlo_disjoint_sequences.cu#L76)

<a id="operand-1318b9484e380e5"></a> `main`。先映射各输入，再用指定初值与二元运算归约。实参 `d_x.begin(), d_x.end(), unary_op, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/norm.cu#L41)

<a id="operand-72b52929711a3b5"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L114)

<a id="operand-e1d0a7d9d730c79"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L114)

<a id="operand-666ba7be316698c"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L115)

<a id="operand-cf4f2ac617555e8"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/padded_grid_reduction.cu#L115)

<a id="operand-d73314b360c5977"></a> `main`。以当前初始值和运算归约输入范围。实参 `thrust::make_permutation_iterator(source.begin(), map.begin()), thrust::make_permutation_iterator(source.begin(), map.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/permutation_iterator.cu#L20)

<a id="operand-101a084c199a03c"></a> `main`。从 init 按步长填充序列。实参 `A.begin(), A.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L89)

<a id="operand-32bebfb68106799"></a> `main`。用给定值填充整个目标范围。实参 `B.begin(), B.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L90)

<a id="operand-b9bb861fd348f8c"></a> `main`。把给定操作应用到范围内每个输入。实参 `thrust::counting_iterator<int, System>(0), thrust::counting_iterator<int, System>(5), copy_iterators<Iterator, Iterator>(A.begin(), B.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L97)

<a id="operand-3a0a6a153ee68ad"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `int, System`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L97)

<a id="operand-af5e0d1e65376fc"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int, System`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L97)

<a id="operand-c338a353692edc8"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `5`。 模板 `int, System`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L98)

<a id="operand-cb5b73f10aec0c8"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int, System`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/raw_reference_cast.cu#L98)

<a id="operand-c04986e7fb367c9"></a> `main`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `thrust::make_zip_iterator(x.begin(), y.begin()), thrust::make_zip_iterator(x.end(), y.end()), is_outside_circle<float>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/remove_points2d.cu#L59)

<a id="operand-45724391999f855"></a> `main`。按原输入范围次序搬到目标起点。实参 `data.begin(), data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L74)

<a id="operand-c8b20e09af2d218"></a> `main`。按原输入范围次序搬到目标起点。实参 `twice.begin(), twice.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L82)

<a id="operand-95e14d795e93102"></a> `main`。按原输入范围次序搬到目标起点。实参 `thrice.begin(), thrice.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L88)

<a id="operand-8b79766754e498b"></a> `main`。做包含当前位置元素的前缀扫描。实参 `lengths.begin(), lengths.end(), lengths.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L39)

<a id="operand-e5d934a0b833121"></a> `main`。定位首个不小于目标值的元素。实参 `lengths.begin(), lengths.end(), thrust::counting_iterator<int>(1), thrust::counting_iterator<int>(N + 1), indices.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L46)

<a id="operand-768beae2f35a0e0"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `1`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L49)

<a id="operand-a58986f32691d97"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L49)

<a id="operand-01e50c9180980b2"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `N + 1`。 模板 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L50)

<a id="operand-23ad09143126f3c"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L50)

<a id="operand-9399da5acbf9ea7"></a> `main`。按索引从源范围收集并依次写出。实参 `indices.begin(), indices.end(), input.begin(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L55)

<a id="operand-6b0471283b90d22"></a> `main`。按原输入范围次序搬到目标起点。实参 `output.begin(), output.end(), std::ostream_iterator<char>(std::cout, "")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_decoding.cu#L59)

<a id="operand-1b347fba7ee3266"></a> `main`。按原输入范围次序搬到目标起点。实参 `input.begin(), input.end(), std::ostream_iterator<char>(std::cout, "")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_encoding.cu#L29)

<a id="operand-fae1f4ebb1edafa"></a> `main`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `input.begin(), input.end(), thrust::constant_iterator<int>(1), output.begin(), lengths.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/run_length_encoding.cu#L34)

<a id="operand-34a056c5ae9bbf0"></a> `main`。从 init 按步长填充序列。实参 `u0.begin(), u0.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L65)

<a id="operand-7fee37931a55c34"></a> `main`。从 init 按步长填充序列。实参 `u1.begin(), u1.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/scan_matrix_by_rows.cu#L69)

<a id="operand-234ea7d73cacb6d"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `keys.begin(), keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L133)

<a id="operand-4b01d1d5a9522b3"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `keys.begin(), keys.end(), cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L142)

<a id="operand-bf28fe16ff45452"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `keys.begin(), keys.end(), evens_before_odds()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L151)

<a id="operand-75656b60507a1b6"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `keys.begin(), keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L160)

<a id="operand-0c076545a7d92c1"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `keys.begin(), keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L169)

<a id="operand-1afa756064de9f0"></a> `main`。按 key 重排并同步移动配对 value。实参 `keys.begin(), keys.end(), values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L179)

<a id="operand-2eb22400d3bc79d"></a> `main`。按 key 重排并同步移动配对 value。实参 `keys.begin(), keys.end(), values.begin(), cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L189)

<a id="operand-f358bcf5554be07"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `structures.begin(), structures.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L72)

<a id="operand-809f95f65a438c9"></a> `main`。按 key 重排并同步移动配对 value。实参 `keys.begin(), keys.end(), values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sorting_aos_vs_soa.cu#L87)

<a id="operand-d632ce255418a7d"></a> `main`。从 init 按步长填充序列。实参 `values.begin(), values.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L44)

<a id="operand-e00b140344498d3"></a> `main`。只将满足谓词的元素转入输出范围。实参 `values.begin(), values.end(), output.begin(), is_odd<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L52)

<a id="operand-1b52ad7782e077a"></a> `main`。统计满足谓词的输入数。实参 `values.begin(), values.end(), is_odd<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L58)

<a id="operand-6494f35ffef5edd"></a> `main`。只将满足谓词的元素转入输出范围。实参 `values.begin(), values.end(), small_output.begin(), is_odd<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L62)

<a id="operand-e12cbee4a4aa40a"></a> `main`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `values.begin(), values.end(), is_odd<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/stream_compaction.cu#L67)

<a id="operand-e82fec656a50174"></a> `main`。按原输入范围次序搬到目标起点。实参 `data.begin(), data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L82)

<a id="operand-96c533be3c2c302"></a> `main`。以当前初始值和运算归约输入范围。实参 `evens.begin(), evens.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L89)

<a id="operand-47cbad09a9f7c44"></a> `main`。以当前初始值和运算归约输入范围。实参 `odds.begin(), odds.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L93)

<a id="operand-b31bd6c54ae2201"></a> `main`。用给定值填充整个目标范围。实参 `odds.begin(), odds.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L97)

<a id="operand-2c50b326610de52"></a> `main`。按原输入范围次序搬到目标起点。实参 `data.begin(), data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L98)

<a id="operand-cbf5f8fc9a43d20"></a> `main`。按给定生成器填入输出范围。实参 `h_vec.begin(), h_vec.end(), my_rand`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum.cu#L19)

<a id="operand-1e08855ede873c7"></a> `main`。以当前初始值和运算归约输入范围。实参 `d_vec.begin(), d_vec.end(), init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum.cu#L31)

<a id="operand-29dfdeaf80d48da"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L29)

<a id="operand-1d9452d1222bc9e"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L47)

<a id="operand-8e0b4c6eb4a4954"></a> `main`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::device, col_idx_begin, col_idx_end, M_transposed, thrust::make_discard_iterator(), sums.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_columns.cu#L55)

<a id="operand-f01ed8734de606a"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_rows.cu#L29)

<a id="operand-b4f519ebac8d1ef"></a> `main`。将连续相等 key 的 value 分段归约并写出结果 key/value。实参 `thrust::device, row_idx_begin, row_idx_end, M.data_handle(), thrust::make_discard_iterator(), sums.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sum_rows.cu#L47)

<a id="operand-22ab6fe9e2f1b44"></a> `main`。先映射各输入，再用指定初值与二元运算归约。实参 `d_x.begin(), d_x.end(), unary_op, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summary_statistics.cu#L149)

<a id="operand-712130768a396bd"></a> `main`。按原输入范围次序搬到目标起点。实参 `data.begin(), data.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L74)

<a id="operand-ad72d3a5552256e"></a> `main`。按原输入范围次序搬到目标起点。实参 `two.begin(), two.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L82)

<a id="operand-714ab94cf376478"></a> `main`。按原输入范围次序搬到目标起点。实参 `three.begin(), three.end(), std::ostream_iterator<int>(std::cout, " ")`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L88)

<a id="operand-fee40beae9274c3"></a> `main`。按需对被解引用的底层值应用 unary 函子。实参 `clamp<int>, VectorIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L83)

<a id="operand-4da898131d2b910"></a> `main`。以当前初始值和运算归约输入范围。实参 `cv_begin, cv_end`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L94)

<a id="operand-eaedd2ebb9a3087"></a> `main`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L98)

<a id="operand-242ec111ceaec91"></a> `main`。按需对被解引用的底层值应用 unary 函子。实参 `clamp<int>, CountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L99)

<a id="operand-b2b08c5abd73aa0"></a> `main`。按需对被解引用的底层值应用 unary 函子。实参 `cuda::std::negate<int>, ClampedCountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L113)

<a id="operand-5d80adcb3a1561b"></a> `main`。按需对被解引用的底层值应用 unary 函子。实参 `simple_negate<int>, VectorIterator, int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_iterator.cu#L122)

<a id="operand-5c530a50aee1b56"></a> `main`。按索引从源范围收集并依次写出。实参 `IDX.begin(), IDX.end(), thrust::make_zip_iterator(U.begin(), V.begin()), thrust::make_transform_output_iterator(W.begin(), Functor())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/transform_output_iterator.cu#L33)

<a id="operand-b96727507343744"></a> `main`。要求范围内全部元素满足谓词。实参 `vec.begin() + 20, vec.end(), _1 == 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/uninitialized_vector.cu#L70)

<a id="operand-f1df1120e7e5ddd"></a> `main`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `vertices.begin(), vertices.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L63)

<a id="operand-3d7ee1194045953"></a> `main`。将相邻相等的元素压缩成一项。实参 `vertices.begin(), vertices.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L66)

<a id="operand-a7c0b0799c2eef9"></a> `main`。定位首个不小于目标值的元素。实参 `vertices.begin(), vertices.end(), input.begin(), input.end(), indices.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/weld_vertices.cu#L69)

<a id="operand-9d67b8fb467fb65"></a> `main.fn`。指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `f'fused_add_rmsnorm batch_size={batch_size}, hidden_size={hidden_size}, dtype={dtype_str}'`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/benchmarks/bench_fused_add_rmsnorm.py#L38)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
