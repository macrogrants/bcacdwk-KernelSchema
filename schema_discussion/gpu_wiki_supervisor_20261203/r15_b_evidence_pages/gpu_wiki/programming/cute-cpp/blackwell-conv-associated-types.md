# BLACKWELL conv · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-665edaa43e08b4"></a> **`76_blackwell_conv_wgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-665edaa43e08b4-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L100)

<a id="type-665edaa43e08b4-824db9"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,Shape<_128>,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L116)

<a id="type-665edaa43e08b4-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L143)

<a id="type-4b5b6e169bacb5"></a> **`76_blackwell_conv_fprop`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4b5b6e169bacb5-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L100)

<a id="type-4b5b6e169bacb5-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L116)

<a id="type-4b5b6e169bacb5-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L143)

<a id="type-3d495666e49c7c"></a> **`76_blackwell_conv_dgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3d495666e49c7c-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L100)

<a id="type-3d495666e49c7c-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L116)

<a id="type-3d495666e49c7c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L143)

[返回BLACKWELL conv 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
