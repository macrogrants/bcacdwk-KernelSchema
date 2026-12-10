# PORTABLE · 算法实参和分发对象（20）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-142e7128f730e88"></a> `TestCopyWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L751)

<a id="operand-d0a3baef51c82aa"></a> `TestCopyWithBigIndexesHelper`。按原输入范围次序搬到目标起点。实参 `thrust::device, begin, end, out`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L759)

<a id="operand-dd14ff6613d10ed"></a> `TestCopyZipIterator`。按原输入范围次序搬到目标起点。实参 `thrust::make_zip_iterator(v1.begin(), v2.begin()), thrust::make_zip_iterator(v1.end(), v2.end()), thrust::make_zip_iterator(v3.begin(), v4.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/copy.cu#L535)

<a id="operand-39fa284779ad5e4"></a> `TestCount`。计算与给定值相等的元素数。实参 `h_data.begin(), h_data.end(), T(5)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L23)

<a id="operand-da68a5c0d73666c"></a> `TestCount`。计算与给定值相等的元素数。实参 `d_data.begin(), d_data.end(), T(5)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L24)

<a id="operand-e3be267c8072191"></a> `TestCountDispatchExplicit`。计算与给定值相等的元素数。实参 `sys, vec.begin(), vec.end(), 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L86)

<a id="operand-fe2eaacc7df17f5"></a> `TestCountDispatchImplicit`。计算与给定值相等的元素数。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L102)

<a id="operand-1e16a7acc629631"></a> `TestCountFromConstIteratorSimple`。计算与给定值相等的元素数。实参 `data.cbegin(), data.cend(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L68)

<a id="operand-611fa719862a44c"></a> `TestCountFromConstIteratorSimple`。计算与给定值相等的元素数。实参 `data.cbegin(), data.cend(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L69)

<a id="operand-35e6220fe8539f9"></a> `TestCountFromConstIteratorSimple`。计算与给定值相等的元素数。实参 `data.cbegin(), data.cend(), 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L70)

<a id="operand-5c9c11876093ac6"></a> `TestCountIf`。统计满足谓词的输入数。实参 `h_data.begin(), h_data.end(), greater_than_five<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L56)

<a id="operand-63823d8d0ec1269"></a> `TestCountIf`。统计满足谓词的输入数。实参 `d_data.begin(), d_data.end(), greater_than_five<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L57)

<a id="operand-5012b718141432c"></a> `TestCountIfSimple`。统计满足谓词的输入数。实参 `data.begin(), data.end(), greater_than_five<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L46)

<a id="operand-48015bb803a9662"></a> `TestCountSimple`。计算与给定值相等的元素数。实参 `data.begin(), data.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L11)

<a id="operand-bcadc080277fa72"></a> `TestCountSimple`。计算与给定值相等的元素数。实参 `data.begin(), data.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L12)

<a id="operand-459be0fb1a5569f"></a> `TestCountSimple`。计算与给定值相等的元素数。实参 `data.begin(), data.end(), 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L13)

<a id="operand-a807d257ff2e192"></a> `TestCountWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L110)

<a id="operand-d9b1511e3a0b007"></a> `TestCountWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L111)

<a id="operand-ae41b4279828cd9"></a> `TestCountWithBigIndexesHelper`。计算与给定值相等的元素数。实参 `thrust::device, begin, end, (1ll << magnitude) - 17`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/count.cu#L114)

<a id="operand-68273d36a8bef73"></a> `TestEngineEqual`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L299)

<a id="operand-c8b61523eca1274"></a> `TestEngineEqual`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L305)

<a id="operand-733bf86053dda54"></a> `TestEngineMax`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), ValidateEngineMax<Engine>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L237)

<a id="operand-dc54dbaa5080734"></a> `TestEngineMax`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), ValidateEngineMax<Engine>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L243)

<a id="operand-dad404b90d160f0"></a> `TestEngineMin`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), ValidateEngineMin<Engine>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L253)

<a id="operand-f6fb816241bffa5"></a> `TestEngineMin`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), ValidateEngineMin<Engine>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L259)

<a id="operand-1234e8b349321d3"></a> `TestEngineUnequal`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L317)

<a id="operand-c36934002d58d46"></a> `TestEngineUnequal`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L323)

<a id="operand-7b1797e11121338"></a> `TestEngineValidation`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), ValidateEngine<Engine>(value_10000)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L221)

<a id="operand-021111a0e4dff96"></a> `TestEngineValidation`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), ValidateEngine<Engine>(value_10000)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/random.cu#L227)

<a id="operand-0fdd6d330202142"></a> `TestEqual`。按元素比较给定的两个范围。实参 `h_data1.begin(), h_data1.begin(), h_data1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L40)

