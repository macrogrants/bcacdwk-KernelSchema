# PORTABLE · 算法实参和分发对象（22）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-840705a6ef6f43f"></a> `TestMerge`。返回最大元素的迭代器。实参 `sizes, sizes + num_sizes`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L72)

<a id="operand-3d2dca8a8179afe"></a> `TestMerge`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L77)

<a id="operand-4e2505606edb03d"></a> `TestMerge`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L78)

<a id="operand-1ea4132109e6b9f"></a> `TestMerge`。合并两段已排序范围。实参 `h_a.begin(), h_a.end(), h_b.begin(), h_b.begin() + size, h_result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L90)

<a id="operand-d8465f4c970964a"></a> `TestMerge`。合并两段已排序范围。实参 `d_a.begin(), d_a.end(), d_b.begin(), d_b.begin() + size, d_result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L91)

<a id="operand-bb41faef8b78794"></a> `TestMergeByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L145)

<a id="operand-13a89af5106bbe3"></a> `TestMergeByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L146)

<a id="operand-a37ec6671a54dad"></a> `TestMergeByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end(), C{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L152)

<a id="operand-fd7f39bb9a41eea"></a> `TestMergeByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end(), C{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L153)

<a id="operand-35d442a125bacba"></a> `TestMergeByKeyFromCuDFDremel`。用给定值填充整个目标范围。实参 `reference_rep_level.begin(), reference_rep_level.begin() + empties_size, level`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L313)

<a id="operand-8a9ec02dfeff087"></a> `TestMergeByKeyFromCuDFDremel`。用给定值填充整个目标范围。实参 `reference_def_level.begin(), reference_def_level.begin() + empties_size, 13 + 10`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L316)

<a id="operand-bb001cc4b58c49a"></a> `TestMergeByKeyToDiscardIterator`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L212)

<a id="operand-7f6d716aea3a30e"></a> `TestMergeByKeyToDiscardIterator`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_by_key.cu#L213)

<a id="operand-64109792ac5087e"></a> `TestMergeDescending`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L129)

<a id="operand-5b283197ffb3977"></a> `TestMergeDescending`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L130)

<a id="operand-3af7e7ee0828e83"></a> `TestMergeDescending`。合并两段已排序范围。实参 `h_a.begin(), h_a.end(), h_b.begin(), h_b.end(), h_result.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L139)

<a id="operand-4b5bd4ea39512f6"></a> `TestMergeDescending`。合并两段已排序范围。实参 `d_a.begin(), d_a.end(), d_b.begin(), d_b.end(), d_result.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L141)

<a id="operand-cacec519069a6fd"></a> `TestMergeDispatchExplicit`。合并两段已排序范围。实参 `sys, vec.begin(), vec.begin(), vec.begin(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L38)

<a id="operand-03209f27eacac81"></a> `TestMergeDispatchImplicit`。合并两段已排序范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L55)

<a id="operand-1e9b596580c7238"></a> `TestMergeKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L44)

<a id="operand-42c598351dfe9a4"></a> `TestMergeKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L45)

<a id="operand-07bbcc1f257ebf0"></a> `TestMergeKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end(), C{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L51)

<a id="operand-3124cf485a9d34d"></a> `TestMergeKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end(), C{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge_key_value.cu#L52)

<a id="operand-f428f839917b7a7"></a> `TestMergeSimple`。合并两段已排序范围。实参 `a.begin(), a.end(), b.begin(), b.end(), result.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L18)

<a id="operand-313c536f786bdf6"></a> `TestMergeSortAscendingKeyValue`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge_sort.cu#L186)

<a id="operand-203e3c65ced501f"></a> `TestMergeSortDescendingKey`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge_sort.cu#L164)

<a id="operand-5ef6b7189896971"></a> `TestMergeSortDescendingKeyValue`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge_sort.cu#L210)

<a id="operand-db51dad3be7861b"></a> `TestMergeSortKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/merge_sort.cu#L240)

<a id="operand-173f178941c07c5"></a> `TestMergeToDiscardIterator`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L107)

<a id="operand-a72bf4de1f28922"></a> `TestMergeToDiscardIterator`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L108)

<a id="operand-3725fe80db270cb"></a> `TestMergeToDiscardIterator`。合并两段已排序范围。实参 `h_a.begin(), h_a.end(), h_b.begin(), h_b.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L113)

