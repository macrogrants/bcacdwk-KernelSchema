# BLACKWELL gemm · 构建器与关联类型（1）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-b88ea2a51b8ddf"></a> **`75_blackwell_grouped_gemm_block_scaled`**。

<a id="type-b88ea2a51b8ddf-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L101)

<a id="type-6c47690508c399"></a> **`75_blackwell_grouped_gemm_block_scaled`**。

<a id="type-6c47690508c399-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L101)

<a id="type-a85c674700b3c5"></a> **`79d_blackwell_geforce_nvfp4_grouped_gemm`**。

<a id="type-a85c674700b3c5-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L98)

<a id="type-ff6daaf1b5a41d"></a> **`92_blackwell_moe_gemm_blockscaled_rcgrouped`**。

<a id="type-ff6daaf1b5a41d-02d6c5"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L96)

<a id="type-4fce23bf98453a"></a> **`75_blackwell_grouped_gemm_block_scaled`**。

<a id="type-4fce23bf98453a-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L101)

<a id="type-bb2c699847e90e"></a> **`75_blackwell_grouped_gemm_block_scaled`**。

<a id="type-bb2c699847e90e-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L101)

<a id="type-7adb65e55cc000"></a> **`79d_blackwell_geforce_nvfp4_grouped_gemm`**。

<a id="type-7adb65e55cc000-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L98)

<a id="type-bf3b119062e2ae"></a> **`92_blackwell_moe_gemm_blockscaled_rcgrouped`**。

<a id="type-bf3b119062e2ae-02d6c5"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L96)

<a id="type-e683b7bc0b535a"></a> **`75_blackwell_grouped_gemm_block_scaled`**。

<a id="type-e683b7bc0b535a-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L101)

<a id="type-26b6ee2f3398d6"></a> **`82_blackwell_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100A_ENABLED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8))`。

<a id="type-26b6ee2f3398d6-2c5166"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×256×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L186)

<a id="type-26b6ee2f3398d6-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L211)

<a id="type-26b6ee2f3398d6-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L221)

<a id="type-fca93fc971f99d"></a> **`86_blackwell_mixed_dtype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fca93fc971f99d-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L72)

<a id="type-fca93fc971f99d-0c36b6"></a> 累加器表示 `AccumulatorType` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L74)

<a id="type-fca93fc971f99d-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L87)

<a id="type-fca93fc971f99d-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L88)

<a id="type-fca93fc971f99d-2c3272"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L90)

<a id="type-fca93fc971f99d-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L91)

<a id="type-fca93fc971f99d-f24d38"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmMixedInputSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L110)

<a id="type-fca93fc971f99d-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L112)

<a id="type-fca93fc971f99d-5fa491"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig<ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L116)

<a id="type-fca93fc971f99d-46a5a9"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `decltype(ScaleConfig::deduce_layout_scale())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L117)

<a id="type-fca93fc971f99d-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L148)

<a id="type-fca93fc971f99d-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L170)

<a id="type-fca93fc971f99d-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L176)

<a id="type-fca93fc971f99d-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L192)

<a id="type-fca93fc971f99d-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L198)

<a id="type-fca93fc971f99d-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L206)

<a id="type-fca93fc971f99d-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L207)

<a id="type-fca93fc971f99d-d164fd"></a> `StrideS` 的步幅描述在该实例绑定为 `typename Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L223)

<a id="type-fca93fc971f99d-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L224)

<a id="type-e1a8c04de5c3d3"></a> **`72b_blackwell_nvfp4_nvfp4_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e1a8c04de5c3d3-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L96)

<a id="type-e1a8c04de5c3d3-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L101)

<a id="type-e1a8c04de5c3d3-ab2dc6"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L106)

<a id="type-e1a8c04de5c3d3-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L108)

<a id="type-e1a8c04de5c3d3-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L109)

<a id="type-e1a8c04de5c3d3-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L110)

<a id="type-e1a8c04de5c3d3-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L158)

<a id="type-e1a8c04de5c3d3-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L181)

<a id="type-f7ba269bfd23ba"></a> **`81_blackwell_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f7ba269bfd23ba-e3abe0"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm100_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L103)

<a id="type-f7ba269bfd23ba-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L105)

<a id="type-f7ba269bfd23ba-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L106)

<a id="type-f7ba269bfd23ba-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L129)

<a id="type-2d2c248ce3d16c"></a> **`86_blackwell_mixed_dtype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2d2c248ce3d16c-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L72)

