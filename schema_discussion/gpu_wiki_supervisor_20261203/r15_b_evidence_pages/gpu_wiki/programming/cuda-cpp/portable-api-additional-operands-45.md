# PORTABLE · 算法实参和分发对象（45）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-e4cfca3d677bd6f"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, ComposedLayout{gather_layout, offset, matrix_layout}`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/util/gather_tensor.hpp#L120)

<a id="operand-ebba359a8400da3"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, ComposedLayout{gather_layout, offset, matrix_layout}`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/common/gather_tensor.hpp#L163)

<a id="operand-3a97e515a66b99e"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, shape, stride`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/common/gather_tensor.hpp#L165)

<a id="operand-50c0c3039844a2d"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, ComposedLayout{gather_layout, offset, matrix_layout}`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/gather_tensor.hpp#L163)

<a id="operand-f373672c8e83bf6"></a> `make_gather_tensor`。把给定指针/引擎和布局组成 view。实参 `iter, shape, stride`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/common/gather_tensor.hpp#L165)

<a id="operand-64ce381bde94a7d"></a> `make_unrolled_kernel`。以当前初始值和运算归约输入范围。实参 `numba_dtype, min_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/python/cuda_cccl/benchmarks/coop/device_side_benchmark.py#L134)

<a id="operand-537bebddff20fe9"></a> `malloc(execution_policy<DerivedPolicy>&, std::size_t n)`。申请指定字节的设备存储，检查返回码和生命周期。实参 `&result, n`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/cuda/detail/malloc_and_free.h#L70)

<a id="operand-19759e02a119ce0"></a> `matrix`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostRegister(&h_array[0], h_array.size() * sizeof(T), cudaHostRegisterPortable)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L80)

<a id="operand-51eb0b2e5a63c54"></a> `matrix`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&ndevs)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/examples/07-cholesky-unified.cu#L108)

<a id="operand-380bad7f6439cb8"></a> `matrix`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaHostRegister(h_array, s, cudaHostRegisterPortable)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L68)

<a id="operand-d2f2bae4ad8a842"></a> `matrix`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetDeviceCount(&ndevs)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/test/stf/gnu/06-pdgemm.cpp#L99)

<a id="operand-f1825b452b74c2c"></a> `max`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `log2_max / MaxReductionLength`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_helper.cuh#L71)

<a id="operand-15eb9cfa523cba0"></a> `max_element`。返回最大元素的迭代器。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/extrema.inl#L140)

<a id="operand-363188b1b72fb42"></a> `max_element`。返回最大元素的迭代器。实参 `select_system(system), first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/extrema.inl#L153)

<a id="operand-7ef7c2bf7b3782a"></a> `max_element`。返回最大元素的迭代器。实参 `exec, first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/extrema.h#L27)

<a id="operand-4b6c734232c120c"></a> `max_element`。返回最大元素的迭代器。实参 `exec, first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/extrema.h#L26)

<a id="operand-260e226593fc38e"></a> `maximum`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `y`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/epilogue/evt_ops.py#L67)

<a id="operand-dde23a0d5f35535"></a> `mem_create`。在断言启用情况下检查传入布尔条件。实参 `false, "mem_create: managed memory is not supported by the VMM API"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/data_place_extension.cuh#L156)

<a id="operand-34c3a726d7a8ac0"></a> `mem_create`。在断言启用情况下检查传入布尔条件。实参 `false, "mem_create: host VMM requires CUDA 12.2+ (CU_MEM_LOCATION_TYPE_HOST not available)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/data_place_extension.cuh#L163)

<a id="operand-efcbd0f174f8596"></a> `mem_create`。在断言启用情况下检查传入布尔条件。实参 `false, "mem_create: managed memory is not supported by the VMM API"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/places/data_place_extension.cuh#L169)

<a id="operand-83c5b2ccb473e53"></a> `merge`。合并两段已排序范围。实参 `select_system(system1, system2, system3), first1, last1, first2, last2, result, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/merge.inl#L161)

<a id="operand-f5f471ff8a58a7e"></a> `merge`。合并两段已排序范围。实参 `select_system(system1, system2, system3), first1, last1, first2, last2, result`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/merge.inl#L179)

<a id="operand-eca58b8c639221e"></a> `merge_adjacent_partitions`。合并两段已排序范围。实参 `exec, first, interval_middle, interval_middle, interval_last, result, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/sequential/stable_merge_sort.h#L126)

