# PORTABLE · 算法实参和分发对象（35）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-563b96de28ab811"></a> `get_tile_offset`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(threadblock_idx / grid_shape.n()), int(threadblock_idx % grid_shape.n()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/13_two_tensor_op_fusion/threadblock/grouped_threadblock_swizzle.h#L81)

<a id="operand-1abbc959159d00f"></a> `get_tile_offset`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `int(threadblock_idx / grid_shape.n()), int(threadblock_idx % grid_shape.n()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/13_two_tensor_op_fusion/threadblock/grouped_threadblock_swizzle.h#L81)

<a id="operand-541b6da8d3159a0"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L70)

<a id="operand-e1e49be28c08c5c"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L176)

<a id="operand-f15ce1143731bc6"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), batch_count % (1 << 16)`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L217)

<a id="operand-5388b0548a4f90e"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L279)

<a id="operand-6a9c0c33069549f"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L350)

<a id="operand-fed76d921012a4f"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L70)

<a id="operand-0f6d2c890b62684"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L176)

<a id="operand-8595204ea4116b5"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), batch_count % (1 << 16)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L217)

<a id="operand-bf525ec94921eaa"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L279)

<a id="operand-a7e6ee2ae88192c"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L350)

<a id="operand-dd074cb9a77b4a9"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L70)

<a id="operand-d1997a8f697a90b"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L176)

<a id="operand-7110cd70a14a6ef"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), batch_count % (1 << 16)`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L217)

<a id="operand-9500de84b13a8de"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L279)

<a id="operand-498fe4674385ef2"></a> `get_tiled_shape`。以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `(problem_size.m() + tile_size.m() - 1) / tile_size.m(), (problem_size.n() + tile_size.n() - 1) / tile_size.n(), partitions`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/threadblock/threadblock_swizzle.h#L350)

<a id="operand-878de9a79ad679a"></a> `get_transformed_problem_shape_MNKL`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/detail.hpp#L84)

<a id="operand-3a2c9072c018644"></a> `get_transformed_problem_shape_MNKL`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/detail.hpp#L92)

<a id="operand-c2593412120c210"></a> `get_transformed_problem_shape_MNKL`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/detail.hpp#L84)

<a id="operand-c4907d6e0a95b34"></a> `get_transformed_problem_shape_MNKL`。将整数编码为 CuTe 的编译期常量。实参 `1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/detail.hpp#L92)

<a id="operand-d6bb39ce6c69112"></a> `graph_data_copy`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGraphAddEmptyNode(&dummy, graph, input_nodes, input_cnt)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/graph/interfaces/void_interface.cuh#L80)

<a id="operand-e9db9a5a80e886d"></a> `graph_node_ref`。在断言启用情况下检查传入布尔条件。实参 `__node_ && __graph_, "construction of a graph_node_ref from a null cudaGraphNode_t handle"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__graph/graph_node_ref.cuh#L78)

<a id="operand-5d936c299ddf6cc"></a> `groupLaunch`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&job, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L690)

<a id="operand-f89cbc03513939d"></a> `have_same_strides`。在断言启用情况下检查传入布尔条件。实参 `extents_lhs.rank() == extents_rhs.rank(), "extents must have the same rank"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/detail/mdspan_utils.cuh#L101)





<a id="operand-9659d9899f3ab08"></a> `ilog10`。在断言启用情况下检查传入布尔条件。实参 `__t > 0, "ilog10() argument must be strictly positive"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/ilog.h#L148)

<a id="operand-977c899891e8c36"></a> `ilog10`。在断言启用情况下检查传入布尔条件。实参 `__log10_approx < static_cast<int>(::cuda::__power_of_10_32bit().size()), "out of bounds"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/ilog.h#L154)