<a id="type-2d2c248ce3d16c-0c36b6"></a> 累加器表示 `AccumulatorType` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L74)

<a id="type-2d2c248ce3d16c-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L87)

<a id="type-2d2c248ce3d16c-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L88)

<a id="type-2d2c248ce3d16c-2c3272"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L90)

<a id="type-2d2c248ce3d16c-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L91)

<a id="type-2d2c248ce3d16c-f24d38"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmMixedInputSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L110)

<a id="type-2d2c248ce3d16c-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L112)

<a id="type-2d2c248ce3d16c-5fa491"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig<ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L116)

<a id="type-2d2c248ce3d16c-46a5a9"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `decltype(ScaleConfig::deduce_layout_scale())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L117)

<a id="type-2d2c248ce3d16c-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L148)

<a id="type-2d2c248ce3d16c-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L170)

<a id="type-2d2c248ce3d16c-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L176)

<a id="type-2d2c248ce3d16c-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L192)

<a id="type-2d2c248ce3d16c-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L198)

<a id="type-2d2c248ce3d16c-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L206)

<a id="type-2d2c248ce3d16c-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L207)

<a id="type-2d2c248ce3d16c-d164fd"></a> `StrideS` 的步幅描述在该实例绑定为 `typename Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L223)

<a id="type-2d2c248ce3d16c-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L224)

<a id="type-b60b48d27f38f7"></a> **`75_blackwell_grouped_gemm_block_scaled`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b60b48d27f38f7-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L128)

<a id="type-b60b48d27f38f7-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L142)

<a id="type-6f86d183969bfd"></a> **`blackwell_gemm_preferred_cluster`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6f86d183969bfd-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L137)

<a id="type-6f86d183969bfd-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L160)

<a id="type-9f28ef312fe571"></a> **`75_blackwell_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-9f28ef312fe571-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L120)

<a id="type-fd02f71bf30360"></a> **`75_blackwell_grouped_gemm_block_scaled`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd02f71bf30360-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L128)

<a id="type-fd02f71bf30360-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L142)

<a id="type-8b71b3ff69d9d9"></a> **`72b_blackwell_nvfp4_nvfp4_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8b71b3ff69d9d9-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L96)

<a id="type-8b71b3ff69d9d9-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L101)

<a id="type-8b71b3ff69d9d9-ab2dc6"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L106)

<a id="type-8b71b3ff69d9d9-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L108)

<a id="type-8b71b3ff69d9d9-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L109)

<a id="type-8b71b3ff69d9d9-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L110)

<a id="type-8b71b3ff69d9d9-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L158)

<a id="type-8b71b3ff69d9d9-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L181)

<a id="type-d3795ac7be83bb"></a> **`72c_blackwell_mixed_mxfp8_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d3795ac7be83bb-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L98)

<a id="type-d3795ac7be83bb-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L103)

<a id="type-d3795ac7be83bb-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L109)

<a id="type-d3795ac7be83bb-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L110)

<a id="type-d3795ac7be83bb-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L142)

<a id="type-b91a37d1dd59e0"></a> **`84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b91a37d1dd59e0-06aaec"></a> `ElementAPair` 的编码对象选择 `mx_float8_t`，其底层数据是 `ElementA`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L95)

<a id="type-b91a37d1dd59e0-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L96)

<a id="type-b91a37d1dd59e0-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L100)

<a id="type-b91a37d1dd59e0-5dc528"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `LayoutTagA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L101)

<a id="type-b91a37d1dd59e0-b156b8"></a> `ElementBPair` 的编码对象选择 `mx_float4_t`，其底层数据是 `ElementB`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L105)

<a id="type-b91a37d1dd59e0-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L106)

<a id="type-b91a37d1dd59e0-7c3f49"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L115)

<a id="type-b91a37d1dd59e0-d2a17d"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L116)

<a id="type-b91a37d1dd59e0-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L156)

<a id="type-b91a37d1dd59e0-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L175)

<a id="type-b91a37d1dd59e0-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L195)

<a id="type-2f5cbbf986a650"></a> **`blackwell_gemm_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-2f5cbbf986a650-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L141)

<a id="type-2f5cbbf986a650-721247"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L163)

