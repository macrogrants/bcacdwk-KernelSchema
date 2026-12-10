# PORTABLE · 算法实参和分发对象（1）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-957dc431a80b35c"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `double`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/blas3.h#L133)

<a id="operand-70b20d6113b3f40"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/threadblock_swizzle.h#L113)

<a id="operand-abdf78cc1336967"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `tile_m, tile_n, split_k_slices`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/threadblock_swizzle.h#L154)

<a id="operand-90865b1124c8c7e"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `1, (implicit_gemm_problem_size.n() + tile_size.n() - 1) / tile_size.n(), split_k_slices`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/conv/threadblock/threadblock_swizzle.h#L185)

<a id="operand-41944616c264eae"></a> 以 M、N、K 顺序保存 GEMM 的三维坐标。实参 `((problem.m() - 1 + ThreadblockShape::kM) / ThreadblockShape::kM), ((problem.n() - 1 + ThreadblockShape::kN) / ThreadblockShape::kN), 1`。 [源中调用或条件](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/kernel/gemm_grouped_problem_visitor.h#L62)

<a id="operand-8d0fff1affdc6e8"></a> 构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[total_k], device='cpu', dtype=torch.int32`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_fail.py#L39)

<a id="operand-19a5e0d3ad0da1e"></a> 按所选 MMA atom 对分片的 A/B/C 执行乘加。实参 `A, B, out, None, None, 128, 192, 1, 1, pingpong=True, persistent=True, cu_seqlens_k=cu_seqlens_k`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_fail.py#L49)

<a id="operand-43e3a12d54bcf88"></a> 构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[total_k], device='cpu', dtype=torch.int32`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_ok.py#L22)

<a id="operand-d36927feaa4986f"></a> 按所选 MMA atom 对分片的 A/B/C 执行乘加。实参 `A, B, out, None, None, 128, 192, 1, 1, pingpong=True, persistent=True, cu_seqlens_k=cu_seqlens_k`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_load_ok.py#L31)

<a id="operand-c6eb19ab41f79df"></a> 构造由输入数据初始化的输入张量，保留显式形状、device 与 dtype。实参 `[0, m1, total_m], device=device, dtype=torch.int32`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_store_ok.py#L23)

<a id="operand-b4763fa0fad8f41"></a> 按所选 MMA atom 对分片的 A/B/C 执行乘加。实参 `A, B.mT, out, None, None, 128, 128, 1, 1, pingpong=False, persistent=True, cu_seqlens_m=cu_seqlens_m`。 [源中调用或条件](https://github.com/Dao-AILab/quack/blob/0735c7d47572bff49b334d5edf35731dffbd2465/AI/repro_tma_store_ok.py#L28)

<a id="operand-dad918e576a0756"></a> 以模板标量类型表示实部和虚部，精度由该类型决定。实参 `random_value`。 模板 `T`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/c2h/include/c2h/detail/generators.cuh#L67)





<a id="operand-ea21d9e1b52db41"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L86)

<a id="operand-729a6f90e7c8f57"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `left, NVBENCH_TYPE_AXES(types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L86)

<a id="operand-c7d4c4a8983f854"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/adjacent_difference/subtract_left.cu#L89)

<a id="operand-6283ee907166791"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L56)

<a id="operand-42ffa5fbf0eeeb3"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `find_if, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L56)

<a id="operand-d78b2041e4e20fd"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/find_if/base.cu#L57)

<a id="operand-8c47de39e9cdfed"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/base.cu#L55)

<a id="operand-8376ebf7ce48269"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `for_each, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/base.cu#L55)

<a id="operand-a0652d09e67b062"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/base.cu#L58)

<a id="operand-9c688b94131a200"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/copy.cu#L52)

<a id="operand-49e6628175c0e32"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `for_each, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/copy.cu#L52)

<a id="operand-74ad5703193f37e"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/copy.cu#L55)

<a id="operand-e06379e290e69de"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/extents.cu#L58)

