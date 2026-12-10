# PORTABLE · 算法实参和分发对象（57）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-c76de1d43b4a09e"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `(x * x) * (y - y), (x + x) * (y - y)`。 模板 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L183)

<a id="operand-e25c434a0e3319b"></a> `thrust::complex<double> ccosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L183)

<a id="operand-a9a84e0a2290583"></a> `thrust::complex<double> cos`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L210)

<a id="operand-0e2031e819b111f"></a> `thrust::complex<double> cosh`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/ccosh.h#L216)

<a id="operand-63b4ca7a219b06d"></a> `thrust::complex<double> proj`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cproj.h#L51)

<a id="operand-671cb5bf1d6aa02"></a> `thrust::complex<float> proj`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `float`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/complex/cproj.h#L57)

<a id="operand-489cc2483c18645"></a> `thrust::detail::it_difference_t<ForwardIterator> unique_count`。统计满足谓词的输入数。实参 `exec, stencil.begin(), stencil.end(), _1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique.inl#L88)

<a id="operand-1783d4c70219051"></a> `thrust::detail::it_difference_t<InputIterator> count`。统计满足谓词的输入数。实参 `exec, first, last, _1 == value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/count.inl#L54)

<a id="operand-3e342273e598b22"></a> `thrust::detail::it_difference_t<InputIterator> count_if`。先映射各输入，再用指定初值与二元运算归约。实参 `exec, first, last, unary_op, CountType(0), binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/count.inl#L66)

<a id="operand-fd20c30918f23b2"></a> `thrust::detail::it_difference_t<RandomAccessIterator> operator()`。定位首个不小于目标值的元素。实参 `begin, end, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L47)

<a id="operand-3830260bae6af19"></a> `thrust::detail::it_difference_t<RandomAccessIterator> operator()`。定位首个大于目标值的元素。实参 `begin, end, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/binary_search.inl#L57)

<a id="operand-3f01ccac350af2a"></a> `thrust::detail::it_value_t<InputIterator> reduce`。以当前初始值和运算归约输入范围。实参 `exec, first, last, T(0)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/reduce.inl#L32)

<a id="operand-a8d730044624efa"></a> `thrust_algorithm`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `thrust::cuda::par_nosync.on(stream), dfirst, dlast, dout, my_transform_functor()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/examples/stf/thrust_zip_iterator.cu#L75)

<a id="operand-80f1c3eb2043e55"></a> `toString`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `sm_version >= 90 && "Invalid cutlass GEMM config"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L417)

<a id="operand-4283423a9257d77"></a> `toString`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `sm_version < 90 && "Invalid cutlass GEMM config"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/include/flashinfer/gemm/cutlass_gemm_configs.h#L429)

<a id="operand-d020e2abed26b61"></a> `to_arch_id`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__has_known_arch(__cc), "this compute capability cannot be converted to arch id"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L128)

<a id="operand-150ebc21273eac1"></a> `to_arch_specific_id`。在断言启用情况下检查传入布尔条件。实参 `::cuda::__has_known_specific_arch(__cc), "this compute capability cannot be converted to arch specific id"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/arch_id.h#L139)

<a id="operand-99cdb70d9a2c432"></a> `transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `select_system(system1, system2), first, last, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/transform.h#L177)

<a id="operand-98c9328a011b587"></a> `transform`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `select_system(system1, system2, system3), first1, last1, first2, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/transform.h#L329)

<a id="operand-b9173539d395d49"></a> `transform_n`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `first, first + count, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L252)

<a id="operand-4ae4fbf4e192051"></a> `transform_n`。按输入迭代范围逐元素应用操作，写到对应输出范围。实参 `first1, first1 + count, first2, result, op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/transform.h#L279)

<a id="operand-a9d169048805033"></a> `transform_reduce`。先映射各输入，再用指定初值与二元运算归约。实参 `select_system(system), first, last, unary_op, init, binary_op`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/transform_reduce.inl#L65)

<a id="operand-9d89aad24bdece7"></a> `transpose`。生成按步长递增的逻辑下标，不需要存储整张序列。实参 `size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L53)

<a id="operand-641d13ba54f1a3f"></a> `transpose`。按索引从源范围收集并依次写出。实参 `thrust::make_transform_iterator(indices, transpose_index(n, m)), thrust::make_transform_iterator(indices, transpose_index(n, m)) + dst.size(), src.begin(), dst.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/summed_area_table.cu#L55)

<a id="operand-582ac9783175217"></a> `trtllm_bf16_moe`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `launcher_it != launchers_map.end(), "Internal error: missing BF16 MoE launcher for tile_N=", tile_N`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L2142)