<a id="type-82c5d3a20fb98b"></a> **`72a_blackwell_nvfp4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-82c5d3a20fb98b-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L97)

<a id="type-82c5d3a20fb98b-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L102)

<a id="type-82c5d3a20fb98b-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L108)

<a id="type-82c5d3a20fb98b-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L109)

<a id="type-82c5d3a20fb98b-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L141)

<a id="type-e24c35bf4df9e7"></a> **`70_blackwell_fp16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e24c35bf4df9e7-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L142)

<a id="type-d704e57a8b5216"></a> **`76_blackwell_conv_fprop`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d704e57a8b5216-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L100)

<a id="type-d704e57a8b5216-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L116)

<a id="type-d704e57a8b5216-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L143)

<a id="type-f1bcc77d19e9de"></a> **`92_blackwell_moe_gemm_rcgrouped`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f1bcc77d19e9de-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L122)

<a id="type-76344b4fe791c4"></a> **`84a_blackwell_nvfp4_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-76344b4fe791c4-3c8c35"></a> `ElementAPair` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementA`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L95)

<a id="type-76344b4fe791c4-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L96)

<a id="type-76344b4fe791c4-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L100)

<a id="type-76344b4fe791c4-5dc528"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `LayoutTagA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L101)

<a id="type-76344b4fe791c4-9bc2ba"></a> `ElementBPair` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementB`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L105)

<a id="type-76344b4fe791c4-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L106)

<a id="type-76344b4fe791c4-7c3f49"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L115)

<a id="type-76344b4fe791c4-d2a17d"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L116)

<a id="type-76344b4fe791c4-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L156)

<a id="type-76344b4fe791c4-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L175)

<a id="type-76344b4fe791c4-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L195)

<a id="type-3564929c59f04a"></a> **`75_blackwell_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3564929c59f04a-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L120)

<a id="type-5af23f05ac9959"></a> **`81_blackwell_grouped_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5af23f05ac9959-791ea1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L108)

<a id="type-5af23f05ac9959-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L114)

<a id="type-5af23f05ac9959-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L115)

<a id="type-5af23f05ac9959-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L137)

<a id="type-4d7457d86e0dff"></a> **`blackwell_gemm_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4d7457d86e0dff-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L141)

<a id="type-4d7457d86e0dff-721247"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L163)

<a id="type-15cd65242318e4"></a> **`84a_blackwell_nvfp4_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-15cd65242318e4-3c8c35"></a> `ElementAPair` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementA`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L95)

<a id="type-15cd65242318e4-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L96)

<a id="type-15cd65242318e4-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L100)

<a id="type-15cd65242318e4-5dc528"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `LayoutTagA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L101)

<a id="type-15cd65242318e4-9bc2ba"></a> `ElementBPair` 的编码对象选择 `nv_float4_t`，其底层数据是 `ElementB`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L105)

<a id="type-15cd65242318e4-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L106)

<a id="type-15cd65242318e4-7c3f49"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L115)

<a id="type-15cd65242318e4-d2a17d"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L116)

<a id="type-15cd65242318e4-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L156)

<a id="type-15cd65242318e4-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L175)

<a id="type-15cd65242318e4-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/84_blackwell_narrow_precision_sparse_gemm/84a_blackwell_nvfp4_bf16_sparse_gemm.cu#L195)

<a id="type-36006ce2032b4f"></a> **`70_blackwell_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-36006ce2032b4f-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L125)

<a id="type-36006ce2032b4f-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L126)

<a id="type-36006ce2032b4f-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L127)

<a id="type-36006ce2032b4f-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L159)

<a id="type-36006ce2032b4f-41b67a"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L177)

<a id="type-36006ce2032b4f-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L203)

<a id="type-68132e6ffc459c"></a> **`81_blackwell_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-68132e6ffc459c-791ea1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L106)

<a id="type-68132e6ffc459c-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L112)

<a id="type-68132e6ffc459c-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L113)

<a id="type-68132e6ffc459c-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L136)

<a id="type-c18df102de6521"></a> **`92_blackwell_moe_gemm_blockscaled_rcgrouped`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c18df102de6521-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L121)

<a id="type-c18df102de6521-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L135)

<a id="type-15451a01edf63e"></a> **`70_blackwell_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-15451a01edf63e-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L125)

<a id="type-15451a01edf63e-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L126)

<a id="type-15451a01edf63e-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L127)

