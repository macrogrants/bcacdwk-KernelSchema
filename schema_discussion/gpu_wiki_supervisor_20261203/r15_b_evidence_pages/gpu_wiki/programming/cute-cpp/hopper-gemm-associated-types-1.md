# HOPPER gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-b279812bbb1975"></a> **`69_hopper_int4_fp8_grouped_gemm`**。

<a id="type-b279812bbb1975-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L92)

<a id="type-c1778ec73a18ce"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。

<a id="type-c1778ec73a18ce-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L90)

<a id="type-1e14692dffabd3"></a> **`69_hopper_int4_fp8_grouped_gemm`**。

<a id="type-1e14692dffabd3-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L92)

<a id="type-883c56ddb54e60"></a> **`69_hopper_int4_bf16_grouped_gemm`**。

<a id="type-883c56ddb54e60-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L92)

<a id="type-d837c4a07bac5b"></a> **`69_hopper_int4_bf16_grouped_gemm`**。

<a id="type-d837c4a07bac5b-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L92)

<a id="type-00d030927f2d9c"></a> **`69_hopper_int4_bf16_grouped_gemm`**。

<a id="type-00d030927f2d9c-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L92)

<a id="type-d3ad7edfa5c731"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。

<a id="type-d3ad7edfa5c731-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L90)

<a id="type-ab877cc4adaf63"></a> **`69_hopper_int4_fp8_grouped_gemm`**。

<a id="type-ab877cc4adaf63-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L92)

<a id="type-09b71d63430b26"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。

<a id="type-09b71d63430b26-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L90)

<a id="type-976cdaf2089a27"></a> **`69_hopper_int4_fp8_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-976cdaf2089a27-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L113)

<a id="type-976cdaf2089a27-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L114)

<a id="type-976cdaf2089a27-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L123)

<a id="type-976cdaf2089a27-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L124)

<a id="type-976cdaf2089a27-ec152e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L126)

<a id="type-976cdaf2089a27-7b7a13"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L127)

<a id="type-976cdaf2089a27-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L128)

<a id="type-976cdaf2089a27-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L144)

<a id="type-976cdaf2089a27-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L146)

<a id="type-976cdaf2089a27-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L147)

<a id="type-976cdaf2089a27-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L173)

<a id="type-976cdaf2089a27-35af97"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L190)

<a id="type-976cdaf2089a27-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L196)

<a id="type-976cdaf2089a27-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L202)

<a id="type-976cdaf2089a27-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L203)

<a id="type-976cdaf2089a27-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L204)

<a id="type-976cdaf2089a27-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L205)

<a id="type-6c2a1fd554ac14"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-6c2a1fd554ac14-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L110)

<a id="type-6c2a1fd554ac14-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L111)

<a id="type-6c2a1fd554ac14-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L113)

<a id="type-6c2a1fd554ac14-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L114)

<a id="type-6c2a1fd554ac14-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L115)

<a id="type-6c2a1fd554ac14-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L131)

<a id="type-6c2a1fd554ac14-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L133)

<a id="type-6c2a1fd554ac14-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L134)

<a id="type-6c2a1fd554ac14-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L158)

<a id="type-6c2a1fd554ac14-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L179)

<a id="type-6c2a1fd554ac14-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L185)

<a id="type-6c2a1fd554ac14-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L191)

<a id="type-6c2a1fd554ac14-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L192)

<a id="type-6c2a1fd554ac14-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L193)

<a id="type-6c2a1fd554ac14-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L194)

<a id="type-67fb0f3d0c044e"></a> **`56_hopper_ptr_array_batched_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-67fb0f3d0c044e-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L98)

<a id="type-d4118a2776e9a2"></a> **`57_hopper_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-d4118a2776e9a2-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L120)

<a id="type-4443f9a098cef7"></a> **`56_hopper_ptr_array_batched_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-4443f9a098cef7-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L98)

<a id="type-f225f910cda309"></a> **`57_hopper_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-f225f910cda309-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L120)

<a id="type-c4721092040048"></a> **`113_hopper_grouped_gemm_fused_act`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-c4721092040048-e92397"></a> 问题形状类型 `GroupProblemShape` 在此特化采用 `gemm::GroupProblemShape<ProblemShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L93)

<a id="type-c4721092040048-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L127)

<a id="type-c4721092040048-697be2"></a> 元素或操作数表示 `ElementIntermediate` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L128)

<a id="type-c4721092040048-373066"></a> tile 几何 `EpiTileShape` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L131)

<a id="type-c4721092040048-1452ba"></a> `TileShapeK` 的编译期表示在该实例绑定为 `Int<128 * 8 / sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L133)

<a id="type-c4721092040048-3178e3"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<Pingpong, KernelSchedulePingpong, KernelScheduleCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L143)

<a id="type-c4721092040048-13dbc7"></a> 回写路径 `EpilogueSchedule` 在此特化采用 `conditional_t<Pingpong, epilogue::PtrArrayTmaWarpSpecializedPingpong, epilogue::PtrArrayTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L144)

<a id="type-c4721092040048-e73b35"></a> tile 几何 `TileShape` 在此特化采用 `conditional_t<Pingpong, Shape<_128,_128,TileShapeK>, Shape<_128,_256,TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L145)

<a id="type-c4721092040048-a187df"></a> GEMM kernel 在此以问题形状 `GroupProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L179)

<a id="type-c4721092040048-0ca663"></a> GEMM kernel 在此以问题形状 `GroupProblemShape`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_act.cu#L210)

<a id="type-25cceb4bc0f01a"></a> **`69_hopper_int4_fp8_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-25cceb4bc0f01a-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L113)

<a id="type-25cceb4bc0f01a-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L114)

<a id="type-25cceb4bc0f01a-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L123)

<a id="type-25cceb4bc0f01a-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L124)

<a id="type-25cceb4bc0f01a-ec152e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L126)

<a id="type-25cceb4bc0f01a-7b7a13"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L127)

<a id="type-25cceb4bc0f01a-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L128)

<a id="type-25cceb4bc0f01a-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L144)

<a id="type-25cceb4bc0f01a-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L146)

<a id="type-25cceb4bc0f01a-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L147)

<a id="type-25cceb4bc0f01a-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L173)

<a id="type-25cceb4bc0f01a-35af97"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L190)

<a id="type-25cceb4bc0f01a-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L196)

<a id="type-25cceb4bc0f01a-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L202)

<a id="type-25cceb4bc0f01a-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L203)

<a id="type-25cceb4bc0f01a-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L204)

<a id="type-25cceb4bc0f01a-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L205)

<a id="type-c953638f685b32"></a> **`69_hopper_int4_bf16_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-c953638f685b32-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L113)

<a id="type-c953638f685b32-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L114)

