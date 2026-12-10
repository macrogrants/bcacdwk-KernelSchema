# SM70 conv · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-e622659210dd2d"></a> **`::Conv2dFpropSM70TestResidualBlock`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM70_SUPPORTED)`。

<a id="type-e622659210dd2d-15b985"></a> 回写路径 `EpilogueOutputOp` 在此特化采用 `epilogue::thread::LinearCombinationResidualBlock< ElementD, ElementAccumulator, ElementCompute, ElementC, 8, ActivationOp, BinaryOp, UnaryOp >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/test/unit/conv/device/conv2d_fprop_with_broadcast_sm70.cu#L70)

[返回SM70 conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-0c2d3ff60)
