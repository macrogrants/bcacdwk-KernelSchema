# PORTABLE · 算法实参和分发对象（21）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e6855b1994dc7a9"></a> `TestFillTuple`。用给定值填充整个目标范围。实参 `d.begin(), d.end(), Tuple(4, 7)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L244)

<a id="operand-58f07630b7f7d43"></a> `TestFillWithNonTrivialAssignment`。用给定值填充整个目标范围。实参 `h.begin(), h.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L331)

<a id="operand-58cb309cc22f4d3"></a> `TestFillWithNonTrivialAssignment`。用给定值填充整个目标范围。实参 `d.begin(), d.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L332)

<a id="operand-9e982b39bc349f6"></a> `TestFillWithTrivialAssignment`。用给定值填充整个目标范围。实参 `h.begin(), h.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L274)

<a id="operand-e22bc4adb5def72"></a> `TestFillWithTrivialAssignment`。用给定值填充整个目标范围。实参 `d.begin(), d.end(), val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L275)

<a id="operand-dac3414641543dc"></a> `TestFillZipIterator`。用给定值填充整个目标范围。实参 `thrust::make_zip_iterator(v1.begin(), v2.begin(), v3.begin()), thrust::make_zip_iterator(v1.end(), v2.end(), v3.end()), cuda::std::tuple<T, T, T>(4, 7, 13)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/fill.cu#L220)

<a id="operand-500efcea9cd645d"></a> `TestFindAsymmetricEquality`。从 init 按步长填充序列。实参 `v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L290)

<a id="operand-673df687adb7625"></a> `TestFindAsymmetricEquality`。在范围中查找首个匹配元素。实参 `dv.begin(), dv.end(), Weird(333, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L292)

<a id="operand-7798bb7c921fb33"></a> `TestFindDispatchExplicit`。在范围中查找首个匹配元素。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L36)

<a id="operand-8ac77041656ecf9"></a> `TestFindDispatchImplicit`。在范围中查找首个匹配元素。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L53)

<a id="operand-23970dd689ba97f"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L15)

<a id="operand-cfe9f40d7ca14bb"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L16)

<a id="operand-4fe547af4086874"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L17)

<a id="operand-829bc96ae6b3fcd"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L18)

<a id="operand-907b4fce2e71aad"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L19)

<a id="operand-dae418f09e8fcbd"></a> `TestFindSimple`。在范围中查找首个匹配元素。实参 `vec.begin(), vec.end(), 5`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L20)

<a id="operand-bb3932b8ff1bab1"></a> `TestFindWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L245)

<a id="operand-59ed786bbceb53c"></a> `TestFindWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L246)

<a id="operand-1df1bd22f39d07f"></a> `TestFindWithBigIndexesHelper`。在范围中查找首个匹配元素。实参 `thrust::device, begin, end, 17`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L249)

<a id="operand-8c572b2c16e1143"></a> `TestFindWithBigIndexesHelper`。在范围中查找首个匹配元素。实参 `thrust::device, begin, end, (1ll << magnitude) - 17`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/find.cu#L252)

<a id="operand-6bfb24251cbe714"></a> `TestForEach`。把给定操作应用到范围内每个输入。实参 `h_input.begin(), h_input.end(), h_f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L187)

<a id="operand-5932ee8e8f4decc"></a> `TestForEach`。把给定操作应用到范围内每个输入。实参 `d_input.begin(), d_input.end(), d_f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L189)

<a id="operand-ee70c04bdf1d560"></a> `TestForEachDispatchExplicit`。把给定操作应用到范围内每个输入。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L57)

<a id="operand-91f407108a4b296"></a> `TestForEachDispatchImplicit`。把给定操作应用到范围内每个输入。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L74)

<a id="operand-dc5cfdf08f4687d"></a> `TestForEachNSimpleAnySystem`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L157)

<a id="operand-3373fa30c65e547"></a> `TestForEachSimple`。把给定操作应用到范围内每个输入。实参 `input.begin(), input.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L37)

<a id="operand-f2b7b71e1c9b2f9"></a> `TestForEachSimpleAnySystem`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L141)

<a id="operand-0ceec9659efd35f"></a> `TestForEachSimpleAnySystem`。把给定操作应用到范围内每个输入。实参 `thrust::make_counting_iterator(0), thrust::make_counting_iterator(5), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L142)

<a id="operand-30a0d4e0f53395d"></a> `TestForEachWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `unsigned long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L344)

<a id="operand-5ecc93d5d237f45"></a> `TestForEachWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `unsigned long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L345)

<a id="operand-d9aa345327dfbbb"></a> `TestForEachWithBigIndexesHelper`。把给定操作应用到范围内每个输入。实参 `thrust::device, begin, end, fn`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L353)

<a id="operand-cc94364aa56a9d5"></a> `TestGather`。按索引从源范围收集并依次写出。实参 `h_map.begin(), h_map.end(), h_source.begin(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L98)

