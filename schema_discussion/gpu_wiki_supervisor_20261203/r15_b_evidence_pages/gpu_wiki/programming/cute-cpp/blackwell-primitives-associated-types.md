# BLACKWELL primitives · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-dd0090f096b028"></a> **`MlaFwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-dd0090f096b028-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L376)

<a id="type-dd0090f096b028-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L377)

<a id="type-dd0090f096b028-1f97d7"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L381)

<a id="type-dd0090f096b028-b99454"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L382)

<a id="type-dd0090f096b028-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L383)

<a id="type-dd0090f096b028-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L385)

<a id="type-dd0090f096b028-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L386)

<a id="type-dd0090f096b028-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L387)

<a id="type-dd0090f096b028-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L388)

<a id="type-dd0090f096b028-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L389)

<a id="type-dd0090f096b028-5381ee"></a> 回写路径 `OrderLoadEpilogue` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, true_type, false_type>`。 [具体特化](https://github.com/mit-han-lab/KernelWiki/blob/2777d18ffb3a3d682d8f25a3e3b8864d925a5ff1/artifacts/kernels/flashmla/full/77_blackwell_mla_fwd.cu#L402)

<a id="type-09401142ff1d56"></a> **`Options`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-09401142ff1d56-1b39f8"></a> 元素或操作数表示 `ElementDA` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/112_blackwell_ssd.cu#L69)

<a id="type-150e6e57b4196c"></a> **`TestBed`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-150e6e57b4196c-8c993c"></a> tile 几何 `TileShape` 在此特化采用 `decltype(make_shape(Options::L, Options::D, Options::N))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/112_blackwell_ssd/112_blackwell_ssd.cu#L374)

[返回BLACKWELL primitives 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