<a id="operand-3cf57567b64f952"></a> `TestEqual`。按元素比较给定的两个范围。实参 `d_data1.begin(), d_data1.begin(), d_data1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L41)

<a id="operand-7935f5075143121"></a> `TestEqual`。按元素比较给定的两个范围。实参 `h_data1.begin(), h_data1.end(), h_data1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L44)

<a id="operand-06eff75a6a4688e"></a> `TestEqual`。按元素比较给定的两个范围。实参 `d_data1.begin(), d_data1.end(), d_data1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L45)

<a id="operand-fc6703d205e68fc"></a> `TestEqual`。按元素比较给定的两个范围。实参 `h_data1.begin(), h_data1.end(), h_data2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L55)

<a id="operand-eb4eb707def5302"></a> `TestEqual`。按元素比较给定的两个范围。实参 `d_data1.begin(), d_data1.end(), d_data2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L56)

<a id="operand-9077af71da948fa"></a> `TestEqual`。按元素比较给定的两个范围。实参 `h_data1.begin(), h_data1.begin() + 1, h_data2.begin(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L59)

<a id="operand-f2c2ded49e34c00"></a> `TestEqual`。按元素比较给定的两个范围。实参 `d_data1.begin(), d_data1.begin() + 1, d_data2.begin(), ::cuda::std::less<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L60)

<a id="operand-faeb5449a96f5cc"></a> `TestEqual`。按元素比较给定的两个范围。实参 `h_data1.begin(), h_data1.begin() + 1, h_data2.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L61)

<a id="operand-5f5916ae7613aa3"></a> `TestEqual`。按元素比较给定的两个范围。实参 `d_data1.begin(), d_data1.begin() + 1, d_data2.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L63)

<a id="operand-acf6eee5166d4aa"></a> `TestEqualDispatchExplicit`。按元素比较给定的两个范围。实参 `sys, vec.begin(), vec.end(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L81)

<a id="operand-071cc82e579c9bc"></a> `TestEqualDispatchImplicit`。按元素比较给定的两个范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L98)

<a id="operand-b5e7c331641b56f"></a> `TestEqualRangeOnStream`。从 init 按步长填充序列。实参 `thrust::device, input.begin(), input.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/cuda/binary_search.cu#L17)

<a id="operand-ace39481b8da7fb"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.end(), v1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L17)

<a id="operand-ba89ad343ce64d1"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.end(), v2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L18)

<a id="operand-5e97aa772c22539"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v2.begin(), v2.end(), v2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L19)

<a id="operand-48478a4fb827758"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.begin() + 0, v1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L21)

<a id="operand-b94741b9d98456d"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.begin() + 1, v1.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L22)

<a id="operand-54e60966c0dd88f"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.begin() + 3, v2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L23)

<a id="operand-642c86e980ed9f0"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.begin() + 4, v2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L24)

<a id="operand-bc250dc4dc53e7c"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.end(), v2.begin(), ::cuda::std::less_equal<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L26)

<a id="operand-b8a7ddf0a1b1c0f"></a> `TestEqualSimple`。按元素比较给定的两个范围。实参 `v1.begin(), v1.end(), v2.begin(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L27)

<a id="operand-b76d6ca832518e6"></a> `TestEqualWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L123)

<a id="operand-217ef5ad4a93759"></a> `TestEqualWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L124)

<a id="operand-247498a4218163a"></a> `TestEqualWithBigIndexesHelper`。按元素比较给定的两个范围。实参 `thrust::device, begin, end, begin, fn`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/equal.cu#L132)

<a id="operand-5b519a1168e97b5"></a> `TestExclusiveScan32`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L206)

<a id="operand-c375553fa6bada8"></a> `TestExclusiveScan32`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L207)

<a id="operand-5dfd57a45d8f584"></a> `TestExclusiveScanDispatchExplicit`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `sys, vec.begin(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L152)

<a id="operand-88c86fcc28612c2"></a> `TestExclusiveScanDispatchImplicit`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L169)

<a id="operand-c78179cb6b2aaf6"></a> `TestExclusiveScanWithBigIndexesHelper`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `thrust::device, begin, end, out, 0ll`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L643)

<a id="operand-af33492a38db054"></a> `TestFill`。用给定值填充整个目标范围。实参 `h_data.begin() + std::min((size_t) 1, n), h_data.begin() + std::min((size_t) 3, n), (T) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L76)

