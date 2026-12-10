# PORTABLE · 算法实参和分发对象（39）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e6735e1f429fc13"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&restored_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L153)

<a id="operand-2610d8723b3394b"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(initial_ctx, &initial_ctx_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L156)

<a id="operand-7c5e8e9aa011196"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(restored_ctx, &restored_ctx_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L157)

<a id="operand-3f0a5d1fdabb244"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&current_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L174)

<a id="operand-f4ead4da75983e9"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&green0_ctx, view0.g_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L176)

<a id="operand-c9fd1ebda2e66e4"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(current_ctx, &current_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L178)

<a id="operand-deb0b397efe595f"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(green0_ctx, &green0_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L179)

<a id="operand-213db67995773ac"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&current_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L186)

<a id="operand-586afeb89deb8b0"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxFromGreenCtx(&green1_ctx, view1.g_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L188)

<a id="operand-313941174c8e2a6"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(current_ctx, &current_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L190)

<a id="operand-cb249c75d2c7dae"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(green1_ctx, &green1_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L191)

<a id="operand-9f27e50c834fcde"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetCurrent(&current_ctx)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L197)

<a id="operand-65a66d1fa8d17bb"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cuCtxGetId(current_ctx, &current_id)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/cpp/test_pick_stream_green_context.cu#L198)

<a id="operand-5200c7c191b7bad"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/ctx_mismatch.cu#L89)

<a id="operand-d1de44ee9ab743f"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/data_interface_mismatch.cu#L99)

<a id="operand-7c487030e161430"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/double_finalize.cu#L77)

<a id="operand-0c97bbccde02d5c"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/erase_frozen.cu#L75)

<a id="operand-dd2f517c20443db"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/misformed_tasks_dbl_end.cu#L75)

<a id="operand-40882316cca5fed"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/misformed_tasks_dbl_start.cu#L73)

<a id="operand-456592d6d96e439"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/non_managed_data.cu#L67)

<a id="operand-4301b2e721f6c3e"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/slice_check_bounds.cu#L80)

<a id="operand-04d90e8f37fb6e3"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/uninitialized_data.cu#L69)

<a id="operand-c04944371b0fda3"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/unsatisfiable_spec.cu#L69)

<a id="operand-11a1c1b930d7453"></a> `main`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `0 && "This should not be reached"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/error_checks/write_frozen.cu#L77)

<a id="operand-c78eea87346a31e"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&ndevs)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L619)

<a id="operand-0f127f3a21d076d"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaSetDevice(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L621)

<a id="operand-5db2bf339990664"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphCreate(&sub_graph, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/freeze_nested_graphs.cu#L51)

<a id="operand-c284c8abd5d9ab5"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddChildGraphNode( &child_graph_node, ctx.get_graph(), fX_ready_nodes.data(), fX_ready_nodes.size(), sub_ctx.get_graph())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/freeze_nested_graphs.cu#L77)

<a id="operand-1a6b52fdfb8c60a"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphCreate(&sub_graph, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/freeze_while_graphs.cu#L63)

<a id="operand-6d3ab54d843bab3"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddChildGraphNode(&child_graph_node, bodyGraph, nullptr, 0, sub_ctx.get_graph())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/freeze_while_graphs.cu#L109)

<a id="operand-7a01cba050f58ce"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddEmptyNode(&n, t.get_graph(), nullptr, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/graph_ctx_low_level.cu#L34)

<a id="operand-154783282a4f3ac"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddEmptyNode(&n2, t2.get_graph(), nullptr, 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/graph/graph_ctx_low_level.cu#L42)

<a id="operand-dfc6c85254a0af1"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&ndevs)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/green_context/gc_grid.cu#L63)

<a id="operand-4b7ec002b6c8d3e"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaStreamAddCallback(stream, host_inc, s_cnt.data_handle(), 0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/stream_add_callback.cu#L39)

<a id="operand-23a61816452508d"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetLastError()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/interface/stream_add_callback.cu#L40)

<a id="operand-304f37e6f78ad91"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `nqpoints == 3, "invalid value"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/parallel_for/parallel_for_host.cu#L23)

<a id="operand-013eaad8b8f8ffc"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaStreamCreate(&stream)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L37)

<a id="operand-d59dd9fd5ac054c"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaStreamDestroy(stream)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/places/cuda_stream_place.cu#L88)

