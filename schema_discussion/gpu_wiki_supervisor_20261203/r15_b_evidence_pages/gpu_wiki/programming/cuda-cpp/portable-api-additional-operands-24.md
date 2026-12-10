# PORTABLE · 算法实参和分发对象（24）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-c49724c7173d528"></a> `TestSetDifference`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L79)

<a id="operand-8acb2be838c782d"></a> `TestSetDifference`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L80)

<a id="operand-d834ed8aac91f00"></a> `TestSetDifferenceByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L132)

<a id="operand-dca739a6a726dbc"></a> `TestSetDifferenceByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L133)

<a id="operand-ca2af746023a831"></a> `TestSetDifferenceByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key_descending.cu#L45)

<a id="operand-693e28c9c64679b"></a> `TestSetDifferenceByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key_descending.cu#L46)

<a id="operand-fefbe8e910bb708"></a> `TestSetDifferenceByKeyEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L187)

<a id="operand-5b5b01d30214ee8"></a> `TestSetDifferenceByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L251)

<a id="operand-9eb1320aa759cbe"></a> `TestSetDifferenceByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_by_key.cu#L252)

<a id="operand-a57588b04136b78"></a> `TestSetDifferenceDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L33)

<a id="operand-15c6066f092e5d8"></a> `TestSetDifferenceDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_descending.cu#L34)

<a id="operand-501ee77c61b9a2d"></a> `TestSetDifferenceEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L111)

<a id="operand-98be27f2ced8994"></a> `TestSetDifferenceKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_key_value.cu#L25)

<a id="operand-76e2e336b262b1f"></a> `TestSetDifferenceKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference_key_value.cu#L26)

<a id="operand-4f88adc414cef1e"></a> `TestSetDifferenceMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L150)

<a id="operand-cc1899b442624ee"></a> `TestSetDifferenceMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L151)

<a id="operand-e54450f4f6160d5"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L178)

<a id="operand-5caef949bff9322"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L179)

<a id="operand-2738d505e305a0b"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_difference.cu#L180)

<a id="operand-81da834a4f0af90"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L212)

<a id="operand-8f47ef9ad19dbb4"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L213)

<a id="operand-38fb6971fa5284b"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L214)

<a id="operand-9ff41d1f41cbc26"></a> `TestSetDifferenceWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L215)

<a id="operand-674449c7e3da73d"></a> `TestSetIntersection`。返回最大元素的迭代器。实参 `sizes, sizes + num_sizes`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L76)

<a id="operand-6b5e6681bc30e99"></a> `TestSetIntersection`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L81)

<a id="operand-cdb5baee915f7e4"></a> `TestSetIntersection`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L82)

<a id="operand-e8188ee27c61eda"></a> `TestSetIntersectionByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L114)

<a id="operand-d74eb344e6a59ad"></a> `TestSetIntersectionByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L115)

<a id="operand-54b3575b5206a94"></a> `TestSetIntersectionByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key_descending.cu#L43)

<a id="operand-c57233343b8975f"></a> `TestSetIntersectionByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key_descending.cu#L44)

<a id="operand-9fc29d2aa6a4ff7"></a> `TestSetIntersectionByKeyEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L166)

<a id="operand-c0c86b957356f9d"></a> `TestSetIntersectionByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L226)

<a id="operand-88f5003c72b5d77"></a> `TestSetIntersectionByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_by_key.cu#L227)

<a id="operand-f3928721663a15e"></a> `TestSetIntersectionDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_descending.cu#L33)

<a id="operand-f952683ba7ebccc"></a> `TestSetIntersectionDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_descending.cu#L34)

<a id="operand-5d4918b9d37ba94"></a> `TestSetIntersectionEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L145)

<a id="operand-501e8c1355c163f"></a> `TestSetIntersectionKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_key_value.cu#L25)

<a id="operand-1f8445e684d35a2"></a> `TestSetIntersectionKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection_key_value.cu#L26)

<a id="operand-414ed4dd187e493"></a> `TestSetIntersectionMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L184)

