# PORTABLE · 算法实参和分发对象（5）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-515a9125555df00"></a> 比较实际与参考张量；绝对和相对容差以本处给出的 atol、rtol 为准。实际测试是否通过需看执行结果。实参 `np.array(attn_out.astype(jnp.float32)), np.array(attn_ref.astype(jnp.float32)), rtol=0.01, atol=0.01`。 [源中调用或条件](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/docs/tutorials/jax_tvm_ffi/flashinfer_jax_tvm_ffi.py#L1060)

<a id="operand-130ba8922872021"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/41_fused_multi_head_attention/fmha_grouped_problem_visitor.h#L59)

<a id="operand-31b7b94e072c730"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), 1, 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/41_fused_multi_head_attention/fmha_grouped_problem_visitor.h#L59)

<a id="operand-1ff4e9cbd4bc627"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/blas3.h#L133)

<a id="operand-f5e0489fb5c5859"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/blas3.h#L133)

<a id="operand-151395699d74798"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/threadblock_swizzle.h#L113)

<a id="operand-81f08bc10616911"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/threadblock_swizzle.h#L154)

<a id="operand-ea2ebca049151a8"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, (implicit_gemm_problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/conv/threadblock/threadblock_swizzle.h#L185)

<a id="operand-d286228606c092c"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/threadblock_swizzle.h#L113)

<a id="operand-bc3ebc97ec16242"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/threadblock_swizzle.h#L154)

<a id="operand-951a30bd4225996"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, (implicit_gemm_problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/conv/threadblock/threadblock_swizzle.h#L185)

<a id="operand-dcfa8febf7001ff"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/kernel/gemm_grouped_problem_visitor.h#L62)

<a id="operand-3b537df0010fdd1"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [源中调用或条件](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/kernel/gemm_grouped_problem_visitor.h#L62)

<a id="operand-51a52a9d6fdf5c1"></a> 构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `list(range(10)) * 1000, dtype=torch.int32`。 [源中调用或条件](https://github.com/xlite-dev/LeetCUDA/blob/a7d8838dd18acc923a55d5584c1a3d69b3e8888a/kernels/histogram/histogram.py#L23)

<a id="operand-6cd9f12ace35e97"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count/basic.cu#L38)

<a id="operand-4f81f720bc4d1ae"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count/basic.cu#L38)

<a id="operand-9c45ad126e9655c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count/basic.cu#L41)

<a id="operand-82d103887f12fbf"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L47)

<a id="operand-9bb1ce9233c01a1"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L47)

<a id="operand-3ef242e347aeffc"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/count_if/basic.cu#L50)

<a id="operand-c73a42abdb4e5b3"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L50)

<a id="operand-f093d46d0a4ec4a"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L50)

<a id="operand-64224a36ea409a7"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each/basic.cu#L53)

<a id="operand-9d38485a6c570b4"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each_n/basic.cu#L50)

<a id="operand-b1b81f0dbc57e9e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each_n/basic.cu#L50)

<a id="operand-13da643b24b265c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/for_each_n/basic.cu#L53)

<a id="operand-2eebe837cdea680"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate/basic.cu#L41)

<a id="operand-6ce87079f281ac7"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate/basic.cu#L41)

<a id="operand-a7f6aa711524cad"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate/basic.cu#L44)

<a id="operand-8bdde113a4c5d41"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate_n/basic.cu#L41)

<a id="operand-fc35724d3a974b7"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate_n/basic.cu#L41)

<a id="operand-5adf096fff0c16a"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/generate_n/basic.cu#L44)

<a id="operand-32468637f2c79a8"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/reduce/basic.cu#L38)

<a id="operand-28d9e7da9630b47"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/reduce/basic.cu#L38)

<a id="operand-13f93ccb2253a8c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/reduce/basic.cu#L41)

<a id="operand-b15fec539d5b73e"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace/basic.cu#L39)

<a id="operand-789c3b4d4e82860"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace/basic.cu#L39)

<a id="operand-20eb62c6a1bbb03"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace/basic.cu#L42)

<a id="operand-4ac61d0603a6e23"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy/basic.cu#L41)

<a id="operand-5b084f447d62745"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy/basic.cu#L41)

<a id="operand-affd5f2d4c431e8"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy/basic.cu#L44)

<a id="operand-8b0f52a4930289a"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L50)

<a id="operand-8a6eb559d4b38f3"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L50)

<a id="operand-288d9591581bd04"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_copy_if/basic.cu#L53)

<a id="operand-b0ac5c77489c4ef"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_if/basic.cu#L49)

<a id="operand-d532aa3b8093bf8"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_if/basic.cu#L49)

<a id="operand-0b26477a7bccc1d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/replace_if/basic.cu#L52)