<a id="operand-ca6a43fb433b11d"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `for_each_in_extents, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/extents.cu#L58)

<a id="operand-5c9f443f9f4cb29"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/for_each/extents.cu#L61)

<a id="operand-5f387223941bac1"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/keys.cu#L102)

<a id="operand-48dd6f36bb627b5"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `keys, NVBENCH_TYPE_AXES(key_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/keys.cu#L102)

<a id="operand-b9be3c7ad600eaf"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/keys.cu#L105)

<a id="operand-56c7dbcac21f35e"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/pairs.cu#L124)

<a id="operand-0c9384aaa7f8483"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `pairs, NVBENCH_TYPE_AXES(key_types, value_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/pairs.cu#L124)

<a id="operand-50c42e2a38f8cce"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge/pairs.cu#L127)

<a id="operand-5fb4b6f3b3d443f"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L121)

<a id="operand-c855fe93e52cf27"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `keys, NVBENCH_TYPE_AXES(all_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L121)

<a id="operand-244371e83b0172e"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/keys.cu#L124)

<a id="operand-6a46c9bb774a72a"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L142)

<a id="operand-0a746b018e9c269"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `pairs, NVBENCH_TYPE_AXES(key_types, value_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L142)

<a id="operand-e065428d0393039"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/merge_sort/pairs.cu#L145)

<a id="operand-d696a9402a0539c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types, distinct_partitions`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L151)

<a id="operand-32e9189a33537be"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `flagged, NVBENCH_TYPE_AXES(fundamental_types, offset_types, distinct_partitions)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L151)

<a id="operand-e4612988749cd0a"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/flagged.cu#L154)

<a id="operand-3a04adcfdca7c8f"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types, distinct_partitions`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L152)

<a id="operand-67dc34079d024d5"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `partition, NVBENCH_TYPE_AXES(fundamental_types, offset_types, distinct_partitions)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L152)

<a id="operand-826a74a03f4fc7f"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/if.cu#L155)

<a id="operand-f701404177c3b08"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/three_way.cu#L127)

<a id="operand-a4fb8713a329ba7"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `partition, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/three_way.cu#L127)

<a id="operand-2cfb3ed7808ca60"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/partition/three_way.cu#L130)

<a id="operand-10aa8975ae49e55"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L96)

<a id="operand-ebaa90b1ab0cf29"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `radix_sort_keys, NVBENCH_TYPE_AXES(fundamental_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L96)

<a id="operand-404f9133b683435"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/keys.cu#L99)

<a id="operand-36cd0b46f6199d9"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L124)

<a id="operand-8ca48895d57cd13"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `radix_sort_values, NVBENCH_TYPE_AXES(key_types, value_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L124)

<a id="operand-879b2596db98bef"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/radix_sort/pairs.cu#L127)

<a id="operand-86a3f7387e551c4"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `value_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/nondeterministic.cu#L101)

<a id="operand-d76cf35eec0fc36"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `nondeterministic_sum, NVBENCH_TYPE_AXES(value_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/nondeterministic.cu#L101)

<a id="operand-baa29756e74577c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/reduce/nondeterministic.cu#L104)

<a id="operand-6568007e6940d8a"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `bench_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L263)

<a id="operand-ee9c48ba4081295"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `benchmark_impl, NVBENCH_TYPE_AXES(bench_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L263)

<a id="operand-ed2a74ba8324c7a"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/applications/P1/running-min-max.cu#L266)

<a id="operand-dd538f1b2bd12aa"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `all_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/base.cuh#L131)

<a id="operand-54967230f75fb55"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(all_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/base.cuh#L131)

<a id="operand-3fe55b17b9377c4"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/base.cuh#L134)

<a id="operand-e76e9b959628060"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types, some_offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L150)

<a id="operand-6691c93c84f56ca"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `scan, NVBENCH_TYPE_AXES(key_types, value_types, some_offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L150)

<a id="operand-fc0321552c9eca8"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/scan/exclusive/by_key.cu#L153)

<a id="operand-efb4e26065306ea"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, some_offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L105)

<a id="operand-579ad280a50febf"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `power_law, NVBENCH_TYPE_AXES(fundamental_types, some_offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L105)

<a id="operand-563e0aa8f3fa8ce"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `22, 30, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L108)

