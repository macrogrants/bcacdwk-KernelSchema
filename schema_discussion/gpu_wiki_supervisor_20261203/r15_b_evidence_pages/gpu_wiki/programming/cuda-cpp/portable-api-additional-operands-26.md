# PORTABLE · 算法实参和分发对象（26）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-1be7da7d312be12"></a> `_Kernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=128`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L139)

<a id="operand-6fe5182413c2262"></a> `_Kernel.kernel`。选择该 TMEM 读、写或共享内存搬运 atom；名字中的访问形状与 repetition 决定每个 warp 的分片。实参 `Repetition(8), Pack.NONE`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L212)

<a id="operand-1639911e6bbdaba"></a> `_Kernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L222)

<a id="operand-da781ce2be09beb"></a> `_Kernel.kernel`。使用通用拷贝 atom，宽度、对齐及实际地址空间取决于 tensor 与调用实参。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_masked.py#L227)

<a id="operand-580b6bd4a7e3a62"></a> `_TestForEachWithLargeTypes`。把给定操作应用到范围内每个输入。实参 `h_data.begin(), h_data.end(), func`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L260)

<a id="operand-bdc7cf544adedaf"></a> `_TestForEachWithLargeTypes`。把给定操作应用到范围内每个输入。实参 `d_data.begin(), d_data.end(), func`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/for_each.cu#L261)

<a id="operand-650408b27f0a70b"></a> `_TestReduceWithLargeTypes`。以当前初始值和运算归约输入范围。实参 `h_data.begin(), h_data.end(), FixedVector<T, N>(T{0})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_large.cu#L19)

<a id="operand-0b5d83b19e9ee2e"></a> `_TestReduceWithLargeTypes`。以当前初始值和运算归约输入范围。实参 `d_data.begin(), d_data.end(), FixedVector<T, N>(T{0})`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/reduce_large.cu#L20)

<a id="operand-f1f6abce8efb985"></a> `_TestScanWithLargeTypes`。做包含当前位置元素的前缀扫描。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L455)

<a id="operand-309abcedbe5c50d"></a> `_TestScanWithLargeTypes`。做包含当前位置元素的前缀扫描。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L456)

<a id="operand-3c99bcc51c1df89"></a> `_TestScanWithLargeTypes`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `h_input.begin(), h_input.end(), h_output.begin(), FixedVector<T, N>(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L460)

<a id="operand-a16201ad49a3ad0"></a> `_TestScanWithLargeTypes`。输出当前位置之前元素的累积值，首项取显式或默认初值。实参 `d_input.begin(), d_input.end(), d_output.begin(), FixedVector<T, N>(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/scan.cu#L461)

<a id="operand-0a72d8f1972ddeb"></a> `_TestStableSortByKeyWithLargeKeys`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L25)

<a id="operand-fcef560b80a87b5"></a> `_TestStableSortByKeyWithLargeKeys`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys.cu#L26)

<a id="operand-ab66f2410e2404f"></a> `_TestStableSortByKeyWithLargeKeysAndValues`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys_and_values.cu#L25)

<a id="operand-d5e20c2eda222e0"></a> `_TestStableSortByKeyWithLargeKeysAndValues`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_keys_and_values.cu#L26)

<a id="operand-23f7202a642557c"></a> `_TestStableSortByKeyWithLargeValues`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L34)

<a id="operand-5db19c468d26136"></a> `_TestStableSortByKeyWithLargeValues`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_vals.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L35)

<a id="operand-0c1853f0c0b2e65"></a> `_TestStableSortByKeyWithLargeValues`。保持等价 key 原序并同步重排 value。实参 `h_keys.begin(), h_keys.end(), h_vals.begin(), greater_div_10<unsigned int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L41)

<a id="operand-62fb454474c6b89"></a> `_TestStableSortByKeyWithLargeValues`。保持等价 key 原序并同步重排 value。实参 `d_keys.begin(), d_keys.end(), d_vals.begin(), greater_div_10<unsigned int>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_by_key_large_values.cu#L42)

