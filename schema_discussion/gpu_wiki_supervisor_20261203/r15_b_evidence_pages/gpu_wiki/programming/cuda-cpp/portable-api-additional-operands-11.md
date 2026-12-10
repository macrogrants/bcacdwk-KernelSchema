# PORTABLE · 算法实参和分发对象（11）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e1bf02f7b7354c0"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `sys, vec.begin(), vec.begin(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L43)

<a id="operand-d19af9e9e6cf1d4"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L59)

<a id="operand-b2a9dd397ace09e"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input1.begin(), input1.end(), input2.begin(), output.begin(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L199)

<a id="operand-80eb2d5b2f480f4"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `sys, vec.begin(), vec.begin(), vec.begin(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L218)

<a id="operand-1f7dbeeb0375580"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L234)

<a id="operand-5d44f38e9b1b60f"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input.begin(), h_input.end(), h_output.begin(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L349)

<a id="operand-cf227841874d024"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input.begin(), d_input.end(), d_output.begin(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L350)

<a id="operand-390950b24b0f56d"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L365)

<a id="operand-30012a5dc50c7a5"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L368)

<a id="operand-42cd45fd000603c"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `Tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L403)

<a id="operand-f3d71485db5f745"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `Tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L404)

<a id="operand-6d4a85f24972693"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input.begin(), h_input.end(), z1, repeat2()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L409)

<a id="operand-c42f3052376087b"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input.begin(), d_input.end(), z2, repeat2()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L411)

<a id="operand-45c8bfcfa58e20e"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input1.begin(), h_input1.end(), h_input2.begin(), h_output.begin(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L519)

<a id="operand-8c6544eeea94cf9"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input1.begin(), d_input1.end(), d_input2.begin(), d_output.begin(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L520)

<a id="operand-611c68ce33ab23b"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input1.begin(), h_input1.end(), h_input2.begin(), h_output.begin(), ::cuda::std::multiplies<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L524)

<a id="operand-b275fed57efbb0b"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input1.begin(), d_input1.end(), d_input2.begin(), d_output.begin(), ::cuda::std::multiplies<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L526)

<a id="operand-9ea42f8816257d1"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input1.begin(), h_input1.end(), h_input2.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L543)

<a id="operand-d0e8fbb0e8e544b"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input1.begin(), d_input1.end(), d_input2.begin(), thrust::make_discard_iterator(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L545)

<a id="operand-0f44b526572be2f"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L660)

<a id="operand-bd8bb7e8e4866cf"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L661)

<a id="operand-33783d14b88242d"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_first, h_first + n, h_result.begin(), ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L666)

<a id="operand-c78438800461fda"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_first, d_first + n, d_result.begin(), ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L667)

<a id="operand-52561a613ccf6e1"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L679)

<a id="operand-5609190e32c1f7d"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L680)

<a id="operand-318bc7c49d55036"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_first, h_first + n, h_first, h_result.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L685)

<a id="operand-c6f1f0200e5b932"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_first, d_first + n, d_first, d_result.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L686)

<a id="operand-6003e424862d694"></a> 按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input1.begin(), input1.end(), input2.begin(), output.begin(), plus_mod3<T>{thrust::raw_pointer_cast(&table[0])}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_transform.cu#L714)

<a id="operand-1b1558353d0c5e1"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L29)

<a id="operand-7d005a1ff1adb01"></a> 按需对被解引用的底层值应用 unary 函子。实参 `stride_functor, CountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L30)