<a id="operand-e737e9007595b59"></a> `ilog10`。在断言启用情况下检查传入布尔条件。实参 `__log10_approx < static_cast<int>(::cuda::__power_of_10_64bit().size()), "out of bounds"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/ilog.h#L167)

<a id="operand-113d3e2b27e4a21"></a> `ilog10`。在断言启用情况下检查传入布尔条件。实参 `__log10_approx < static_cast<int>(::cuda::__power_of_10_128bit().size()), "out of bounds"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/ilog.h#L174)

<a id="operand-ba962b935872d1d"></a> `ilog2`。在断言启用情况下检查传入布尔条件。实参 `__t > 0, "ilog2() argument must be strictly positive"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/ilog.h#L44)

<a id="operand-acf08f6519cc558"></a> `inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `select_system(system1, system2), first, last, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L288)

<a id="operand-addb0b55985547b"></a> `inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `select_system(system1, system2), first, last, result, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L303)

<a id="operand-4f45eed7b68b5b6"></a> `inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `select_system(system1, system2), first, last, result, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/scan.inl#L319)

<a id="operand-137a1505ae84f3c"></a> `inclusive_scan`。做包含当前位置元素的前缀扫描。实参 `policy, first, last, result, ::cuda::std::plus<>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L264)

<a id="operand-a0a897765eec45a"></a> `inclusive_scan_n`。做包含当前位置元素的前缀扫描。实参 `cvt_to_seq(derived_cast(policy)), first, first + num_items, result, init, scan_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L223)

<a id="operand-072b18a0a79a95a"></a> `inclusive_scan_n`。做包含当前位置元素的前缀扫描。实参 `cvt_to_seq(derived_cast(policy)), first, first + num_items, result, scan_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/scan.h#L233)

<a id="operand-cc1c0ce43f93879"></a> `incomplete_beta`。计算自然指数。实参 `log_prefix`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/stats_functions.h#L127)

<a id="operand-52a28843bfae73b"></a> `incomplete_gamma`。计算自然指数。实参 `-x + a * cuda::std::log(x) - cuda::std::lgamma(a)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/random_utilities/stats_functions.h#L39)

<a id="operand-35051d566f2ef5d"></a> `index_as`。取得所选层级的 mode 数。实参 `block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__hierarchy/warp_level.h#L61)

<a id="operand-4962bf46d23755a"></a> `init`。在断言启用情况下检查传入布尔条件。实参 `__expected >= 0, "Cannot initialize barrier with negative arrival count"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier.h#L50)

<a id="operand-8b7f232c15a8712"></a> `init`。在断言启用情况下检查传入布尔条件。实参 `__expected >= 0, "Cannot initialize barrier with negative arrival count"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier.h#L56)

<a id="operand-8e9b9c113361247"></a> `initChannel`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `sharedRes->peers + channelId, sharedRes->tpNRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L32)

<a id="operand-a907d49c8995f01"></a> `initChannel`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&channel->devPeersHostPtr, nPeers`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L48)

<a id="operand-a9e5fedc7fa2e2b"></a> `initCollnetChannel`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&channel->collnetPeers, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L134)

<a id="operand-0fa7ecc72a6a5c2"></a> `initNvlsChannel`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&channel->nvlsPeers, nvlsRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/channel.cc#L94)

<a id="operand-eef845bb6f76042"></a> `init_output_partition_buffer`。计算与给定值相等的元素数。实参 `d_flags, d_flags + num_items, true`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L60)

<a id="operand-eb4687db7460272"></a> `init_output_partition_buffer`。统计满足谓词的输入数。实参 `d_in, d_in + num_items, select_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L61)

<a id="operand-3cf89b6b359d746"></a> `initialize`。从 init 按步长填充序列。实参 `v2.begin(), v2.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/sort.cu#L63)

<a id="operand-e5abad0746d2104"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/conv2d.cu#L125)

<a id="operand-99f3c48d1b0c7fd"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/conv2d.cu#L126)

<a id="operand-c66f064e47dbc52"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/conv2d.cu#L127)