<a id="operand-1a9ac13a4474c00"></a> `_TestStableSortWithLargeKeys`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `h_keys.begin(), h_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_large.cu#L21)

<a id="operand-c7a5caf6536c1d0"></a> `_TestStableSortWithLargeKeys`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `d_keys.begin(), d_keys.end()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/stable_sort_large.cu#L22)

<a id="operand-01281cb1125ea27"></a> `_WsSsF16Kernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=128`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L315)

<a id="operand-f3ec3d1a2cafd1d"></a> `_WsSsF16Kernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), a_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L350)

<a id="operand-dd00ae807c97bc5"></a> `_WsSsF16Kernel.kernel`。按对应 layout 将逻辑坐标映成线性偏移。实参 `((0, 0), 0, ks, 0), b_outer`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L351)

<a id="operand-55658bfc11374ba"></a> `_WsSsF16Kernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L367)

<a id="operand-766470d07a0324a"></a> `_WsSsTf32CollectorKernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=128`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L469)

<a id="operand-a4718a2be5e7d3e"></a> `_WsSsTf32CollectorKernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L498)

<a id="operand-ce8f15cc023e1e1"></a> `_WsSsTf32Kernel.kernel`。绑定 CTA 内具名 barrier 编号和参与线程数。实参 `barrier_id=2, num_threads=128`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L159)

<a id="operand-d5907bd49ca5a94"></a> `_WsSsTf32Kernel.kernel`。在 TMEM 异步读的相应视图上建立需要的先后顺序。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/tests/test_ptx_umma_ws.py#L192)

<a id="operand-232980be9c59d98"></a> `__associate_address_space(void* __ptr, [[maybe_unused]] _Property __prop)`。在断言启用情况下检查传入布尔条件。实参 `__b, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/associate_access_property.h#L66)

<a id="operand-c3f81e01224ebcb"></a> `__associate_address_space(void* __ptr, [[maybe_unused]] _Property __prop)`。在断言启用情况下检查传入布尔条件。实参 `__b, ""`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/associate_access_property.h#L72)

<a id="operand-66f5276fc48bf23"></a> `__block_elect_one`。在断言启用情况下检查传入布尔条件。实参 `blockDim.y == 1 && blockDim.z == 1, "The block must by one dimensional"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/elect_one.h#L39)

<a id="operand-924fd1733ee543a"></a> `__completion_mechanism __dispatch_memcpy_async`。在断言启用情况下检查传入布尔条件。实参 `!(__allowed_completions & uint32_t(__completion_mechanism::__mbarrier_complete_tx)), "Cannot allow mbarrier_complete_tx completion mechanism when not passing a barrier. "`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/dispatch_memcpy_async.h#L155)

<a id="operand-9fd420f576bce02"></a> `__completion_mechanism __dispatch_memcpy_async_global_to_shared`。在断言启用情况下检查传入布尔条件。实参 `__can_use_complete_tx == (nullptr != __bar_handle), "Pass non-null bar_handle if and only if can_use_complete_tx."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/dispatch_memcpy_async.h#L79)

<a id="operand-65fb8adef41edb4"></a> `__declfn`。在断言启用情况下检查传入布尔条件。实参 `false, "__declfn should never be called at runtime."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__detail/type_traits.cuh#L50)

<a id="operand-3a672f5eaebfa32"></a> `__find_index`。在范围中查找首个匹配元素。实参 `__il.begin(), __il.end(), true`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__utility/__basic_any/interfaces.h#L186)

<a id="operand-8e258f97ef1b48a"></a> `__get_execute_bulk_fn`。在断言启用情况下检查传入布尔条件。实参 `__valid_args, "internal error: predecessor results are not stored in the bulk operation state"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/task_scheduler.cuh#L328)