<a id="type-c953638f685b32-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L126)

<a id="type-c953638f685b32-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L127)

<a id="type-c953638f685b32-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L128)

<a id="type-c953638f685b32-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L130)

<a id="type-c953638f685b32-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L131)

<a id="type-c953638f685b32-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L132)

<a id="type-c953638f685b32-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L148)

<a id="type-c953638f685b32-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L150)

<a id="type-c953638f685b32-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L151)

<a id="type-c953638f685b32-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L175)

<a id="type-c953638f685b32-acc73c"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L194)

<a id="type-c953638f685b32-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L215)

<a id="type-c953638f685b32-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L221)

<a id="type-c953638f685b32-f1a6ec"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L234)

<a id="type-c953638f685b32-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L240)

<a id="type-c953638f685b32-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L244)

<a id="type-c953638f685b32-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L245)

<a id="type-c953638f685b32-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L246)

<a id="type-c953638f685b32-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L247)

<a id="type-67754ce8d33d5c"></a> **`56_hopper_ptr_array_batched_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-67754ce8d33d5c-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/56_hopper_ptr_array_batched_gemm/56_hopper_ptr_array_batched_gemm.cu#L98)

<a id="type-5e83bf18b452c0"></a> **`69_hopper_int4_bf16_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-5e83bf18b452c0-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L113)

<a id="type-5e83bf18b452c0-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L114)

<a id="type-5e83bf18b452c0-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L126)

<a id="type-5e83bf18b452c0-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L127)

<a id="type-5e83bf18b452c0-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L128)

<a id="type-5e83bf18b452c0-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L130)

<a id="type-5e83bf18b452c0-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L131)

<a id="type-5e83bf18b452c0-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L132)

<a id="type-5e83bf18b452c0-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L148)

<a id="type-5e83bf18b452c0-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L150)

<a id="type-5e83bf18b452c0-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L151)

<a id="type-5e83bf18b452c0-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L175)

<a id="type-5e83bf18b452c0-acc73c"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L194)

<a id="type-5e83bf18b452c0-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L215)

<a id="type-5e83bf18b452c0-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L221)

<a id="type-5e83bf18b452c0-f1a6ec"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L234)

<a id="type-5e83bf18b452c0-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L240)

<a id="type-5e83bf18b452c0-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L244)

<a id="type-5e83bf18b452c0-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L245)

<a id="type-5e83bf18b452c0-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L246)

<a id="type-5e83bf18b452c0-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L247)

<a id="type-072cb71db25d41"></a> **`69_hopper_int4_bf16_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-072cb71db25d41-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L113)

<a id="type-072cb71db25d41-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L114)

<a id="type-072cb71db25d41-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L126)

<a id="type-072cb71db25d41-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L127)

<a id="type-072cb71db25d41-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L128)

<a id="type-072cb71db25d41-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L130)

<a id="type-072cb71db25d41-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L131)

<a id="type-072cb71db25d41-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L132)

<a id="type-072cb71db25d41-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L148)

<a id="type-072cb71db25d41-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L150)

<a id="type-072cb71db25d41-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L151)

<a id="type-072cb71db25d41-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L175)

<a id="type-072cb71db25d41-acc73c"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L194)

<a id="type-072cb71db25d41-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L215)

<a id="type-072cb71db25d41-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L221)

<a id="type-072cb71db25d41-f1a6ec"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L234)

<a id="type-072cb71db25d41-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L240)

<a id="type-072cb71db25d41-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L244)

<a id="type-072cb71db25d41-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L245)

<a id="type-072cb71db25d41-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L246)

<a id="type-072cb71db25d41-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_bf16_grouped_gemm.cu#L247)

<a id="type-26554ab2f915d6"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-26554ab2f915d6-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L110)

<a id="type-26554ab2f915d6-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L111)

<a id="type-26554ab2f915d6-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L113)

<a id="type-26554ab2f915d6-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L114)

<a id="type-26554ab2f915d6-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L115)

<a id="type-26554ab2f915d6-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L131)

<a id="type-26554ab2f915d6-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L133)

<a id="type-26554ab2f915d6-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L134)

<a id="type-26554ab2f915d6-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L158)

<a id="type-26554ab2f915d6-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L179)

<a id="type-26554ab2f915d6-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L185)

<a id="type-26554ab2f915d6-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L191)

<a id="type-26554ab2f915d6-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L192)

<a id="type-26554ab2f915d6-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L193)

<a id="type-26554ab2f915d6-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L194)

<a id="type-87e80ebf6fe074"></a> **`57_hopper_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-87e80ebf6fe074-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/57_hopper_grouped_gemm/57_hopper_grouped_gemm.cu#L120)

<a id="type-4500c47de44fff"></a> **`113_hopper_grouped_gemm_fused_gated_act`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-4500c47de44fff-e92397"></a> 问题形状类型 `GroupProblemShape` 在此特化采用 `gemm::GroupProblemShape<ProblemShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L95)

<a id="type-4500c47de44fff-59c4a5"></a> 问题形状类型 `GatedProblemShape` 在此特化采用 `decltype(sm90_make_gated_shape<0>(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L97)

<a id="type-4500c47de44fff-85da58"></a> 问题形状类型 `GatedGroupProblemShape` 在此特化采用 `gemm::GroupProblemShape<GatedProblemShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L98)

<a id="type-4500c47de44fff-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L132)

<a id="type-4500c47de44fff-697be2"></a> 元素或操作数表示 `ElementIntermediate` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L133)

<a id="type-4500c47de44fff-373066"></a> tile 几何 `EpiTileShape` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L136)

<a id="type-4500c47de44fff-1452ba"></a> `TileShapeK` 的编译期表示在该实例绑定为 `Int<128 * 8 / sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L138)

<a id="type-4500c47de44fff-3178e3"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<Pingpong, KernelSchedulePingpong, KernelScheduleCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L148)

<a id="type-4500c47de44fff-13dbc7"></a> 回写路径 `EpilogueSchedule` 在此特化采用 `conditional_t<Pingpong, epilogue::PtrArrayTmaWarpSpecializedPingpong, epilogue::PtrArrayTmaWarpSpecializedCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L149)

<a id="type-4500c47de44fff-e73b35"></a> tile 几何 `TileShape` 在此特化采用 `conditional_t<Pingpong, Shape<_128,_128,TileShapeK>, Shape<_128,_256,TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L150)

<a id="type-4500c47de44fff-54e82d"></a> GEMM kernel 在此以问题形状 `GatedGroupProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `GroupSchedulerTileShapeDependent`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L178)

<a id="type-4500c47de44fff-0ca663"></a> GEMM kernel 在此以问题形状 `GroupProblemShape`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L210)