<a id="operand-0dbb01294032849"></a> `TestSetIntersectionMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L185)

<a id="operand-5bc351afd7ce50f"></a> `TestSetIntersectionToDiscardIterator`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L115)

<a id="operand-64fd62b33e2f3b6"></a> `TestSetIntersectionToDiscardIterator`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_intersection.cu#L116)

<a id="operand-771b2e7518a6d5e"></a> `TestSetSymmetricDifference`。返回最大元素的迭代器。实参 `sizes, sizes + num_sizes`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L75)

<a id="operand-1d9ef048ffec14d"></a> `TestSetSymmetricDifference`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L80)

<a id="operand-e1e3d4b8e1a1e35"></a> `TestSetSymmetricDifference`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L81)

<a id="operand-603a23e204227c6"></a> `TestSetSymmetricDifferenceByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L127)

<a id="operand-5695c9cd11fba61"></a> `TestSetSymmetricDifferenceByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L128)

<a id="operand-608ebcc274014c7"></a> `TestSetSymmetricDifferenceByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L44)

<a id="operand-30ef974325c4303"></a> `TestSetSymmetricDifferenceByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key_descending.cu#L45)

<a id="operand-9f07ac76fa55078"></a> `TestSetSymmetricDifferenceByKeyEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L184)

<a id="operand-92978e0a7d6731b"></a> `TestSetSymmetricDifferenceByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L250)

<a id="operand-e241af2e0c14927"></a> `TestSetSymmetricDifferenceByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_by_key.cu#L251)

<a id="operand-351d419b37fa7f3"></a> `TestSetSymmetricDifferenceDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_descending.cu#L33)

<a id="operand-44be35ecb87c0d2"></a> `TestSetSymmetricDifferenceDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference_descending.cu#L34)

<a id="operand-f78baa4b33ddd1f"></a> `TestSetSymmetricDifferenceEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L112)

<a id="operand-a82f2c1a8e7ef1c"></a> `TestSetSymmetricDifferenceKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L190)

<a id="operand-5bd24b52bb70f0b"></a> `TestSetSymmetricDifferenceKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L191)

<a id="operand-e1b621a308542ee"></a> `TestSetSymmetricDifferenceMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L150)

<a id="operand-207e6b192038a03"></a> `TestSetSymmetricDifferenceMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_symmetric_difference.cu#L151)

<a id="operand-784b0ffeb55d050"></a> `TestSetUnion`。返回最大元素的迭代器。实参 `sizes, sizes + num_sizes`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L92)

<a id="operand-a40ac341e649452"></a> `TestSetUnion`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L97)

<a id="operand-1b70a2054c90ebd"></a> `TestSetUnion`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L98)

<a id="operand-815705a4698e067"></a> `TestSetUnionByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a_keys.begin(), h_a_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L127)

<a id="operand-f9c59e93657a080"></a> `TestSetUnionByKey`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b_keys.begin(), h_b_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L128)

<a id="operand-c7f079dda8d7a0e"></a> `TestSetUnionByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key_descending.cu#L44)

<a id="operand-3fc8d348d171187"></a> `TestSetUnionByKeyDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key_descending.cu#L45)

<a id="operand-3e6699cc5b48630"></a> `TestSetUnionByKeyEquivalentRanges`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L184)

<a id="operand-8e4f98dd463dca4"></a> `TestSetUnionByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a_key.begin(), h_a_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L250)

<a id="operand-fd91dc93cac043f"></a> `TestSetUnionByKeyMultiset`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b_key.begin(), h_b_key.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_by_key.cu#L251)

<a id="operand-ba5b50141860b05"></a> `TestSetUnionDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L32)

<a id="operand-f47d192293371be"></a> `TestSetUnionDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_descending.cu#L33)

<a id="operand-5682ed2c718ac4e"></a> `TestSetUnionKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L25)

<a id="operand-278337c6643c34a"></a> `TestSetUnionKeyValue`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L26)

<a id="operand-27d4e9f8a825d80"></a> `TestSetUnionKeyValueDescending`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_a.begin(), h_a.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L65)

<a id="operand-30bce88f12cea1d"></a> `TestSetUnionKeyValueDescending`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_b.begin(), h_b.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union_key_value.cu#L66)

<a id="operand-b61e745ef9d398f"></a> `TestSetUnionToDiscardIterator`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_a.begin(), h_a.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L131)

<a id="operand-ed8ac69df1a40e9"></a> `TestSetUnionToDiscardIterator`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_b.begin(), h_b.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/set_union.cu#L132)

<a id="operand-13c3e84017759d5"></a> `TestSortAscendingKey`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L70)

<a id="operand-e8bee61e754619c"></a> `TestSortAscendingKey`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L71)

<a id="operand-fe2bcc01090199c"></a> `TestSortAscendingKeyValue`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L80)