<a id="operand-87e5dfbf65ba73d"></a> `merge_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.inl#L80)

<a id="operand-d4a0de9b9c3bf74"></a> `merge_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.inl#L81)

<a id="operand-d0f78d2c7fdc289"></a> `merge_by_key`。按同一逻辑下标组成多个底层元素的引用元组。实参 `iterator_tuple3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.inl#L82)

<a id="operand-cc13e065d596e45"></a> `merge_by_key`。合并两段已排序范围。实参 `exec, zipped_first1, zipped_last1, zipped_first2, zipped_last2, zipped_result, comp_first`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/merge.inl#L95)

<a id="operand-99a81fc26da6541"></a> `merge_sort`。按比较器稳定排序，等价元素保持原先的相对次序。实参 `thrust::seq, first1, last1, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L87)

<a id="operand-08ee7052f3e036d"></a> `merge_sort`。按原输入范围次序搬到目标起点。实参 `thrust::seq, first1, last1, first2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L91)

<a id="operand-d09dc7ae6b8380d"></a> `merge_sort`。合并两段已排序范围。实参 `exec, first2, mid2, mid2, last2, first1, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L110)

<a id="operand-6affcaf0c484efa"></a> `merge_sort`。合并两段已排序范围。实参 `exec, first1, mid1, mid1, last1, first2, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L114)

<a id="operand-d16a495cd56a50a"></a> `merge_sort_by_key`。保持等价 key 原序并同步重排 value。实参 `thrust::seq, first1, last1, first2, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L210)

<a id="operand-a1f5a9cbb3b91af"></a> `merge_sort_by_key`。按原输入范围次序搬到目标起点。实参 `thrust::seq, first1, last1, first3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L214)

<a id="operand-93fac76711e3360"></a> `merge_sort_by_key`。按原输入范围次序搬到目标起点。实参 `thrust::seq, first2, last2, first4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/sort.h#L215)

<a id="operand-f037e499edc29fc"></a> `min`。计算以 2 为底的指数，softmax 的 logits 缩放须与所用底数匹配。实参 `log2_abs_min / MaxReductionLength`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/thread_reduce/catch2_test_thread_reduce_helper.cuh#L66)

<a id="operand-16b19c7e6137a7a"></a> `min_element`。返回最小元素的迭代器。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/extrema.inl#L114)

<a id="operand-ab43844df348063"></a> `min_element`。返回最小元素的迭代器。实参 `select_system(system), first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/extrema.inl#L127)

<a id="operand-f49a8236b948f57"></a> `min_element`。返回最小元素的迭代器。实参 `exec, first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/extrema.h#L35)

<a id="operand-368c1b01f6eaa6d"></a> `min_element`。返回最小元素的迭代器。实参 `exec, first, last, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/tbb/detail/extrema.h#L34)

<a id="operand-82719cfe9effc42"></a> `minimum`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `y`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/python/cutlass/epilogue/evt_ops.py#L74)

<a id="operand-609965a7c413fcd"></a> `minmax_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L225)

<a id="operand-1df3c83448d0fd9"></a> `minmax_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L225)

<a id="operand-25ae617a4347563"></a> `minmax_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `0`。 模板 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L226)

<a id="operand-8b06ea08e5cafec"></a> `minmax_element`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `IndexType`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/extrema.inl#L226)

<a id="operand-c297f782d3cdf8b"></a> `mismatch`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/mismatch.inl#L42)

<a id="operand-a0c66400596232b"></a> `mm_bf16_cublaslt_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `mat1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L48)

<a id="operand-96c868d273d142e"></a> `mm_bf16_cublaslt_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `mat2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L49)

<a id="operand-587c1688573cdc6"></a> `mm_bf16_cublaslt_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `out`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L50)

<a id="operand-f7a804a76903b66"></a> `mm_bf16_cublaslt_get_algos`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `workspace_buffer`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L58)

<a id="operand-3b1a6e7174a989f"></a> `mm_bf16_cublaslt_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `mat1`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L85)

<a id="operand-4f1065ecbc3bd8a"></a> `mm_bf16_cublaslt_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `mat2`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L86)

<a id="operand-b82e16b61d9b869"></a> `mm_bf16_cublaslt_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `out`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L87)