<a id="type-4500c47de44fff-514cbb"></a> 坐标步长 `StrideARef` 在此特化采用 `GemmKernelRef::InternalStrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L223)

<a id="type-4500c47de44fff-8392fc"></a> 坐标步长 `StrideBRef` 在此特化采用 `GemmKernelRef::InternalStrideB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L224)

<a id="type-4500c47de44fff-840fbf"></a> 坐标步长 `StrideCRef` 在此特化采用 `GemmKernelRef::InternalStrideC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L225)

<a id="type-4500c47de44fff-d06743"></a> 坐标步长 `StrideDRef` 在此特化采用 `GemmKernelRef::InternalStrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_grouped_gemm_fused_gated_act.cu#L226)

<a id="type-241a94d3136862"></a> **`69_hopper_int4_fp8_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-241a94d3136862-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L113)

<a id="type-241a94d3136862-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L114)

<a id="type-241a94d3136862-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L123)

<a id="type-241a94d3136862-1a08c2"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,Int<1>>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L124)

<a id="type-241a94d3136862-ec152e"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L126)

<a id="type-241a94d3136862-7b7a13"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L127)

<a id="type-241a94d3136862-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L128)

<a id="type-241a94d3136862-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L144)

<a id="type-241a94d3136862-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L146)

<a id="type-241a94d3136862-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L147)

<a id="type-241a94d3136862-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L173)

<a id="type-241a94d3136862-35af97"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L190)

<a id="type-241a94d3136862-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L196)

<a id="type-241a94d3136862-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L202)

<a id="type-241a94d3136862-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L203)

<a id="type-241a94d3136862-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L204)

<a id="type-241a94d3136862-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_int4_fp8_grouped_gemm.cu#L205)

<a id="type-472c22468a0e15"></a> **`69_hopper_mixed_dtype_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-472c22468a0e15-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L110)

<a id="type-472c22468a0e15-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L111)

<a id="type-472c22468a0e15-3c90ac"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L113)

<a id="type-472c22468a0e15-592f7a"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L114)

<a id="type-472c22468a0e15-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L115)

<a id="type-472c22468a0e15-7d994c"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_16,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L131)

<a id="type-472c22468a0e15-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L133)

<a id="type-472c22468a0e15-7122ac"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L134)

<a id="type-472c22468a0e15-c9399e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L158)

<a id="type-472c22468a0e15-f9fa3d"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L179)

<a id="type-472c22468a0e15-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L185)

<a id="type-472c22468a0e15-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L191)

<a id="type-472c22468a0e15-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L192)

<a id="type-472c22468a0e15-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L193)

<a id="type-472c22468a0e15-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/69_hopper_mixed_dtype_grouped_gemm/69_hopper_mixed_dtype_grouped_gemm.cu#L194)

<a id="type-2ac4b91c459d3c"></a> **`67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-2ac4b91c459d3c-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L113)

<a id="type-2ac4b91c459d3c-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L114)

<a id="type-2ac4b91c459d3c-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L115)

<a id="type-2ac4b91c459d3c-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L120)

<a id="type-2ac4b91c459d3c-f92717"></a> `TileShape_` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L123)

<a id="type-e86aa37acfb813"></a> **`55_hopper_int4_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e86aa37acfb813-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L122)

<a id="type-e86aa37acfb813-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L137)

<a id="type-e86aa37acfb813-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L138)

<a id="type-e86aa37acfb813-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L146)

<a id="type-e86aa37acfb813-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L147)

<a id="type-e86aa37acfb813-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L149)

<a id="type-e86aa37acfb813-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L150)

<a id="type-e86aa37acfb813-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L151)

<a id="type-e86aa37acfb813-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L168)

<a id="type-e86aa37acfb813-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L170)

<a id="type-e86aa37acfb813-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L172)

<a id="type-e86aa37acfb813-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L201)

<a id="type-e86aa37acfb813-0111d9"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L219)

<a id="type-e86aa37acfb813-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L225)

<a id="type-e86aa37acfb813-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L231)

<a id="type-e86aa37acfb813-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L232)

<a id="type-e86aa37acfb813-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L249)

<a id="type-e86aa37acfb813-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L250)

<a id="type-40f707c4f6160b"></a> **`55_hopper_mixed_dtype_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-40f707c4f6160b-1ca561"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L115)

<a id="type-40f707c4f6160b-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L130)

<a id="type-40f707c4f6160b-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L131)

<a id="type-40f707c4f6160b-0c2802"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L133)

<a id="type-40f707c4f6160b-38b819"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L134)

<a id="type-40f707c4f6160b-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L135)

<a id="type-40f707c4f6160b-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L152)

<a id="type-40f707c4f6160b-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L154)

<a id="type-40f707c4f6160b-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L156)

<a id="type-40f707c4f6160b-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L186)

<a id="type-40f707c4f6160b-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L208)

<a id="type-40f707c4f6160b-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L214)

<a id="type-40f707c4f6160b-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L230)

<a id="type-40f707c4f6160b-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L236)

<a id="type-40f707c4f6160b-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L244)

<a id="type-40f707c4f6160b-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L245)

<a id="type-40f707c4f6160b-d6bd8a"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleWithZeroPoint` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L261)

<a id="type-40f707c4f6160b-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L262)

<a id="type-293aa52aeb02d8"></a> **`67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-293aa52aeb02d8-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L113)

<a id="type-293aa52aeb02d8-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L114)

<a id="type-293aa52aeb02d8-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L115)

<a id="type-293aa52aeb02d8-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L120)

<a id="type-293aa52aeb02d8-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L125)

<a id="type-293aa52aeb02d8-6315d3"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, GMMA::Major::MN, GMMA::Major::K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L135)

<a id="type-293aa52aeb02d8-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L137)

<a id="type-293aa52aeb02d8-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L138)

<a id="type-293aa52aeb02d8-73a076"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L140)

<a id="type-293aa52aeb02d8-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L142)

<a id="type-293aa52aeb02d8-5232d0"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L170)

<a id="type-293aa52aeb02d8-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L189)

<a id="type-293aa52aeb02d8-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L212)

<a id="type-60c0ac12875d22"></a> **`48_hopper_warp_specialized_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-60c0ac12875d22-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L110)

<a id="type-60c0ac12875d22-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L112)

<a id="type-60c0ac12875d22-9708da"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L113)

<a id="type-60c0ac12875d22-d470e1"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L136)

<a id="type-22fb5494ac2fa9"></a> **`61_hopper_gemm_with_topk_and_softmax`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-22fb5494ac2fa9-fe38e5"></a> `TileShape` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L122)

<a id="type-22fb5494ac2fa9-1ffb1f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L124)

