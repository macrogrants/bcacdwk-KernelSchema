# PORTABLE · 算法实参和分发对象（15）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-b1cf94534b812a7"></a> `ElementTypeName<cutlass::complex<double>>`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L399)

<a id="operand-d0b7488e018a99e"></a> `ElementTypeName<cutlass::complex<double>>`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L399)

<a id="operand-3a2796c398a8444"></a> `ElementTypeName<cutlass::complex<float>>`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/conv/cache_testbed_output.h#L394)

<a id="operand-8c73f7a2bf47b87"></a> `ElementTypeName<cutlass::complex<float>>`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/cache_testbed_output.h#L394)

<a id="operand-a624e51ccef1fb6"></a> `ExpectDeath`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "unreachable"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L371)

<a id="operand-b73912d70a5468d"></a> `ForwardIterator is_sorted_until`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/sort.inl#L127)

<a id="operand-b05e795e423813d"></a> `ForwardIterator lower_bound`。定位首个不小于目标值的元素。实参 `exec, begin, end, value, ::cuda::std::less<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L184)

<a id="operand-3cc34d06b06c05a"></a> `ForwardIterator max_element`。返回最大元素的迭代器。实参 `exec, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L176)

<a id="operand-cb381c7dd7f0ab5"></a> `ForwardIterator max_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L193)

<a id="operand-8f3bf1c06227e70"></a> `ForwardIterator max_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L193)

<a id="operand-8eb7ff7fa5ddb77"></a> `ForwardIterator max_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L194)

<a id="operand-7a6b98e4ecc2a6c"></a> `ForwardIterator max_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L194)

<a id="operand-2c049f8fd2398a1"></a> `ForwardIterator min_element`。返回最小元素的迭代器。实参 `exec, first, last, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L145)

<a id="operand-a29603e53b8f44a"></a> `ForwardIterator min_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L162)

<a id="operand-89316fec8a0c682"></a> `ForwardIterator min_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L162)

<a id="operand-1a56bab9922458d"></a> `ForwardIterator min_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L163)

<a id="operand-c899d5e7dfddc80"></a> `ForwardIterator min_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L163)

<a id="operand-030afacf301ab5d"></a> `ForwardIterator remove`。保留不满足去除谓词的元素，返回新的逻辑尾部。实参 `exec, first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L32)

<a id="operand-a3905403aeffdf8"></a> `ForwardIterator stable_partition`。统计满足谓词的输入数。实参 `exec, first, last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/partition.inl#L43)

<a id="operand-18b811a3d3e56df"></a> `ForwardIterator stable_partition`。统计满足谓词的输入数。实参 `exec, stencil, stencil_last, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/partition.inl#L68)

<a id="operand-8f7e9e49333b2bb"></a> `ForwardIterator transform_if`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L164)

<a id="operand-524db5a35532ae0"></a> `ForwardIterator transform_if`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first, result), thrust::make_zip_iterator(last, result), UnaryTransformIfFunctor{unary_op, pred}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L166)

<a id="operand-d31aead32d9f698"></a> `ForwardIterator transform_if`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L194)

<a id="operand-fcf4343822b1e1a"></a> `ForwardIterator transform_if`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first, stencil, result), thrust::make_zip_iterator(last, stencil, result), UnaryTransformIfFunctor{unary_op, pred}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L196)

<a id="operand-a7e07247796ada3"></a> `ForwardIterator transform_if`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L226)

<a id="operand-ff85872f0d74d23"></a> `ForwardIterator transform_if`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first1, first2, stencil, result), thrust::make_zip_iterator(last1, first2, stencil, result), BinaryTransformIfFunctor{binary_op, pred}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L228)

<a id="operand-9d7d267d567e762"></a> `ForwardIterator uninitialized_copy`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_copy.inl#L52)

<a id="operand-06b95a4466897bc"></a> `ForwardIterator uninitialized_copy`。把给定操作应用到范围内每个输入。实参 `exec, begin, end, f`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_copy.inl#L68)

<a id="operand-18b65f4095358d5"></a> `ForwardIterator uninitialized_copy`。按原输入范围次序搬到目标起点。实参 `exec, first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_copy.inl#L83)

<a id="operand-17ca27ed4d5c6bd"></a> `ForwardIterator uninitialized_copy_n`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_copy.inl#L97)

<a id="operand-5ba6a60cbb0fbe8"></a> `ForwardIterator uninitialized_copy_n`。复制从源起点开始的指定数量元素。实参 `exec, first, n, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_copy.inl#L123)

