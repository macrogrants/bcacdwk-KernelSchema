# PORTABLE · 算法实参和分发对象（25）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-adc1a3812c528f1"></a> `TestStableSortPermutationIterator`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `S.begin(), S.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L84)

<a id="operand-f3a5e2118366674"></a> `TestStableSortSimple`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `unsorted_keys.begin(), unsorted_keys.end(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L69)

<a id="operand-85074c1a9005543"></a> `TestStableSortWithIndirection`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `data.begin(), data.end(), comp_mod3<T>(thrust::raw_pointer_cast(&table[0]))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L132)

<a id="operand-3849b14256a3d9c"></a> `TestTabulateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L88)

<a id="operand-bbd23da0736ebf3"></a> `TestTabulateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::device_system_tag`。 模板 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L88)

<a id="operand-66b230414e9ad8c"></a> `TestTabulateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `n`。 模板 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L89)

<a id="operand-3d75788edb2c786"></a> `TestTabulateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/tabulate.cu#L89)

<a id="operand-76fde262d9e0dae"></a> `TestTransformReduce`。先映射各输入，再用指定初值与二元运算归约。实参 `h_data.begin(), h_data.end(), ::cuda::std::negate<T>(), init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L67)

<a id="operand-a822c7385734805"></a> `TestTransformReduce`。先映射各输入，再用指定初值与二元运算归约。实参 `d_data.begin(), d_data.end(), ::cuda::std::negate<T>(), init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L69)

<a id="operand-8d1930c4cf56c59"></a> `TestTransformReduceCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, space`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L98)

<a id="operand-39145f9da1606e1"></a> `TestTransformReduceCountingIterator`。先映射各输入，再用指定初值与二元运算归约。实参 `first, first + 3, ::cuda::std::negate<short>(), 0, ::cuda::std::plus<short>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L100)

<a id="operand-ccd28b34711228d"></a> `TestTransformReduceDispatchExplicit`。先映射各输入，再用指定初值与二元运算归约。实参 `sys, vec.begin(), vec.begin(), 0, 0, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L21)

<a id="operand-1eecf7bdc05e327"></a> `TestTransformReduceDispatchImplicit`。先映射各输入，再用指定初值与二元运算归约。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0, 0, 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L38)

<a id="operand-94aa163ef9f5c72"></a> `TestTransformReduceFromConst`。先映射各输入，再用指定初值与二元运算归约。实参 `h_data.cbegin(), h_data.cend(), ::cuda::std::negate<T>(), init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L84)

<a id="operand-2a16d909b1d926c"></a> `TestTransformReduceFromConst`。先映射各输入，再用指定初值与二元运算归约。实参 `d_data.cbegin(), d_data.cend(), ::cuda::std::negate<T>(), init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L86)

<a id="operand-5f953313f290c12"></a> `TestTransformReduceSimple`。先映射各输入，再用指定初值与二元运算归约。实参 `data.begin(), data.end(), ::cuda::std::negate<T>(), init, ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_reduce.cu#L52)

<a id="operand-183fd79f2a10914"></a> `TestTransformScanCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, space`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/transform_scan.cu#L309)

<a id="operand-97890cf5f812ab3"></a> `TestTransformWithLambda`。检查是否至少有一项满足谓词。实参 `A.begin(), A.end(), l`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_iterator.cu#L13)

<a id="operand-46e6fb9a5ab14ee"></a> `TestTransformWithLambda`。检查是否至少有一项满足谓词。实参 `B.begin(), B.end(), l`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/transform_iterator.cu#L16)

<a id="operand-8c28dc61aa0eb9a"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<char>(), "char"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L39)

<a id="operand-2ddde414bf5e21a"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<signed char>(), "signed char"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L40)

<a id="operand-914fda8ff4d03f4"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<unsigned char>(), "unsigned char"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L41)

<a id="operand-0df27b2049b7f0f"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<int>(), "int"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L42)

<a id="operand-e2fe29c97258957"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<float>(), "float"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L43)

<a id="operand-c3dc11c20859871"></a> `TestTypeName`。用测试框架比较两个值相等。实参 `unittest::type_name<double>(), "double"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unittest_tester.cu#L44)

<a id="operand-473c95edb19fe8b"></a> `TestUnaryFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input.begin(), input.end(), output.begin(), Operator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L34)

<a id="operand-e21b9a65ad2dc70"></a> `TestUnaryFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `std_input.begin(), std_input.end(), std_output.begin(), ReferenceOperator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L35)