<a id="operand-d5c8f74353afc31"></a> 以索引迭代器选择底层元素。实参 `Iterator, TransformIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L31)

<a id="operand-91fc2d897d9367f"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L319)

<a id="operand-b30737e4acadd44"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest/assertions.h#L370)

<a id="operand-cfdb2222c30c70f"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L513)

<a id="operand-b291fcf401088ee"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L544)

<a id="operand-5677301576cb89c"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L559)

<a id="operand-4fd4867b91436b3"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L574)

<a id="operand-a36a9cfd948b7d6"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L589)

<a id="operand-8da4e12aa95e24c"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L604)

<a id="operand-25e2689d729c0ce"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L619)

<a id="operand-a51732466870be0"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L634)

<a id="operand-3c6781fd9bfef60"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L646)

<a id="operand-b45e2d076af5834"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L661)

<a id="operand-b62aefb35b593b0"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L676)

<a id="operand-ef4b6de193e1d69"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L691)

<a id="operand-c1a362abfc94698"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L706)

<a id="operand-0c0299651979a47"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L783)

<a id="operand-a3ef227125746b5"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L798)

<a id="operand-82305afe164b67e"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `::cuda::std::common_type_t<T0, T1>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/complex.h#L813)

<a id="operand-1ff2260bb7a2573"></a> 在断言启用情况下检查传入布尔条件。实参 `false, "Exception thrown in deallocate"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/temporary_allocator.h#L96)

<a id="operand-6635af8a8210109"></a> 按原输入范围次序搬到目标起点。实参 `select_system(thrust::detail::derived_cast(thrust::detail::strip_const(system1)), thrust::detail::derived_cast(thrust::detail::strip_const(system2))), first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/copy.inl#L73)

<a id="operand-9836183874213ee"></a> 复制从源起点开始的指定数量元素。实参 `select_system(thrust::detail::derived_cast(thrust::detail::strip_const(system1)), thrust::detail::derived_cast(thrust::detail::strip_const(system2))), first, n, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/copy.inl#L94)

<a id="operand-360aeecc35bf41d"></a> 按需对被解引用的底层值应用 unary 函子。实参 `head_flag_functor, thrust::counting_iterator<IndexType>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L56)

<a id="operand-e0ee8707be55770"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L56)

<a id="operand-95377c01fcfa53c"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L60)

<a id="operand-6dfe251427cca56"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/head_flags.h#L60)

<a id="operand-7da4ee9f3c20d5f"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L60)

<a id="operand-4285cc05f819c0e"></a> 按需对被解引用的底层值应用 unary 函子。实参 `tail_flag_functor, counting_iterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/range/tail_flags.h#L63)

<a id="operand-6b157e8ee8c565f"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `Start`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L217)

<a id="operand-8af713ba7c53c58"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `Start`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L222)

<a id="operand-5c21139e94ee3ae"></a> 以索引迭代器选择底层元素。实参 `Iter, Offset`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L228)

<a id="operand-009bdb7535527f1"></a> 以索引迭代器选择底层元素。实参 `Iter, Offset`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L233)

<a id="operand-fb770a1bc604af9"></a> 按需对被解引用的底层值应用 unary 函子。实参 `Fn, Iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L289)

<a id="operand-3662fe592084e26"></a> 按需对被解引用的底层值应用 unary 函子。实参 `Fn, Iter`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L292)

<a id="operand-b691e9808ba7fcb"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `Iterators...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L296)

<a id="operand-171a21481ea5fb6"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `Iterators...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/iterator_traits.h#L301)

<a id="operand-4556320a7d083fe"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/zip_iterator.h#L346)

<a id="operand-c60b83a6a84b91b"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/zip_iterator.h#L348)

<a id="operand-efa97303ceedc39"></a> 计算相邻输入的差。实参 `cvt_to_seq(derived_cast(policy)), first, last, result, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L178)

<a id="operand-3c6adea3f6b132c"></a> 按原输入范围次序搬到目标起点。实参 `cvt_to_seq(derived_cast(system)), first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/copy.h#L220)

<a id="operand-8471da10fc3a844"></a> 返回最小元素的迭代器。实参 `cvt_to_seq(derived_cast(policy)), first, last, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L375)

<a id="operand-6d8b7cb9f87e211"></a> 返回最大元素的迭代器。实参 `cvt_to_seq(derived_cast(policy)), first, last, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L394)