<a id="operand-6f316c93113c07d"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/fib.cu#L77)

<a id="operand-39fcb768606adb8"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `fib, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/fib.cu#L77)

<a id="operand-844ce3deeacdaa4"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/benchmarks/bench/transform/fib.cu#L80)

<a id="operand-b1ac6eafecc2d02"></a> 在断言启用情况下检查传入布尔条件。实参 `!__is_smem, "shared memory pointer is not supported on the host"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L73)

<a id="operand-5ae86a019432400"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(__p, ::cuda::device::address_space::shared), "__p must be shared"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L79)

<a id="operand-d7210ed8cb67834"></a> 在断言启用情况下检查传入布尔条件。实参 `__p != nullptr, "__p must not be null"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L85)

<a id="operand-f63a1856ab83ba0"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(__p, ::cuda::device::address_space::global), "__p must be global"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L89)

<a id="operand-48b8e188586c913"></a> 在断言启用情况下检查传入布尔条件。实参 `__p != nullptr, "__p must not be null"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L104)

<a id="operand-e9f985236f9e60e"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(__p, ::cuda::device::address_space::global), "__p must be global"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/annotated_ptr.h#L106)

<a id="operand-1339c1d03192cab"></a> 在断言启用情况下检查传入布尔条件。实参 `__ptr != nullptr, "null pointer"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/apply_access_property.h#L40)

<a id="operand-15cffb558a1f63c"></a> 在断言启用情况下检查传入布尔条件。实参 `__ptr != nullptr, "null pointer"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/apply_access_property.h#L64)

<a id="operand-7560849cb18399f"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::device::is_address_from(__ptr, ::cuda::device::address_space::global), "ptr must be global"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L180)

<a id="operand-a10c043392187a2"></a> 在断言启用情况下检查传入布尔条件。实参 `__primary_size > 0, "primary_size  must be greater than zero"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L181)

<a id="operand-f97d243bd334f97"></a> 在断言启用情况下检查传入布尔条件。实参 `__primary_size <= __total_size, "primary_size must be less than or equal to total_size"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L182)

<a id="operand-bbba9113c9ffcf8"></a> 在断言启用情况下检查传入布尔条件。实参 `__secondary == __l2_evict_t::_L2_Evict_First &#124;&#124; __secondary == __l2_evict_t::_L2_Evict_Unchanged, "secondary policy must be evict_first or evict_unchanged"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L183)

<a id="operand-e91cac394baecb7"></a> 在断言启用情况下检查传入布尔条件。实参 `__fraction > 0.0f && __fraction <= 1.0f, "fraction must be between 0.0f and 1.0f"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L196)

<a id="operand-2196e8e14a12453"></a> 在断言启用情况下检查传入布尔条件。实参 `__secondary == __l2_evict_t::_L2_Evict_First &#124;&#124; __secondary == __l2_evict_t::_L2_Evict_Unchanged, "secondary policy must be evict_first or evict_unchanged"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__annotated_ptr/createpolicy.h#L197)

<a id="operand-f3f4db3f95cb089"></a> 按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_thread_scope.h#L35)

<a id="operand-f33750237cf5ffa"></a> 按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_thread, ::cuda::std::__empty_completion`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_thread_scope.h#L35)

<a id="operand-b98acadf60eb0e5"></a> 按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `thread_scope_block`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__barrier/barrier_thread_scope.h#L37)

<a id="operand-8dab00f99d8c9a5"></a> 在断言启用情况下检查传入布尔条件。实参 `__width >= 0 && __width <= __digits, "width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L73)

<a id="operand-94d437ac0c60d63"></a> 在断言启用情况下检查传入布尔条件。实参 `__start >= 0 && __start <= __digits, "start position out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L74)

<a id="operand-e739e667dc85c3b"></a> 在断言启用情况下检查传入布尔条件。实参 `__start + __width <= __digits, "start position + width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L75)

<a id="operand-a1aa177224cd62e"></a> 在断言启用情况下检查传入布尔条件。实参 `__width >= 0 && __width <= __digits, "width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L99)

<a id="operand-28f6bfd11366a54"></a> 在断言启用情况下检查传入布尔条件。实参 `__start >= 0 && __start <= __digits, "start position out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L100)

<a id="operand-45fa65ba2f75e47"></a> 在断言启用情况下检查传入布尔条件。实参 `__start + __width <= __digits, "start position + width out of range"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__bit/bitfield.h#L101)

<a id="operand-37f91f27c0bf0d4"></a> 在断言启用情况下检查传入布尔条件。实参 `__divisor > 0, "divisor must be positive"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/fast_modulo_division.h#L74)

<a id="operand-acdfe8319629f33"></a> 在断言启用情况下检查传入布尔条件。实参 `!_DivisorIsNeverOne &#124;&#124; __divisor1 != 1, "cuda::fast_mod_div: divisor must not be one"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/fast_modulo_division.h#L75)