<a id="type-15451a01edf63e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L159)

<a id="type-15451a01edf63e-41b67a"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L177)

<a id="type-15451a01edf63e-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L203)

<a id="type-054db4f0a590ce"></a> **`81_blackwell_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-054db4f0a590ce-791ea1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L106)

<a id="type-054db4f0a590ce-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L112)

<a id="type-054db4f0a590ce-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L113)

<a id="type-054db4f0a590ce-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_groupwise.cu#L136)

<a id="type-f9553954c5e640"></a> **`78_blackwell_emulated_bf16x9_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f9553954c5e640-e672d6"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmFastFP32SmemSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L125)

<a id="type-f9553954c5e640-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L137)

<a id="type-fcc0cef98529a2"></a> **`92_blackwell_moe_gemm_rcgrouped`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fcc0cef98529a2-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L122)

<a id="type-72723b4df26b3a"></a> **`72a_blackwell_nvfp4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-72723b4df26b3a-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L97)

<a id="type-72723b4df26b3a-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L102)

<a id="type-72723b4df26b3a-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L108)

<a id="type-72723b4df26b3a-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L109)

<a id="type-72723b4df26b3a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L141)

<a id="type-3e16e7252541df"></a> **`83_blackwell_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-3e16e7252541df-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L92)

<a id="type-3e16e7252541df-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L96)

<a id="type-3e16e7252541df-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L100)

<a id="type-3e16e7252541df-35c254"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L106)

<a id="type-3e16e7252541df-bb062a"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L107)

<a id="type-3e16e7252541df-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L147)

<a id="type-3e16e7252541df-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L170)

<a id="type-3e16e7252541df-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L186)

<a id="type-961f79c1e5b9f7"></a> **`75_blackwell_grouped_gemm_block_scaled`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-961f79c1e5b9f7-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L128)

<a id="type-961f79c1e5b9f7-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L142)

<a id="type-69a67afb17a18e"></a> **`75_blackwell_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-69a67afb17a18e-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L120)

<a id="type-13c1138c69047c"></a> **`76_blackwell_conv_fprop`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-13c1138c69047c-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L100)

<a id="type-13c1138c69047c-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L116)

<a id="type-13c1138c69047c-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_fprop.cu#L143)

<a id="type-d9979edd645f91"></a> **`blackwell_gemm_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-d9979edd645f91-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L141)

<a id="type-d9979edd645f91-721247"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L163)

<a id="type-24c2d50f072153"></a> **`70_blackwell_fp16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-24c2d50f072153-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L142)

<a id="type-32f1baea34e14d"></a> **`75_blackwell_grouped_gemm_block_scaled`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-32f1baea34e14d-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L128)

<a id="type-32f1baea34e14d-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L142)

<a id="type-7bbe80a60ebd40"></a> **`86_blackwell_mixed_dtype`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-7bbe80a60ebd40-158636"></a> 矩阵乘加路径 `MmaType` 在此特化采用 `bfloat16_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L72)

<a id="type-7bbe80a60ebd40-0c36b6"></a> 累加器表示 `AccumulatorType` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L74)

<a id="type-7bbe80a60ebd40-4d917e"></a> 坐标到存储偏移的映射 `LayoutA_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutA>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L87)

<a id="type-7bbe80a60ebd40-100c77"></a> 坐标到存储偏移的映射 `LayoutB_Transpose` 在此特化采用 `typename layout::LayoutTranspose<LayoutB>::type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L88)

<a id="type-7bbe80a60ebd40-2c3272"></a> 元素或操作数表示 `ElementZero` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L90)

<a id="type-7bbe80a60ebd40-d692c9"></a> 元素或操作数表示 `ElementScale` 在此特化采用 `MmaType`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L91)

<a id="type-7bbe80a60ebd40-f24d38"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmMixedInputSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L110)

<a id="type-7bbe80a60ebd40-68c2ea"></a> 回写路径 `EpilogueTileType` 在此特化采用 `epilogue::collective::EpilogueTileAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L112)

<a id="type-7bbe80a60ebd40-5fa491"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100MixedInputBlockwiseScaleConfig<ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L116)

<a id="type-7bbe80a60ebd40-46a5a9"></a> 坐标到存储偏移的映射 `LayoutScale` 在此特化采用 `decltype(ScaleConfig::deduce_layout_scale())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L117)

