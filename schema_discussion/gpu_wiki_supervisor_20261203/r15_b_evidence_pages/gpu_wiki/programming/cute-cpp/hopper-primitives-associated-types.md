# HOPPER primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-469e3b47ea336b"></a> **`::gett_kernel`**。

<a id="type-469e3b47ea336b-e09363"></a> `TileShape` 的形状在该实例绑定为 `Shape<Shape<_128>, Shape<_128>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/gett_kernel.cuh#L77)

<a id="type-469e3b47ea336b-fee2b0"></a> GEMM kernel 在此以问题形状 `ProblemShapeMNKL`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/gett_kernel.cuh#L112)

<a id="type-795f1347f91ac6"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-795f1347f91ac6-ae2331"></a> `RowModeStridesA` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L154)

<a id="type-795f1347f91ac6-8f3470"></a> `RedModeStridesA` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L155)

<a id="type-795f1347f91ac6-e20960"></a> `BatModeStridesA` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L156)

<a id="type-795f1347f91ac6-00b2f7"></a> `ColModeStridesB` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L160)

<a id="type-795f1347f91ac6-9fb212"></a> `RedModeStridesB` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L161)

<a id="type-795f1347f91ac6-ac7f39"></a> `BatModeStridesB` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L162)

<a id="type-795f1347f91ac6-d7c283"></a> `RowModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L165)

<a id="type-795f1347f91ac6-fcc5a6"></a> `ColModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L166)

<a id="type-795f1347f91ac6-c5c6ba"></a> `BatModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L167)

<a id="type-795f1347f91ac6-ff5b47"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/51_hopper_gett/51_hopper_gett.cu#L186)

<a id="type-5ec887673e0d19"></a> **`ExampleRunner`**。

<a id="type-5ec887673e0d19-eb48c6"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `gemm::kernel::GemmGather< ProblemShape, Mainloop, Epilogue, void, GatherA, GatherB >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L216)

<a id="type-5ec887673e0d19-84b895"></a> 主循环路径 `MainloopRef` 在此特化采用 `Mainloop`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L252)

<a id="type-5ec887673e0d19-47eca9"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopRef` 和 epilogue `EpilogueRef` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L262)

<a id="type-5ec887673e0d19-ab92cf"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `MainloopOpt` 和 epilogue `EpilogueOpt` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/52_hopper_gather_scatter_fusion/52_hopper_gather_scatter_fusion.cu#L296)

<a id="type-2a53878c3c635d"></a> **`Options`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-2a53878c3c635d-1b39f8"></a> 元素或操作数表示 `ElementDA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L69)

<a id="type-7c1c02013d638a"></a> **`TestBed`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-7c1c02013d638a-8c993c"></a> tile 几何 `TileShape` 在此特化采用 `decltype(make_shape(Options::L, Options::D, Options::N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/111_hopper_ssd/111_hopper_ssd.cu#L373)

[返回HOPPER primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