<a id="type-22fb5494ac2fa9-684092"></a> 回写路径 `EpilogueTileType` 在此特化采用 `decltype(take<0,2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L134)

<a id="type-22fb5494ac2fa9-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L159)

<a id="type-22fb5494ac2fa9-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L186)

<a id="type-dd12ac377c9bf8"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-dd12ac377c9bf8-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L118)

<a id="type-dd12ac377c9bf8-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L133)

<a id="type-dd12ac377c9bf8-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L134)

<a id="type-dd12ac377c9bf8-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L145)

<a id="type-dd12ac377c9bf8-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L146)

<a id="type-dd12ac377c9bf8-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L147)

<a id="type-dd12ac377c9bf8-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L149)

<a id="type-dd12ac377c9bf8-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L150)

<a id="type-dd12ac377c9bf8-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L151)

<a id="type-dd12ac377c9bf8-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L168)

<a id="type-dd12ac377c9bf8-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L170)

<a id="type-dd12ac377c9bf8-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L172)

<a id="type-dd12ac377c9bf8-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L202)

<a id="type-dd12ac377c9bf8-4c39e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L222)

<a id="type-dd12ac377c9bf8-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L244)

<a id="type-dd12ac377c9bf8-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L250)

<a id="type-dd12ac377c9bf8-af644c"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L264)

<a id="type-dd12ac377c9bf8-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L270)

<a id="type-dd12ac377c9bf8-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L286)

<a id="type-dd12ac377c9bf8-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L292)

<a id="type-dd12ac377c9bf8-383adb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPointShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L306)

<a id="type-dd12ac377c9bf8-30fdf8"></a> 缩放表示 `GemmScaleWithZeroPointShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPointShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L312)

<a id="type-dd12ac377c9bf8-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L318)

<a id="type-dd12ac377c9bf8-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L319)

<a id="type-dd12ac377c9bf8-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L336)

<a id="type-dd12ac377c9bf8-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L337)

<a id="type-f2cff3ce80fb5e"></a> **`54_hopper_fp8_warp_specialized_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-f2cff3ce80fb5e-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L118)

<a id="type-f2cff3ce80fb5e-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L119)

<a id="type-f2cff3ce80fb5e-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L120)

<a id="type-f2cff3ce80fb5e-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L128)

<a id="type-f2cff3ce80fb5e-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L130)

<a id="type-f2cff3ce80fb5e-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L132)

<a id="type-f2cff3ce80fb5e-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L159)

<a id="type-f2cff3ce80fb5e-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L177)

<a id="type-f2cff3ce80fb5e-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L203)

<a id="type-e08d53f6ac9bef"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e08d53f6ac9bef-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L118)

<a id="type-e08d53f6ac9bef-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L133)

<a id="type-e08d53f6ac9bef-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L134)

<a id="type-e08d53f6ac9bef-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L145)

<a id="type-e08d53f6ac9bef-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L146)

<a id="type-e08d53f6ac9bef-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L147)

<a id="type-e08d53f6ac9bef-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L149)

<a id="type-e08d53f6ac9bef-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L150)

<a id="type-e08d53f6ac9bef-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L151)

<a id="type-e08d53f6ac9bef-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L168)

<a id="type-e08d53f6ac9bef-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L170)

<a id="type-e08d53f6ac9bef-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L172)

<a id="type-e08d53f6ac9bef-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L202)

<a id="type-e08d53f6ac9bef-4c39e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L222)

<a id="type-e08d53f6ac9bef-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L244)

<a id="type-e08d53f6ac9bef-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L250)

<a id="type-e08d53f6ac9bef-af644c"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L264)

<a id="type-e08d53f6ac9bef-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L270)

<a id="type-e08d53f6ac9bef-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L286)

<a id="type-e08d53f6ac9bef-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L292)

<a id="type-e08d53f6ac9bef-383adb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPointShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L306)

<a id="type-e08d53f6ac9bef-30fdf8"></a> 缩放表示 `GemmScaleWithZeroPointShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPointShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L312)

<a id="type-e08d53f6ac9bef-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L318)

<a id="type-e08d53f6ac9bef-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L319)

<a id="type-e08d53f6ac9bef-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L336)

<a id="type-e08d53f6ac9bef-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L337)

<a id="type-3dbc80c4dbaa42"></a> **`67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3dbc80c4dbaa42-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L113)

<a id="type-3dbc80c4dbaa42-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L114)

<a id="type-3dbc80c4dbaa42-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L115)

<a id="type-3dbc80c4dbaa42-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L120)

<a id="type-3dbc80c4dbaa42-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L124)

<a id="type-3dbc80c4dbaa42-1e1ac1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm90_trivial_blockwise_scale_config(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L127)

<a id="type-3dbc80c4dbaa42-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L129)

<a id="type-3dbc80c4dbaa42-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L130)

<a id="type-3dbc80c4dbaa42-73a076"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L132)

<a id="type-3dbc80c4dbaa42-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L135)

<a id="type-3dbc80c4dbaa42-a8b8f8"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithBlockWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L162)

<a id="type-3dbc80c4dbaa42-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L180)

<a id="type-3dbc80c4dbaa42-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L203)

<a id="type-1d0ee7e654b140"></a> **`55_hopper_mixed_dtype_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-1d0ee7e654b140-1ca561"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L115)

<a id="type-1d0ee7e654b140-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L130)

<a id="type-1d0ee7e654b140-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L131)

<a id="type-1d0ee7e654b140-0c2802"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L133)

<a id="type-1d0ee7e654b140-38b819"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L134)

<a id="type-1d0ee7e654b140-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L135)

<a id="type-1d0ee7e654b140-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L152)

<a id="type-1d0ee7e654b140-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L154)

<a id="type-1d0ee7e654b140-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L156)

<a id="type-1d0ee7e654b140-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L186)

<a id="type-1d0ee7e654b140-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L208)

<a id="type-1d0ee7e654b140-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L214)

<a id="type-1d0ee7e654b140-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L230)

<a id="type-1d0ee7e654b140-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L236)

<a id="type-1d0ee7e654b140-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L244)

<a id="type-1d0ee7e654b140-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L245)

<a id="type-1d0ee7e654b140-d6bd8a"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleWithZeroPoint` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L261)

<a id="type-1d0ee7e654b140-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L262)

<a id="type-4b47d7516ad312"></a> **`55_hopper_int4_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4b47d7516ad312-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L122)

<a id="type-4b47d7516ad312-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L145)

<a id="type-4b47d7516ad312-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L146)

<a id="type-4b47d7516ad312-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L154)

<a id="type-4b47d7516ad312-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L155)

<a id="type-4b47d7516ad312-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L157)

<a id="type-4b47d7516ad312-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L158)

<a id="type-4b47d7516ad312-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L159)

<a id="type-4b47d7516ad312-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L176)