<a id="operand-b1cc85fd0c55e13"></a> `ForwardIterator uninitialized_fill_n`。从目标起点填充指定数量。实参 `exec, first, n, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L58)

<a id="operand-ee07a63a41f1123"></a> `ForwardIterator unique`。将相邻相等的元素压缩成一项。实参 `exec, first, last, ::cuda::std::equal_to<InputType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L37)

<a id="operand-626859cd326cacf"></a> `ForwardIterator upper_bound`。定位首个大于目标值的元素。实参 `exec, begin, end, value, ::cuda::std::less<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L204)

<a id="operand-8028952f6ee20e9"></a> `ForwardIterator2 swap_ranges`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/swap_ranges.inl#L50)

<a id="operand-ff9dc5d530dd1c4"></a> `ForwardIterator2 swap_ranges`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first1, first2), thrust::make_zip_iterator(last1, first2), detail::swap_pair_elements()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/swap_ranges.inl#L52)

<a id="operand-223d5c52c617b41"></a> `FusedAddRMSNormKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L235)

<a id="operand-80549f0fc22d100"></a> `FusedAddRMSNormKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L284)

<a id="operand-a8e8ffcde540efb"></a> `FusedAddRMSNormKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L285)

<a id="operand-84849fa8ca0004f"></a> `FusedAddRMSNormKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L286)

<a id="operand-27e3375a162b9ae"></a> `FusedAddRMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L303)

<a id="operand-b7c4a9b5d5c5a27"></a> `FusedAddRMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L308)

<a id="operand-6e934b4f51e85ce"></a> `FusedAddRMSNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L373)

<a id="operand-2def8f8c40341ad"></a> `FusedAddRMSNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tRrR, dtype=mR.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L374)

<a id="operand-ec1c9f11330103b"></a> `FusedAddRMSNormKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L396)

<a id="operand-8a599c6a6ea3f22"></a> `FusedAddRMSNormKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L399)

<a id="operand-c7819260ecb96f3"></a> `FusedAddRMSNormKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L400)

<a id="operand-b87b06caee58bde"></a> `FusedAddRMSNormKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L415)

<a id="operand-33e87359a253965"></a> `FusedAddRMSNormQuantKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L552)

<a id="operand-6eda254e3d21f69"></a> `FusedAddRMSNormQuantKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L606)

<a id="operand-228b3c5872ea647"></a> `FusedAddRMSNormQuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L607)

<a id="operand-26b58f929457bdf"></a> `FusedAddRMSNormQuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L608)

<a id="operand-ffd6342bb7f77a1"></a> `FusedAddRMSNormQuantKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L625)

<a id="operand-e310c068dce1374"></a> `FusedAddRMSNormQuantKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L630)

<a id="operand-83eb8d6a0d541b3"></a> `FusedAddRMSNormQuantKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L695)

<a id="operand-4f32a6eb20f678d"></a> `FusedAddRMSNormQuantKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tRrR, dtype=mR.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L696)

<a id="operand-968e7a1e8828420"></a> `FusedAddRMSNormQuantKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L718)

<a id="operand-30588289155ed65"></a> `FusedAddRMSNormQuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L721)

<a id="operand-83f7e574cd9b642"></a> `FusedAddRMSNormQuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L722)

<a id="operand-83705675566504a"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L758)

<a id="operand-e2f59a74d516b16"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L774)

<a id="operand-37f5f8e7bc3d8c4"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L793)

<a id="operand-668a40ba426a6fd"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L809)

<a id="operand-9ab405def569783"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L826)

<a id="operand-cca10c166aa7996"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L842)

<a id="operand-f25b6f98ac81c5c"></a> `FusedAddRMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L859)

<a id="operand-d4163cd4782af52"></a> `FusedAddRMSNormQuantKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L870)

<a id="operand-5fdefbbf1a89f89"></a> `GroupedGemm.run`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `A[i].shape[0], B[i].shape[1], A[i].shape[1]`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/op/gemm_grouped.py#L240)

<a id="operand-3d37f819bd0fe5c"></a> `GroupedGemm.run`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `A[i].shape[0], B[i].shape[1], A[i].shape[1]`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/python/cutlass_cppgen/op/gemm_grouped.py#L245)

<a id="operand-3b004cfbdc65b66"></a> `GroupedGemm.run`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `A[i].shape[0], B[i].shape[1], A[i].shape[1]`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/python/cutlass_cppgen/op/gemm_grouped.py#L245)

<a id="operand-60cb650244e90d9"></a> `InputIterator find_if`。按需对被解引用的底层值应用 unary 函子。实参 `Predicate, InputIterator, bool`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L83)