<a id="operand-ead9e62c2922a1c"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `res_sum == N, "Invalid result"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/reductions/reduce_sum.cu#L37)

<a id="operand-d373da9977c3937"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostRegister(X7, 128 * 128 * 128, cudaHostRegisterPortable)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/slice/pinning.cu#L45)

<a id="operand-155f9a7476cc3fb"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostRegister(X9, 1024, cudaHostRegisterPortable)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/slice/pinning.cu#L50)

<a id="operand-0ff6c386ece752d"></a> `main`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostRegister(X8, 4 * 4 * 4, cudaHostRegisterPortable)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/slice/pinning.cu#L55)

<a id="operand-fa9a23de3a12a28"></a> `main`。以当前初始值和运算归约输入范围。实参 `data.cbegin(), data.cend()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/examples/thrust_flexible_device_system/example.cpp#L28)

<a id="operand-35476dcee5ab56b"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `local_memory_selector`, `cuda::thread_scope_thread`。 模板 `local_memory_selector, cuda::thread_scope_thread`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L59)

<a id="operand-5f3b020f0f02303"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `global_memory_selector`, `cuda::thread_scope_block`。 模板 `global_memory_selector, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L60)

<a id="operand-95e8d191c4ffd5e"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `global_memory_selector`, `cuda::thread_scope_device`。 模板 `global_memory_selector, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/atomics/atomic_16b_ld_st.pass.cpp#L61)

<a id="operand-eddae46be4a7285"></a> `main`。按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/arrive_tx_cluster.runfail.cpp#L45)

<a id="operand-8f1d0650f68a21d"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `smem_coord, SMEM_DIMS_DEV, GMEM_DIMS_DEV, gmem_tensor, gmem_len`。 模板 `smem_len`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/cp_async_bulk_tensor_1d.pass.cpp#L57)

<a id="operand-ca7b630a2d16830"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `smem_coord, SMEM_DIMS_DEV, GMEM_DIMS_DEV, gmem_tensor, gmem_len`。 模板 `smem_len`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/cp_async_bulk_tensor_2d.pass.cpp#L62)

<a id="operand-45d7ff6c96e06a5"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `smem_coord, SMEM_DIMS_DEV, GMEM_DIMS_DEV, gmem_tensor, gmem_len`。 模板 `smem_len`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/cp_async_bulk_tensor_3d.pass.cpp#L57)

<a id="operand-f9488153a78c85e"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `smem_coord, SMEM_DIMS_DEV, GMEM_DIMS_DEV, gmem_tensor, gmem_len`。 模板 `smem_len`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/cp_async_bulk_tensor_4d.pass.cpp#L58)

<a id="operand-2162bee6ed1a894"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `smem_coord, SMEM_DIMS_DEV, GMEM_DIMS_DEV, gmem_tensor, gmem_len`。 模板 `smem_len`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/barrier/cp_async_bulk_tensor_5d.pass.cpp#L58)

<a id="operand-09cfcfc0723f460"></a> `main`。以索引迭代器选择底层元素。实参 `int*, int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/iterators/permutation_iterator/implicit_ctad.pass.cpp#L24)

<a id="operand-7cecbcbc4b2b2f9"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_device(), "Should fail on device"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_device.runfail.cpp#L26)

<a id="operand-965dffe4ee780c0"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_device(), "Should fail on device"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_device_disabled.pass.cpp#L23)

<a id="operand-12e2b0cb3d13f58"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_device(), "Should fail on device"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_device_enable_device.runfail.cpp#L26)

<a id="operand-162cec172a0e821"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_device(), "Should fail on device"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_device_enable_host.pass.cpp#L24)

<a id="operand-1f279cbe78974f7"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_host(), "Should fail on host"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_host.runfail.cpp#L28)

<a id="operand-ed4976d29f19458"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_host(), "Should fail on host"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_host_disable.pass.cpp#L25)

<a id="operand-2be43319d03748d"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `true, "Should not fail on device"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_host_enable_device.pass.cpp#L22)