<a id="type-4b47d7516ad312-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L178)

<a id="type-4b47d7516ad312-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L180)

<a id="type-4b47d7516ad312-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L209)

<a id="type-4b47d7516ad312-0111d9"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L227)

<a id="type-4b47d7516ad312-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L233)

<a id="type-4b47d7516ad312-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L239)

<a id="type-4b47d7516ad312-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L240)

<a id="type-4b47d7516ad312-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L257)

<a id="type-4b47d7516ad312-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L258)

<a id="type-3e068d70cbf87e"></a> **`54_hopper_fp8_warp_specialized_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3e068d70cbf87e-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L118)

<a id="type-3e068d70cbf87e-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L119)

<a id="type-3e068d70cbf87e-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L120)

<a id="type-3e068d70cbf87e-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L128)

<a id="type-3e068d70cbf87e-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L130)

<a id="type-3e068d70cbf87e-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L132)

<a id="type-3e068d70cbf87e-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L159)

<a id="type-3e068d70cbf87e-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L177)

<a id="type-3e068d70cbf87e-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/54_hopper_fp8_warp_specialized_gemm/54_hopper_fp8_warp_specialized_gemm.cu#L203)

<a id="type-3d750eaa8a2fef"></a> **`61_hopper_gemm_with_topk_and_softmax`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3d750eaa8a2fef-fe38e5"></a> `TileShape` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L122)

<a id="type-3d750eaa8a2fef-1ffb1f"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L124)

<a id="type-3d750eaa8a2fef-684092"></a> 回写路径 `EpilogueTileType` 在此特化采用 `decltype(take<0,2>(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L134)

<a id="type-3d750eaa8a2fef-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L159)

<a id="type-3d750eaa8a2fef-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/61_hopper_gemm_with_topk_and_softmax/61_hopper_gemm_with_topk_and_softmax.cu#L186)

<a id="type-e4abc160632f51"></a> **`63_hopper_gemm_with_weight_prefetch`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-e4abc160632f51-fe38e5"></a> `TileShape` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L161)

<a id="type-e4abc160632f51-9d3b96"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L164)

<a id="type-e4abc160632f51-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L166)

<a id="type-e4abc160632f51-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L190)

<a id="type-e4abc160632f51-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L220)

<a id="type-044bba7792d722"></a> **`63_hopper_gemm_with_weight_prefetch`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-044bba7792d722-fe38e5"></a> `TileShape` 的形状在该实例绑定为 64×64×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L161)

<a id="type-044bba7792d722-9d3b96"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedFP8FastAccumWithPrefetchAndSplitDMA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L164)

<a id="type-044bba7792d722-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L166)

<a id="type-044bba7792d722-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L190)

<a id="type-044bba7792d722-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/63_hopper_gemm_with_weight_prefetch/63_hopper_gemm_with_weight_prefetch.cu#L220)

<a id="type-a3ce2b138f50e3"></a> **`55_hopper_mixed_dtype_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-a3ce2b138f50e3-1ca561"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L115)

<a id="type-a3ce2b138f50e3-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L130)

<a id="type-a3ce2b138f50e3-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L131)

<a id="type-a3ce2b138f50e3-0c2802"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L133)

<a id="type-a3ce2b138f50e3-38b819"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L134)

<a id="type-a3ce2b138f50e3-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L135)

<a id="type-a3ce2b138f50e3-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L152)

<a id="type-a3ce2b138f50e3-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L154)

<a id="type-a3ce2b138f50e3-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L156)

<a id="type-a3ce2b138f50e3-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L186)

<a id="type-a3ce2b138f50e3-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L208)

<a id="type-a3ce2b138f50e3-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L214)

<a id="type-a3ce2b138f50e3-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L230)

<a id="type-a3ce2b138f50e3-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L236)

<a id="type-a3ce2b138f50e3-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L244)

<a id="type-a3ce2b138f50e3-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L245)

<a id="type-a3ce2b138f50e3-d6bd8a"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleWithZeroPoint` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L261)

<a id="type-a3ce2b138f50e3-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_mixed_dtype_gemm.cu#L262)

<a id="type-0942b931e82756"></a> **`67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-0942b931e82756-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L115)

<a id="type-0942b931e82756-5e14fb"></a> `TileShape` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L119)

<a id="type-0942b931e82756-6315d3"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, GMMA::Major::MN, GMMA::Major::K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L129)

<a id="type-0942b931e82756-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L131)

<a id="type-0942b931e82756-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L132)

<a id="type-0942b931e82756-73a076"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L134)

<a id="type-0942b931e82756-c0ee21"></a> `EpilogueTileType` 的形状在该实例绑定为 128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L137)

<a id="type-0942b931e82756-a8b8f8"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithBlockWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L165)

<a id="type-0942b931e82756-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L175)

<a id="type-0942b931e82756-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L194)

<a id="type-4ccc39dcad35c0"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-4ccc39dcad35c0-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L118)

<a id="type-4ccc39dcad35c0-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L133)

<a id="type-4ccc39dcad35c0-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L134)

<a id="type-4ccc39dcad35c0-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L145)

<a id="type-4ccc39dcad35c0-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L146)

<a id="type-4ccc39dcad35c0-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L147)

<a id="type-4ccc39dcad35c0-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L149)

<a id="type-4ccc39dcad35c0-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L150)

<a id="type-4ccc39dcad35c0-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L151)

<a id="type-4ccc39dcad35c0-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L168)

<a id="type-4ccc39dcad35c0-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L170)

<a id="type-4ccc39dcad35c0-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L172)

<a id="type-4ccc39dcad35c0-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L202)

<a id="type-4ccc39dcad35c0-4c39e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L222)

<a id="type-4ccc39dcad35c0-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L244)

<a id="type-4ccc39dcad35c0-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L250)

<a id="type-4ccc39dcad35c0-af644c"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L264)

<a id="type-4ccc39dcad35c0-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L270)

<a id="type-4ccc39dcad35c0-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L286)

<a id="type-4ccc39dcad35c0-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L292)

<a id="type-4ccc39dcad35c0-383adb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPointShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L306)

<a id="type-4ccc39dcad35c0-30fdf8"></a> 缩放表示 `GemmScaleWithZeroPointShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPointShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L312)

<a id="type-4ccc39dcad35c0-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L318)

<a id="type-4ccc39dcad35c0-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L319)

<a id="type-4ccc39dcad35c0-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L336)

<a id="type-4ccc39dcad35c0-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L337)