<a id="operand-ca2936665f564b2"></a> `trtllm_fp4_block_scale_moe`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `launcher_it != launchers_map.end(), "Internal error: missing FP4 block-scale MoE launcher for tile_N=", tile_N`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L2521)

<a id="operand-afc8884fb0e2b30"></a> `trtllm_fp8_block_scale_moe`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `launcher_it != launchers_map.end(), "Internal error: missing FP8 block-scale MoE launcher for tile_N=", tile_N`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L2373)

<a id="operand-85dabd33673800a"></a> `trtllm_fp8_per_tensor_scale_moe`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `launcher_it != launchers_map.end(), "Internal error: missing FP8 per-tensor MoE launcher for tile_N=", tile_N`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L2232)

<a id="operand-027524a09a10a41"></a> `trtllm_mxint4_block_scale_moe`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `launcher_it != launchers_map.end(), "Internal error: missing MXINT4 block-scale MoE launcher for tile_N=", tile_N`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/trtllm_fused_moe_kernel_launcher.cu#L2622)

<a id="operand-12dbb5a0d4a1a79"></a> `type`。在断言启用情况下检查传入布尔条件。实参 `__node_ != nullptr, "cannot get the type of a null graph node"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__graph/graph_node_ref.cuh#L192)

<a id="operand-d9c1e6339d609dc"></a> `ulysses_varlen_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `seq_lens_q, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L141)

<a id="operand-bc29f226396f571"></a> `ulysses_varlen_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `seq_lens_kv, dtype=torch.int32`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L152)

<a id="operand-aa55e5257767d33"></a> `unblock_and_wait_stream`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/host_launch.cu#L27)

<a id="operand-31229d7bf840ad5"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L48)

<a id="operand-04ac254a30db6ca"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L49)

<a id="operand-f5b3d44e3afa3b7"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementE, LayoutE`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L50)

<a id="operand-cb0f7b8943441fb"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L48)

<a id="operand-da8c552a1d05100"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L49)

<a id="operand-6874133053e0be0"></a> `uncompress`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementE, LayoutE`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L50)

<a id="operand-d3b76a7d3154047"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L128)

<a id="operand-c42095e3af7da57"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L129)

<a id="operand-70944ffa285275d"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementE, LayoutE`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/tools/util/include/cutlass/util/host_uncompress.h#L130)

<a id="operand-295fa868c294327"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L128)

<a id="operand-513d7ebe4e8e277"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementA, LayoutA`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L129)

<a id="operand-083e63d06857fd7"></a> `uncompress_ell_block_sparse`。将元素类型和具体 layout 绑定到存储引用。实参 `ElementE, LayoutE`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/tools/util/include/cutlass/util/host_uncompress.h#L130)

<a id="operand-3d49881f26b0f63"></a> `uneven_cp_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[seq_len_cur_rank], dtype=torch.int32, device=device`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L305)

<a id="operand-a604702b12f6ca7"></a> `uneven_cp_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `ring_ranks`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L329)

<a id="operand-0253f6a46bc3ef7"></a> `uneven_cp_config`。构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `ulysses_ranks`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/flashinfer/parallel_attention/utils.py#L333)

<a id="operand-5170508d941c42c"></a> `unexpectedEnqueue`。分配并按该封装的初始化合同准备连续缓冲，元素数量及错误码取实际调用。实参 `&unex, 1`。 [源中调用或条件](https://github.com/NVIDIA/nccl/blob/1933fdd6360a8bfccaa0166bd71bce363d32e5b6/src/bootstrap.cc#L981)

<a id="operand-aa44332547e0732"></a> `uninitialized_copy_with_allocator`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L81)

<a id="operand-c4f393b7c91c57d"></a> `uninitialized_copy_with_allocator`。把给定操作应用到范围内每个输入。实参 `to_system, begin, end, copy_construct_with_allocator<Allocator, InputType, OutputType>{a}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L96)

<a id="operand-6405a38b63cf190"></a> `uninitialized_copy_with_allocator_n`。按同一逻辑下标组成多个底层元素的引用元组。实参 `IteratorTuple`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/allocator/copy_construct_range.h#L126)

<a id="operand-1ba007d587fb163"></a> `uninitialized_fill`。用给定值填充整个目标范围。实参 `exec, first, last, x`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L34)

<a id="operand-e84f943a0f2d049"></a> `uninitialized_fill`。把给定操作应用到范围内每个输入。实参 `exec, first, last, thrust::detail::uninitialized_fill_functor<ValueType>{x}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/uninitialized_fill.inl#L47)

<a id="operand-99b52f00134b8bf"></a> `unique`。将相邻相等的元素压缩成一项。实参 `select_system(system), first, last`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/unique.inl#L186)

<a id="operand-f213659fa202ba2"></a> `unique`。将相邻相等的元素压缩成一项。实参 `select_system(system), first, last, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/unique.inl#L199)