<a id="operand-ade2fba9cbfbba3"></a> `main`。在断言启用情况下检查传入布尔条件。实参 `failed_on_host(), "Should fail on host"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/asserts/assert_host_enable_host.runfail.cpp#L27)

<a id="operand-cc19d61b4262dcd"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/atomics/diagnose_invalid_memory_order.fail.cpp#L24)

<a id="operand-420cc50eecf78d5"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/libcxx/atomics/diagnose_invalid_memory_order.fail.cpp#L25)

<a id="operand-14218dd83d9d5b1"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L166)

<a id="operand-68bc65c1cd948fa"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L167)

<a id="operand-4b68a7d750d5915"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L167)

<a id="operand-f614396fdcaf08f"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L168)

<a id="operand-5de702a0ae6a58e"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L168)

<a id="operand-46230f76dd3bae2"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L169)

<a id="operand-e5fec26f00a4d5c"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L169)

<a id="operand-038f2d9af21bb18"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L171)

<a id="operand-36fceeeb0dd86b1"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L172)

<a id="operand-37144031b4e05fd"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L172)

<a id="operand-219ce7fb1f980db"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L173)

<a id="operand-be19d86a0d178b3"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L173)

<a id="operand-3bcbee08abe0a14"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L174)

<a id="operand-bbb8203cdf077e3"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L174)

<a id="operand-d24930a56936721"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L178)

<a id="operand-e3fc2a37dfb1f3a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_system>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_system>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L179)

<a id="operand-d1165ffafdea007"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L179)

<a id="operand-6e0f6e85e2577eb"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_device>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_device>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L180)

<a id="operand-dd64622b136272b"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L180)

<a id="operand-ed49cb6770c4f30"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_block>`, `int*`, `shared_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_block>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L181)

<a id="operand-e97e1bb456c5797"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L181)

<a id="operand-4b204cfa39c1569"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic<int*>`, `int*`, `global_memory_selector`。 模板 `cuda::std::atomic<int*>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L188)

<a id="operand-54e4e14ebe2f2d4"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L188)

<a id="operand-d3b5ef0acb8671c"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_system>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_system>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L189)

<a id="operand-d8f48058ee156e4"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L189)

<a id="operand-b0d2acdf0752212"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_device>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_device>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L190)

<a id="operand-09da25d4b23bef5"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L190)

<a id="operand-fbe2860b0bd7bcb"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic<int*, cuda::thread_scope_block>`, `int*`, `global_memory_selector`。 模板 `cuda::atomic<int*, cuda::thread_scope_block>, int*, global_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L191)

<a id="operand-d9e2cdd9944a7e1"></a> `main`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address.pass.cpp#L191)

<a id="operand-4f70802da7bc814"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L136)

<a id="operand-4b3fbf4ff0278e7"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic_ref<int*>`, `int*`, `local_memory_selector`。 模板 `cuda::std::atomic_ref<int*>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L136)

<a id="operand-3f46a39588eeba4"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L137)

<a id="operand-9c0f868d845b159"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L137)

<a id="operand-706e2185547b877"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L138)

<a id="operand-17d83e5878da70c"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L138)

<a id="operand-5e12e5bd6ffcc69"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L139)

<a id="operand-e568f6c542aeeb4"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L139)

<a id="operand-3a6b36e7e4ee70d"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L141)

<a id="operand-d7fbff450f6da2a"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic_ref<int*>`, `int*`, `local_memory_selector`。 模板 `cuda::std::atomic_ref<int*>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L141)

<a id="operand-148c18fd4bbe31a"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_system`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L142)

<a id="operand-c90aa9342ff1206"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_system>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_system>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L142)

<a id="operand-7b6ebae7dea6a17"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_device`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L143)

<a id="operand-1c9992e3755fa66"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_device>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_device>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L143)

<a id="operand-6e9a8b4f342b581"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*, cuda::thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L144)

<a id="operand-22a02334c7a6361"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::atomic_ref<int*, cuda::thread_scope_block>`, `int*`, `local_memory_selector`。 模板 `cuda::atomic_ref<int*, cuda::thread_scope_block>, int*, local_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L144)

<a id="operand-ce5fb87330cc63f"></a> `main`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `int*`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L148)

<a id="operand-6656a27c0cf26cb"></a> `main`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。原调用的实参/显式模板为 `cuda::std::atomic_ref<int*>`, `int*`, `shared_memory_selector`。 模板 `cuda::std::atomic_ref<int*>, int*, shared_memory_selector`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/std/atomics/atomics.types.generic/address_ref.pass.cpp#L148)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