<a id="operand-7bd5ced41f322eb"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `12, 20, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L109)

<a id="operand-805ae20fa30b78e"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, some_offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L127)

<a id="operand-bc1b1af30de6214"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `uniform, NVBENCH_TYPE_AXES(fundamental_types, some_offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L127)

<a id="operand-19e7e1e5faf93fe"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `22, 30, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L130)

<a id="operand-a8a922152a22f07"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `1, 8, 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L131)

<a id="operand-bd628efb6b56749"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, some_offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L133)

<a id="operand-6a9e70ad204e0af"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `uniform, NVBENCH_TYPE_AXES(fundamental_types, some_offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L133)

<a id="operand-fc1b5d6cde7664d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `22, 30, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L136)

<a id="operand-919bd111ceb6cef"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `10, 18, 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/segmented_radix_sort/keys.cu#L137)

<a id="operand-6a4f836d47e4562"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, select_offset_types, is_in_place`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L148)

<a id="operand-1b9c26353e0d93b"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `select, NVBENCH_TYPE_AXES(fundamental_types, select_offset_types, is_in_place)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L148)

<a id="operand-6e75dceba3cf27c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/flagged.cu#L151)

<a id="operand-a09944c63082aa7"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types, select_offset_types, is_in_place`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/if.cu#L149)

<a id="operand-30b111285b28fb3"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `select, NVBENCH_TYPE_AXES(fundamental_types, select_offset_types, is_in_place)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/if.cu#L149)

<a id="operand-9a38d47683d835e"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/select/if.cu#L152)

<a id="operand-8b36e25c8d2bd9c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/complex_cmp.cu#L49)

<a id="operand-a59b8731ae9994b"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `compare_complex, NVBENCH_TYPE_AXES(offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/complex_cmp.cu#L49)

<a id="operand-ccb7446ee4bcd71"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/complex_cmp.cu#L52)

<a id="operand-b898230a4fcca3b"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fib.cu#L77)

<a id="operand-16f23993abbe18f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `fibonacci, NVBENCH_TYPE_AXES(offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fib.cu#L77)

<a id="operand-4872087a302a222"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fib.cu#L80)

<a id="operand-36a0fea9881cb6d"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fill.cu#L58)

<a id="operand-70f9820949fdea8"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `fill, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fill.cu#L58)

<a id="operand-1b3444d70b600b9"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/fill.cu#L61)

<a id="operand-f2df3374905627c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `value_types, offset_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L89)

<a id="operand-2e0a2084f8ac7aa"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `grayscale, NVBENCH_TYPE_AXES(value_types, offset_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L89)

<a id="operand-32ea3e521c1e54d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/grayscale.cu#L92)

<a id="operand-a35fb24b4f1be26"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `heaviness`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/heavy.cu#L83)

<a id="operand-cf5a159a6335629"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `heavy, NVBENCH_TYPE_AXES(heaviness)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/heavy.cu#L83)

<a id="operand-90876f23469cd3b"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 32, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/benchmarks/bench/transform/heavy.cu#L86)

<a id="operand-cd076e07829025a"></a> 向上取整的商计算 tile/block 数，最后一块可能不满。实参 `num_items_, tile_items`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/cub/grid/grid_even_share.cuh#L128)

<a id="operand-43d11f64e34b263"></a> 计算相邻输入的差。实参 `host_in.begin(), host_in.end(), expected.begin(), cuda::std::minus<value_t>{}`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_custom_policy_hub.cu#L50)

<a id="operand-e58b3478c6b13e0"></a> 接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L62)

<a id="operand-97cc6571a4a69d1"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `cuda::std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L255)

<a id="operand-98893c74c88f0ae"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `cuda::std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L283)

<a id="operand-8ec23239a107d43"></a> 接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_left.cu#L284)

<a id="operand-58463c1f0fbd6ec"></a> 接收并丢弃输出值，算法本身仍可返回计数。原调用的实参/显式模板为 零个显式数据实参。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L62)

<a id="operand-aae82db76879f4f"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `cuda::std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L307)

<a id="operand-b8a54a41b81296d"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `cuda::std::size_t`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/cub/test/catch2_test_device_adjacent_difference_substract_right.cu#L336)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