<a id="type-186827a086949c"></a> **`55_hopper_int4_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-186827a086949c-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L122)

<a id="type-186827a086949c-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L137)

<a id="type-186827a086949c-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L138)

<a id="type-186827a086949c-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L146)

<a id="type-186827a086949c-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L147)

<a id="type-186827a086949c-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L149)

<a id="type-186827a086949c-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L150)

<a id="type-186827a086949c-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L151)

<a id="type-186827a086949c-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L168)

<a id="type-186827a086949c-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L170)

<a id="type-186827a086949c-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L172)

<a id="type-186827a086949c-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L201)

<a id="type-186827a086949c-0111d9"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L219)

<a id="type-186827a086949c-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L225)

<a id="type-186827a086949c-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L231)

<a id="type-186827a086949c-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L232)

<a id="type-186827a086949c-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L249)

<a id="type-186827a086949c-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L250)

<a id="type-8c8d6215cda8b6"></a> **`113_hopper_gemm_fused_act`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-8c8d6215cda8b6-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L113)

<a id="type-8c8d6215cda8b6-697be2"></a> 元素或操作数表示 `ElementIntermediate` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L114)

<a id="type-8c8d6215cda8b6-373066"></a> tile 几何 `EpiTileShape` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L117)

<a id="type-8c8d6215cda8b6-1452ba"></a> `TileShapeK` 的编译期表示在该实例绑定为 `Int<128 * 8 / sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L119)

<a id="type-8c8d6215cda8b6-3178e3"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<Pingpong, KernelSchedulePingpong, KernelScheduleCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L129)

<a id="type-8c8d6215cda8b6-e73b35"></a> tile 几何 `TileShape` 在此特化采用 `conditional_t<Pingpong, Shape<_128,_128,TileShapeK>, Shape<_128,_256,TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L131)

<a id="type-8c8d6215cda8b6-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L163)

<a id="type-8c8d6215cda8b6-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_act.cu#L194)

<a id="type-c9e017eadbd7bb"></a> **`55_hopper_int4_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c9e017eadbd7bb-ac2959"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L122)

<a id="type-c9e017eadbd7bb-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L137)

<a id="type-c9e017eadbd7bb-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L138)

<a id="type-c9e017eadbd7bb-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L146)

<a id="type-c9e017eadbd7bb-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L147)

<a id="type-c9e017eadbd7bb-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L149)

<a id="type-c9e017eadbd7bb-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L150)

<a id="type-c9e017eadbd7bb-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L151)

<a id="type-c9e017eadbd7bb-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L168)

<a id="type-c9e017eadbd7bb-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L170)

<a id="type-c9e017eadbd7bb-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L172)

<a id="type-c9e017eadbd7bb-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L201)

<a id="type-c9e017eadbd7bb-0111d9"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L219)

<a id="type-c9e017eadbd7bb-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L225)

<a id="type-c9e017eadbd7bb-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L231)

<a id="type-c9e017eadbd7bb-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L232)

<a id="type-c9e017eadbd7bb-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L249)

<a id="type-c9e017eadbd7bb-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_fp8_gemm.cu#L250)

<a id="type-c45a1e92dbef49"></a> **`48_hopper_warp_specialized_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-c45a1e92dbef49-d5d275"></a> `TileShape` 的形状在该实例绑定为 128×128×32。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L110)

<a id="type-c45a1e92dbef49-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L112)

<a id="type-c45a1e92dbef49-9708da"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L113)

<a id="type-c45a1e92dbef49-d470e1"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/48_hopper_warp_specialized_gemm/48_hopper_warp_specialized_gemm.cu#L136)

<a id="type-d76f4541c15b4e"></a> **`67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-d76f4541c15b4e-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L115)

<a id="type-d76f4541c15b4e-5e14fb"></a> `TileShape` 的形状在该实例绑定为 256×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L119)

<a id="type-d76f4541c15b4e-6315d3"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, GMMA::Major::MN, GMMA::Major::K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L129)

<a id="type-d76f4541c15b4e-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L131)

<a id="type-d76f4541c15b4e-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L132)

<a id="type-d76f4541c15b4e-73a076"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L134)

<a id="type-d76f4541c15b4e-c0ee21"></a> `EpilogueTileType` 的形状在该实例绑定为 128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L137)

<a id="type-d76f4541c15b4e-a8b8f8"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithBlockWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L165)

<a id="type-d76f4541c15b4e-04cb5d"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `ElementCompute`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L175)

<a id="type-d76f4541c15b4e-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_groupwise_scaling.cu#L194)

<a id="type-42c1f3477fff4e"></a> **`67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-42c1f3477fff4e-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L113)

<a id="type-42c1f3477fff4e-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L114)

<a id="type-42c1f3477fff4e-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L115)

<a id="type-42c1f3477fff4e-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L120)

<a id="type-42c1f3477fff4e-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L124)

<a id="type-42c1f3477fff4e-49341a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8BlockScaledAccum<>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L126)

<a id="type-42c1f3477fff4e-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L129)

<a id="type-42c1f3477fff4e-a8b8f8"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithBlockWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L156)

<a id="type-42c1f3477fff4e-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L174)

<a id="type-42c1f3477fff4e-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L206)

<a id="type-0d65a0a977c54f"></a> **`67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-0d65a0a977c54f-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L113)

<a id="type-0d65a0a977c54f-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L114)

<a id="type-0d65a0a977c54f-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L115)

<a id="type-0d65a0a977c54f-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L120)

<a id="type-0d65a0a977c54f-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L124)

<a id="type-0d65a0a977c54f-1e1ac1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm90_trivial_blockwise_scale_config(TileShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L127)

<a id="type-0d65a0a977c54f-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L129)

<a id="type-0d65a0a977c54f-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L130)

<a id="type-0d65a0a977c54f-73a076"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L132)

<a id="type-0d65a0a977c54f-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L135)

<a id="type-0d65a0a977c54f-a8b8f8"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopWithBlockWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L162)

<a id="type-0d65a0a977c54f-03e7d4"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L180)

<a id="type-0d65a0a977c54f-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling.cu#L203)

<a id="type-038462a5e289d5"></a> **`113_hopper_gemm_fused_gated_act`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-038462a5e289d5-59c4a5"></a> 问题形状类型 `GatedProblemShape` 在此特化采用 `decltype(sm90_make_gated_shape<0>(ProblemShape{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L93)

<a id="type-038462a5e289d5-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L117)

<a id="type-038462a5e289d5-697be2"></a> 元素或操作数表示 `ElementIntermediate` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L118)

<a id="type-038462a5e289d5-373066"></a> tile 几何 `EpiTileShape` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L121)

<a id="type-038462a5e289d5-1452ba"></a> `TileShapeK` 的编译期表示在该实例绑定为 `Int<128 * 8 / sizeof_bits<ElementA>::value>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L123)

<a id="type-038462a5e289d5-3178e3"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `conditional_t<Pingpong, KernelSchedulePingpong, KernelScheduleCooperative>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L133)