<a id="operand-1d76a89740b3bda"></a> `TestGather`。按索引从源范围收集并依次写出。实参 `d_map.begin(), d_map.end(), d_source.begin(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L99)

<a id="operand-9f299407290d455"></a> `TestGatherCountingIterator`。从 init 按步长填充序列。实参 `source.begin(), source.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L321)

<a id="operand-2a9de8e8f49a3f2"></a> `TestGatherCountingIterator`。从 init 按步长填充序列。实参 `map.begin(), map.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L324)

<a id="operand-9039275ea97e327"></a> `TestGatherCountingIterator`。用给定值填充整个目标范围。实参 `output.begin(), output.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L329)

<a id="operand-d98e11cd855a4f3"></a> `TestGatherCountingIterator`。按索引从源范围收集并依次写出。实参 `map.begin(), map.end(), thrust::make_counting_iterator(0), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L330)

<a id="operand-e558ada64283427"></a> `TestGatherCountingIterator`。用给定值填充整个目标范围。实参 `output.begin(), output.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L335)

<a id="operand-4452944d8a03488"></a> `TestGatherCountingIterator`。按索引从源范围收集并依次写出。实参 `thrust::make_counting_iterator(0), thrust::make_counting_iterator((int) source.size()), source.begin(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L336)

<a id="operand-df3ad418e7cc6b5"></a> `TestGatherCountingIterator`。用给定值填充整个目标范围。实参 `output.begin(), output.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L344)

<a id="operand-968b664adbbd899"></a> `TestGatherCountingIterator`。按索引从源范围收集并依次写出。实参 `thrust::make_counting_iterator(0), thrust::make_counting_iterator((int) output.size()), thrust::make_counting_iterator(0), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L345)

<a id="operand-85cf750151a5482"></a> `TestGatherDispatchExplicit`。按索引从源范围收集并依次写出。实参 `sys, vec.begin(), vec.end(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L49)

<a id="operand-29b073e22b788ac"></a> `TestGatherDispatchImplicit`。按索引从源范围收集并依次写出。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L66)

<a id="operand-2fb40872840bf93"></a> `TestGatherSimple`。按索引从源范围收集并依次写出。实参 `map.begin(), map.end(), src.begin(), dst.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L30)

<a id="operand-bc8dddfa53fcad8"></a> `TestGatherToDiscardIterator`。按索引从源范围收集并依次写出。实参 `h_map.begin(), h_map.end(), h_source.begin(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L125)

<a id="operand-7c9980f477892fa"></a> `TestGatherToDiscardIterator`。按索引从源范围收集并依次写出。实参 `d_map.begin(), d_map.end(), d_source.begin(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/gather.cu#L128)

<a id="operand-597f58f9df66dc3"></a> `TestGenerate`。按给定生成器填入输出范围。实参 `h_result.begin(), h_result.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L86)

<a id="operand-d547f071cc5213e"></a> `TestGenerate`。按给定生成器填入输出范围。实参 `d_result.begin(), d_result.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L87)

<a id="operand-c1f9ae8f2a5e75f"></a> `TestGenerateDispatchExplicit`。按给定生成器填入输出范围。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L55)

<a id="operand-d56147e08899d90"></a> `TestGenerateDispatchImplicit`。按给定生成器填入输出范围。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L71)

<a id="operand-8442d9b4c8992c4"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L168)

<a id="operand-177278a3b1b63dc"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L169)

<a id="operand-b4773ffa57a2076"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::host_system_tag`。 模板 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L169)

<a id="operand-5a3ef6e09a7c412"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L171)

<a id="operand-f45634cfcd73162"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L172)

<a id="operand-c60b40f3f8d4c25"></a> `TestGenerateNToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 `thrust::device_system_tag`。 模板 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L172)

<a id="operand-1271af21468a429"></a> `TestGenerateSimple`。按给定生成器填入输出范围。实参 `result.begin(), result.end(), f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L37)

<a id="operand-288486b8fbfe1a9"></a> `TestGenerateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::host_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L99)

<a id="operand-e7554def26072b0"></a> `TestGenerateToDiscardIterator`。按给定生成器填入输出范围。实参 `h_first, h_first + 10, f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L100)

<a id="operand-d326f7dca88b721"></a> `TestGenerateToDiscardIterator`。接收并丢弃输出值，算法本身仍可返回计数。实参 `thrust::device_system_tag`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L102)