<a id="operand-786a2294667cca2"></a> `TestMergeToDiscardIterator`。合并两段已排序范围。实参 `d_a.begin(), d_a.end(), d_b.begin(), d_b.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/merge.cu#L114)

<a id="operand-66d9841df4c3837"></a> `TestMinElement`。返回最小元素的迭代器。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L44)

<a id="operand-0f27617576105b1"></a> `TestMinElement`。返回最小元素的迭代器。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L45)

<a id="operand-8619d0cc53bca0c"></a> `TestMinElement`。返回最小元素的迭代器。实参 `h_data.begin(), h_data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L50)

<a id="operand-0ecfb9d0da3ef6f"></a> `TestMinElement`。返回最小元素的迭代器。实参 `d_data.begin(), d_data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L52)

<a id="operand-57fc030fb8a88fe"></a> `TestMinElementDispatchExplicit`。返回最小元素的迭代器。实参 `sys, vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L70)

<a id="operand-a6faf792b410624"></a> `TestMinElementDispatchImplicit`。返回最小元素的迭代器。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L87)

<a id="operand-ad451f6533ddda6"></a> `TestMinElementSimple`。返回最小元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L13)

<a id="operand-2a0db7ce86a0bce"></a> `TestMinElementSimple`。返回最小元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L14)

<a id="operand-c966ae849681c8c"></a> `TestMinElementSimple`。返回最小元素的迭代器。实参 `data.begin(), data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L16)

<a id="operand-f9ba5840bd78977"></a> `TestMinElementSimple`。返回最小元素的迭代器。实参 `data.begin(), data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L17)

<a id="operand-f5b59fbcbea2a9b"></a> `TestMinElementWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L95)

<a id="operand-70923b35f19b202"></a> `TestMinElementWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L96)

<a id="operand-1409b0d2a18fb4b"></a> `TestMinElementWithBigIndexesHelper`。返回最小元素的迭代器。实参 `thrust::device, begin, end, ::cuda::std::greater<long long>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L99)

<a id="operand-e2f8cb5bce31f8b"></a> `TestMinElementWithTransform`。返回最小元素的迭代器。实参 `thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L28)

<a id="operand-c22ebd32a1ce414"></a> `TestMinElementWithTransform`。返回最小元素的迭代器。实参 `thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>()), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/min_element.cu#L31)

<a id="operand-d239a57e6fa29ae"></a> `TestMinMaxElementWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/minmax_element.cu#L103)

<a id="operand-3613212623b66cf"></a> `TestMinimumFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input1.begin(), input1.end(), input2.begin(), output.begin(), ::cuda::minimum<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L259)

<a id="operand-992f1cdf1635986"></a> `TestNot1`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input.begin(), input.end(), output.begin(), ::cuda::std::not_fn(::cuda::std::identity{})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L273)

<a id="operand-6266a7aa03f473c"></a> `TestNot2`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input1.begin(), input1.end(), input2.begin(), output.begin(), ::cuda::std::not_fn(::cuda::std::equal_to<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L290)

<a id="operand-c33fc3613a7d029"></a> `TestNvccIndependenceExclusiveScan`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L56)

<a id="operand-08fcd2d56b53a3d"></a> `TestNvccIndependenceExclusiveScan`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L57)

<a id="operand-d29b41c6900642f"></a> `TestNvccIndependenceReduce`。以当前初始值和运算归约输入范围。实参 `h_data.begin(), h_data.end(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L38)

<a id="operand-2cebc2f2a6ca47a"></a> `TestNvccIndependenceReduce`。以当前初始值和运算归约输入范围。实参 `d_data.begin(), d_data.end(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L39)

<a id="operand-febbbbe72013228"></a> `TestNvccIndependenceSort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L70)

<a id="operand-dff3fc8a5777076"></a> `TestNvccIndependenceSort`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L71)

<a id="operand-3c4f3eea07185e0"></a> `TestNvccIndependenceTransform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `h_input.begin(), h_input.end(), h_output.begin(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L21)

