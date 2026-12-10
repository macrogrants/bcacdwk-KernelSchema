# PORTABLE · 算法实参和分发对象（16）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-5462bd365ccacbb"></a> `NVFP4QuantizeTMAKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/nvfp4_quantize.py#L1322)

<a id="operand-993404105c6374b"></a> `OutputIterator adjacent_difference`。计算相邻输入的差。实参 `exec, first, last, result, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/adjacent_difference.inl#L32)

<a id="operand-be38ad196c01890"></a> `OutputIterator adjacent_difference`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, input_copy.begin() + 1, input_copy.end(), input_copy.begin(), result + 1, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/adjacent_difference.inl#L58)

<a id="operand-d2d0ba3d869cc6a"></a> `OutputIterator copy`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, first, last, result, ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy.inl#L31)

<a id="operand-d4c30169c9568b9"></a> `OutputIterator copy_if`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, stencil, stencil + n, predicates.begin(), thrust::detail::predicate_to_integral<Predicate, IndexType>{pred}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy_if.inl#L54)

<a id="operand-94767b8962a4f1e"></a> `OutputIterator copy_if`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `exec, predicates.begin(), predicates.end(), scatter_indices.begin(), static_cast<IndexType>(0), ::cuda::std::plus<IndexType>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy_if.inl#L59)

<a id="operand-e9b098b24fc3c8e"></a> `OutputIterator copy_if`。只将满足谓词的元素转入输出范围。实参 `exec, first, last, first, result, pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy_if.inl#L89)

<a id="operand-77b3eb2dba23aa9"></a> `OutputIterator copy_n`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/copy.inl#L43)

<a id="operand-f4aac6c15b10d5a"></a> `OutputIterator exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `exec, first, last, result, ValueType{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan.h#L48)

<a id="operand-f0e17be3e3833c5"></a> `OutputIterator exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `exec, first, last, result, init, ::cuda::std::plus<>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan.h#L60)

<a id="operand-c699f5ffb20b884"></a> `OutputIterator exclusive_scan_by_key`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, first1, last1 - 1, first1 + 1, flags.begin() + 1, ::cuda::std::not_fn(binary_pred)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L193)

<a id="operand-1ca931e99f8d5de"></a> `OutputIterator fill_n`。从目标起点填充指定数量。实参 `select_system(system), first, n, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/fill.inl#L81)

<a id="operand-2879a654d25377c"></a> `OutputIterator gather`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, thrust::make_permutation_iterator(input_first, map_first), thrust::make_permutation_iterator(input_first, map_last), result, ::cuda::std::identity{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/gather.inl#L32)

<a id="operand-9295264bd305f74"></a> `OutputIterator inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `exec, first, last, result, ::cuda::std::plus<>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan.h#L30)

<a id="operand-41b8ce194d7d5dd"></a> `OutputIterator inclusive_scan_by_key`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, first1, last1 - 1, first1 + 1, flags.begin() + 1, ::cuda::std::not_fn(binary_pred)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/scan_by_key.inl#L104)

<a id="operand-78cc7c3ec61c550"></a> `OutputIterator lower_bound`。定位首个不小于目标值的元素。实参 `exec, begin, end, values_begin, values_end, output, ::cuda::std::less<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L251)

<a id="operand-fb360ee0678ab2e"></a> `OutputIterator merge`。合并两段已排序范围。实参 `exec, first1, last1, first2, last2, result, ::cuda::std::less<value_type>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.inl#L53)

<a id="operand-01fbe1b8f7d6f4d"></a> `OutputIterator remove_copy_if`。只将满足谓词的元素转入输出范围。实参 `exec, first, last, stencil, result, ::cuda::std::not_fn(pred)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/remove.inl#L103)

<a id="operand-059fbf99d068b2b"></a> `OutputIterator reverse_copy`。按原输入范围次序搬到目标起点。实参 `exec, ::cuda::std::reverse_iterator{last}, ::cuda::std::reverse_iterator{first}, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reverse.inl#L49)

<a id="operand-8a9b820ab55c6c6"></a> `OutputIterator transform`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L110)

<a id="operand-d0362d06e47bbe3"></a> `OutputIterator transform`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first, result), thrust::make_zip_iterator(last, result), UnaryTransformFunctor{op}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L112)

<a id="operand-f765935a87aaa5b"></a> `OutputIterator transform`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L136)

<a id="operand-c04dab173bcf1d5"></a> `OutputIterator transform`。把给定操作应用到范围内每个输入。实参 `exec, thrust::make_zip_iterator(first1, first2, result), thrust::make_zip_iterator(last1, first2, result), BinaryTransformFunctor{op}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L138)

<a id="operand-ea97d82a085173e"></a> `OutputIterator transform_exclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L92)

<a id="operand-0b0bd37526f6bcc"></a> `OutputIterator transform_exclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L93)

<a id="operand-c2381ddacb4810f"></a> `OutputIterator transform_exclusive_scan`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `exec, _first, _last, result, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L95)

<a id="operand-b01ea7a23326146"></a> `OutputIterator transform_inclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L43)

<a id="operand-49fddb30e02d99a"></a> `OutputIterator transform_inclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L44)