<a id="operand-a6ea488b9a49f49"></a> `TestUniqueDispatchExplicit`。将相邻相等的元素压缩成一项。实参 `sys, vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L22)

<a id="operand-18413902d754394"></a> `TestUniqueDispatchImplicit`。将相邻相等的元素压缩成一项。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L39)

<a id="operand-90f3a01e91e69cc"></a> `TestUniqueSimple`。将相邻相等的元素压缩成一项。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L135)

<a id="operand-39e0f0eb5f5ea8c"></a> `TestUniqueSimple`。将相邻相等的元素压缩成一项。实参 `data.begin(), new_last, is_equal_div_10_unique<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/unique.cu#L142)

<a id="operand-0ca37fd9fa2b5ee"></a> `TestVectorBinarySearchDescendingSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L78)

<a id="operand-ab3e8119fa84a37"></a> `TestVectorBinarySearchSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L192)

<a id="operand-611d52690c314e6"></a> `TestVectorLowerBoundDescendingSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L31)

<a id="operand-68a0cd399c09ed5"></a> `TestVectorLowerBoundDescendingSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), input.begin(), input.end(), integral_output.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L38)

<a id="operand-8635d2af089f6bf"></a> `TestVectorLowerBoundDispatchExplicit`。定位首个不小于目标值的元素。实参 `sys, vec.begin(), vec.end(), vec.begin(), vec.end(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L78)

<a id="operand-5e206eae1b8d091"></a> `TestVectorLowerBoundDispatchImplicit`。定位首个不小于目标值的元素。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L95)

<a id="operand-d7624ad14444433"></a> `TestVectorLowerBoundSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L30)

<a id="operand-b65fcb3dcd11321"></a> `TestVectorLowerBoundSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), input.begin(), input.end(), integral_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L37)

<a id="operand-5569e6ee9830b7f"></a> `TestVectorLowerBoundSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), input.begin(), input.end(), integral_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L40)

<a id="operand-ef52646abca7b84"></a> `TestVectorUpperBoundDescendingSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L54)

<a id="operand-1e8644d5239873c"></a> `TestVectorUpperBoundDescendingSimple`。定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), input.begin(), input.end(), integral_output.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector_descending.cu#L62)

<a id="operand-d1086549b4a23bc"></a> `TestVectorUpperBoundDispatchExplicit`。定位首个大于目标值的元素。实参 `sys, vec.begin(), vec.end(), vec.begin(), vec.end(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L158)

<a id="operand-4e79fd9e21b58ae"></a> `TestVectorUpperBoundDispatchImplicit`。定位首个大于目标值的元素。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L175)

<a id="operand-e9dda1a8d3c39e8"></a> `TestVectorUpperBoundSimple`。从 init 按步长填充序列。实参 `input.begin(), input.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L112)

<a id="operand-002ca8d6e71ba55"></a> `TestVectorUpperBoundSimple`。定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), input.begin(), input.end(), integral_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_vector.cu#L120)

<a id="operand-ee320995a8919ad"></a> `TestWrappedNamespace`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `in_1_begin, in_1_begin + n, in_2_begin, d_out.begin(), ::cuda::std::plus<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/namespace_wrapped.cu#L28)

<a id="operand-950d6a10572b763"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/descriptions.h#L123)

<a id="operand-fd56ce2a0de1e1d"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/descriptions.h#L125)

<a id="operand-64cdfe66df97750"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/descriptions.h#L129)

<a id="operand-6d2c560fcdf157e"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/descriptions.h#L123)

<a id="operand-f466e68557eed6b"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/descriptions.h#L125)

<a id="operand-8663abda09ef01e"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/descriptions.h#L129)

<a id="operand-133f846790a6b5f"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/descriptions.h#L123)

<a id="operand-16b8426d7df5ac5"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/descriptions.h#L125)

<a id="operand-479cef959118050"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/descriptions.h#L129)

<a id="operand-57084f2739bfd95"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/descriptions.h#L123)

<a id="operand-2a7acc8441eb8d1"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/descriptions.h#L125)

<a id="operand-f4c216a2912a11e"></a> `TileDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/descriptions.h#L129)

<a id="operand-a002ff1746f1c35"></a> `TllmGenFmhaRunner`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mSM == kSM_100 &#124;&#124; mSM == kSM_103, "Unsupported architecture"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunner.cuh#L37)

<a id="operand-d88e61618c82165"></a> `TllmGenFmhaRunner`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mDtypeQ == DATA_TYPE_E4M3 &#124;&#124; mDtypeQ == DATA_TYPE_FP16 &#124;&#124; mDtypeQ == DATA_TYPE_BF16 &#124;&#124; mDtypeQ == DATA_TYPE_INT8, "Unsupported Q data type: " + std::string(toStr(mDtypeQ))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunner.cuh#L38)

<a id="operand-52f255907e03507"></a> `TllmGenFmhaRunner`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mDtypeV == DATA_TYPE_E4M3 &#124;&#124; mDtypeV == DATA_TYPE_E2M1 &#124;&#124; mDtypeV == DATA_TYPE_FP16 &#124;&#124; mDtypeV == DATA_TYPE_BF16, "Unsupported V data type: " + std::string(toStr(mDtypeV))`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/trtllm/fmha/fmhaRunner.cuh#L45)