<a id="operand-f848e83b5291553"></a> `InputIterator find_if`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L84)

<a id="operand-205eb9450ead4dc"></a> `InputIterator find_if`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L85)

<a id="operand-95fe2337ff9321f"></a> `InputIterator find_if`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L88)

<a id="operand-f5fee626161fd88"></a> `InputIterator find_if`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L88)

<a id="operand-668ae7983bf7ff8"></a> `InputIterator find_if`。以当前初始值和运算归约输入范围。实参 `exec, interval_begin, interval_end, result_type(false, interval_end - begin), find_if_functor<result_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/find.inl#L101)

<a id="operand-cc570ca7eaa6a46"></a> `LayerNormKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L137)

<a id="operand-776f053b33154aa"></a> `LayerNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L169)

<a id="operand-3e5e561c8ef64cc"></a> `LayerNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L185)

<a id="operand-33a0b87f5d40a97"></a> `LayerNormKernel.kernel`。计算倒平方根。实参 `variance + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L221)

<a id="operand-6685e05de6f3176"></a> `LayerNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `gamma_reg, dtype=Float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L230)

<a id="operand-0c0e629e7e73923"></a> `LayerNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `beta_reg, dtype=Float32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L231)

<a id="operand-06db0b43a2ef38f"></a> `LayerNormKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/layernorm.py#L256)





<a id="operand-67102defc4f8bf7"></a> `MXFP4QuantizeLinearKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L237)

<a id="operand-e9303021546b835"></a> `MXFP4QuantizeLinearKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L363)

<a id="operand-bf68f4915bd3014"></a> `MXFP4QuantizeSwizzledKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L480)

<a id="operand-a9254af28fcc62d"></a> `MXFP4QuantizeSwizzledKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L782)

<a id="operand-c9f7c14ef829841"></a> `MXFP8QuantizeLinearKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L233)

<a id="operand-7961baa79b52053"></a> `MXFP8QuantizeLinearKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L330)

<a id="operand-52547fd951970ee"></a> `MXFP8QuantizeSwizzledKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L458)

<a id="operand-af6875146e64f11"></a> `MXFP8QuantizeSwizzledKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L731)

<a id="operand-e819cda2e11e9bf"></a> `Matches`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `!empty() && "empty matcher"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L55)

<a id="operand-25cadcbab97b5bd"></a> `MathInstructionDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/tools/library/include/cutlass/library/descriptions.h#L66)

<a id="operand-4d758ac7e80c282"></a> `MathInstructionDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/include/cutlass/library/descriptions.h#L66)

<a id="operand-e8521a368eabdc5"></a> `MathInstructionDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/include/cutlass/library/descriptions.h#L66)

<a id="operand-b3e72aa26e39001"></a> `MathInstructionDescription`。以 M、N、K 顺序保存 GEMM 的三维坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/tools/library/include/cutlass/library/descriptions.h#L66)

<a id="operand-10e0d1fcb0697a4"></a> `MatrixInverse64x64.__init__`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=3, num_threads=cuda_core_threads`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L65)

<a id="operand-22cf01bb2d2d6a8"></a> `MatrixInverse64x64.load_row_mat8x8`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L176)

<a id="operand-4c34a2be6bde34c"></a> `MatrixInverse64x64.store_row_mat8x8`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/inv.py#L196)

<a id="operand-89f1de0b2471c10"></a> `Merge`。合并两段已排序范围。实参 `A.begin(), A.end(), B.begin(), B.end(), C.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/set_operations.cu#L53)

<a id="operand-6148ec416d10a2f"></a> `NVFP4QuantizeLinearKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L228)

<a id="operand-024353b9ccf3cf2"></a> `NVFP4QuantizeLinearKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L288)

<a id="operand-125c1e72ea69e8b"></a> `NVFP4QuantizePerTokenKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L715)

<a id="operand-1e14bde843a983c"></a> `NVFP4QuantizePerTokenKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L796)

<a id="operand-fdad15a41ce4814"></a> `NVFP4QuantizeSwizzledKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L405)

<a id="operand-ef23c9382955dbe"></a> `NVFP4QuantizeSwizzledKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L584)

<a id="operand-924aa2b0466ae0b"></a> `NVFP4QuantizeTMAKernel.__call__`。组合外/内布局及偏移形成新的坐标映射。实参 `smem_swizzle, 0, smem_outer_single`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L999)

<a id="operand-5ecd1b3cca34722"></a> `NVFP4QuantizeTMAKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1087)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
