# PORTABLE · 算法实参和分发对象（8）

结合所选修订和函数查实际使用条件。它们描述源码的调用、测试或适用前提；静态定义与一次实机结果需分别核实。

<a id="operand-fb3f2ae59c8f33e"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference.cu#L27)

<a id="operand-bf6b04527d02581"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference.cu#L30)

<a id="operand-74b20927d328eda"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference_by_key.cu#L39)

<a id="operand-078bcb50b57a555"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference_by_key.cu#L39)

<a id="operand-2ec6267a513e997"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/symmetric_difference_by_key.cu#L42)

<a id="operand-ce5da075bc50b2c"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union.cu#L27)

<a id="operand-f06dc66a7f8f95f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union.cu#L27)

<a id="operand-395e3f949eb9df8"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union.cu#L30)

<a id="operand-a60ae179699db28"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union_by_key.cu#L39)

<a id="operand-213813ceaefcf55"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union_by_key.cu#L39)

<a id="operand-7a039a0814cd193"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/set_operations/union_by_key.cu#L42)

<a id="operand-1851889fb6761c8"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/shuffle/basic.cu#L68)

<a id="operand-78d4a5f1d1a8581"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/shuffle/basic.cu#L68)

<a id="operand-161d3e3c3186f98"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/shuffle/basic.cu#L71)

<a id="operand-c6482187d8462ae"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L34)

<a id="operand-0e71d9a38f48f23"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L34)

<a id="operand-770ad42ef4e43f4"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys.cu#L37)

<a id="operand-6221f02c1edf0af"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L34)

<a id="operand-99dd544a71f502f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L34)

<a id="operand-c9a4c398216bceb"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/keys_custom.cu#L37)

<a id="operand-214a2b30c84cd4f"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L41)

<a id="operand-d34221a2ca2795a"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L41)

<a id="operand-d9e340e92a5b5de"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs.cu#L44)

<a id="operand-1f888f8096b497d"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs_custom.cu#L42)

<a id="operand-430f4851fc90cab"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs_custom.cu#L42)

<a id="operand-2aed07d11d4d5fd"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/sort/pairs_custom.cu#L45)

<a id="operand-f8a7d7a17fdb577"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L27)

<a id="operand-cc85d82b42c5c58"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L27)

<a id="operand-fda445b5b10951b"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/swap_ranges/basic.cu#L30)

<a id="operand-41d91f8fa1ef8ef"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L31)

<a id="operand-1045da9ded6ebf0"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `sequence, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L31)

<a id="operand-202d9eb1867caa4"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L34)

<a id="operand-1a23376ef608321"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L68)

<a id="operand-c30cfa005b661e7"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `seg_size, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L68)

<a id="operand-1048314e85e3d1c"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/tabulate/basic.cu#L71)

<a id="operand-10f7347815e1f63"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/fib.cu#L63)

<a id="operand-5194d79edd37879"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `fib, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/fib.cu#L63)

<a id="operand-c56b390f6b5d146"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/fib.cu#L66)

<a id="operand-e7bc7703ab9b0d4"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if.cu#L34)

<a id="operand-ba4be11eb42c813"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `negate_if, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if.cu#L34)

<a id="operand-e4cea19653b9e5d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if.cu#L37)

<a id="operand-5cc91851fce676b"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `integral_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L36)

<a id="operand-eb0e6f743b6da0c"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `negate_if_stencil, NVBENCH_TYPE_AXES(integral_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L36)

<a id="operand-3d262b6459b58c3"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform/if_stencil.cu#L38)

<a id="operand-c7c48e4f5dc2854"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L38)

<a id="operand-326b7211cfe9da5"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L38)

<a id="operand-29d926eab1040fb"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/transform_reduce/sum.cu#L41)

<a id="operand-8a19dace1c77868"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `fundamental_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/basic.cu#L36)

<a id="operand-258e942056b58c8"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(fundamental_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/basic.cu#L36)

<a id="operand-7e7491894ad8b7b"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/basic.cu#L39)

<a id="operand-f7a6a88b56714df"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `key_types, value_types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L54)

<a id="operand-b04405b1fe0f0a9"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(key_types, value_types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L54)

<a id="operand-6dcc6a7b8776bae"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/unique/by_key.cu#L57)

<a id="operand-acce40808ad63e5"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L39)

<a id="operand-3b63f1c7415ea89"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L39)

<a id="operand-57fee56f0b05c2d"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/base.cu#L42)

<a id="operand-fff2de7d6c27981"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L39)

<a id="operand-e6fdda5c3a70f9f"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L39)

<a id="operand-b4a59d42fa989c5"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/lower_bound.cu#L42)

<a id="operand-b89b5bd46d4cda6"></a> 为 benchmark 生成编译期类型轴，轴内组合只代表供执行的候选。实参 `types`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/upper_bound.cu#L39)

<a id="operand-82f4f4e43f36866"></a> 登记 benchmark 的编译期类型轴，枚举不证明实际运行。实参 `basic, NVBENCH_TYPE_AXES(types)`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/upper_bound.cu#L39)

<a id="operand-fbc3d01287a6311"></a> 指定 benchmark 扫描轴的上下限、步长或取值集合。实参 `16, 28, 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/benchmarks/bench/vectorized_search/upper_bound.cu#L42)

<a id="operand-6d1f7ce818d23c4"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L38)

<a id="operand-56e2ae7859eeebf"></a> 按需对被解引用的底层值应用 unary 函子。实参 `repeat_functor, CountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L39)

<a id="operand-a9562bc2c781435"></a> 以索引迭代器选择底层元素。实参 `Iterator, TransformIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/repeated_range.cu#L40)

<a id="operand-34d334f0340ddaa"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L38)

<a id="operand-a74c45ce84c35e3"></a> 按需对被解引用的底层值应用 unary 函子。实参 `stride_functor, CountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L39)