<a id="operand-bb549e9b56330bd"></a> `TrackedValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::MOVED_FROM && "copying a moved-from object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L32)

<a id="operand-805ab54bc836011"></a> `TrackedValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::DESTROYED && "copying a destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L33)

<a id="operand-f4826c9ccbb87c7"></a> `TrackedValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::MOVED_FROM && "double moving from an object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L39)

<a id="operand-93b49014b2c8e94"></a> `TrackedValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::DESTROYED && "moving from a destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L40)

<a id="operand-936c67b69aee651"></a> `TrtllmGenBatchedGemmRunner::getValidConfigIndices`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!validConfigIndices.empty(), "No valid config found for the given problem shape"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L460)

<a id="operand-26e50aaf76252f7"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `numBatches > 0, "Batched GEMM requires numBatches > 0"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L221)

<a id="operand-728c3e78911d20c"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `totalNumPaddedTokens, "Batched GEMM with dynamic batching requires totalNumPaddedTokens"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L223)

<a id="operand-b532c63d13016e9"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ctaIdxXyToBatchIdx, "Batched GEMM with dynamic batching requires ctaIdxXyToBatchIdx"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L225)

<a id="operand-bdd487726dd6b94"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `ctaIdxXyToMnLimit, "Batched GEMM with dynamic batching requires ctaIdxXyToMnLimit"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L227)

<a id="operand-dcd2279279838d1"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `numNonExitingCtas, "Batched GEMM with dynamic batching requires numNonExitingCtas"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L229)

<a id="operand-6df7f4600778c04"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `maxNumCtasInBatchDim > 0, "Batched GEMM with dynamic batching requires maxNumCtasInBatchDim > 0"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L234)

<a id="operand-524faa0e1f1ef54"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `routeMap, "Batched GEMM with routeAct requires routeMap"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L239)

<a id="operand-c059d04d8297c4b"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `numTokens > 0, "Batched GEMM with routeAct requires numTokens > 0"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L240)

<a id="operand-bc7801704262ca2"></a> `TrtllmGenBatchedGemmRunner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `err == 0, "Error occurred when running GEMM!" " (numBatches: ", numBatches, ", GemmMNK: ", m, " ", n, " ", k, ", Kernel: ", config.mFunctionName, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_batched_gemm_runner.cu#L305)

<a id="operand-9a1c0d088515c5c"></a> `TrtllmLowLatencyGemmRunner`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `mPassingConfigIndices.size() > 0, "No valid low latency TRTLLM-GEN GEMM kernel was found for the given data types."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_low_latency_gemm_runner.cu#L153)

<a id="operand-a4b88fa1b2e7ac1"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), Validator(Distribution())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L684)

<a id="operand-8485d462719440f"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), Validator(Distribution())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L690)

<a id="operand-67fd8c555399b33"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), Validator(Distribution(Engine::min, Engine::max))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L701)

<a id="operand-93fef7a81550aee"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), Validator(Distribution(Engine::min, Engine::max))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L706)

<a id="operand-0693e61619d9678"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), Validator(Distribution(engine_range / 3, (2 * engine_range) / 3))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L714)

<a id="operand-ba01f0cbb3e1096"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), Validator(Distribution(engine_range / 3, (2 * engine_range) / 3))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L719)

<a id="operand-254a5b0fcae2436"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), Validator(Distribution(1, 6))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L727)

<a id="operand-0b0e13dab69e485"></a> `ValidateDistributionCharacteristic`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), Validator(Distribution(1, 6))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L732)

<a id="operand-286a8ad0f7be926"></a> `_CCCL_FORCEINLINE static ::cuda::std::ptrdiff_t Invoke`。定位首个不小于目标值的元素。实参 `first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/binary_search_helpers.cuh#L55)

<a id="operand-890659f2b9b5788"></a> `_CCCL_FORCEINLINE static ::cuda::std::ptrdiff_t Invoke`。定位首个大于目标值的元素。实参 `first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/binary_search_helpers.cuh#L65)

<a id="operand-72591907d06b125"></a> `_CCCL_HOST_DEVICE adjacent_difference`。计算相邻输入的差。实参 `policy, first, last, result, ::cuda::std::minus<input_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/adjacent_difference.h#L187)

<a id="operand-d05758945cf9e51"></a> `_CCCL_HOST_DEVICE count`。统计满足谓词的输入数。实参 `policy, first, last, thrust::detail::equal_to_value<Value>{value}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/count.h#L48)

