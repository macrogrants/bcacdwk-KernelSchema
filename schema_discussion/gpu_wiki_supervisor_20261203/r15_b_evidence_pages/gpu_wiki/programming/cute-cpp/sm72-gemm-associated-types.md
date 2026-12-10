# SM72 gemm · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-fac9b19443cdca"></a> **`wmma_sm72`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM72_ENABLED)`。

<a id="type-fac9b19443cdca-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/gemm/warp/wmma_sm72.cu#L71)

<a id="type-a2f8141c807831"></a> **`wmma_sm72`**。条件 `编译分支 defined(CUTLASS_ARCH_WMMA_SM72_ENABLED)`。

<a id="type-a2f8141c807831-185b9e"></a> 运算类型 `WmmaTensorOp` 在此特化采用 `typename gemm::warp::DefaultMmaTensorOpWmma< WarpShape, InstructionShape, ElementA, LayoutA, ElementB, LayoutB, ElementC, LayoutC>::Type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/gemm/warp/wmma_sm72.cu#L71)

[返回SM72 gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0ddc6d077)