<a id="operand-68417e456bf5274"></a> 以索引迭代器选择底层元素。实参 `Iterator, TransformIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/strided_range.cu#L40)

<a id="operand-5419774d726daaa"></a> 生成按步长递增的逻辑下标，不需要存储整张序列。实参 `difference_type`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L38)

<a id="operand-4fe84e134869f0e"></a> 按需对被解引用的底层值应用 unary 函子。实参 `tile_functor, CountingIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L39)

<a id="operand-44b387857c54166"></a> 以索引迭代器选择底层元素。实参 `Iterator, TransformIterator`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/examples/tiled_range.cu#L40)

<a id="operand-9eaf0a4a987a9ec"></a> 计算相邻输入的差。实参 `input.begin(), input.end(), output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L20)

<a id="operand-81708160bd8effb"></a> 计算相邻输入的差。实参 `input.begin(), input.end(), output.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L26)

<a id="operand-572cc646a3fbdfb"></a> 计算相邻输入的差。实参 `input.begin(), input.end(), input.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L33)

<a id="operand-bf6667f0298e57c"></a> 计算相邻输入的差。实参 `h_input.begin(), h_input.end(), h_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L54)

<a id="operand-41c96465391b8dd"></a> 计算相邻输入的差。实参 `d_input.begin(), d_input.end(), d_output.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L55)

<a id="operand-a83bce2bbd47d23"></a> 计算相邻输入的差。实参 `h_input.begin(), h_input.end(), h_output.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L61)

<a id="operand-cd2998c3fe3885e"></a> 计算相邻输入的差。实参 `d_input.begin(), d_input.end(), d_output.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L62)

<a id="operand-0ea6aaf28e47268"></a> 计算相邻输入的差。实参 `h_input.begin(), h_input.end(), h_input.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L69)

<a id="operand-2ef3f5df4190c33"></a> 计算相邻输入的差。实参 `d_input.begin(), d_input.end(), d_input.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L70)

<a id="operand-b2ba8016cb8c130"></a> 计算相邻输入的差。实参 `h_input.begin(), h_input.end(), h_output.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L93)

<a id="operand-4f8218ab749a20f"></a> 计算相邻输入的差。实参 `d_input.begin(), d_input.end(), d_output.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L94)

<a id="operand-8859208181d1730"></a> 计算相邻输入的差。实参 `h_input.cbegin(), h_input.cend(), h_input.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L97)

<a id="operand-c18523e86df4d6a"></a> 计算相邻输入的差。实参 `d_input.cbegin(), d_input.cend(), d_input.begin(), ::cuda::std::plus<T>()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L98)

<a id="operand-33e3616d0599a23"></a> 计算相邻输入的差。实参 `h_input.begin(), h_input.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L116)

<a id="operand-ed0fe3c53ec3c1c"></a> 计算相邻输入的差。实参 `d_input.begin(), d_input.end(), thrust::make_discard_iterator()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L118)

<a id="operand-b657772bc2c064b"></a> 计算相邻输入的差。实参 `sys, d_input.begin(), d_input.end(), d_input.begin()`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L139)

<a id="operand-a1ec6a4f5687c05"></a> 计算相邻输入的差。实参 `thrust::retag<my_tag>(d_input.begin()), thrust::retag<my_tag>(d_input.end()), thrust::retag<my_tag>(d_input.begin())`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_adjacent_difference.cu#L155)

<a id="operand-c5dfdb2b996c1a1"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L23)

<a id="operand-78e5080a29e9d2b"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L24)

<a id="operand-9c06ffcc1927119"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L25)

<a id="operand-44f01f187da3ed2"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L26)

<a id="operand-139b621b076bd34"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L27)

<a id="operand-49f8ec9e66fcaac"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 5`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L28)

<a id="operand-3a0f004f0ccf3be"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 6`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L29)

<a id="operand-0b8ca0c93d1ca87"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 7`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L30)

<a id="operand-5da7dc8666cade5"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 8`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L31)

<a id="operand-da4440ca4096d8e"></a> 定位首个不小于目标值的元素。实参 `vec.begin(), vec.end(), 9`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L32)

<a id="operand-77f2e7fac1e6d8c"></a> 定位首个不小于目标值的元素。实参 `sys, vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L48)

<a id="operand-4576b680d855bb9"></a> 定位首个不小于目标值的元素。实参 `thrust::retag<my_tag>(vec.begin()), thrust::retag<my_tag>(vec.end()), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L64)

<a id="operand-1f513f70e2a0dbe"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 0`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L74)

<a id="operand-2277e07986e085c"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 1`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L75)

<a id="operand-e9a20a1bc49dc62"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 2`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L76)

<a id="operand-782c84679cbff9d"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 3`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L77)

<a id="operand-d7a8bdffe88f52e"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 4`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L78)

<a id="operand-daa11b2bf71c38e"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 5`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L79)

<a id="operand-574cb6af93fde45"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 6`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L80)

<a id="operand-1e4c56a0c25978a"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 7`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L81)

<a id="operand-16d3cceb6cc3add"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 8`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L82)

<a id="operand-3658c2bdbec692f"></a> 定位首个大于目标值的元素。实参 `vec.begin(), vec.end(), 9`。 [源中调用或条件](https://github.com/NVIDIA/cccl/blob/876867684f7fac130e0f5911236e0a92a970d4fd/thrust/testing/catch2_test_binary_search.cu#L83)

[返回PORTABLE 专题](launch-and-data-movement.md#dispatch) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](launch-and-data-movement-dispatch-guide.md#category-48e870b2a)