<a id="type-7bbe80a60ebd40-da10dc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopConvertOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L148)

<a id="type-7bbe80a60ebd40-cc222e"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleOnly` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L170)

<a id="type-7bbe80a60ebd40-ea11cc"></a> 缩放表示 `GemmScaleOnly` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleOnly>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L176)

<a id="type-7bbe80a60ebd40-8201cc"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopScaleWithZeroPoint` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L192)

<a id="type-7bbe80a60ebd40-74e2dc"></a> 缩放表示 `GemmScaleWithZeroPoint` 在此特化采用 `gemm::device::GemmUniversalAdapter<GemmKernelScaleWithZeroPoint>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L198)

<a id="type-7bbe80a60ebd40-5eac80"></a> 坐标步长 `StrideC_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L206)

<a id="type-7bbe80a60ebd40-98e563"></a> 坐标步长 `StrideD_ref` 在此特化采用 `detail::TagToStrideC_t<LayoutD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L207)

<a id="type-7bbe80a60ebd40-d164fd"></a> `StrideS` 的步幅描述在该实例绑定为 `typename Stride<Int<1>, int64_t, int64_t>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L223)

<a id="type-7bbe80a60ebd40-897490"></a> 坐标步长 `StrideS_ref` 在此特化采用 `detail::TagToStrideB_t<LayoutScale>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L224)

<a id="type-c5edf578461e57"></a> **`76_blackwell_conv_wgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-c5edf578461e57-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L100)

<a id="type-c5edf578461e57-824db9"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,Shape<_128>,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L116)

<a id="type-c5edf578461e57-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L143)

<a id="type-307626cacf7d4a"></a> **`blackwell_gemm_preferred_cluster`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-307626cacf7d4a-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L137)

<a id="type-307626cacf7d4a-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L160)

<a id="type-4475f64501798a"></a> **`84b_blackwell_mixed_mxfp8_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4475f64501798a-06aaec"></a> `ElementAPair` 的编码对象选择 `mx_float8_t`，其底层数据是 `ElementA`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L95)

<a id="type-4475f64501798a-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L96)

<a id="type-4475f64501798a-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L100)

<a id="type-4475f64501798a-5dc528"></a> 坐标到存储偏移的映射 `LayoutTagE` 在此特化采用 `LayoutTagA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L101)

<a id="type-4475f64501798a-b156b8"></a> `ElementBPair` 的编码对象选择 `mx_float4_t`，其底层数据是 `ElementB`；scale 的表示和分组长度仍由所选 block-scale 路径确定。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L105)

<a id="type-4475f64501798a-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L106)

<a id="type-4475f64501798a-7c3f49"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L115)

<a id="type-4475f64501798a-d2a17d"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L116)

<a id="type-4475f64501798a-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L156)

<a id="type-4475f64501798a-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L175)

<a id="type-4475f64501798a-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/84_blackwell_narrow_precision_sparse_gemm/84b_blackwell_mixed_mxfp8_bf16_sparse_gemm.cu#L195)

<a id="type-a6ae9c92e63fe4"></a> **`81_blackwell_grouped_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a6ae9c92e63fe4-e3abe0"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm100_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L105)

<a id="type-a6ae9c92e63fe4-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L107)

<a id="type-a6ae9c92e63fe4-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L108)

<a id="type-a6ae9c92e63fe4-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L130)

<a id="type-108dd3a332bd88"></a> **`78_blackwell_emulated_bf16x9_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-108dd3a332bd88-e672d6"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmFastFP32SmemSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L125)

<a id="type-108dd3a332bd88-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L137)

<a id="type-749887eb9611fd"></a> **`75_blackwell_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-749887eb9611fd-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L120)

<a id="type-73f492d1a58d73"></a> **`83_blackwell_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-73f492d1a58d73-65c4dd"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L92)

<a id="type-73f492d1a58d73-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L96)

<a id="type-73f492d1a58d73-972dbc"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L100)

<a id="type-73f492d1a58d73-35c254"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L106)

<a id="type-73f492d1a58d73-bb062a"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L107)

<a id="type-73f492d1a58d73-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L147)

<a id="type-73f492d1a58d73-45c14e"></a> 坐标步长 `StrideE` 在此特化采用 `StrideA`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L170)