<a id="type-038462a5e289d5-e73b35"></a> tile 几何 `TileShape` 在此特化采用 `conditional_t<Pingpong, Shape<_128,_128,TileShapeK>, Shape<_128,_256,TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L135)

<a id="type-038462a5e289d5-ae87c9"></a> GEMM kernel 在此以问题形状 `GatedProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L161)

<a id="type-038462a5e289d5-097cd2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L192)

<a id="type-038462a5e289d5-1e2fb0"></a> 坐标步长 `StrideARef` 在此特化采用 `GemmKernelRef::StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L205)

<a id="type-038462a5e289d5-5f5f0d"></a> 坐标步长 `StrideBRef` 在此特化采用 `GemmKernelRef::StrideB`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L206)

<a id="type-038462a5e289d5-aba6e5"></a> 坐标步长 `StrideCRef` 在此特化采用 `GemmKernelRef::StrideC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L207)

<a id="type-038462a5e289d5-749f10"></a> 坐标步长 `StrideDRef` 在此特化采用 `GemmKernelRef::StrideD`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/113_hopper_gemm_activation_fusion/113_hopper_gemm_fused_gated_act.cu#L208)

<a id="type-477f354fbf9ac7"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-477f354fbf9ac7-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L153)

<a id="type-477f354fbf9ac7-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L154)

<a id="type-477f354fbf9ac7-249017"></a> 坐标到存储偏移的映射 `LayoutB_Reordered` 在此特化采用 `decltype(tile_to_shape(LayoutAtomQuant{}, Layout<Shape<int,int,int>, StrideB>{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L175)

<a id="type-477f354fbf9ac7-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L177)

<a id="type-477f354fbf9ac7-8003d7"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `ElementScale`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L178)

<a id="type-477f354fbf9ac7-df87fa"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L179)

<a id="type-477f354fbf9ac7-50b18b"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Int<TileShapeK>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L196)

<a id="type-477f354fbf9ac7-01ff04"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecializedCooperative`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L198)

<a id="type-477f354fbf9ac7-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L200)

<a id="type-477f354fbf9ac7-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L230)

<a id="type-477f354fbf9ac7-4c39e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L250)

<a id="type-477f354fbf9ac7-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L272)

<a id="type-477f354fbf9ac7-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L278)

<a id="type-477f354fbf9ac7-af644c"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnlyShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L292)

<a id="type-477f354fbf9ac7-841fb1"></a> 缩放表示 `GemmScaleOnlyShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnlyShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L298)

<a id="type-477f354fbf9ac7-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L314)

<a id="type-477f354fbf9ac7-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L320)

<a id="type-477f354fbf9ac7-383adb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPointShuffled` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L334)

<a id="type-477f354fbf9ac7-30fdf8"></a> 缩放表示 `GemmScaleWithZeroPointShuffled` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPointShuffled>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L340)

<a id="type-477f354fbf9ac7-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L346)

<a id="type-477f354fbf9ac7-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L347)

<a id="type-477f354fbf9ac7-6b9081"></a> 坐标步长 `StrideS` 随 `CollectiveMainloopScaleOnly` 的关联类型 `StrideScale` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L364)

<a id="type-477f354fbf9ac7-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L365)

<a id="type-a3ae870c36c603"></a> **`68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-a3ae870c36c603-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L128)

<a id="type-a3ae870c36c603-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L133)

<a id="type-a3ae870c36c603-54ecdd"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L143)

<a id="type-a3ae870c36c603-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L145)

<a id="type-a3ae870c36c603-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L146)

<a id="type-a3ae870c36c603-2d4823"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L148)

<a id="type-a3ae870c36c603-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L150)

<a id="type-a3ae870c36c603-45d284"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L176)

<a id="type-0359a50f2ecaa5"></a> **`68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-0359a50f2ecaa5-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L130)

<a id="type-0359a50f2ecaa5-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L135)

<a id="type-0359a50f2ecaa5-6315d3"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, GMMA::Major::MN, GMMA::Major::K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L144)

<a id="type-0359a50f2ecaa5-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L146)

<a id="type-0359a50f2ecaa5-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L147)

<a id="type-0359a50f2ecaa5-bde945"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L150)

<a id="type-0359a50f2ecaa5-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L152)

<a id="type-0359a50f2ecaa5-45d284"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L178)

<a id="type-c53ff65b3a2958"></a> **`68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-c53ff65b3a2958-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L128)

<a id="type-c53ff65b3a2958-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L133)

<a id="type-c53ff65b3a2958-54ecdd"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L143)

<a id="type-c53ff65b3a2958-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L145)

<a id="type-c53ff65b3a2958-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L146)

<a id="type-c53ff65b3a2958-2d4823"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedCooperativeFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L148)

<a id="type-c53ff65b3a2958-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L150)

<a id="type-c53ff65b3a2958-45d284"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling.cu#L176)

<a id="type-6de023f0e30299"></a> **`68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED) && defined(CUTLASS_ARCH_MMA_MODIFIABLE_TMA_SM90_SUPPORTED)`。

<a id="type-6de023f0e30299-b6f665"></a> 元素或操作数表示 `ElementBlockScale` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L130)

<a id="type-6de023f0e30299-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L135)

<a id="type-6de023f0e30299-6315d3"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm90BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK, GMMA::Major::MN, GMMA::Major::K>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L144)

<a id="type-6de023f0e30299-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L146)

<a id="type-6de023f0e30299-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L147)

<a id="type-6de023f0e30299-bde945"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecializedPingpongFP8Blockwise`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L150)

<a id="type-6de023f0e30299-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L152)

<a id="type-6de023f0e30299-45d284"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopWithGroupWiseScaling` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling/68_hopper_fp8_warp_specialized_grouped_gemm_with_blockwise_scaling_with_sparse_groups.cu#L178)

<a id="type-ceeadf53ac99b0"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTLASS_MIXED_DTYPE_E2M1) &#124;&#124; defined(CUTLASS_USE_TF32)`。

<a id="type-ceeadf53ac99b0-12dcb1"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L166)

<a id="type-8bbfcc23962766"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTLASS_MIXED_DTYPE_E2M1) &#124;&#124; defined(CUTLASS_USE_TF32)，前项的 else 分支`。

<a id="type-8bbfcc23962766-3ee17b"></a> `MmaAtomShape` 的坐标映射在该实例绑定为 `Layout<Shape<_1,Int<NumShuffleAtoms>>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L172)

<a id="type-8bbfcc23962766-44a4b3"></a> 坐标到存储偏移的映射 `LayoutAtomQuant` 在此特化采用 `decltype(compute_memory_reordering_atom<MmaType, MmaAtomShape, ValueShuffle>())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L173)