<a id="operand-66de21e8fdc9789"></a> 按谓词划分输入范围。实参 `cvt_to_seq(derived_cast(policy)), first, last, stencil, predicate`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L321)

<a id="operand-81846bd36f6bc8b"></a> 按谓词划分输入范围。实参 `cvt_to_seq(derived_cast(policy)), first, last, predicate`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L332)

<a id="operand-3c38fa953e54670"></a> 将范围内元素按逆序排列。实参 `policy, ret, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/partition.h#L363)

<a id="operand-53cdbecf9387e7f"></a> 只将满足谓词的元素转入输出范围。实参 `policy, first, last, stencil, first, ::cuda::std::not_fn(predicate)`。 模板 `cub::SelectImpl::SelectPotentiallyInPlace`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L29)

<a id="operand-aa47bba03a8680e"></a> 只将满足谓词的元素转入输出范围。实参 `policy, first, last, static_cast<cub::NullType*>(nullptr), first, ::cuda::std::not_fn(predicate)`。 模板 `cub::SelectImpl::SelectPotentiallyInPlace`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L39)

<a id="operand-51fb779c4797b2d"></a> 输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `cvt_to_seq(derived_cast(policy)), first, first + num_items, result, init, scan_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L280)

<a id="operand-2a7fd57ab5aa83a"></a> 按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `policy, first, last, ::cuda::std::less<item_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L423)

<a id="operand-11220181965c3fe"></a> 先映射各输入，再用指定初值与二元运算归约。实参 `cvt_to_seq(derived_cast(policy)), first, first + num_items, transform_op, init, reduce_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/transform_reduce.h#L110)

<a id="operand-7b1a5bd520a46fb"></a> 按原输入范围次序搬到目标起点。实参 `exec, first2, last2, thrust::copy(exec, first1, last1, result)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/merge.h#L61)

<a id="operand-07c1f9f2adc328c"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/library_internal.h#L164)

<a id="operand-96772fa0e7295da"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/library_internal.h#L168)

<a id="operand-c27d8e9e069e836"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/library_internal.h#L172)

<a id="operand-9c6d3f949bc2f05"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `cutlass::half_t`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/library_internal.h#L164)

<a id="operand-8a7bf23c72b6791"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/library_internal.h#L168)

<a id="operand-77a1d034791a1c4"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/library_internal.h#L172)

<a id="operand-1ebad79e2b1b095"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L67)

<a id="operand-750030606dd1e3e"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L68)

<a id="operand-bfca1a4589fdcf5"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L104)

<a id="operand-95970367bfa3182"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L105)

<a id="operand-35e6f0cf1f7fe52"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L145)

<a id="operand-3cea382233d8e4b"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L146)

<a id="operand-15af31e874c5f30"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L185)

<a id="operand-d0b59ee55856bac"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L186)

<a id="operand-c215e9a4db4684d"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L225)

<a id="operand-54952645d596d3f"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L226)

<a id="operand-8c94fa06dc86cc1"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L525)

<a id="operand-ff536fd47dc1916"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L67)

<a id="operand-35b42885712f9e8"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L68)

<a id="operand-bf279e43006b5da"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L107)

<a id="operand-e26dd6483012250"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L108)

<a id="operand-f916c1e9b9ae2fd"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L332)

<a id="operand-893adde38975498"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L67)

<a id="operand-ad85de46abe6785"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L68)

<a id="operand-a080bd53e96aeba"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L104)

<a id="operand-9fd410b380f4579"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L105)

<a id="operand-04ff18883e222ac"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L145)

<a id="operand-6d7e6e2a9bfbe2d"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L146)

<a id="operand-ebbd892f8c6b8aa"></a> 将存储表示、布局与可访问边界组合成张量视图。实参 `Element, Layout`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/reference/host/tensor_compare.h#L185)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