<a id="operand-e97c219caa530aa"></a> `OutputIterator transform_inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `exec, _first, _last, result, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L46)

<a id="operand-3fc491eb65f06c9"></a> `OutputIterator transform_inclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L68)

<a id="operand-c85a715971cebd0"></a> `OutputIterator transform_inclusive_scan`。按需对被解引用的底层值应用 unary 函子。实参 `UnaryFunction, InputIterator, ValueType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L69)

<a id="operand-930930420aea6fd"></a> `OutputIterator transform_inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `exec, _first, _last, result, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform_scan.inl#L71)

<a id="operand-fd513c4f6a795b8"></a> `OutputIterator transform_n`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, first, first + count, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L245)

<a id="operand-34488436f220968"></a> `OutputIterator transform_n`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `exec, first1, first1 + count, first2, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L268)

<a id="operand-758a4702b5295e8"></a> `OutputIterator unique_copy`。只将满足谓词的元素转入输出范围。实参 `exec, first, last, stencil.begin(), output, _1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L74)

<a id="operand-42dc345d42beb97"></a> `OutputIterator upper_bound`。定位首个大于目标值的元素。实参 `exec, begin, end, values_begin, values_end, output, ::cuda::std::less<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L280)

<a id="operand-c6a84cffb4df67f"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L386)

<a id="operand-8048fcae3f57e35"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(K, K))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L391)

<a id="operand-93c628bc7038ffd"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(row, K))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L396)

<a id="operand-0bf2b6fc74685fa"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(row, col))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L401)

<a id="operand-32513ca60103de1"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(row, row))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L405)

<a id="operand-245a98d9fa3a73e"></a> `PDPOTRF`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L409)

<a id="operand-31f8914a6270202"></a> `PDTRSM`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(k, k))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L445)

<a id="operand-f516ff81fd3a753"></a> `PDTRSM`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(m, k))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L452)

<a id="operand-f5e21d8810a8530"></a> `PDTRSM`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(B.mt - k - 1, B.mt - k - 1))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L468)

<a id="operand-e993e9f2d4caf41"></a> `PDTRSM`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(A.get_preferred_devid(B.mt - k - 1, B.mt - 1 - m))`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L475)

<a id="operand-86425f62e9bdb9b"></a> `PDTRSM`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L489)

<a id="operand-7173a4646a1b12e"></a> `PersistentDenseGemmKernel.__call__`。按 A 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `a_op, a, a_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if a.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L518)

<a id="operand-be797ce8114ef13"></a> `PersistentDenseGemmKernel.__call__`。按 B 操作数的 global/shared 布局及 MMA 分片构造 TMA atom。实参 `b_op, b, b_smem_layout, self.mma_tiler, tiled_mma, self.cluster_layout_vmnk.shape, internal_type=cutlass.TFloat32 if b.element_type is cutlass.Float32 else None`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L535)

<a id="operand-90f0ad9852e7ec5"></a> `PersistentDenseGemmKernel.epilogue`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1276)

<a id="operand-af6f7afab498df2"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。通过已提交 store 组完成协议控制 epilogue 输出缓冲复用。实参 `num_stages=self.num_c_stage, producer_group=c_producer_group`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1147)

<a id="operand-77c0c7cf5583e57"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.epilog_sync_bar_id, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1151)

<a id="operand-7a9cbfef1aa3182"></a> `PersistentDenseGemmKernel.epilogue_tma_store`。在指定 scope 的两个访问 proxy 间建立顺序。实参 `cute.arch.ProxyKind.async_shared, space=cute.arch.SharedSpace.shared_cta`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L1211)

<a id="operand-fc6613491895bcf"></a> `PersistentDenseGemmKernel.kernel`。取得本 CTA 在 cluster 中的坐标。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L633)

<a id="operand-10c7945c8133453"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_alloc_sync_bar_id, num_threads=32 * len((self.mma_warp_id, *self.epilog_warp_id))`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L690)

<a id="operand-eb9c8b7f2cc70c0"></a> `PersistentDenseGemmKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=self.tmem_dealloc_sync_bar_id, num_threads=32 * len(self.epilog_warp_id)`。 [源中调用或条件](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/persistent-kernels/full/dense_gemm_persistent_prefetch.py#L696)









<a id="operand-a7162c3c6aa84c8"></a> `QKRMSNormKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L527)

<a id="operand-0faf15c743f2253"></a> `QKRMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L580)

<a id="operand-b92cf49ab22c242"></a> `QKRMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L585)

<a id="operand-d2038d701a4f8b8"></a> `QKRMSNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L641)

<a id="operand-8f59312e0de2c3e"></a> `QKRMSNormKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L654)

<a id="operand-93b91f4664bd712"></a> `QKRMSNormKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L676)

<a id="operand-307963c52c514f3"></a> `RMSNormKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L251)

<a id="operand-81283af9de36ea7"></a> `RMSNormKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L295)

<a id="operand-3e71b0d9925d692"></a> `RMSNormKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L296)

<a id="operand-6213ebd4d84009b"></a> `RMSNormKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L297)