<a id="operand-b14aa3b3a29e876"></a> `TestGenerateToDiscardIterator`。按给定生成器填入输出范围。实参 `d_first, d_first + 10, f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L103)

<a id="operand-69aa042ca73ac0d"></a> `TestGenerateTuple`。按给定生成器填入输出范围。实参 `h.begin(), h.end(), return_value<Tuple>(Tuple(4, 7))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L208)

<a id="operand-3b589563818be7e"></a> `TestGenerateTuple`。按给定生成器填入输出范围。实参 `d.begin(), d.end(), return_value<Tuple>(Tuple(4, 7))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L209)

<a id="operand-5541bfc5fd8f2b4"></a> `TestGenerateZipIterator`。按给定生成器填入输出范围。实参 `thrust::make_zip_iterator(v1.begin(), v2.begin()), thrust::make_zip_iterator(v1.end(), v2.end()), return_value<cuda::std::tuple<T, T>>(cuda::std::tuple<T, T>(4, 7))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/generate.cu#L189)

<a id="operand-5dc366511e1d88c"></a> `TestGetTemporaryBuffer`。从目标起点填充指定数量。实参 `ptr_and_sz.first, n, ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L174)

<a id="operand-6f6f9d64a5edc78"></a> `TestGetTemporaryBuffer`。要求范围内全部元素满足谓词。实参 `ptr_and_sz.first, ptr_and_sz.first + n, thrust::placeholders::_1 == ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L176)

<a id="operand-09fd54fb7259487"></a> `TestGetTemporaryBufferDispatchExplicit`。从目标起点填充指定数量。实参 `ptr_and_sz.first, n, ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L262)

<a id="operand-1c68460a3af5d10"></a> `TestGetTemporaryBufferDispatchExplicit`。要求范围内全部元素满足谓词。实参 `ptr_and_sz.first, ptr_and_sz.first + n, thrust::placeholders::_1 == ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L264)

<a id="operand-d8cc29f5df22937"></a> `TestGetTemporaryBufferDispatchImplicit`。从 init 按步长填充序列。实参 `vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L283)

<a id="operand-1f7bbb6772197f3"></a> `TestGetTemporaryBufferDispatchImplicit`。将范围内元素按逆序排列。实参 `vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L284)

<a id="operand-1f1de31ba7fc9ce"></a> `TestGetTemporaryBufferDispatchImplicit`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `sys, vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L289)

<a id="operand-ecc22b091fc9dab"></a> `TestIdentityFunctionalVector`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input.begin(), input.end(), output.begin(), ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L195)

<a id="operand-4b2f94e30ba785f"></a> `TestInclusiveScan32`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L187)

<a id="operand-7f69e2fca0e1dd5"></a> `TestInclusiveScan32`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L188)

<a id="operand-60d6e98197f7e0b"></a> `TestInclusiveScanDispatchExplicit`。做包含当前位置元素的前缀扫描。实参 `sys, vec.begin(), vec.begin(), vec.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L116)

<a id="operand-860904241c4812c"></a> `TestInclusiveScanDispatchImplicit`。做包含当前位置元素的前缀扫描。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L133)

<a id="operand-2649e8c07745449"></a> `TestInclusiveScanWithBigIndexesHelper`。做包含当前位置元素的前缀扫描。实参 `thrust::device, begin, end, out`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L612)

<a id="operand-c691fd48984a8f8"></a> `TestInclusiveScanWithConstAccumulator`。做包含当前位置元素的前缀扫描。实参 `data.begin(), data.end(), data.begin(), const_ref_plus_mod3<T>(thrust::raw_pointer_cast(&table[0]))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L531)

<a id="operand-6d27bf156dbfe1c"></a> `TestInclusiveScanWithIndirection`。做包含当前位置元素的前缀扫描。实参 `data.begin(), data.end(), data.begin(), plus_mod3<T>(thrust::raw_pointer_cast(&table[0]))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L502)

<a id="operand-d08d4e1d0b73237"></a> `TestInclusiveScanWithNonCommutativeOp`。做包含当前位置元素的前缀扫描。实参 `input.begin(), input.end(), output.begin(), composition_op_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L759)

<a id="operand-3c1a60729415cd3"></a> `TestInclusiveScanWithNonCommutativeOp`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `input.begin(), input.end(), output.begin(), identity, composition_op_t{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L774)

<a id="operand-fd8ec9062f3799e"></a> `TestInnerProductDispatchExplicit`。按所选算术组成内积。实参 `sys, vec.begin(), vec.end(), vec.begin(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L36)

<a id="operand-940226de6a37f29"></a> `TestInnerProductDispatchImplicit`。按所选算术组成内积。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), thrust::retag<my_tag>(vec.begin()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L52)

<a id="operand-d6011487fb99cc2"></a> `TestInnerProductPlaceholders`。按所选算术组成内积。实参 `v1.begin(), v1.end(), v2.begin(), 0.0f, ::cuda::std::plus<float>{}, _1 * _2 + 1.0f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L151)