<a id="operand-259474824081b68"></a> `TestSortAscendingKeyValue`。按 key 重排并同步移动配对 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L81)

<a id="operand-1583001cd214cb8"></a> `TestSortBool`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L98)

<a id="operand-d883ee325554552"></a> `TestSortBool`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L99)

<a id="operand-97c1bd16904ffc2"></a> `TestSortBoolDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end(), ::cuda::std::greater<bool>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L112)

<a id="operand-f362a7146989ef9"></a> `TestSortBoolDescending`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end(), ::cuda::std::greater<bool>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L113)

<a id="operand-e41b395956e6ec5"></a> `TestSortByKeyBool`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L115)

<a id="operand-dff434721b574a6"></a> `TestSortByKeyBool`。按 key 重排并同步移动配对 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L116)

<a id="operand-62452c0970f4209"></a> `TestSortByKeyBoolDescending`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), ::cuda::std::greater<bool>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L133)

<a id="operand-0df050088cdc45b"></a> `TestSortByKeyBoolDescending`。按 key 重排并同步移动配对 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin(), ::cuda::std::greater<bool>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L134)

<a id="operand-c0d21d64dea9dcf"></a> `TestSortByKeyDispatchExplicit`。按 key 重排并同步移动配对 value。实参 `sys, vec.begin(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L18)

<a id="operand-6761070b8365f7e"></a> `TestSortByKeyDispatchImplicit`。按 key 重排并同步移动配对 value。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L34)

<a id="operand-ddf8af80a7585d6"></a> `TestSortByKeyPermutationIterator`。按 key 重排并同步移动配对 value。实参 `S.begin(), S.end(), T.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L102)

<a id="operand-fb8846d9cada058"></a> `TestSortByKeySimple`。按 key 重排并同步移动配对 value。实参 `unsorted_keys.begin(), unsorted_keys.end(), unsorted_values.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L64)

<a id="operand-8b88f013d1879e3"></a> `TestSortDescendingKey`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L84)

<a id="operand-e37698679644044"></a> `TestSortDescendingKey`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `d_data.begin(), d_data.end(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L85)

<a id="operand-9f39113feb1418d"></a> `TestSortDescendingKeyValue`。按 key 重排并同步移动配对 value。实参 `h_keys.begin(), h_keys.end(), h_values.begin(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L97)

<a id="operand-dd6d7e57a882443"></a> `TestSortDescendingKeyValue`。按 key 重排并同步移动配对 value。实参 `d_keys.begin(), d_keys.end(), d_values.begin(), ::cuda::std::greater<int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_by_key.cu#L98)

<a id="operand-c6df7d702114052"></a> `TestSortDispatchExplicit`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `sys, vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L18)

<a id="operand-507a67ee3f84d79"></a> `TestSortDispatchImplicit`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L34)

<a id="operand-6053632956d04d2"></a> `TestSortPermutationIterator`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `S.begin(), S.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L68)

<a id="operand-8e31f401ed29dd5"></a> `TestSortSimple`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `unsorted_keys.begin(), unsorted_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L58)

<a id="operand-f965b376d37ac05"></a> `TestSortTrivial`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort.cu#L125)

<a id="operand-85c5264bfa447a4"></a> `TestStablePartitionStencilZipIterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L914)

<a id="operand-10e49e30740eb77"></a> `TestStablePartitionZipIterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/partition.cu#L888)

<a id="operand-272f3455823f590"></a> `TestStableSortByKeyDispatchExplicit`。保持等价 key 原序并同步重排 value。实参 `sys, vec.begin(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L18)

<a id="operand-2d2100cd7ad8ae0"></a> `TestStableSortByKeyDispatchImplicit`。保持等价 key 原序并同步重排 value。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L34)

<a id="operand-88a1ec49cbb373a"></a> `TestStableSortByKeyPermutationIterator`。保持等价 key 原序并同步重排 value。实参 `S.begin(), S.end(), T.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/sort_permutation_iterator.cu#L123)

<a id="operand-4f572292abd1952"></a> `TestStableSortByKeySimple`。保持等价 key 原序并同步重排 value。实参 `unsorted_keys.begin(), unsorted_keys.end(), unsorted_values.begin(), less_div_10<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key.cu#L75)

<a id="operand-a69f860c1a2dab6"></a> `TestStableSortDispatchExplicit`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `sys, vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L18)

<a id="operand-d53489a61702393"></a> `TestStableSortDispatchImplicit`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort.cu#L34)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
