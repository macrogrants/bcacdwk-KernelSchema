# PORTABLE · 算法实参和分发对象（58）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-7120fb8a06a4828"></a> `value`。在断言启用情况下检查传入布尔条件。实参 `value % align == 0, "aligned_size_t must be constructed with a size that is a multiple of the alignment"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/aligned_size.h#L42)

<a id="operand-7d46ecde8d72e2b"></a> `vector_base<T, Alloc>::copy_insert`。按原输入范围次序搬到目标起点。实参 `first, last, position`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L727)

<a id="operand-f2cab5232c146ab"></a> `vector_base<T, Alloc>::copy_insert`。按原输入范围次序搬到目标起点。实参 `first, mid, position`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L747)

<a id="operand-e2a74337993011f"></a> `vector_base<T, Alloc>::fill_assign`。用给定值填充整个目标范围。实参 `begin(), end(), x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1071)

<a id="operand-5751dde56e6fe3c"></a> `vector_base<T, Alloc>::fill_assign`。从目标起点填充指定数量。实参 `begin(), n, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1082)

<a id="operand-e42a91872ada40c"></a> `vector_base<T, Alloc>::fill_insert`。从目标起点填充指定数量。实参 `position, n, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L905)

<a id="operand-fcae7d5deef037b"></a> `vector_base<T, Alloc>::fill_insert`。用给定值填充整个目标范围。实参 `position, old_end, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L922)

<a id="operand-521c03cc0f2e135"></a> `vector_base<T, Alloc>::range_assign`。按原输入范围次序搬到目标起点。实参 `first, last, begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1005)

<a id="operand-e3a52aae8e28f3e"></a> `vector_base<T, Alloc>::range_assign`。按原输入范围次序搬到目标起点。实参 `first, mid, begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1024)

<a id="operand-7bd9ef44521b55a"></a> `vector_base<T, Alloc>::resize`。在嵌套 layout/shape 的指定层级增加 mode。实参 `new_size - size()`。 模板 `/* SkipInit = */ ::cuda::std::is_trivially_constructible_v<T>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L331)

<a id="operand-9082e4aa9afb021"></a> `vector_equal`。按元素比较给定的两个范围。实参 `first1, last1, first2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1136)

<a id="operand-db7290c5b7f194b"></a> `vector_equal`。按元素比较给定的两个范围。实参 `rng1.begin(), rng1.end(), rng2.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/vector_base.inl#L1158)

<a id="operand-d8839757cfd1ec5"></a> `vector_to_pgm`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `static_cast<int>(t.size()) == m * n && "Vector size does not match image dims."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/discrete_voronoi.cu#L153)

<a id="operand-67621bf3a81bb8e"></a> `verify_pairs_consistency`。按元素比较给定的两个范围。实参 `keys_out.cbegin(), keys_out.cend(), permutation_it`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L125)

<a id="operand-7011c7c9f6dda14"></a> `verify_stream_green_context`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuStreamGetGreenCtx(CUstream(stream), &stream_cugc)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L27)

<a id="operand-8425a6f2a3bc0e1"></a> `verify_stream_green_context`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&stream_green_primary, stream_cugc)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L37)

<a id="operand-de09ac8206a389f"></a> `verify_stream_green_context`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(stream_green_primary, &stream_ctxId)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L38)

<a id="operand-523c4977a7c9d05"></a> `verify_stream_green_context`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&expected_green_primary, expected_g_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L40)

<a id="operand-374a8dcda3b60a6"></a> `verify_stream_green_context`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(expected_green_primary, &expected_ctxId)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L41)

<a id="operand-c01cf4ee9833829"></a> `verify_unique_indices`。统计满足谓词的输入数。实参 `thrust::make_counting_iterator(size_t{0}), thrust::make_counting_iterator(num_items - 1), flag_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_segmented_topk_pairs.cu#L145)

<a id="operand-40482a0b2576e82"></a> `wait`。在断言启用情况下检查传入布尔条件。实参 `__ev.get() != nullptr, "cuda::stream_ref::wait invalid event passed"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/stream_ref.h#L194)

<a id="operand-01a73bcd19de4c7"></a> `wait`。在断言启用情况下检查传入布尔条件。实参 `__stream != ::cuda::__invalid_stream(), "cuda::stream_ref::wait invalid stream passed"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/stream_ref.h#L209)

<a id="operand-27f219df75243d7"></a> `warp_match_all`。在断言启用情况下检查传入布尔条件。实参 `__lane_mask != lane_mask::none(), "lane_mask must be non-zero"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_match_all.h#L43)

<a id="operand-1ff62e9a7fa9061"></a> `warp_match_all`。向上取整的商计算 tile/block 数，最后一块可能不满。实参 `sizeof(_Up), sizeof(uint32_t)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/warp_match_all.h#L44)

<a id="operand-ed64f1fa7ef9e8e"></a> `word_count`。按所选算术组成内积。实参 `input.begin(), input.end() - 1, input.begin() + 1, 0, cuda::std::plus<int>{}, is_word_start`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/word_count.cu#L37)

<a id="operand-b433e3e258ae761"></a> `xmlAlloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&mem, xmlMemSize(maxNodes)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/xml.h#L75)

<a id="operand-aff99ea6f10f93d"></a> `zip_iterator<::cuda::std::tuple<Iterators...>> make_zip_iterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `::cuda::std::tuple<Iterators...>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/zip_iterator.h#L316)

<a id="operand-57c72e8a196e479"></a> `zip_iterator<::cuda::std::tuple<Iterators...>> make_zip_iterator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `::cuda::std::tuple<Iterators...>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/iterator/zip_iterator.h#L330)

<a id="operand-9918036e958f22e"></a> `~Runtime`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `cuLibraryUnload(lib_)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/deep_gemm/runtime.cuh#L68)

<a id="operand-3a76cd12c1a3d21"></a> `~TrackedValue`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `state != State::DESTROYED && "double-destroying an object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L65)

<a id="operand-2bfbd04386519f3"></a> `~__intrusive_queue`。在断言启用情况下检查传入布尔条件。实参 `empty(), ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/intrusive_queue.cuh#L54)

<a id="operand-60804a2bce3de3c"></a> `~localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuMemUnmap(base_ptr + offset, sz)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L309)

<a id="operand-2877f0d094803cc"></a> `~localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuMemRelease(item.alloc_handle)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L310)

<a id="operand-bb46bec9f5afc09"></a> `~localized_array`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuMemAddressFree(base_ptr, vm_total_size_bytes)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/localization/composite_slice.cuh#L313)

<a id="operand-029f299d5a98b74"></a> `原行表达式；符号 __try_get_barrier_handle, cuda::thread_scope_block, cuda::std, __empty_completion, maybe_unused, barrier, thread_scope_block, __barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/try_get_barrier_handle.h#L47)

<a id="operand-88e312f8e4fcb39"></a> `原行表达式；符号 allocate, backend_ctx_untyped, const, data_place, memory_node, std::ptrdiff_t, event_list, prereqs, override`。在断言启用情况下检查传入布尔条件。实参 `large_sz >= 0, "failed to allocate large buffer"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/allocators/cached_allocator.cuh#L254)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