<a id="operand-0a8e52cf4364933"></a> `TestFill`。用给定值填充整个目标范围。实参 `d_data.begin() + std::min((size_t) 1, n), d_data.begin() + std::min((size_t) 3, n), (T) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L77)

<a id="operand-e7e8614cbc39e51"></a> `TestFill`。用给定值填充整个目标范围。实参 `h_data.begin() + std::min((size_t) 117, n), h_data.begin() + std::min((size_t) 367, n), (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L81)

<a id="operand-25b9f3d2b6d7e30"></a> `TestFill`。用给定值填充整个目标范围。实参 `d_data.begin() + std::min((size_t) 117, n), d_data.begin() + std::min((size_t) 367, n), (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L82)

<a id="operand-a3b57fb3538ead9"></a> `TestFill`。用给定值填充整个目标范围。实参 `h_data.begin() + std::min((size_t) 8, n), h_data.begin() + std::min((size_t) 259, n), (T) 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L86)

<a id="operand-f4b3048400386bb"></a> `TestFill`。用给定值填充整个目标范围。实参 `d_data.begin() + std::min((size_t) 8, n), d_data.begin() + std::min((size_t) 259, n), (T) 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L87)

<a id="operand-a45e92758e618a0"></a> `TestFill`。用给定值填充整个目标范围。实参 `h_data.begin() + std::min((size_t) 3, n), h_data.end(), (T) 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L91)

<a id="operand-e52b1bca7a80aad"></a> `TestFill`。用给定值填充整个目标范围。实参 `d_data.begin() + std::min((size_t) 3, n), d_data.end(), (T) 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L92)

<a id="operand-80fdef5d8dc516e"></a> `TestFill`。用给定值填充整个目标范围。实参 `h_data.begin(), h_data.end(), (T) 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L96)

<a id="operand-e1b32152a74f859"></a> `TestFill`。用给定值填充整个目标范围。实参 `d_data.begin(), d_data.end(), (T) 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L97)

<a id="operand-27c9020d86d532d"></a> `TestFillDiscardIterator`。用给定值填充整个目标范围。实参 `thrust::discard_iterator<thrust::host_system_tag>(), thrust::discard_iterator<thrust::host_system_tag>(10), 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L45)

<a id="operand-602176e1a1d0714"></a> `TestFillDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L46)

<a id="operand-2054bc3fb1b99d2"></a> `TestFillDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::host_system_tag`。 模板 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L46)

<a id="operand-19568da6de4cf8f"></a> `TestFillDiscardIterator`。用给定值填充整个目标范围。实参 `thrust::discard_iterator<thrust::device_system_tag>(), thrust::discard_iterator<thrust::device_system_tag>(10), 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L48)

<a id="operand-91b951e830f8d41"></a> `TestFillDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L49)

<a id="operand-5f7e5ddfb5c3e8a"></a> `TestFillDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::device_system_tag`。 模板 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L49)

<a id="operand-c0c3efaff05a751"></a> `TestFillDispatchExplicit`。用给定值填充整个目标范围。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L354)

<a id="operand-4ccd544056d732f"></a> `TestFillDispatchImplicit`。用给定值填充整个目标范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L370)

<a id="operand-959a5e26d287e8e"></a> `TestFillMixedTypes`。用给定值填充整个目标范围。实参 `v.begin(), v.end(), bool(true)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L58)

<a id="operand-d00a62b1bc17faf"></a> `TestFillMixedTypes`。用给定值填充整个目标范围。实参 `v.begin(), v.end(), char(20)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L63)

<a id="operand-55a49f422807a38"></a> `TestFillN`。从目标起点填充指定数量。实参 `h_data.begin() + begin_offset, std::min((size_t) 3, n) - begin_offset, (T) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L181)

<a id="operand-56f2baca00dfd5e"></a> `TestFillN`。从目标起点填充指定数量。实参 `d_data.begin() + begin_offset, std::min((size_t) 3, n) - begin_offset, (T) 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L182)

<a id="operand-b432dd3739d28f7"></a> `TestFillN`。从目标起点填充指定数量。实参 `h_data.begin() + begin_offset, std::min((size_t) 367, n) - begin_offset, (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L187)