<a id="type-caaca7cf8bf2e0"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTLASS_USE_FP16)`。

<a id="type-caaca7cf8bf2e0-1ca561"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L121)

<a id="type-9639eebe53bdc2"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTLASS_USE_FP16)，编译分支 defined(CUTLASS_USE_TF32)`。

<a id="type-9639eebe53bdc2-f90a0d"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `tfloat32_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L123)

<a id="type-ec228ace0f0338"></a> **`55_hopper_int4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)，编译分支 defined(CUTLASS_USE_FP16)，编译分支 defined(CUTLASS_USE_TF32)，前项的 else 分支`。

<a id="type-ec228ace0f0338-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/55_hopper_mixed_dtype_gemm/55_hopper_int4_bf16_gemm.cu#L125)

<a id="type-1846a1698be4b8"></a> **`62_hopper_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-1846a1698be4b8-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L77)

<a id="type-1846a1698be4b8-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L82)

<a id="type-1846a1698be4b8-35c254"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L87)

<a id="type-1846a1698be4b8-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L92)

<a id="type-1846a1698be4b8-0021b1"></a> `TileShapeRef` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L93)

<a id="type-1846a1698be4b8-9708da"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L95)

<a id="type-1846a1698be4b8-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L123)

<a id="type-1846a1698be4b8-ad21b5"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L154)

<a id="type-1846a1698be4b8-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L171)

<a id="type-1846a1698be4b8-d6ab0f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L183)

<a id="type-1fe495e087f2ad"></a> **`62_hopper_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SPARSE_SM90_SUPPORTED)`。

<a id="type-1fe495e087f2ad-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L77)

<a id="type-1fe495e087f2ad-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L82)

<a id="type-1fe495e087f2ad-35c254"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L87)

<a id="type-1fe495e087f2ad-ef61b7"></a> `TileShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L92)

<a id="type-1fe495e087f2ad-0021b1"></a> `TileShapeRef` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L93)

<a id="type-1fe495e087f2ad-9708da"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::collective::KernelScheduleAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L95)

<a id="type-1fe495e087f2ad-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L123)

<a id="type-1fe495e087f2ad-ad21b5"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L154)

<a id="type-1fe495e087f2ad-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L171)

<a id="type-1fe495e087f2ad-d6ab0f"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, arch::Sm90>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/62_hopper_sparse_gemm/62_hopper_sparse_gemm.cu#L183)

<a id="type-01ce50f2d5318b"></a> **`::gett_epilogue`**。

<a id="type-01ce50f2d5318b-107380"></a> 元素或操作数表示 `ElementAux` 随 `EpilogueParams::TensorAux` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L312)

<a id="type-2f8c351f849e19"></a> **`::gett_epilogue`**。

<a id="type-2f8c351f849e19-107380"></a> 元素或操作数表示 `ElementAux` 随 `EpilogueParams::TensorAux` 的关联类型 `value_type` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L298)

<a id="type-ad7bf32ee05da8"></a> **`::gett_kernel`**。

<a id="type-ad7bf32ee05da8-e09363"></a> `TileShape` 的形状在该实例绑定为 `Shape<Shape<_128>, Shape<_128>, Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/gett_kernel.cuh#L77)

<a id="type-ad7bf32ee05da8-fee2b0"></a> GEMM kernel 在此以问题形状 `ProblemShapeMNKL`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/gett_kernel.cuh#L112)

<a id="type-839b8931908e56"></a> **`::gett_mainloop`**。

<a id="type-839b8931908e56-905a3d"></a> 元素或操作数表示 `ElementBlockScaleA` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineScaleA::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L199)

<a id="type-839b8931908e56-30f08a"></a> 元素或操作数表示 `ElementBlockScaleB` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineScaleB::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_groupwise_scaling.h#L200)

<a id="type-b3fdcab2bf7184"></a> **`::gett_mainloop`**。

<a id="type-b3fdcab2bf7184-905a3d"></a> 元素或操作数表示 `ElementBlockScaleA` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineScaleA::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L199)

<a id="type-b3fdcab2bf7184-30f08a"></a> 元素或操作数表示 `ElementBlockScaleB` 在此特化采用 `typename ElementTraits<typename MainloopParams::EngineScaleB::value_type>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/67_hopper_fp8_warp_specialized_gemm_with_blockwise_scaling/reference/host/gemm_with_blockwise_scaling.h#L200)

<a id="type-beeae1d1fbfc51"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-beeae1d1fbfc51-ff5b47"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L789)

<a id="type-beeae1d1fbfc51-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L792)

<a id="type-65003e587159e0"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-65003e587159e0-ff5b47"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L789)

<a id="type-65003e587159e0-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L792)

<a id="type-239ea7686104c7"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-239ea7686104c7-ff5b47"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L789)

<a id="type-239ea7686104c7-d6d731"></a> `TileShape` 的形状在该实例绑定为 128×128×64。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/53_hopper_gemm_permute/53_hopper_gemm_permute.cu#L792)

<a id="type-3a3093dd0d7906"></a> **`::main`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM90_SUPPORTED)`。

<a id="type-3a3093dd0d7906-ae2331"></a> `RowModeStridesA` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L154)

<a id="type-3a3093dd0d7906-8f3470"></a> `RedModeStridesA` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L155)

<a id="type-3a3093dd0d7906-e20960"></a> `BatModeStridesA` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L156)

<a id="type-3a3093dd0d7906-00b2f7"></a> `ColModeStridesB` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L160)

<a id="type-3a3093dd0d7906-9fb212"></a> `RedModeStridesB` 的步幅描述在该实例绑定为 `Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L161)

<a id="type-3a3093dd0d7906-ac7f39"></a> `BatModeStridesB` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L162)

<a id="type-3a3093dd0d7906-d7c283"></a> `RowModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L165)

<a id="type-3a3093dd0d7906-fcc5a6"></a> `ColModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L166)

<a id="type-3a3093dd0d7906-c5c6ba"></a> `BatModeStridesC` 的步幅描述在该实例绑定为 `Stride<int64_t, int64_t, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L167)

<a id="type-3a3093dd0d7906-ff5b47"></a> 元素或操作数表示 `ElementEpilogue` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/51_hopper_gett/51_hopper_gett.cu#L186)

<a id="type-819f8cb9786fd7"></a> **`::make_permute_layout`**。条件 `条件分支 (Transpose)，前项的 else 分支，条件分支 (cutlass::layout::is_trivial_permute<Permute>)，前项的 else 分支`。

<a id="type-819f8cb9786fd7-7a6beb"></a> 坐标步长 `StrideOrder` 在此特化采用 `typename PermuteTraits<Permute>::StrideOrder`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/53_hopper_gemm_permute/permute_traits.hpp#L96)

[返回HOPPER gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-9d7eab95e)