<a id="operand-721ae8485a0f41f"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/conv2d.cu#L128)

<a id="operand-88eba0ab0477d10"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/library/src/reference/conv2d.cu#L129)

<a id="operand-ce01e56aaa2e4e9"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/conv2d.cu#L125)

<a id="operand-3850f78eeb9effd"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/conv2d.cu#L126)

<a id="operand-0e7489ba95c00c1"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/conv2d.cu#L127)

<a id="operand-6016439e930ecf4"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/conv2d.cu#L128)

<a id="operand-57fdc170a2a61d1"></a> `initialize_conv2d_reference_operations`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/library/src/reference/conv2d.cu#L129)

<a id="operand-fab73eefbf8fe7f"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L110)

<a id="operand-d6345ca30b3730a"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{0, 0, 0}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L110)

<a id="operand-032c5ff1e170007"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L111)

<a id="operand-2b4595ab8b5946e"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L111)

<a id="operand-5cb041b9d0b8450"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L112)

<a id="operand-368f7973ea03995"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L112)

<a id="operand-e44b65e9d15ac8d"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L118)

<a id="operand-aac4784b2b1d584"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L118)

<a id="operand-b2d862ca9eb5636"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L119)

<a id="operand-eedf6fe66e1c1ff"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L119)

<a id="operand-ccfff8d66338685"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L120)

<a id="operand-9c40708f4ba0299"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L120)

<a id="operand-f47d8945afa5fdf"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L127)

<a id="operand-99485f0fe0c8a0f"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L127)

<a id="operand-13776f664292fe4"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L128)

<a id="operand-469cef9b5e0db8a"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{0, 0, 0}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L128)

<a id="operand-c057599c5350678"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L130)

<a id="operand-ab0e269a1b702d2"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L130)

<a id="operand-38189b8862d0d5c"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L131)

<a id="operand-5b8bc0edbcc4dab"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L131)

<a id="operand-becaef380237a9a"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L137)

<a id="operand-6da6e62ada0d73d"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L137)

<a id="operand-5c39bdf0aeb9fc7"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L138)

<a id="operand-279c45abd55a133"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L138)

<a id="operand-1d33c98442834f1"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L139)

<a id="operand-9c4f3b5f6ce879c"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L139)

<a id="operand-4a4fad667af5be9"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L146)

<a id="operand-8074d541516c9b3"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L146)

<a id="operand-2037b906f9ebc2c"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L147)

<a id="operand-4b2bc8071722e59"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{0, 0, 0}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L147)

<a id="operand-811abb6e0c3b610"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L149)

<a id="operand-b37ec2c9470a10a"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L149)

<a id="operand-a6889b46d03a4ef"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L150)

<a id="operand-23c9443290449a8"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L150)

<a id="operand-d37e46a80350fdc"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L156)

<a id="operand-5b2adb6692ce431"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L156)

<a id="operand-d8c7e4ce51b7d59"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L157)

<a id="operand-b781047f76144fe"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L157)

<a id="operand-b2e43f9197d7759"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L158)

<a id="operand-d5496fbfe1a6296"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L158)

<a id="operand-92863d6a63c9334"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L164)

<a id="operand-fe1a7eb3ce93297"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{0, 0, 0}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L164)

<a id="operand-e3f0312e2281d90"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L165)

<a id="operand-c9f980b0941019a"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L165)

<a id="operand-450767ac45a5aaf"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L166)

<a id="operand-d13397f38ebcaed"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L166)

<a id="operand-2e559ce2fa695f6"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L172)

<a id="operand-4bc274e975040f2"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{0, 0, 0}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L172)

<a id="operand-5a34a3aaabd442f"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L173)

<a id="operand-b1c6277d792d07d"></a> `initialize_conv3d_default_sizes`。以模板 rank 描述定维整数坐标。实参 `{1, 1, 1}`。 模板 `3`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv3d_problems.h#L173)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