<a id="operand-3b968e4ea5762ca"></a> `RMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L314)

<a id="operand-90126e030e35a78"></a> `RMSNormKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L319)

<a id="operand-27cca2ca2555e30"></a> `RMSNormKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L376)

<a id="operand-5362b5c2096b624"></a> `RMSNormKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L389)

<a id="operand-af60acc3100ed21"></a> `RMSNormKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L392)

<a id="operand-ea175edd9f00c15"></a> `RMSNormKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L393)

<a id="operand-6ca37bdb01763c9"></a> `RMSNormKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L414)

<a id="operand-57d45578756b90e"></a> `RMSNormQuantKernel.kernel`。等待先行依赖 grid 的相应执行阶段。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L805)

<a id="operand-75b18c7568b0863"></a> `RMSNormQuantKernel.kernel`。对 mbarrier 初始化与后续观察建立所需的排序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L854)

<a id="operand-1c8634f7324cec4"></a> `RMSNormQuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L855)

<a id="operand-514915764619baa"></a> `RMSNormQuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L856)

<a id="operand-829a9917a849545"></a> `RMSNormQuantKernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L872)

<a id="operand-0811079dee8ac40"></a> `RMSNormQuantKernel.kernel`。构造按该初值或参照布局的输入张量，保留显式形状、device 与 dtype。实参 `tXrX, dtype=mX.element_type`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L923)

<a id="operand-bda39c316a8a86d"></a> `RMSNormQuantKernel.kernel`。计算倒平方根。实参 `mean_sq + eps, fastmath=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L936)

<a id="operand-63a8218dca477ca"></a> `RMSNormQuantKernel.kernel`。以 relaxed 形式到达 cluster barrier，所需可见性另按相应语义安排。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L939)

<a id="operand-610081faa51fe18"></a> `RMSNormQuantKernel.kernel`。等待与本 cluster barrier 对应的到达。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L940)

<a id="operand-c88dcfba395ceb5"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L983)

<a id="operand-e92417a645bec19"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L999)

<a id="operand-da936fbdfe2e82e"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1018)

<a id="operand-8b74c434f639ac8"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1034)

<a id="operand-907dec4f2d5dd28"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1051)

<a id="operand-6fd1456f74ef0cc"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col_e)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1067)

<a id="operand-2e335577df7a4ff"></a> `RMSNormQuantKernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `(Int64(actual_row), Int32(abs_col)), mY.layout`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1084)

<a id="operand-e697f8c3ceed1c8"></a> `RMSNormQuantKernel.kernel`。允许依赖的后续 grid 在协议允许时开始启动。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/rmsnorm.py#L1095)

<a id="operand-7f069e9c92c939e"></a> `RayAll2AllWorker.run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0, 1, 2, 3, 4, 5], dtype=torch.int64, device=self.device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L62)

<a id="operand-3d4c4dcd02c478c"></a> `RayAll2AllWorker.run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[10, 11, 12, 13, 14, 15, 16, 17, 18], dtype=torch.int64, device=self.device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L66)

<a id="operand-2bf9a272bbc1ea4"></a> `RayAll2AllWorker.run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[20, 21, 22, 23, 24], dtype=torch.int64, device=self.device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L72)

<a id="operand-8d124b7ac1bda99"></a> `RayAll2AllWorker.run`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[30, 31, 32, 33, 34, 35, 36], dtype=torch.int64, device=self.device`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/others/pytorch/distributed/test_all_to_all_single_ray.py#L76)

<a id="operand-daab785c33e5ce4"></a> `Run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `pipe_res != -1 && "failed to create pipe"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L189)

<a id="operand-272d37f124c79a6"></a> `Run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `pipe_res != -1 && "failed to create pipe"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L191)

<a id="operand-9aa77ed447fabcd"></a> `Run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `child_pid != -1 && "failed to fork a process to perform a death test"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L193)

<a id="operand-0f9128e53fd78b4"></a> `Run`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `false && "unreachable"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L198)

<a id="operand-7ae1654c16362aa"></a> `RunForParent`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `result != -1 && "there is no child process to wait for"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/check_assertion.h#L269)



<a id="operand-eedb13026fd2432"></a> `Runner::Runner`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `!mPassingConfigs.empty(), "No compatible configs found for the fp8 block scale MoE runner."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L634)

<a id="operand-10fc97bf344b310"></a> `Runner::getDefaultValidConfigIndex`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `it != mPassingConfigs.end(), "No compatible configs found for the block scale MoE runner."`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L751)

<a id="operand-7ec22ee28b8d8a9"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `topK <= 22, "For DeepSeek routing method, must have topK <= 22"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L147)

<a id="operand-af1092eb7898acc"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `topkGroup <= 4, "For DeepSeek routing method, must have topkGroup <= 4"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L148)

<a id="operand-cd951c5cd69df37"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `topK == 1, "For Llama routing method, must have topK == 1"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L189)

<a id="operand-cac5e7acd5f8d59"></a> `Runner::run`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `false, "Unimplemented routing method ", serializeMoeRoutingMethodType(routingMethodType), " of enum ", (int)routingMethodType`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_runner.cu#L312)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