<a id="operand-b332d4bdad4b2d7"></a> `mm_bf16_cublaslt_run_with_algo`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `workspace_buffer`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/mm_bf16_cublaslt.cu#L95)

<a id="operand-0cf90c7b241f4eb"></a> `mxfp8_quantize`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `input`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/thop/fp8Quantize.cpp#L31)

<a id="operand-7ee4234b079c7ff"></a> `ncclGdrCudaCalloc`。在 CUDA 设备侧取得并初始化供 NCCL 使用的缓冲。实参 `&devMem, mapSize+GPU_PAGE_SIZE-1, manager`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/gdrwrap.h#L225)

<a id="operand-516fe666b9726d1"></a> `ncclGdrCudaCalloc`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&md, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/gdrwrap.h#L246)

<a id="operand-99092ec1293b250"></a> `ncclGetSystemId`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `xmlGetAttr(xmlCpu, "host_hash", &hostHashStr)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/topo.cc#L590)

<a id="operand-ae46217c52113d6"></a> `ncclGetUserP2pLevel`。检查此处 NCCL 调用的返回状态；通信完成与错误检查仍需按 stream 或异步错误接口核实。实参 `ncclGetLevel(&ncclTopoUserP2pLevel, "NCCL_P2P_DISABLE", "NCCL_P2P_LEVEL")`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/graph/paths.cc#L273)

<a id="operand-01af2016be7122f"></a> `ncclGinConnectOnce`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginCommCountHandles, comm->nRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L157)

<a id="operand-ecfba793c8b35c2"></a> `ncclGinConnectOnce`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&allHandles, (size_t)comm->nRanks * NCCL_NET_HANDLE_MAXSIZE`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L174)

<a id="operand-cf2cd8e370dd095"></a> `ncclGinConnectOnce`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&handles, comm->nRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L175)

<a id="operand-1e4163065f81b1b"></a> `ncclGinDevCommSetup`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginStateDevComm, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/gin/gin_host.cc#L259)

<a id="operand-5be099c6e651d6b"></a> `ncclGinIbAllGather`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `rrequest, &done, NULL`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L165)

<a id="operand-49bb9c5876d2945"></a> `ncclGinIbAllGather`。在所选类型与内存选择器上实例化或执行测试函数；该定义在本机是否运行另核。实参 `srequest, &done, NULL`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L170)

<a id="operand-e64be0eb402fbe6"></a> `ncclGinIbInitType`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&netCommConfig, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L106)

<a id="operand-5a47ee03e107ee3"></a> `ncclGinIbProxyCreateContext`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginProxyCtx, config->nContexts`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L419)

<a id="operand-dc0a74be7cdc8da"></a> `ncclGinIbProxyRegMrSymDmaBuf`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginMrHandle, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L486)

<a id="operand-bd12773a853c9a6"></a> `ncclGinIbProxyRegMrSymDmaBuf`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginMrHandle->base_vas, cComm->nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L490)

<a id="operand-26630819dbb320f"></a> `ncclGinIbProxyRegMrSymDmaBuf`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ginMrHandle->rkeys, cComm->nranks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/gin.cc#L491)

<a id="operand-6aee2f5246d096b"></a> `ncclGinInboxA2ASession<Coop, ginBackendMask>::postSends`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `char`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/device/symmetric/gin_scratch__funcs.h#L227)

<a id="operand-5152d87e6358518"></a> `ncclGinReadCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L771)

<a id="operand-9ebe6e2ee92e331"></a> `ncclGinReadCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L771)

<a id="operand-a7ab520d1776394"></a> `ncclGinReadSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L820)

<a id="operand-32217813e9efa91"></a> `ncclGinReadSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L820)

<a id="operand-674b8b8416f5eb8"></a> `ncclGinWaitCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L747)

<a id="operand-c24839b7a9cdfc9"></a> `ncclGinWaitCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L747)

<a id="operand-4f943775cf81acf"></a> `ncclGinWaitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L994)

<a id="operand-986cdce26146770"></a> `ncclGinWaitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L994)

<a id="operand-4789e6656292956"></a> `ncclGin_BackendMask<beMask>::put`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L461)

<a id="operand-7304ec575fd06e6"></a> `ncclGin_BackendMask<beMask>::putValue`。表示本团队中的对称内存地址，换 rank 时解释同一逻辑位置。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L601)

<a id="operand-509bc44c231483c"></a> `ncclGin_BackendMask<beMask>::readCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L759)