<a id="operand-c178d063115ffeb"></a> `TestNvccIndependenceTransform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `d_input.begin(), d_input.end(), d_output.begin(), ::cuda::std::negate<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/omp/nvcc_independence.cpp#L22)

<a id="operand-70a17ee5e3d7740"></a> `TestOnStream`。以当前初始值和运算归约输入范围。实参 `streampolicy, v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/stream_wrapper.cu#L60)

<a id="operand-3ec412ea2ef204d"></a> `TestPartitionDispatchExplicit`。按谓词划分输入范围。实参 `sys, vec.begin(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L939)

<a id="operand-5a7187683dbf4ba"></a> `TestPartitionDispatchImplicit`。按谓词划分输入范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L974)

<a id="operand-8f82b8aeeb47c53"></a> `TestPartitionPointWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L98)

<a id="operand-5107388ba5e0075"></a> `TestPartitionPointWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition_point.cu#L99)

<a id="operand-75f453422930492"></a> `TestPartitionSimple`。按谓词划分输入范围。实参 `data.begin(), data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L44)

<a id="operand-6321510a446b634"></a> `TestPartitionStencilDispatchExplicit`。按谓词划分输入范围。实参 `sys, vec.begin(), vec.begin(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L957)

<a id="operand-7a24ddd11b9309c"></a> `TestPartitionStencilDispatchImplicit`。按谓词划分输入范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L991)

<a id="operand-d22422ad5436966"></a> `TestPartitionStencilSimple`。按谓词划分输入范围。实参 `data.begin(), data.end(), stencil.begin(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L63)

<a id="operand-fcfef7a0382bb55"></a> `TestPartitionStencilZipIterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L867)

<a id="operand-660745e8e8abc53"></a> `TestPartitionStencilZipIterator`。按谓词划分输入范围。实参 `data.begin(), data.end(), stencil_begin, is_ordered()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L871)

<a id="operand-f825a20fac050ef"></a> `TestPartitionZipIterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L841)

<a id="operand-b583a25f3ee08b8"></a> `TestPartitionZipIterator`。按谓词划分输入范围。实参 `begin, end, is_ordered()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L846)

<a id="operand-3e4c4f944a1ec32"></a> `TestProject1stFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `lhs.begin(), lhs.end(), rhs.begin(), output.begin(), thrust::project1st<T, T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L210)

<a id="operand-1acea3814fb9894"></a> `TestProject2ndFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `lhs.begin(), lhs.end(), rhs.begin(), output.begin(), thrust::project2nd<T, T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L226)

<a id="operand-c53fe792b8042f8"></a> `TestReduceCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L167)

<a id="operand-7741f4d12d2450a"></a> `TestReduceCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L168)

<a id="operand-1918af67a282d36"></a> `TestReduceCountingIterator`。以当前初始值和运算归约输入范围。实参 `h_first, h_first + n, init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L172)

<a id="operand-7b9c4107df8de61"></a> `TestReduceCountingIterator`。以当前初始值和运算归约输入范围。实参 `d_first, d_first + n, init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L173)

<a id="operand-86916984a9764e1"></a> `TestReduceDispatchExplicit`。以当前初始值和运算归约输入范围。实参 `sys, vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L46)

<a id="operand-86c97b90b22122e"></a> `TestReduceDispatchImplicit`。以当前初始值和运算归约输入范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L62)

<a id="operand-27cce3ba0194c46"></a> `TestReduceIntoCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L192)

<a id="operand-ef3833cbdfbc8d4"></a> `TestReduceIntoCountingIterator`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `T, thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_into.cu#L193)

<a id="operand-f88c2700d90a54e"></a> `TestReduceMixedTypes`。以当前初始值和运算归约输入范围。实参 `float_input.begin(), float_input.end(), (int) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L95)

<a id="operand-ab70cf86c0abc97"></a> `TestReduceMixedTypes`。以当前初始值和运算归约输入范围。实参 `int_input.begin(), int_input.end(), (float) 0.5`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L98)

<a id="operand-b0976c828c4047e"></a> `TestReduceSimple`。以当前初始值和运算归约输入范围。实参 `v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L27)

