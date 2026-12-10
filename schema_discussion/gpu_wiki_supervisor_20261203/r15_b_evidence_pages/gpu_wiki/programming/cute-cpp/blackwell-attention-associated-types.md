# BLACKWELL attention · 构建器与关联类型

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-acfe4951c1ee26"></a> **`::main_single`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-acfe4951c1ee26-0be782"></a> 矩阵原子类型 `UMMA` 在此特化采用 `true_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L781)

<a id="type-4ccf81cf15a63a"></a> **`::main_single`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4ccf81cf15a63a-0be782"></a> 矩阵原子类型 `UMMA` 在此特化采用 `true_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L781)

<a id="type-0ffbf9fa98a535"></a> **`BwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0ffbf9fa98a535-087d44"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L419)

<a id="type-0ffbf9fa98a535-76dbda"></a> `StrideK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L420)

<a id="type-0ffbf9fa98a535-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L421)

<a id="type-0ffbf9fa98a535-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L422)

<a id="type-0ffbf9fa98a535-667811"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L423)

<a id="type-0ffbf9fa98a535-d79ba9"></a> 坐标步长 `StrideDQ` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L426)

<a id="type-0ffbf9fa98a535-0f2b47"></a> 坐标步长 `StrideDK` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L427)

<a id="type-0ffbf9fa98a535-1834da"></a> 坐标步长 `StrideDV` 在此特化采用 `StrideV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L428)

<a id="type-0ffbf9fa98a535-7aa4e5"></a> 坐标步长 `StrideDO` 在此特化采用 `StrideO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L429)

<a id="type-5472558bf63ea5"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5472558bf63ea5-ea2ddb"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L335)

<a id="type-5472558bf63ea5-a25aa2"></a> `StrideNewK` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L336)

<a id="type-5472558bf63ea5-76e3ef"></a> `StrideCacheK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L337)

<a id="type-5472558bf63ea5-1f2926"></a> 坐标步长 `StrideNewV` 在此特化采用 `StrideNewK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L338)

<a id="type-5472558bf63ea5-1403fa"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideCacheK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L339)

<a id="type-5472558bf63ea5-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L340)

<a id="type-e31caf09ca2b7f"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e31caf09ca2b7f-ea2ddb"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L335)

<a id="type-e31caf09ca2b7f-a25aa2"></a> `StrideNewK` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L336)

<a id="type-e31caf09ca2b7f-76e3ef"></a> `StrideCacheK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L337)

<a id="type-e31caf09ca2b7f-1f2926"></a> 坐标步长 `StrideNewV` 在此特化采用 `StrideNewK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L338)

<a id="type-e31caf09ca2b7f-1403fa"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideCacheK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L339)

<a id="type-e31caf09ca2b7f-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L340)

<a id="type-22212c9a848076"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-22212c9a848076-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L418)

<a id="type-22212c9a848076-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L419)

<a id="type-22212c9a848076-16b570"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L423)

<a id="type-22212c9a848076-d9fb23"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L424)

<a id="type-22212c9a848076-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L425)

<a id="type-22212c9a848076-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L427)

<a id="type-22212c9a848076-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L428)

<a id="type-22212c9a848076-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L429)

<a id="type-22212c9a848076-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L430)

<a id="type-22212c9a848076-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L431)

<a id="type-7d9840aa30127e"></a> **`MlaFwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7d9840aa30127e-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L385)

<a id="type-7d9840aa30127e-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L386)

<a id="type-7d9840aa30127e-1f97d7"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L390)

<a id="type-7d9840aa30127e-b99454"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, tuple<int, int>, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L391)

<a id="type-7d9840aa30127e-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L392)

<a id="type-7d9840aa30127e-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L394)

<a id="type-7d9840aa30127e-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L395)

<a id="type-7d9840aa30127e-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L396)

<a id="type-7d9840aa30127e-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L397)

<a id="type-7d9840aa30127e-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L398)

<a id="type-7d9840aa30127e-5381ee"></a> 回写路径 `OrderLoadEpilogue` 在此特化采用 `std::conditional_t<IsOrderLoadEpilogue, true_type, false_type>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla_fwd.cu#L411)

<a id="type-5b3db5b063cce5"></a> **`Runner`**。条件 `编译分支 (defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM103_SUPPORTED))`。

<a id="type-5b3db5b063cce5-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L295)

<a id="type-5b3db5b063cce5-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L296)

<a id="type-5b3db5b063cce5-98841c"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L301)

<a id="type-5b3db5b063cce5-9ce1d9"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L302)

<a id="type-5b3db5b063cce5-9ec44c"></a> 坐标步长 `StrideO` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L303)

<a id="type-5b3db5b063cce5-d42170"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L304)

<a id="type-5b3db5b063cce5-4394e1"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::Sm100FmhaMlaKernelTmaWarpspecialized< TileShape, Element, ElementAcc, ElementOut, ElementAcc, TileScheduler >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/77_blackwell_mla.cu#L312)

<a id="type-bdd728c6d1ee22"></a> **`Runner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bdd728c6d1ee22-430c84"></a> tile 几何 `TileShapeH` 在此特化采用 `tuple_element_t<0, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L291)

<a id="type-bdd728c6d1ee22-0fa063"></a> tile 几何 `TileShapeD` 在此特化采用 `tuple_element_t<2, TileShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L292)

<a id="type-bdd728c6d1ee22-98841c"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L297)

<a id="type-bdd728c6d1ee22-9ce1d9"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int64_t, _1, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L298)

<a id="type-bdd728c6d1ee22-9ec44c"></a> 坐标步长 `StrideO` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L299)

<a id="type-bdd728c6d1ee22-d42170"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L300)

<a id="type-bdd728c6d1ee22-4394e1"></a> 最终 kernel 类型 `Kernel` 在此特化采用 `fmha::kernel::Sm100FmhaMlaKernelTmaWarpspecialized< TileShape, Element, ElementAcc, ElementOut, ElementAcc, TileScheduler >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/77_blackwell_fmha/77_blackwell_mla.cu#L308)

<a id="type-6557d6461ed495"></a> **`Sm100FmhaBwd`**。

<a id="type-6557d6461ed495-89b3b9"></a> 问题形状类型 `ProblemShapeMLA` 在此特化采用 `decltype(to_bwd_shape(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/77_blackwell_fmha/device/fmha_device_bwd.hpp#L141)

[返回BLACKWELL attention 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