<a id="type-73f492d1a58d73-b5be06"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< ProblemShape, ElementA, LayoutTagA, SparseConfig, ArchTag>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/83_blackwell_sparse_gemm/83_blackwell_sparse_gemm.cu#L186)

<a id="type-a4f04e7e838a53"></a> **`72c_blackwell_mixed_mxfp8_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-a4f04e7e838a53-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L98)

<a id="type-a4f04e7e838a53-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L103)

<a id="type-a4f04e7e838a53-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L109)

<a id="type-a4f04e7e838a53-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L110)

<a id="type-a4f04e7e838a53-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L142)

<a id="type-6146e558777ce2"></a> **`92_blackwell_moe_gemm_blockscaled_rcgrouped`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6146e558777ce2-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L121)

<a id="type-6146e558777ce2-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L135)

<a id="type-988ed3e83fa847"></a> **`76_blackwell_conv_wgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-988ed3e83fa847-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L100)

<a id="type-988ed3e83fa847-824db9"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,Shape<_128>,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L116)

<a id="type-988ed3e83fa847-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_wgrad.cu#L143)

<a id="type-0f72a46581dc0d"></a> **`76_blackwell_conv_dgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0f72a46581dc0d-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L100)

<a id="type-0f72a46581dc0d-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L116)

<a id="type-0f72a46581dc0d-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L143)

<a id="type-da87416689fcc4"></a> **`81_blackwell_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-da87416689fcc4-e3abe0"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm100_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L103)

<a id="type-da87416689fcc4-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L105)

<a id="type-da87416689fcc4-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L106)

<a id="type-da87416689fcc4-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_gemm_blockwise.cu#L129)

<a id="type-fd67b21e1b51ae"></a> **`blackwell_gemm_preferred_cluster`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fd67b21e1b51ae-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L137)

<a id="type-fd67b21e1b51ae-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/73_blackwell_gemm_preferred_cluster/blackwell_gemm_preferred_cluster.cu#L160)

<a id="type-8753eeae110100"></a> **`72c_blackwell_mixed_mxfp8_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-8753eeae110100-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L98)

<a id="type-8753eeae110100-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L103)

<a id="type-8753eeae110100-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L109)

<a id="type-8753eeae110100-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L110)

<a id="type-8753eeae110100-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72c_blackwell_mixed_mxfp8_bf16_gemm.cu#L142)

<a id="type-b65c2875fab7c2"></a> **`72b_blackwell_nvfp4_nvfp4_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b65c2875fab7c2-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L96)

<a id="type-b65c2875fab7c2-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L101)

<a id="type-b65c2875fab7c2-ab2dc6"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L106)

<a id="type-b65c2875fab7c2-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L108)

<a id="type-b65c2875fab7c2-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L109)

<a id="type-b65c2875fab7c2-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L110)

<a id="type-b65c2875fab7c2-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L158)

<a id="type-b65c2875fab7c2-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L181)

<a id="type-095aa510d97a37"></a> **`75_blackwell_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-095aa510d97a37-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L120)

<a id="type-4f0ce75cb12096"></a> **`81_blackwell_grouped_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4f0ce75cb12096-791ea1"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm100BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L108)

<a id="type-4f0ce75cb12096-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L114)

<a id="type-4f0ce75cb12096-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L115)

<a id="type-4f0ce75cb12096-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_groupwise.cu#L137)

<a id="type-23c56fc5a7bdee"></a> **`75_blackwell_grouped_gemm_block_scaled`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-23c56fc5a7bdee-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L127)

<a id="type-23c56fc5a7bdee-8525d0"></a> 回写路径 `EpilogueOperatorClass` 在此特化采用 `arch::OpClassTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L140)

<a id="type-23c56fc5a7bdee-7b9788"></a> 主循环路径 `MainloopOperatorClass` 在此特化采用 `arch::OpClassBlockScaledTensorOp`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L141)

<a id="type-23c56fc5a7bdee-8725af"></a> 流水级 `StageCountType` 在此特化采用 `gemm::collective::StageCountAuto`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L142)

<a id="type-b58b3b9e4df053"></a> **`81_blackwell_grouped_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-b58b3b9e4df053-e3abe0"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm100_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L105)

<a id="type-b58b3b9e4df053-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L107)

<a id="type-b58b3b9e4df053-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L108)

<a id="type-b58b3b9e4df053-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/81_blackwell_gemm_blockwise/81_blackwell_grouped_gemm_blockwise.cu#L130)