<a id="operand-43f478cc869dfa8"></a> `ncclGin_BackendMask<beMask>::readCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L759)

<a id="operand-1a680bf438aabbc"></a> `ncclGin_BackendMask<beMask>::readSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L801)

<a id="operand-8d2dd56759fc527"></a> `ncclGin_BackendMask<beMask>::readSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L801)

<a id="operand-37866d8a4af45bb"></a> `ncclGin_BackendMask<beMask>::readSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L808)

<a id="operand-53bc78cd579a6f1"></a> `ncclGin_BackendMask<beMask>::readSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L808)

<a id="operand-65a8e4967cb7674"></a> `ncclGin_BackendMask<beMask>::waitCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L725)

<a id="operand-2da8187d644be70"></a> `ncclGin_BackendMask<beMask>::waitCounter`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L725)

<a id="operand-d66066f72efe049"></a> `ncclGin_BackendMask<beMask>::waitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L954)

<a id="operand-a914dd3dc9cbca3"></a> `ncclGin_BackendMask<beMask>::waitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L954)

<a id="operand-7fa82309179e5ae"></a> `ncclGin_BackendMask<beMask>::waitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L972)

<a id="operand-b1fb9c49e1d0c09"></a> `ncclGin_BackendMask<beMask>::waitSignal`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L972)

<a id="operand-e0c08326ebc5cd2"></a> `ncclGin_BackendMask<beMask>::waitSignalFollowShadow`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1032)

<a id="operand-7743710a58b7cad"></a> `ncclGin_BackendMask<beMask>::waitSignalFollowShadow`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1032)

<a id="operand-c0280ac250d4920"></a> `ncclGin_BackendMask<beMask>::waitSignalMeetShadow`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。实参 `uint64_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1013)

<a id="operand-b652163fb8731ad"></a> `ncclGin_BackendMask<beMask>::waitSignalMeetShadow`。以具名 scope 对既有对象建立原子访问，地址对齐与对象生命周期需满足要求。原调用的实参/显式模板为 `uint64_t`, `ord`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/include/nccl_device/impl/gin__funcs.h#L1013)

<a id="operand-0c2ae8cb7750f2e"></a> `ncclIbAccept`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&lComm->stage, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L1165)

<a id="operand-ae28292a28b20a6"></a> `ncclIbInit`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&netCommConfig, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L450)

<a id="operand-5ec470c4c836153"></a> `ncclIbInitDevices`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&ncclIbDevs[ncclNIbDevs].pciPath, PATH_MAX`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/init.cc#L371)

<a id="operand-a304b7c23bd584b"></a> `ncclIbListen`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&comm, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/transport/net_ib/connect.cc#L470)

<a id="operand-e38ef94be9422db"></a> `ncclMnnvlCheck`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&comm->clique.ranks, comm->nRanks`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/mnnvl.cc#L33)

<a id="operand-3e20d244c14753e"></a> `ncclNet_init`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&config_v10, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/plugin/net/net_v10.cc#L80)

<a id="operand-aa4d839543464e6"></a> `ncclOsSocketProgressOpt`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint32_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/linux.cc#L351)

<a id="operand-740a941c098e0e0"></a> `ncclOsSocketProgressOpt`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `uint32_t`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/os/windows.cc#L381)

<a id="operand-482289998c9fe50"></a> `ncclPrepareTasksAndCollPreconnect`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&job->algoNeedConnect, NCCL_NUM_ALGORITHMS`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/group.cc#L576)

<a id="operand-64f7b82b58757c7"></a> `ncclProxyConnect`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sharedProxyState->peerSocks, peerArraySize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1145)

<a id="operand-851c6fc94ccbea7"></a> `ncclProxyConnect`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sharedProxyState->proxyOps, peerArraySize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1146)

<a id="operand-dbe40293a17a1df"></a> `ncclProxyConnect`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&sharedProxyState->sharedDevMems, peerArraySize`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1147)

<a id="operand-40ecacefc63f028"></a> `ncclProxyNewConnection`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `pool->pools+pool->banks, NCCL_PROXY_CONN_POOL_SIZE`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L1070)

<a id="operand-2285ac56dc4177f"></a> `ncclProxySaveOp`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&nstepsSend, log2Up(nranks)`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/proxy.cc#L659)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