<a id="operand-0c54c0bfb176aa7"></a> `__get_execute_bulk_fn`。在断言启用情况下检查传入布尔条件。实参 `__valid_args, "internal error: predecessor results are not stored in the bulk operation state"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__execution/task_scheduler.cuh#L380)

<a id="operand-6233ec88df8b52f"></a> `__is_local_smem_barrier`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/is_local_smem_barrier.h#L41)

<a id="operand-b83d67cfc0a7206"></a> `__ptr_in_range_device`。在断言启用情况下检查传入布尔条件。实参 `__end_ptr >= __start_ptr, "__ptr_in_range_device: __end must be greater than __start"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ptr_in_range.h#L66)

<a id="operand-7e4c075b12fdfb8"></a> `__ptr_in_range_host`。在断言启用情况下检查传入布尔条件。实参 `::std::greater_equal<>{}(__end, __start), "__ptr_in_range_host: __end must be greater than __start"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ptr_in_range.h#L51)

<a id="operand-5fc4f88e2ec8873"></a> `__ptr_ranges_overlap_device`。在断言启用情况下检查传入布尔条件。实参 `__lhs_start_ptr <= __lhs_end_ptr, "lhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L46)

<a id="operand-42bd75a10154627"></a> `__ptr_ranges_overlap_device`。在断言启用情况下检查传入布尔条件。实参 `__rhs_start_ptr <= __rhs_end_ptr, "rhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L47)

<a id="operand-1e51bcb7835a34a"></a> `__ptr_ranges_overlap_host`。在断言启用情况下检查传入布尔条件。实参 `::std::less_equal<>{}(__lhs_begin, __lhs_end), "lhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L57)

<a id="operand-7a9da34418ee772"></a> `__ptr_ranges_overlap_host`。在断言启用情况下检查传入布尔条件。实参 `::std::less_equal<>{}(__rhs_begin, __rhs_end), "rhs range is invalid"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memory/ranges_overlap.h#L58)

<a id="operand-0a52454771ff03a"></a> `__shfl_sync_checks`。在断言启用情况下检查传入布尔条件。实参 `__lane_mask & (1u << ::cuda::ptx::get_sreg_laneid()), "lane_mask must contain the current lane"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/shfl_sync.h#L86)

<a id="operand-6f2ad52abdab42f"></a> `__shfl_sync_checks`。在断言启用情况下检查传入布尔条件。实参 `__lane_idx_offset < 32, "the lane index or offset must be less than the warp size"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/shfl_sync.h#L89)

<a id="operand-f8aac7df832352c"></a> `__shfl_sync_checks`。在断言启用情况下检查传入布尔条件。实参 `(__clamp_segmask &#124; 0b1111100011111) == 0b1111100011111, "clamp value + segmentation mask must use the bit positions [0:4] and [8:12]"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/shfl_sync.h#L91)

<a id="operand-2f404b6a3f51c2e"></a> `__shfl_sync_checks`。在断言启用情况下检查传入布尔条件。实参 `::cuda::ptx::__shfl_sync_dst_lane(__shfl_mode, __lane_idx_offset, __clamp_segmask) & __lane_mask, "the destination lane must be a member of the lane mask"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__ptx/instructions/shfl_sync.h#L93)

<a id="operand-e257d142428c07d"></a> `__try_get_barrier_handle(barrier<_Sco, _CompF>&)`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/try_get_barrier_handle.h#L39)

<a id="operand-9eac02da65508a6"></a> `_compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1036)

<a id="operand-4e984a61a6917a9"></a> `_compile`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/gpu_pipe_microbench.py#L453)

<a id="operand-d83dd6934821e6d"></a> `_compile_block_permute`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/microbenchmarks/global_memory_coalescing.py#L1157)

<a id="operand-0f74dc9b3206d9d"></a> `_compile_block_scaled_gemm`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/gemm/gemm_base.py#L4569)

<a id="operand-db26c8ce211bcf6"></a> `_compile_scale_by_complex`。为编译或测试构造张量描述。实参 `Complex64, (batch_sym, n), stride=(n, 1), assumed_align=8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L70)

<a id="operand-5c400cbc3ec83e3"></a> `_compile_scale_by_complex`。为编译或测试构造张量描述。实参 `Complex64, (batch_sym, n), stride=(n, 1), assumed_align=8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L73)