<a id="operand-e3ff419ecd9e386"></a> `unique`。将相邻相等的元素压缩成一项。实参 `exec, first, last, binary_pred`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/omp/detail/unique.h#L29)

<a id="operand-540adb56aaf7e62"></a> `unique_by_key_copy`。按同一逻辑下标组成多个底层元素的引用元组。实参 `::cuda::std::tuple<OutputIterator1, OutputIterator2>`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/system/detail/generic/unique_by_key.inl#L98)

<a id="operand-a9f17e1b0554931"></a> `unique_id`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `_value >= 0 && "Reading a dead unique_id is not allowed."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L42)

<a id="operand-0d27be639a9a816"></a> `unique_id`。启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `val >= 0 && "A unique_id must contain a non-negative value."`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/unique_id.cuh#L47)

<a id="operand-fe0bf0f4cebe792"></a> `unpin_memory`。检查内部 CUDA 操作返回状态，把失败传播到调用者。实参 `cudaGetLastError()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cudax/include/cuda/experimental/__stf/utility/memory.cuh#L293)

<a id="operand-94f96e62262a636"></a> `update_permutation`。按索引从源范围收集并依次写出。实参 `permutation.begin(), permutation.end(), keys.begin(), temp.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lexicographical_sort.cu#L22)

<a id="operand-d85a3d9c57706d0"></a> `update_permutation`。保持等价 key 原序并同步重排 value。实参 `temp.begin(), temp.end(), permutation.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/lexicographical_sort.cu#L25)

<a id="operand-9b27d7d28da0be9"></a> `upper_bound`。定位首个大于目标值的元素。实参 `select_system(system), first, last, value`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L312)

<a id="operand-267b8367b1a28d4"></a> `upper_bound`。定位首个大于目标值的元素。实参 `select_system(system), first, last, value, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L325)

<a id="operand-6c724bddaec4630"></a> `upper_bound`。定位首个大于目标值的元素。实参 `select_system(system1, system2, system3), first, last, values_first, values_last, output`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L451)

<a id="operand-976061ebd6dc147"></a> `upper_bound`。定位首个大于目标值的元素。实参 `select_system(system1, system2, system3), first, last, values_first, values_last, output, comp`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/thrust/detail/binary_search.inl#L474)

<a id="operand-d98a78f297ddc71"></a> `user_complex`。以模板标量类型表示实部和虚部，精度由该类型决定。实参 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_complex.cu#L686)

<a id="operand-e530b88e38d8002"></a> `validate_A_tensor`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `A`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L53)

<a id="operand-f01955421ff6491"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.size(0) == nheads, "A.size(0) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L55)

<a id="operand-03e2bca371c0729"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.size(1) == dim, "A.size(1) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L56)

<a id="operand-71284ea98e0be31"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.size(2) == dstate, "A.size(2) must equal dstate"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L57)

<a id="operand-d6ae8f7f00de53c"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.stride(0) == 1, "A.stride(0) must be 1, got ", A.stride(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L58)

<a id="operand-8da6b767941d6ba"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.stride(1) == 0, "A.stride(1) must be 0 (broadcasted), got ", A.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L59)

<a id="operand-ddc0e9884b1c7af"></a> `validate_A_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `A.stride(2) == 0, "A.stride(2) must be 0 (broadcasted), got ", A.stride(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L60)

<a id="operand-98664eab42a3763"></a> `validate_D_tensor`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `D`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L44)

<a id="operand-85db2765e46f19b"></a> `validate_D_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.size(0) == nheads, "D.size(0) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L46)

<a id="operand-03e52fbf1b3804c"></a> `validate_D_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.size(1) == dim, "D.size(1) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L47)

<a id="operand-464516d4754c220"></a> `validate_D_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.stride(0) == 1, "D.stride(0) must be 1, got ", D.stride(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L48)

<a id="operand-9efb66ef44d81b9"></a> `validate_D_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.stride(1) == 0, "D.stride(1) must be 0 (broadcasted), got ", D.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L49)

<a id="operand-e7aa53f2a683028"></a> `validate_dt_bias_tensor`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `bias`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L67)

<a id="operand-f46bd62ada61389"></a> `validate_dt_bias_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `bias.size(0) == nheads, "dt_bias.size(0) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L69)

<a id="operand-814b2a4e05fd7cc"></a> `validate_dt_bias_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `bias.size(1) == dim, "dt_bias.size(1) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L70)

<a id="operand-0e537f426575988"></a> `validate_dt_bias_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `bias.stride(0) == 1, "dt_bias.stride(0) must be 1, got ", bias.stride(0)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L71)

<a id="operand-646a576688d85c9"></a> `validate_dt_bias_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `bias.stride(1) == 0, "dt_bias.stride(1) must be 0 (broadcasted), got ", bias.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L72)

<a id="operand-94d04f7265292d0"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `D.dtype() == weight_dtype, "D must have the same dtype as dt"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L133)