<a id="operand-1b44d7840f80c6d"></a> `TestFillN`。从目标起点填充指定数量。实参 `d_data.begin() + begin_offset, std::min((size_t) 367, n) - begin_offset, (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L188)

<a id="operand-b8cd93c387ef233"></a> `TestFillN`。从目标起点填充指定数量。实参 `h_data.begin() + begin_offset, std::min((size_t) 259, n) - begin_offset, (T) 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L193)

<a id="operand-fb3c6df93d29eb6"></a> `TestFillN`。从目标起点填充指定数量。实参 `d_data.begin() + begin_offset, std::min((size_t) 259, n) - begin_offset, (T) 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L194)

<a id="operand-b556c865fe6130b"></a> `TestFillN`。从目标起点填充指定数量。实参 `h_data.begin() + begin_offset, h_data.size() - begin_offset, (T) 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L199)

<a id="operand-a42d8b94f050f99"></a> `TestFillN`。从目标起点填充指定数量。实参 `d_data.begin() + begin_offset, d_data.size() - begin_offset, (T) 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L200)

<a id="operand-e2a4bc0de10bc1c"></a> `TestFillN`。从目标起点填充指定数量。实参 `h_data.begin(), h_data.size(), (T) 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L204)

<a id="operand-72680fb92e9f9ca"></a> `TestFillN`。从目标起点填充指定数量。实参 `d_data.begin(), d_data.size(), (T) 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L205)

<a id="operand-a3149d7deaea90b"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L142)

<a id="operand-e1926969d5f0909"></a> `TestFillNDiscardIterator`。从目标起点填充指定数量。实参 `thrust::discard_iterator<thrust::host_system_tag>(), 10, 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L143)

<a id="operand-fc49ee0d37334c7"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L143)

<a id="operand-df5e47176acb6aa"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::host_system_tag`。 模板 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L143)

<a id="operand-e6f86326a10ecf3"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L145)

<a id="operand-57dd8bb486db683"></a> `TestFillNDiscardIterator`。从目标起点填充指定数量。实参 `thrust::discard_iterator<thrust::device_system_tag>(), 10, 13`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L146)

<a id="operand-bb8103f427d9ee6"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L146)

<a id="operand-07173ba1c56f543"></a> `TestFillNDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::device_system_tag`。 模板 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L146)

<a id="operand-9a97b4bfd6ff4fa"></a> `TestFillNDispatchExplicit`。从目标起点填充指定数量。实参 `sys, vec.begin(), vec.size(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L388)

<a id="operand-6881a0669e071bc"></a> `TestFillNDispatchImplicit`。从目标起点填充指定数量。实参 `thrust::retag<my_tag>(vec.begin()), vec.size(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L405)

<a id="operand-7fea9a7fba66c74"></a> `TestFillNMixedTypes`。从目标起点填充指定数量。实参 `v.begin(), v.size(), bool(true)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L160)

<a id="operand-9d28e04c890c889"></a> `TestFillNMixedTypes`。从目标起点填充指定数量。实参 `v.begin(), v.size(), char(20)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L166)

<a id="operand-f4bbf6a7f326bc6"></a> `TestFillNSimple`。从目标起点填充指定数量。实参 `v.begin() + 1, 3, (T) 7`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L110)

<a id="operand-67a25c5ec45ff90"></a> `TestFillNSimple`。从目标起点填充指定数量。实参 `v.begin() + 0, 3, (T) 8`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L117)

<a id="operand-999071bc4952e42"></a> `TestFillNSimple`。从目标起点填充指定数量。实参 `v.begin() + 2, 3, (T) 9`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L124)

<a id="operand-6e2c6359af7f415"></a> `TestFillNSimple`。从目标起点填充指定数量。实参 `v.begin(), v.size(), (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L131)

<a id="operand-c2f8ddfc9990e18"></a> `TestFillSimple`。用给定值填充整个目标范围。实参 `v.begin() + 1, v.begin() + 4, (T) 7`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L20)

<a id="operand-61f67dbf17a56ea"></a> `TestFillSimple`。用给定值填充整个目标范围。实参 `v.begin() + 0, v.begin() + 3, (T) 8`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L25)

<a id="operand-4ddf9fae6433cec"></a> `TestFillSimple`。用给定值填充整个目标范围。实参 `v.begin() + 2, v.end(), (T) 9`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L30)

<a id="operand-0daa51a837c7f4d"></a> `TestFillSimple`。用给定值填充整个目标范围。实参 `v.begin(), v.end(), (T) 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L35)

<a id="operand-3daa222c7ec386f"></a> `TestFillTuple`。用给定值填充整个目标范围。实参 `h.begin(), h.end(), Tuple(4, 7)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L243)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