<a id="operand-1da92850c895701"></a> 向上取整的商计算 tile/block 数，最后一块可能不满。实参 `__larger_t{1} << __k, __divisor`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__cmath/fast_modulo_division.h#L80)

<a id="operand-e4a3c168beae38e"></a> 在断言启用情况下检查传入布尔条件。实参 `__minor < 10, "invalid minor compute capability"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__device/compute_capability.h#L54)

<a id="operand-8372dba4ff52909"></a> 按所选浮点规则取较大值。实参 `__lhs, __rhs`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__functional/maximum.h#L44)

<a id="operand-69cd70d19ba2776"></a> 在断言启用情况下检查传入布尔条件。实参 `__index() > 0, "The index must be greater than or equal to 0"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/constant_iterator.h#L165)

<a id="operand-159f87aaa887dea"></a> 在断言启用情况下检查传入布尔条件。实参 `__index() + __n >= 0, "The index must be greater than or equal to 0"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/constant_iterator.h#L186)

<a id="operand-c29999bd70536e5"></a> 在断言启用情况下检查传入布尔条件。实参 `__index() - __n >= 0, "The index must be greater than or equal to 0"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/constant_iterator.h#L218)

<a id="operand-c5c61988a54e09d"></a> 按同一逻辑下标组成多个底层元素的引用元组。实参 `_Iterators...`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__iterator/zip_iterator.h#L551)

<a id="operand-52cd47585cb6e9e"></a> 按模板中的 thread scope 建立参与范围；初始化时须给期望到达数。实参 `_Sco, _CompF`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L107)

<a id="operand-4bf519b47ec593f"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::__memcpy_async_check_pre(__destination, __source, __size), "memcpy_async preconditions unmet"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__memcpy_async/memcpy_async.h#L110)

<a id="operand-542939a51ba1f25"></a> 在断言启用情况下检查传入布尔条件。实参 `__rhs != _Rhs{0}, "division by zero"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__numeric/div_overflow.h#L71)

<a id="operand-9a7194c5ce4e8bf"></a> 在断言启用情况下检查传入布尔条件。实参 `__status == cudaSuccess, _MSG`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__runtime/api_wrapper.h#L45)

<a id="operand-381033241a11463"></a> 在断言启用情况下检查传入布尔条件。实参 `!this->has_value(), "__construct called for engaged __optional_storage"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__stream/launch_transform.h#L120)

<a id="operand-810b1f5b5009493"></a> 在断言启用情况下检查传入布尔条件。实参 `::cuda::std::isnan(__start) &#124;&#124; ::cuda::std::isnan(__end) &#124;&#124; __end >= __start, "in_range: __end must be greater than or equal to __start"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__utility/in_range.h#L41)

<a id="operand-88e5faf1a4523f7"></a> 在断言启用情况下检查传入布尔条件。实参 `__shift >= 0 && __shift < 32, "shift must be in range [0, 32)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/lane_mask.h#L255)

<a id="operand-0d0235da7cddb41"></a> 在断言启用情况下检查传入布尔条件。实参 `__shift >= 0 && __shift < 32, "shift must be in range [0, 32)"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/__warp/lane_mask.h#L281)

<a id="operand-f3d2239a1a85eee"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `terminate_handler`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/include/cuda/std/__exception/terminate.h#L49)



















<a id="operand-990f54af5c23bf1"></a> 按元素类型及 scope 提供原子访问；Host std::atomic 和 device 的作用域分别核。实参 `int`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/launch/host_launch.cu#L172)

<a id="operand-c57ef695282a637"></a> 选择库的 device 系统策略。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/stream/stream_smoke.cu#L123)

<a id="operand-40a1ac83fcf6a9a"></a> 选择库的 device 系统策略。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/libcudacxx/cuda/ccclrt/stream/stream_smoke.cu#L125)



<a id="operand-81912ff915b367e"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `state != State::DESTROYED && "copy assigning into destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L46)

<a id="operand-eb9c0949a6b6829"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::MOVED_FROM && "copying a moved-from object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L47)

<a id="operand-1fa8979664d3155"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::DESTROYED && "copying a destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L48)

<a id="operand-ce50e3a63d6e580"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `state != State::DESTROYED && "move assigning into destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L55)

<a id="operand-017dc8af7a83cb1"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::MOVED_FROM && "double moving from an object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L56)

<a id="operand-7a4fbd60ca212cb"></a> 启用断言时，运行到此处需要谓词成立；发布构建可能移除普通 C assert。实参 `t.state != State::DESTROYED && "moving from a destroyed object"`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/libcudacxx/test/support/tracked_value.h#L57)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
