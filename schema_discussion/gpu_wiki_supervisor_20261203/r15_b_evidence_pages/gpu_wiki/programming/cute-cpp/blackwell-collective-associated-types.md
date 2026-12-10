# BLACKWELL collective · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e031313245d265"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e031313245d265-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L179)

<a id="type-e031313245d265-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L181)

<a id="type-e031313245d265-d8f1b0"></a> 矩阵乘加路径 `MmaTileMNK` 在此特化采用 `std::conditional_t<Use2SmMma, Shape<_256,_128,_64>, Shape<_128,_128,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L188)

<a id="type-e031313245d265-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L240)

<a id="type-e031313245d265-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L248)

<a id="type-e031313245d265-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L255)

<a id="type-e031313245d265-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L256)

<a id="type-e031313245d265-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L257)

<a id="type-e031313245d265-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L258)

<a id="type-df694f7f0b54f8"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-df694f7f0b54f8-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L183)

<a id="type-df694f7f0b54f8-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L185)

<a id="type-df694f7f0b54f8-d8f1b0"></a> 矩阵乘加路径 `MmaTileMNK` 在此特化采用 `std::conditional_t<Use2SmMma, Shape<_256,_128,_64>, Shape<_128,_128,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L192)

<a id="type-df694f7f0b54f8-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L244)

<a id="type-df694f7f0b54f8-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L252)

<a id="type-df694f7f0b54f8-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L259)

<a id="type-df694f7f0b54f8-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L260)

<a id="type-df694f7f0b54f8-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L261)

<a id="type-df694f7f0b54f8-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L262)

<a id="type-67cd6a75aa926b"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-67cd6a75aa926b-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L183)

<a id="type-67cd6a75aa926b-b70bf2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 2×2×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L185)

<a id="type-67cd6a75aa926b-d8f1b0"></a> 矩阵乘加路径 `MmaTileMNK` 在此特化采用 `std::conditional_t<Use2SmMma, Shape<_256,_128,_64>, Shape<_128,_128,_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L192)

<a id="type-67cd6a75aa926b-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L244)

<a id="type-67cd6a75aa926b-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L252)

<a id="type-67cd6a75aa926b-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L259)

<a id="type-67cd6a75aa926b-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L260)

<a id="type-67cd6a75aa926b-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L261)

<a id="type-67cd6a75aa926b-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/71_blackwell_gemm_with_collective_builder/71_blackwell_gemm_with_collective_builder.cu#L262)

[返回BLACKWELL collective 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