<a id="operand-0a8539988395b8e"></a> `_CCCL_HOST_DEVICE equal`。按元素比较给定的两个范围。实参 `policy, first1, last1, first2, ::cuda::std::equal_to<InputType1>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/equal.h#L35)

<a id="operand-2c504388232adc8"></a> `_CCCL_HOST_DEVICE fill`。从目标起点填充指定数量。实参 `policy, first, ::cuda::std::distance(first, last), value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/fill.h#L66)

<a id="operand-11af715ca802a64"></a> `_CCCL_HOST_DEVICE gather`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, thrust::make_permutation_iterator(items, map_first), thrust::make_permutation_iterator(items, map_last), result, ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/gather.h#L29)

<a id="operand-23c1dca0aaa312c"></a> `_CCCL_HOST_DEVICE inner_product`。按所选算术组成内积。实参 `policy, first1, last1, first2, init, ::cuda::std::plus<T>(), ::cuda::std::multiplies<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/inner_product.h#L48)

<a id="operand-635e368f9161cb9"></a> `_CCCL_HOST_DEVICE max_element`。返回最大元素的迭代器。实参 `policy, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L402)

<a id="operand-d9e0e82a8cb1738"></a> `_CCCL_HOST_DEVICE min_element`。返回最小元素的迭代器。实参 `policy, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/extrema.h#L383)

<a id="operand-35ab652d9043520"></a> `_CCCL_HOST_DEVICE remove`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `policy, first, last, _1 == value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L49)

<a id="operand-9af4fbe2b0738ab"></a> `_CCCL_HOST_DEVICE remove_copy_if`。只将满足谓词的元素转入输出范围。实参 `policy, first, last, stencil, result, ::cuda::std::not_fn(predicate)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L63)

<a id="operand-54318963d806260"></a> `_CCCL_HOST_DEVICE remove_copy_if`。只将满足谓词的元素转入输出范围。实参 `policy, first, last, result, ::cuda::std::not_fn(predicate)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/remove.h#L70)

<a id="operand-b3bb7bb78e652e7"></a> `_CCCL_HOST_DEVICE replace_copy_if`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, first, last, result, new_value_if_t{predicate, new_value}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L67)

<a id="operand-b75f4771f09c345"></a> `_CCCL_HOST_DEVICE replace_copy_if`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, first, last, stencil, result, new_value_if_t{predicate, new_value}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/replace.h#L82)

<a id="operand-f7c4d715e51e441"></a> `_CCCL_HOST_DEVICE reverse_copy`。按原输入范围次序搬到目标起点。实参 `policy, ::cuda::std::reverse_iterator{last}, ::cuda::std::reverse_iterator{first}, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/reverse.h#L43)

<a id="operand-fb02eb8e80a17d9"></a> `_CCCL_HOST_DEVICE scatter`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `policy, first, last, thrust::make_permutation_iterator(result, map), ::cuda::proclaim_copyable_arguments(::cuda::std::identity{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scatter.h#L30)

<a id="operand-8c4b02a7bd033df"></a> `_CCCL_HOST_DEVICE sort_by_key`。按 key 重排并同步移动配对 value。实参 `policy, keys_first, keys_last, values, ::cuda::std::less<key_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L438)

<a id="operand-4d0286b901b19b4"></a> `_CCCL_HOST_DEVICE stable_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `policy, first, last, ::cuda::std::less<item_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L430)

<a id="operand-b449d1569d71014"></a> `_CCCL_HOST_DEVICE stable_sort_by_key`。保持等价 key 原序并同步重排 value。实参 `policy, keys_first, keys_last, values, ::cuda::std::less<key_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/sort.h#L446)

<a id="operand-fd24621763d2a1e"></a> `_CCCL_HOST_DEVICE tabulate`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `size_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/tabulate.h#L35)

<a id="operand-5355bd63ad37ccc"></a> `_CCCL_HOST_DEVICE uninitialized_copy_n`。复制从源起点开始的指定数量元素。实参 `policy, first, count, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/uninitialized_copy.h#L72)

<a id="operand-f0605081ff80075"></a> `_CCCL_HOST_DEVICE uninitialized_fill_n`。从目标起点填充指定数量。实参 `policy, first, count, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/uninitialized_fill.h#L62)

<a id="operand-bd690c03598db4e"></a> `_CCCL_HOST_DEVICE unique`。将相邻相等的元素压缩成一项。实参 `policy, first, last, ::cuda::std::equal_to<input_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/unique.h#L230)

<a id="operand-c7c20fe58c63831"></a> `_Finalizer`。在断言启用情况下检查传入布尔条件。实参 `::cuda::in_range(__precision_, 4, 18), "Precision must be between 4 and 18"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__cuco/__hyperloglog/finalizer.cuh#L59)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