<a id="operand-8148b51fd2ee4f7"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `B.dtype() == input_dtype, "B must have the same dtype as x"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L134)

<a id="operand-1662f9cf6bc993f"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `C.dtype() == input_dtype, "C must have the same dtype as x"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L135)

<a id="operand-8584558a767ef11"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `dt_bias.value().dtype() == weight_dtype, "dt_bias must have the same dtype as dt"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L137)

<a id="operand-576c1c188bea387"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `z.value().dtype() == input_dtype, "z must have the same dtype as x"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L141)

<a id="operand-bf3f7224afb75df"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `out.value().dtype() == input_dtype, "out must have the same dtype as x"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L144)

<a id="operand-0352318a61bde40"></a> `validate_dtype_consistency`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `intermediate_states_buffer.value().dtype() == state_dtype, "intermediate_states_buffer must have the same dtype as state"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L147)

<a id="operand-504a4f801692299"></a> `validate_intermediate_state_indices`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `intermediate_state_indices.value()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L93)

<a id="operand-b62e989b9cc98dd"></a> `validate_intermediate_state_indices`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `intermediate_state_indices.value().size(0) == batch, "intermediate_state_indices.shape must be (", batch, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L96)

<a id="operand-87e4defbcead6eb"></a> `validate_intermediate_states_buffer`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `intermediate_states_buffer.value()`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L103)

<a id="operand-479033ce4befb40"></a> `validate_not_lock_free`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `big_not_lockfree_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_cuda_generic.pass.cpp#L20)

<a id="operand-7e761773304ac2e"></a> `validate_not_lock_free`。按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `big_not_lockfree_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/heterogeneous/atomic/atomic_std_generic.pass.cpp#L20)

<a id="operand-60bfecd6852092c"></a> `validate_state_batch_indices`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `sbi.dim() == 1 &#124;&#124; sbi.dim() == 2, "state_batch_indices must be 1D or 2D, got ", sbi.dim(), "D"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L80)

<a id="operand-987a20e34bdb5d8"></a> `validate_state_batch_indices`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `sbi.size(0) >= batch, "state_batch_indices.size(0) must be >= batch (", batch, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L82)

<a id="operand-b47dd04524bf1cc"></a> `validate_state_batch_indices`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `sbi.size(1) >= max_seqlen, "state_batch_indices.size(1) must be >= max_seqlen (", max_seqlen, ")"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L85)

<a id="operand-1cbdbf8f8c3f8b0"></a> `validate_state_scale`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `scale`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L111)

<a id="operand-ac46e02e29240d3"></a> `validate_state_scale`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `scale.size(0) == state_cache_size, "state_scale.size(0) must equal state_cache_size"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L113)

<a id="operand-48ee1e38887da5a"></a> `validate_state_scale`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `scale.size(1) == nheads, "state_scale.size(1) must equal nheads"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L115)

<a id="operand-12c2a8e47a5de38"></a> `validate_state_scale`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `scale.size(2) == dim, "state_scale.size(2) must equal dim"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L116)

<a id="operand-571e95be4dc9673"></a> `validate_state_scale`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `scale.stride(2) == 1, "state_scale.stride(2) must be 1, got ", scale.stride(2)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L118)

<a id="operand-70b09c497efbdbe"></a> `validate_state_scale`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `scale.stride(1) == dim, "state_scale.stride(1) must equal dim, got ", scale.stride(1)`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L119)

<a id="operand-e41180c6b9261f0"></a> `validate_state_tensor`。检查传入表达式的运行时条件或 CUDA 状态，精确定义由该文件的宏决定。实参 `state`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L31)

<a id="operand-86d9c6d497619ac"></a> `validate_state_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `strides[3] == 1, "state dimension 3 (dstate) must have stride 1"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L36)

<a id="operand-a064251c18c4a81"></a> `validate_state_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `strides[2] == sizes[3], "state dimension 2 (dim) must be contiguous with dimension 3"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L37)

<a id="operand-a315846776eba16"></a> `validate_state_tensor`。在 FlashInfer 的选中路径检验调用前提，失败走错误分支。实参 `strides[1] == sizes[2] * sizes[3], "state dimension 1 (nheads) must be contiguous with dimension 2"`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/selective_state_update.cu#L39)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