<a id="operand-ece2f1123169aef"></a> `_compile_scale_by_complex`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L81)

<a id="operand-7d85bfc65e1863d"></a> `_compile_smem_roundtrip`。为编译或测试构造张量描述。实参 `Complex64, (batch_sym, _SMEM_BLOCK_ELEMS), stride=(_SMEM_BLOCK_ELEMS, 1), assumed_align=8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L152)

<a id="operand-0b5c5560980ceea"></a> `_compile_smem_roundtrip`。为编译或测试构造张量描述。实参 `Complex64, (batch_sym, _SMEM_BLOCK_ELEMS), stride=(_SMEM_BLOCK_ELEMS, 1), assumed_align=8`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L158)

<a id="operand-d7edf4a6d88881f"></a> `_compile_smem_roundtrip`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/tests/test_complex.py#L168)

<a id="operand-3b12983658ecf59"></a> `_define_kernels.kda_kernel_large_batch`。计算自然指数。实参 `cutlass.Float32(A_log[i_hv])`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L858)

<a id="operand-fd51c1edb587e67"></a> `_define_kernels.kda_kernel_large_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_exp_A, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L859)

<a id="operand-bdef133d222ccc7"></a> `_define_kernels.kda_kernel_large_batch`。计算自然指数。实参 `beta_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L867)

<a id="operand-31f0cd09f36deda"></a> `_define_kernels.kda_kernel_large_batch`。计算自然指数。实参 `-r_exp_A * softplus_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L873)

<a id="operand-68ea6f2f75a10b7"></a> `_define_kernels.kda_kernel_large_batch`。计算自然指数。实参 `-r_b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L878)

<a id="operand-6436aa19c516065"></a> `_define_kernels.kda_kernel_large_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L879)

<a id="operand-f5278d5b910d240"></a> `_define_kernels.kda_kernel_large_batch`。计算倒平方根。实参 `local_sum_q + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L911)

<a id="operand-623751cebd673f0"></a> `_define_kernels.kda_kernel_large_batch`。计算倒平方根。实参 `local_sum_k + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L912)

<a id="operand-e53dff213608266"></a> `_define_kernels.kda_kernel_large_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L970)

<a id="operand-2a6f16193e52ac6"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算自然指数。实参 `cutlass.Float32(A_log[i_hv])`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1073)

<a id="operand-04051d5b5e212ba"></a> `_define_kernels.kda_kernel_large_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_exp_A, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1074)

<a id="operand-77ec9bdc5635199"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算自然指数。实参 `beta_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1082)

<a id="operand-4724109b9d0c45a"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算自然指数。实参 `-r_exp_A * softplus_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1088)

<a id="operand-f898440b58d6640"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算自然指数。实参 `-r_b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1093)

<a id="operand-999cf949c6166d1"></a> `_define_kernels.kda_kernel_large_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1094)

<a id="operand-b6c0514d67499d8"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算倒平方根。实参 `local_sum_q + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1126)

<a id="operand-a3fc4d6ed755ee8"></a> `_define_kernels.kda_kernel_large_batch_varlen`。计算倒平方根。实参 `local_sum_k + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1127)

<a id="operand-215a493f20f15aa"></a> `_define_kernels.kda_kernel_large_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L1185)

<a id="operand-a381c91129bfed8"></a> `_define_kernels.kda_kernel_small_batch`。计算倒平方根。实参 `sum_q_partial + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L400)

<a id="operand-8ac08835c142265"></a> `_define_kernels.kda_kernel_small_batch`。计算倒平方根。实参 `sum_k_partial + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L401)

<a id="operand-0e744dd8803768a"></a> `_define_kernels.kda_kernel_small_batch`。计算自然指数。实参 `cutlass.Float32(A_log[i_hv])`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L425)

<a id="operand-bbebd3efeceb4a6"></a> `_define_kernels.kda_kernel_small_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_exp_A, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L426)

<a id="operand-225ebd84bb7a89c"></a> `_define_kernels.kda_kernel_small_batch`。计算自然指数。实参 `beta_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L434)

<a id="operand-882ff37ce5d2f5d"></a> `_define_kernels.kda_kernel_small_batch`。计算自然指数。实参 `-r_exp_A * softplus_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L440)