<a id="operand-6ba6b2b3e71bd22"></a> `TestReduceSimple`。以当前初始值和运算归约输入范围。实参 `v.begin(), v.end(), (T) 10`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L30)

<a id="operand-e5c1c184cc6b588"></a> `TestReduceWithBigIndexesHelper`。以当前初始值和运算归约输入范围。实参 `thrust::device, begin, end`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L186)

<a id="operand-569e0acb9d0f42e"></a> `TestReduceWithIndirection`。以当前初始值和运算归约输入范围。实参 `data.begin(), data.end(), T(0), plus_mod3<T>(thrust::raw_pointer_cast(&table[0]))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce.cu#L154)

<a id="operand-0ba333d04a30770"></a> `TestRemoveCopyIfStencilToDiscardIterator`。统计满足谓词的输入数。实参 `h_stencil.begin(), h_stencil.end(), ::cuda::std::not_fn(is_true<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L575)

<a id="operand-dc990cd6d44d714"></a> `TestRemoveCopyIfToDiscardIterator`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), ::cuda::std::not_fn(is_true<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L523)

<a id="operand-7555dd2a16a5144"></a> `TestRemoveCopyToDiscardIterator`。计算与给定值相等的元素数。实参 `h_data.begin(), h_data.end(), T(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L440)

<a id="operand-edf8efe88b157f0"></a> `TestRemoveCopyToDiscardIteratorZipped`。计算与给定值相等的元素数。实参 `h_data.begin(), h_data.end(), T(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L465)

<a id="operand-cc48a2686cadf97"></a> `TestRemoveCopyToDiscardIteratorZipped`。按同一逻辑下标组成多个底层元素的引用元组。实参 `Tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L471)

<a id="operand-236b6dc0aa636bd"></a> `TestRemoveCopyToDiscardIteratorZipped`。按同一逻辑下标组成多个底层元素的引用元组。实参 `Tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L472)

<a id="operand-716ba2120ea2cbf"></a> `TestRemoveIf`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `h_data.begin(), h_data.end(), is_true<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L380)

<a id="operand-00670cd7db7f0f1"></a> `TestRemoveIf`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `d_data.begin(), d_data.end(), is_true<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L381)

<a id="operand-d52df08a29a753a"></a> `TestRemoveIfDispatchExplicit`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L166)

<a id="operand-601afa6fb1fa4a5"></a> `TestRemoveIfDispatchImplicit`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L183)

<a id="operand-f99797dc3e9f70b"></a> `TestRemoveIfSimple`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `data.begin(), data.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L144)

<a id="operand-d3ae99686cd5f36"></a> `TestRemoveIfStencil`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `h_data.begin(), h_data.end(), h_stencil.begin(), is_true<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L401)

<a id="operand-e774bd6408571b6"></a> `TestRemoveIfStencil`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `d_data.begin(), d_data.end(), d_stencil.begin(), is_true<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L402)

<a id="operand-570ad0c85fe584b"></a> `TestRemoveIfStencilDispatchExplicit`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `sys, vec.begin(), vec.begin(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L217)

<a id="operand-1556598907eeaf9"></a> `TestRemoveIfStencilDispatchImplicit`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L234)

<a id="operand-d70dfadaea5f7e6"></a> `TestRemoveIfStencilSimple`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `data.begin(), data.end(), stencil.begin(), ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/remove.cu#L195)

<a id="operand-a1a4b4165a6e287"></a> `TestReverseDispatchExplicit`。将范围内元素按逆序排列。实参 `sys, vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L33)

<a id="operand-21f93c3a7ec94a0"></a> `TestReverseDispatchImplicit`。将范围内元素按逆序排列。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L49)

<a id="operand-c32c89f53cf0f49"></a> `TestReverseSimple`。将范围内元素按逆序排列。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reverse.cu#L14)

<a id="operand-f1b957c0b09f30c"></a> `TestScalarLowerBoundDescendingSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), T{0}, ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L19)

<a id="operand-b34ae4dcfa7740c"></a> `TestScalarLowerBoundDescendingSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), T{1}, ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L20)

<a id="operand-eb0a53debec16ef"></a> `TestScalarLowerBoundDescendingSimple`。定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), T{2}, ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/binary_search_descending.cu#L21)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