<a id="operand-d69de652eaa7856"></a> `TestInnerProductSimple`。按所选算术组成内积。实参 `v1.begin(), v1.end(), v2.begin(), init`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L19)

<a id="operand-5176addcae64c48"></a> `TestInnerProductWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L114)

<a id="operand-f24a04457051f52"></a> `TestInnerProductWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L115)

<a id="operand-1fd146185519c56"></a> `TestInnerProductWithBigIndexesHelper`。按所选算术组成内积。实参 `thrust::device, begin, end, begin, 0ll, ::cuda::std::plus<long long>(), fn`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L123)

<a id="operand-3d672171831030e"></a> `TestInnerProductWithOperator`。按所选算术组成内积。实参 `v1.begin(), v1.end(), v2.begin(), init, ::cuda::std::multiplies<T>(), ::cuda::std::minus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/inner_product.cu#L69)

<a id="operand-bc1cb7c487dd5e3"></a> `TestIsPartitioned`。按谓词划分输入范围。实参 `v.begin(), v.end(), is_even<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_partitioned.cu#L57)

<a id="operand-ddc96700b186ff1"></a> `TestIsSorted`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted.cu#L59)

<a id="operand-7675ed88d1aba32"></a> `TestIsSortedUntil`。按比较器为 [first,last) 排序；这一路不承诺相等元素保持原顺序。实参 `v.begin(), v.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/is_sorted_until.cu#L82)

<a id="operand-0a5d93986bd1bb3"></a> `TestMalloc`。从目标起点填充指定数量。实参 `ptr, n, ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L193)

<a id="operand-2a8c8bb060d2154"></a> `TestMalloc`。要求范围内全部元素满足谓词。实参 `ptr, ptr + n, thrust::placeholders::_1 == ref_val`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/memory.cu#L195)

<a id="operand-0131ee7dd975e15"></a> `TestMaxElement`。返回最大元素的迭代器。实参 `h_data.begin(), h_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L46)

<a id="operand-ab18f9c6fc62b3f"></a> `TestMaxElement`。返回最大元素的迭代器。实参 `d_data.begin(), d_data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L47)

<a id="operand-5f77bdd4db25f30"></a> `TestMaxElement`。返回最大元素的迭代器。实参 `h_data.begin(), h_data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L52)

<a id="operand-55250c8e2db2e8b"></a> `TestMaxElement`。返回最大元素的迭代器。实参 `d_data.begin(), d_data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L54)

<a id="operand-62e91b83c22b057"></a> `TestMaxElementDispatchExplicit`。返回最大元素的迭代器。实参 `sys, vec.begin(), vec.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L72)

<a id="operand-7f637057515b392"></a> `TestMaxElementDispatchImplicit`。返回最大元素的迭代器。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L89)

<a id="operand-1f4ee14cc23d546"></a> `TestMaxElementSimple`。返回最大元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L15)

<a id="operand-2903448b4fb38a0"></a> `TestMaxElementSimple`。返回最大元素的迭代器。实参 `data.begin(), data.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L16)

<a id="operand-f68953b9806316f"></a> `TestMaxElementSimple`。返回最大元素的迭代器。实参 `data.begin(), data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L18)

<a id="operand-3f08d166a399556"></a> `TestMaxElementSimple`。返回最大元素的迭代器。实参 `data.begin(), data.end(), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L19)

<a id="operand-4687fd015077a14"></a> `TestMaxElementWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L97)

<a id="operand-d24f7990d0b8137"></a> `TestMaxElementWithBigIndexesHelper`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `long long`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L98)

<a id="operand-8cfd4faa5553942"></a> `TestMaxElementWithBigIndexesHelper`。返回最大元素的迭代器。实参 `thrust::device, begin, end`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L101)

<a id="operand-51f177af47ae406"></a> `TestMaxElementWithTransform`。返回最大元素的迭代器。实参 `thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L30)

<a id="operand-4cb7fe98cbcaade"></a> `TestMaxElementWithTransform`。返回最大元素的迭代器。实参 `thrust::make_transform_iterator(data.begin(), ::cuda::std::negate<T>()), thrust::make_transform_iterator(data.end(), ::cuda::std::negate<T>()), ::cuda::std::greater<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/max_element.cu#L33)

<a id="operand-b3936f8182ebb99"></a> `TestMaximumFunctional`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `input1.begin(), input1.end(), input2.begin(), output.begin(), ::cuda::maximum<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/functional.cu#L242)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