<a id="operand-855186c9a9f2ad4"></a> `_define_kernels.kda_kernel_small_batch`。计算自然指数。实参 `-r_b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L448)

<a id="operand-d8975a0169fa557"></a> `_define_kernels.kda_kernel_small_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L449)

<a id="operand-8b6dda4966f5da7"></a> `_define_kernels.kda_kernel_small_batch`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L515)

<a id="operand-b85372b567a0889"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算自然指数。实参 `cutlass.Float32(A_log[i_hv])`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L630)

<a id="operand-dd795e02cd2bb85"></a> `_define_kernels.kda_kernel_small_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_exp_A, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L631)

<a id="operand-69ec78564270349"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算自然指数。实参 `beta_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L639)

<a id="operand-e0ab26ec9378f55"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算自然指数。实参 `-r_exp_A * softplus_x`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L645)

<a id="operand-5ff7bf067923067"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算自然指数。实参 `-r_b`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L653)

<a id="operand-6fb2e466f094171"></a> `_define_kernels.kda_kernel_small_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `r_beta, 0`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L654)

<a id="operand-c9bbe01869914c9"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算倒平方根。实参 `sum_q_partial + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L674)

<a id="operand-0a27a73f7c84484"></a> `_define_kernels.kda_kernel_small_batch_varlen`。计算倒平方根。实参 `sum_k_partial + 1e-06`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L675)

<a id="operand-2dfbc891be961ac"></a> `_define_kernels.kda_kernel_small_batch_varlen`。按当前 warp 参与掩码从给定 lane 选取寄存器值。实参 `v_new, v_local`。 [源中调用或条件](https://github.com/inclusionAI/cuLA/blob/6cacc37fd420e72c859c1dec6c870a13dc2a0e9a/cula/ops/kda_decode.py#L754)

<a id="operand-12b046f08f1fe88"></a> `_get_compiled_fused_add_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L911)

<a id="operand-5acfe2db4551c5c"></a> `_get_compiled_fused_add_rmsnorm_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_r, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L914)

<a id="operand-f43f86008418cd7"></a> `_get_compiled_fused_add_rmsnorm_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L920)

<a id="operand-80577f449ed7e73"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。为编译或测试构造张量描述。实参 `out_dtype, (sym_m, H), (sym_row_stride_y, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L977)

<a id="operand-ba8cae8a89dcd4e"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_x, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L980)

<a id="operand-d59f13fa45ed21f"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。为编译或测试构造张量描述。实参 `dtype, (sym_m, H), (sym_row_stride_r, 1), assumed_align=16`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L983)

<a id="operand-3c48da7c58629f8"></a> `_get_compiled_fused_add_rmsnorm_quant_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/norm/kernels/fused_add_rmsnorm.py#L990)

<a id="operand-7ffc9af523605be"></a> `_get_compiled_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(N, HV_state, V, K), stride=(S_batch, V * K, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1652)

<a id="operand-4a8089079d5f946"></a> `_get_compiled_kernel`。为编译或测试构造张量描述。实参 `cute.BFloat16, shape=(B, T_dim, HV, K), stride=(G_batch_stride, G_token_stride, K, 1), assumed_align=32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1665)

<a id="operand-fde64d683cc4c5f"></a> `_get_compiled_kernel`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/kda_kernels/recurrent_kda.py#L1689)

<a id="operand-0e39216f8db8d07"></a> `_get_compiled_kernel_mxfp4`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp4_quantize.py#L824)

<a id="operand-7cbc1653b859238"></a> `_get_compiled_kernel_mxfp8_linear`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L773)

<a id="operand-f6568c9c28d4fb3"></a> `_get_compiled_kernel_mxfp8_swizzled`。为编译签名创建占位 stream，实际提交使用调用端 CUDA stream。实参 `use_tvm_ffi_env_stream=True`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/quantization/kernels/mxfp8_quantize.py#L826)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