<a id="type-84bfaf18d06f08"></a> **`70_blackwell_fp8_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-84bfaf18d06f08-a729ea"></a> 元素或操作数表示 `ElementAux` 在此特化采用 `ElementC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L125)

<a id="type-84bfaf18d06f08-994d9b"></a> 坐标到存储偏移的映射 `LayoutAux` 在此特化采用 `LayoutC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L126)

<a id="type-84bfaf18d06f08-dee4f0"></a> 元素或操作数表示 `ElementAmax` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L127)

<a id="type-84bfaf18d06f08-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L159)

<a id="type-84bfaf18d06f08-41b67a"></a> 坐标步长 `StrideAux` 在此特化采用 `StrideC`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L177)

<a id="type-84bfaf18d06f08-46af68"></a> 坐标到存储偏移的映射 `LayoutScalar` 在此特化采用 `layout::PackedVectorLayout`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp8_gemm.cu#L203)

<a id="type-6217107ea6de5a"></a> **`78_blackwell_emulated_bf16x9_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-6217107ea6de5a-e672d6"></a> 主循环路径 `MainloopSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmFastFP32SmemSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L125)

<a id="type-6217107ea6de5a-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/78_blackwell_emulated_bf16x9_gemm/78_blackwell_emulated_bf16x9_gemm.cu#L137)

<a id="type-f056907fd21e80"></a> **`76_blackwell_conv_dgrad`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f056907fd21e80-82196f"></a> 元素或操作数表示 `ElementXformedAct` 在此特化采用 `half_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L100)

<a id="type-f056907fd21e80-40c4b8"></a> `TileShape` 的形状在该实例绑定为 `Shape<_128,_128,Shape<_64>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L116)

<a id="type-f056907fd21e80-f6679e"></a> 卷积 kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/76_blackwell_conv/76_blackwell_conv_dgrad.cu#L143)

<a id="type-ed15d0d03e03a9"></a> **`blackwell_gemm_streamk`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-ed15d0d03e03a9-c6ab87"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelTmaWarpSpecialized2SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L141)

<a id="type-ed15d0d03e03a9-721247"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `cutlass::gemm::StreamKScheduler`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/74_blackwell_gemm_streamk/blackwell_gemm_streamk.cu#L163)

<a id="type-816c10602dfd29"></a> **`72a_blackwell_nvfp4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-816c10602dfd29-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L97)

<a id="type-816c10602dfd29-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L102)

<a id="type-816c10602dfd29-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L108)

<a id="type-816c10602dfd29-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L109)

<a id="type-816c10602dfd29-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72a_blackwell_nvfp4_bf16_gemm.cu#L141)

<a id="type-880f1b4d60ee65"></a> **`70_blackwell_fp16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-880f1b4d60ee65-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/70_blackwell_gemm/70_blackwell_fp16_gemm.cu#L142)

<a id="type-9a26654f0bd198"></a> **`82_blackwell_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8))`。

<a id="type-9a26654f0bd198-2c5166"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×256×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L186)

<a id="type-9a26654f0bd198-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L211)

<a id="type-9a26654f0bd198-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L221)

<a id="type-a22402a57ee412"></a> **`82_blackwell_distributed_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED) && \ (__CUDACC_VER_MAJOR__ > 12 &#124;&#124; (__CUDACC_VER_MAJOR__ == 12 && __CUDACC_VER_MINOR__ >= 8))`。

<a id="type-a22402a57ee412-2c5166"></a> `PerSmTileShape_MNK` 的形状在该实例绑定为 128×256×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L186)

<a id="type-a22402a57ee412-6d6feb"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int, int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L211)

<a id="type-a22402a57ee412-0107c6"></a> 最终 kernel 类型 `DistGemmKernel` 在此特化采用 `distributed::kernel::DistributedGemmKernelWrapper< GemmKernel, DistSchedule >`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/82_blackwell_distributed_gemm/82_blackwell_distributed_gemm.cu#L221)

<a id="type-78295c26d47cf1"></a> **`79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-78295c26d47cf1-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L100)

<a id="type-78295c26d47cf1-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L105)

<a id="type-78295c26d47cf1-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L111)

<a id="type-78295c26d47cf1-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L112)

<a id="type-78295c26d47cf1-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L121)

<a id="type-78295c26d47cf1-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L144)

[返回BLACKWELL gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
