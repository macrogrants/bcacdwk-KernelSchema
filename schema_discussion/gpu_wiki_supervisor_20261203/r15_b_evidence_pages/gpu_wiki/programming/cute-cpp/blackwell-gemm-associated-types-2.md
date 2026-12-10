# BLACKWELL gemm · 构建器与关联类型（2）

先找到构建器或模板，再按主循环、epilogue、坐标和实际元素检查参数。配置的目的和类型应与当前调用相符。

<a id="type-797cd5d8a53cc8"></a> **`79b_blackwell_geforce_nvfp4_nvfp4_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-797cd5d8a53cc8-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L98)

<a id="type-797cd5d8a53cc8-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L103)

<a id="type-797cd5d8a53cc8-ab2dc6"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L108)

<a id="type-797cd5d8a53cc8-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L110)

<a id="type-797cd5d8a53cc8-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L111)

<a id="type-797cd5d8a53cc8-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L112)

<a id="type-797cd5d8a53cc8-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L123)

<a id="type-797cd5d8a53cc8-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L159)

<a id="type-797cd5d8a53cc8-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L182)

<a id="type-41a6e6c358dde0"></a> **`80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-41a6e6c358dde0-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L87)

<a id="type-41a6e6c358dde0-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L91)

<a id="type-41a6e6c358dde0-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L96)

<a id="type-41a6e6c358dde0-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L97)

<a id="type-41a6e6c358dde0-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L101)

<a id="type-41a6e6c358dde0-2f5a1f"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L108)

<a id="type-41a6e6c358dde0-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L128)

<a id="type-3f91c9b514905e"></a> **`80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-3f91c9b514905e-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L87)

<a id="type-3f91c9b514905e-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L91)

<a id="type-3f91c9b514905e-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L96)

<a id="type-3f91c9b514905e-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L97)

<a id="type-3f91c9b514905e-f851ee"></a> 缩放表示 `outputScaleFactor` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L101)

<a id="type-3f91c9b514905e-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L103)

<a id="type-3f91c9b514905e-2f5a1f"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L111)

<a id="type-3f91c9b514905e-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L133)

<a id="type-3f91c9b514905e-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L152)

<a id="type-7bc593effa7092"></a> **`87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-7bc593effa7092-cf9722"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L127)

<a id="type-7bc593effa7092-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L129)

<a id="type-7bc593effa7092-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L130)

<a id="type-7bc593effa7092-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L153)

<a id="type-46fa8e9d8c7d80"></a> **`79d_blackwell_geforce_nvfp4_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-46fa8e9d8c7d80-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L106)

<a id="type-46fa8e9d8c7d80-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L111)

<a id="type-46fa8e9d8c7d80-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L116)

<a id="type-46fa8e9d8c7d80-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L118)

<a id="type-46fa8e9d8c7d80-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L119)

<a id="type-46fa8e9d8c7d80-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L120)

<a id="type-46fa8e9d8c7d80-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L132)

<a id="type-46fa8e9d8c7d80-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L167)

<a id="type-46fa8e9d8c7d80-be296b"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopPingpong` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L187)

<a id="type-46fa8e9d8c7d80-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L200)

<a id="type-46fa8e9d8c7d80-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L201)

<a id="type-46fa8e9d8c7d80-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L209)

<a id="type-e31758acce8159"></a> **`79a_blackwell_geforce_nvfp4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-e31758acce8159-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L100)

<a id="type-e31758acce8159-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L105)

<a id="type-e31758acce8159-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L111)

<a id="type-e31758acce8159-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L112)

<a id="type-e31758acce8159-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L121)

<a id="type-e31758acce8159-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L144)

<a id="type-7c91787fe69c32"></a> **`87a_blackwell_geforce_fp8_bf16_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-7c91787fe69c32-a38155"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm120_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L124)

<a id="type-7c91787fe69c32-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L126)

<a id="type-7c91787fe69c32-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L127)

<a id="type-7c91787fe69c32-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L150)

<a id="type-492654f8329b12"></a> **`87b_blackwell_geforce_fp8_bf16_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-492654f8329b12-364608"></a> `CooperativeMmaTileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L121)

<a id="type-492654f8329b12-8d7877"></a> `PingpongMmaTileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L123)

<a id="type-492654f8329b12-cf9722"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L130)

<a id="type-492654f8329b12-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L132)

<a id="type-492654f8329b12-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L133)

<a id="type-492654f8329b12-25d90b"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop<TileShape, Schedule>` 和 epilogue `CollectiveEpilogue<TileShape>` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L159)

<a id="type-02a8044a6a4f02"></a> **`87b_blackwell_geforce_fp8_bf16_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-02a8044a6a4f02-364608"></a> `CooperativeMmaTileShape_MNK` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L121)

<a id="type-02a8044a6a4f02-8d7877"></a> `PingpongMmaTileShape_MNK` 的形状在该实例绑定为 64×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L123)

<a id="type-02a8044a6a4f02-cf9722"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L130)

<a id="type-02a8044a6a4f02-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L132)

<a id="type-02a8044a6a4f02-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L133)

<a id="type-02a8044a6a4f02-25d90b"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop<TileShape, Schedule>` 和 epilogue `CollectiveEpilogue<TileShape>` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87b_blackwell_geforce_fp8_bf16_gemm_groupwise.cu#L159)

<a id="type-21efd29d34fa29"></a> **`80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-21efd29d34fa29-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L87)

<a id="type-21efd29d34fa29-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L91)

<a id="type-21efd29d34fa29-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L96)

<a id="type-21efd29d34fa29-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L97)

<a id="type-21efd29d34fa29-f851ee"></a> 缩放表示 `outputScaleFactor` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L101)

<a id="type-21efd29d34fa29-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L103)

<a id="type-21efd29d34fa29-2f5a1f"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L111)

<a id="type-21efd29d34fa29-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L133)

<a id="type-21efd29d34fa29-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L152)

<a id="type-8e8600089b1404"></a> **`87a_blackwell_geforce_fp8_bf16_gemm_blockwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-8e8600089b1404-a38155"></a> 缩放表示 `ScaleConfig` 在此特化采用 `decltype(detail::sm120_trivial_blockwise_scale_config(MmaTileShape_MNK{}))`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L124)

<a id="type-8e8600089b1404-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L126)

<a id="type-8e8600089b1404-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L127)

<a id="type-8e8600089b1404-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87a_blackwell_geforce_fp8_bf16_gemm_blockwise.cu#L150)

<a id="type-ac9ac2695f9e20"></a> **`87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-ac9ac2695f9e20-cf9722"></a> 缩放表示 `ScaleConfig` 在此特化采用 `detail::Sm120BlockwiseScaleConfig<ScaleGranularityM, ScaleGranularityN, ScaleGranularityK>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L127)

<a id="type-ac9ac2695f9e20-75f2d1"></a> 坐标到存储偏移的映射 `LayoutSFA` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFA())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L129)

<a id="type-ac9ac2695f9e20-a49ee1"></a> 坐标到存储偏移的映射 `LayoutSFB` 在此特化采用 `decltype(ScaleConfig::deduce_layoutSFB())`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L130)

<a id="type-ac9ac2695f9e20-53212e"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/87_blackwell_geforce_gemm_blockwise/87c_blackwell_geforce_fp8_bf16_grouped_gemm_groupwise.cu#L153)

<a id="type-d62a562a7157bb"></a> **`79d_blackwell_geforce_nvfp4_grouped_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-d62a562a7157bb-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L106)

<a id="type-d62a562a7157bb-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L111)

<a id="type-d62a562a7157bb-0bddc3"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue4m3_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L116)

<a id="type-d62a562a7157bb-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L118)

<a id="type-d62a562a7157bb-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L119)

<a id="type-d62a562a7157bb-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L120)

<a id="type-d62a562a7157bb-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L132)

<a id="type-d62a562a7157bb-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L167)

<a id="type-d62a562a7157bb-be296b"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloopPingpong` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L187)

<a id="type-d62a562a7157bb-c90990"></a> 坐标到存储偏移的映射 `LayoutSFA` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFA` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L200)

<a id="type-d62a562a7157bb-349fe0"></a> 坐标到存储偏移的映射 `LayoutSFB` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `InternalLayoutSFB` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L201)

<a id="type-d62a562a7157bb-0edc41"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `Sm1xxBlockScaledOutputConfig` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79d_blackwell_geforce_nvfp4_grouped_gemm.cu#L209)

<a id="type-af051b4d16b005"></a> **`79b_blackwell_geforce_nvfp4_nvfp4_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-af051b4d16b005-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L98)

<a id="type-af051b4d16b005-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L103)

<a id="type-af051b4d16b005-ab2dc6"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `float_ue8m0_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L108)

<a id="type-af051b4d16b005-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L110)

<a id="type-af051b4d16b005-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L111)

<a id="type-af051b4d16b005-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L112)

<a id="type-af051b4d16b005-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L123)

<a id="type-af051b4d16b005-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L159)

<a id="type-af051b4d16b005-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L182)

<a id="type-98db0fc0e07c15"></a> **`80a_blackwell_geforce_mxfp8_bf16_sparse_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-98db0fc0e07c15-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L87)

<a id="type-98db0fc0e07c15-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L91)

<a id="type-98db0fc0e07c15-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L96)

<a id="type-98db0fc0e07c15-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L97)

<a id="type-98db0fc0e07c15-bb9335"></a> 元素或操作数表示 `ElementE` 在此特化采用 `uint8_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L101)

<a id="type-98db0fc0e07c15-2f5a1f"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L108)

<a id="type-98db0fc0e07c15-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L128)

<a id="type-7369ff54a98217"></a> **`79a_blackwell_geforce_nvfp4_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-7369ff54a98217-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L100)

<a id="type-7369ff54a98217-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L105)

<a id="type-7369ff54a98217-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L111)

<a id="type-7369ff54a98217-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L112)

<a id="type-7369ff54a98217-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L121)

<a id="type-7369ff54a98217-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79a_blackwell_geforce_nvfp4_bf16_gemm.cu#L144)

<a id="type-1740e7935606a6"></a> **`79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-1740e7935606a6-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L100)

<a id="type-1740e7935606a6-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L105)

<a id="type-1740e7935606a6-99a6aa"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L111)

<a id="type-1740e7935606a6-fb0cb6"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L112)

<a id="type-1740e7935606a6-57954b"></a> `ThreadBlockShape` 的形状在该实例绑定为 128×128×128。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L121)

<a id="type-1740e7935606a6-08c9e3"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成，附加模板实参 `void`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79c_blackwell_geforce_mixed_mxfp8_mxfp6_bf16_gemm.cu#L144)

<a id="type-f0decec238aab6"></a> **`::256, 1) __global__ static void`**。

<a id="type-f0decec238aab6-4c8a8d"></a> 生产消费流水结构 `TileSchedulingPipeline` 随 `Scheduler` 的关联类型 `Pipeline` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L93)

<a id="type-64b76c8dba7d5d"></a> **`::256, 1) __global__ static void`**。

<a id="type-64b76c8dba7d5d-4f186a"></a> 生产消费流水结构 `TileSchedulingPipeline` 在此特化采用 `PipelineCLCFetchAsync<Stages, ClusterShape>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/test/unit/pipeline/pipeline_cluster_launch_control_async_warp_specialized_blackwell.cu#L89)

<a id="type-52ba01b579a94d"></a> **`::initialize`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-52ba01b579a94d-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L365)

<a id="type-aef411eac48e77"></a> **`::initialize`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-aef411eac48e77-fc0845"></a> 缩放表示 `Sm100BlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm100BlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L367)

<a id="type-f5f86647ea0bd5"></a> **`::initialize`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-f5f86647ea0bd5-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/72_blackwell_narrow_precision_gemm/72b_blackwell_nvfp4_nvfp4_gemm.cu#L365)

<a id="type-297644ee3f09a3"></a> **`::initialize`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-297644ee3f09a3-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L363)

<a id="type-8520f9ba112cdc"></a> **`::initialize`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-8520f9ba112cdc-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/79_blackwell_geforce_gemm/79b_blackwell_geforce_nvfp4_nvfp4_gemm.cu#L363)

<a id="type-7a6fa6f9b51f0e"></a> **`::initialize_sparse_blocks`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-7a6fa6f9b51f0e-6516ac"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA::DataType, LayoutATag, SparseConfig, arch::Sm120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L303)

<a id="type-0e3074d79aa38e"></a> **`::initialize_sparse_blocks`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-0e3074d79aa38e-6516ac"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA::DataType, LayoutATag, SparseConfig, arch::Sm120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L314)

<a id="type-e9fc3e3d729894"></a> **`::initialize_sparse_blocks`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-e9fc3e3d729894-6516ac"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA::DataType, LayoutATag, SparseConfig, arch::Sm120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80b_blackwell_geforce_nvfp4_nvfp4_sparse_gemm.cu#L314)

<a id="type-c9b0ffb2bfd3ce"></a> **`::initialize_sparse_blocks`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM120_SUPPORTED) &#124;&#124; defined(CUTLASS_ARCH_MMA_SM121_SUPPORTED)`。

<a id="type-c9b0ffb2bfd3ce-6516ac"></a> 最终 kernel 类型 `CompressorKernel` 在此特化采用 `transform::kernel::StructuredSparseCompressor< Shape<int, int, int, int>, ElementA::DataType, LayoutATag, SparseConfig, arch::Sm120>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/80_blackwell_geforce_sparse_gemm/80a_blackwell_geforce_mxfp8_bf16_sparse_gemm.cu#L303)

<a id="type-4241b4383c2478"></a> **`::main_single`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4241b4383c2478-0be782"></a> 矩阵原子类型 `UMMA` 在此特化采用 `true_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L766)

<a id="type-0acee1f07faff0"></a> **`::main_single`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0acee1f07faff0-0be782"></a> 矩阵原子类型 `UMMA` 在此特化采用 `true_type`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L773)

<a id="type-56fc5a162d2437"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-56fc5a162d2437-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L357)

<a id="type-0f10565f6a282c"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0f10565f6a282c-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L358)

<a id="type-4511e7bf576a89"></a> **`::verify`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4511e7bf576a89-a94b26"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloopRef` 和 epilogue `CollectiveEpilogueRef` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/86_blackwell_mixed_dtype_gemm/86_blackwell_mixed_dtype.cu#L358)

<a id="type-4cfa1d43886e66"></a> **`BwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4cfa1d43886e66-087d44"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L419)

<a id="type-4cfa1d43886e66-76dbda"></a> `StrideK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L420)

<a id="type-4cfa1d43886e66-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L421)

<a id="type-4cfa1d43886e66-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L422)

<a id="type-4cfa1d43886e66-667811"></a> `StrideLSE` 的步幅描述在该实例绑定为 `Stride<_1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L423)

<a id="type-4cfa1d43886e66-d79ba9"></a> 坐标步长 `StrideDQ` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L426)

<a id="type-4cfa1d43886e66-0f2b47"></a> 坐标步长 `StrideDK` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L427)

<a id="type-4cfa1d43886e66-1834da"></a> 坐标步长 `StrideDV` 在此特化采用 `StrideV`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L428)

<a id="type-4cfa1d43886e66-7aa4e5"></a> 坐标步长 `StrideDO` 在此特化采用 `StrideO`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_bwd.cu#L429)

<a id="type-39804b16ab03ae"></a> **`ExampleRunner`**。

<a id="type-39804b16ab03ae-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L230)

<a id="type-39804b16ab03ae-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L231)

<a id="type-39804b16ab03ae-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L232)

<a id="type-39804b16ab03ae-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L233)

<a id="type-39804b16ab03ae-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L234)

<a id="type-39804b16ab03ae-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L236)

<a id="type-39804b16ab03ae-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L243)

<a id="type-39804b16ab03ae-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L246)

<a id="type-39804b16ab03ae-97c9e6"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<Int<TileM>,_64,_64>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L251)

<a id="type-39804b16ab03ae-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L292)

<a id="type-39804b16ab03ae-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L300)

<a id="type-39804b16ab03ae-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L315)

<a id="type-262cb5f2a19211"></a> **`ExampleRunner`**。

<a id="type-262cb5f2a19211-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L226)

<a id="type-262cb5f2a19211-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L227)

<a id="type-262cb5f2a19211-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L228)

<a id="type-262cb5f2a19211-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L229)

<a id="type-262cb5f2a19211-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L230)

<a id="type-262cb5f2a19211-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L232)

<a id="type-262cb5f2a19211-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L239)

<a id="type-262cb5f2a19211-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L242)

<a id="type-262cb5f2a19211-d53e6e"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<Int<TileM>,_64,_256>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L245)

<a id="type-262cb5f2a19211-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L289)

<a id="type-262cb5f2a19211-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L311)

<a id="type-bf0c7e4599ccbe"></a> **`ExampleRunner`**。

<a id="type-bf0c7e4599ccbe-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L191)

<a id="type-bf0c7e4599ccbe-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L193)

<a id="type-bf0c7e4599ccbe-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L224)

<a id="type-bf0c7e4599ccbe-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L238)

<a id="type-bf0c7e4599ccbe-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L239)

<a id="type-bf0c7e4599ccbe-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L240)

<a id="type-bf0c7e4599ccbe-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L241)

<a id="type-dc95ed59beda7e"></a> **`ExampleRunner`**。

<a id="type-dc95ed59beda7e-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L192)

<a id="type-dc95ed59beda7e-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L194)

<a id="type-dc95ed59beda7e-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L223)

<a id="type-dc95ed59beda7e-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L231)

<a id="type-dc95ed59beda7e-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L238)

<a id="type-dc95ed59beda7e-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L239)

<a id="type-dc95ed59beda7e-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L240)

<a id="type-dc95ed59beda7e-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L241)

<a id="type-d617769d5cafdf"></a> **`ExampleRunner`**。

<a id="type-d617769d5cafdf-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L229)

<a id="type-d617769d5cafdf-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L230)

<a id="type-d617769d5cafdf-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L231)

<a id="type-d617769d5cafdf-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L232)

<a id="type-d617769d5cafdf-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L233)

<a id="type-d617769d5cafdf-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L235)

<a id="type-d617769d5cafdf-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L242)

<a id="type-d617769d5cafdf-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L245)

<a id="type-d617769d5cafdf-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L249)

<a id="type-d617769d5cafdf-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L250)

<a id="type-d617769d5cafdf-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L291)

<a id="type-d617769d5cafdf-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L299)

<a id="type-d617769d5cafdf-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L314)

<a id="type-9a23d905096e7f"></a> **`ExampleRunner`**。

<a id="type-9a23d905096e7f-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L190)

<a id="type-9a23d905096e7f-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L192)

<a id="type-9a23d905096e7f-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L193)

<a id="type-9a23d905096e7f-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L222)

<a id="type-9a23d905096e7f-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L230)

<a id="type-9a23d905096e7f-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L237)

<a id="type-9a23d905096e7f-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L238)

<a id="type-9a23d905096e7f-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L239)

<a id="type-9a23d905096e7f-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L240)

<a id="type-9c09573ef40f03"></a> **`ExampleRunner`**。

<a id="type-9c09573ef40f03-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L190)

<a id="type-9c09573ef40f03-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L192)

<a id="type-9c09573ef40f03-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L193)

<a id="type-9c09573ef40f03-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L222)

<a id="type-9c09573ef40f03-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L230)

<a id="type-9c09573ef40f03-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L237)

<a id="type-9c09573ef40f03-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L238)

<a id="type-9c09573ef40f03-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L239)

<a id="type-9c09573ef40f03-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L240)

<a id="type-f3f0fbfb866d9a"></a> **`ExampleRunner`**。

<a id="type-f3f0fbfb866d9a-6d1be8"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmBlockScaledSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L218)

<a id="type-f3f0fbfb866d9a-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L223)

<a id="type-f3f0fbfb866d9a-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L224)

<a id="type-f3f0fbfb866d9a-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L225)

<a id="type-f3f0fbfb866d9a-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L226)

<a id="type-f3f0fbfb866d9a-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L227)

<a id="type-f3f0fbfb866d9a-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L229)

<a id="type-f3f0fbfb866d9a-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L236)

<a id="type-f3f0fbfb866d9a-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L239)

<a id="type-f3f0fbfb866d9a-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L243)

<a id="type-f3f0fbfb866d9a-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L244)

<a id="type-f3f0fbfb866d9a-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L288)

<a id="type-f3f0fbfb866d9a-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L310)

<a id="type-627b2374828139"></a> **`ExampleRunner`**。

<a id="type-627b2374828139-6d1be8"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmBlockScaledSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L218)

<a id="type-627b2374828139-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L223)

<a id="type-627b2374828139-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L224)

<a id="type-627b2374828139-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L225)

<a id="type-627b2374828139-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L226)

<a id="type-627b2374828139-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L227)

<a id="type-627b2374828139-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L229)

<a id="type-627b2374828139-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L236)

<a id="type-627b2374828139-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L239)

<a id="type-627b2374828139-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L243)

<a id="type-627b2374828139-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L244)

<a id="type-627b2374828139-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L288)

<a id="type-627b2374828139-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L310)

<a id="type-e10a1dfcf9cf1f"></a> **`ExampleRunner`**。

<a id="type-e10a1dfcf9cf1f-01a3aa"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L175)

<a id="type-e10a1dfcf9cf1f-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L190)

<a id="type-e10a1dfcf9cf1f-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L192)

<a id="type-e10a1dfcf9cf1f-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L193)

<a id="type-e10a1dfcf9cf1f-235a5d"></a> 问题形状类型 `ProblemShapeGroup` 在此特化采用 `gemm::GroupProblemShape<Shape<int,int,int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L222)

<a id="type-e10a1dfcf9cf1f-f02e1c"></a> `ProblemShapeMax` 的形状在该实例绑定为 `Shape<int,int,int,int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L223)

<a id="type-e10a1dfcf9cf1f-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L226)

<a id="type-e10a1dfcf9cf1f-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L242)

<a id="type-e10a1dfcf9cf1f-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L243)

<a id="type-e10a1dfcf9cf1f-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L244)

<a id="type-e10a1dfcf9cf1f-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L245)

<a id="type-0cbdd8eb8f5d1a"></a> **`ExampleRunner`**。

<a id="type-0cbdd8eb8f5d1a-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L229)

<a id="type-0cbdd8eb8f5d1a-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L230)

<a id="type-0cbdd8eb8f5d1a-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L231)

<a id="type-0cbdd8eb8f5d1a-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L232)

<a id="type-0cbdd8eb8f5d1a-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L233)

<a id="type-0cbdd8eb8f5d1a-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L235)

<a id="type-0cbdd8eb8f5d1a-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L242)

<a id="type-0cbdd8eb8f5d1a-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L245)

<a id="type-0cbdd8eb8f5d1a-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L249)

<a id="type-0cbdd8eb8f5d1a-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L250)

<a id="type-0cbdd8eb8f5d1a-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L291)

<a id="type-0cbdd8eb8f5d1a-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L299)

<a id="type-0cbdd8eb8f5d1a-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L314)

<a id="type-de40ac27f5f540"></a> **`ExampleRunner`**。

<a id="type-de40ac27f5f540-01a3aa"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L175)

<a id="type-de40ac27f5f540-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L190)

<a id="type-de40ac27f5f540-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L192)

<a id="type-de40ac27f5f540-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L193)

<a id="type-de40ac27f5f540-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L224)

<a id="type-de40ac27f5f540-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L238)

<a id="type-de40ac27f5f540-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L239)

<a id="type-de40ac27f5f540-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L240)

<a id="type-de40ac27f5f540-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L241)

<a id="type-f0b97e8f3710e6"></a> **`ExampleRunner`**。

<a id="type-f0b97e8f3710e6-6d1be8"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmBlockScaledSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L218)

<a id="type-f0b97e8f3710e6-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L223)

<a id="type-f0b97e8f3710e6-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L224)

<a id="type-f0b97e8f3710e6-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L225)

<a id="type-f0b97e8f3710e6-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L226)

<a id="type-f0b97e8f3710e6-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L227)

<a id="type-f0b97e8f3710e6-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L229)

<a id="type-f0b97e8f3710e6-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L236)

<a id="type-f0b97e8f3710e6-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L239)

<a id="type-f0b97e8f3710e6-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L243)

<a id="type-f0b97e8f3710e6-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L244)

<a id="type-f0b97e8f3710e6-235a5d"></a> 问题形状类型 `ProblemShapeGroup` 在此特化采用 `gemm::GroupProblemShape<Shape<int,int,int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L286)

<a id="type-f0b97e8f3710e6-f02e1c"></a> `ProblemShapeMax` 的形状在该实例绑定为 `Shape<int,int,int,int>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L287)

<a id="type-f0b97e8f3710e6-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L290)

<a id="type-f0b97e8f3710e6-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L312)

<a id="type-33335639b1334e"></a> **`ExampleRunner`**。

<a id="type-33335639b1334e-01a3aa"></a> 主循环路径 `MainloopScheduleType` 在此特化采用 `gemm::KernelMixedTmaCpAsyncWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L175)

<a id="type-33335639b1334e-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L190)

<a id="type-33335639b1334e-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L192)

<a id="type-33335639b1334e-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L193)

<a id="type-33335639b1334e-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L224)

<a id="type-33335639b1334e-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L238)

<a id="type-33335639b1334e-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L239)

<a id="type-33335639b1334e-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L240)

<a id="type-33335639b1334e-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_grouped.cu#L241)

<a id="type-6c59497dc83121"></a> **`ExampleRunner`**。

<a id="type-6c59497dc83121-5a2e02"></a> 坐标到存储偏移的映射 `LayoutATag` 在此特化采用 行主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L229)

<a id="type-6c59497dc83121-85d026"></a> 坐标到存储偏移的映射 `LayoutBTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L230)

<a id="type-6c59497dc83121-cda463"></a> 坐标到存储偏移的映射 `LayoutCTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L231)

<a id="type-6c59497dc83121-a49ca8"></a> 坐标到存储偏移的映射 `LayoutDTag` 在此特化采用 列主序。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L232)

<a id="type-6c59497dc83121-e99d0d"></a> 坐标到存储偏移的映射 `LayoutSFDTag` 在此特化采用 `LayoutDTag`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L233)

<a id="type-6c59497dc83121-ac9d09"></a> 元素或操作数表示 `ElementInput` 在此特化采用 `float_e2m1_t`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L235)

<a id="type-6c59497dc83121-c8591e"></a> 元素或操作数表示 `ElementSFD` 在此特化采用 `ElementSF`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L242)

<a id="type-6c59497dc83121-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L245)

<a id="type-6c59497dc83121-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L249)

<a id="type-6c59497dc83121-0f42e9"></a> `MmaTileMNK` 的形状在该实例绑定为 128×64×256。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L250)

<a id="type-6c59497dc83121-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L291)

<a id="type-6c59497dc83121-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L299)

<a id="type-6c59497dc83121-dac40e"></a> 坐标到存储偏移的映射 `LayoutSFD` 随 `SfdOutputCfg` 的关联类型 `LayoutSF` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L314)

<a id="type-16e358d8e66bf2"></a> **`ExampleRunner`**。

<a id="type-16e358d8e66bf2-ee30ac"></a> 元素或操作数表示 `ElementScalar` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L190)

<a id="type-16e358d8e66bf2-5da5e2"></a> `ClusterShapeMNK` 的形状在该实例绑定为 1×1×1。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L192)

<a id="type-16e358d8e66bf2-657203"></a> `MmaTileMNK` 的形状在该实例绑定为 `Shape<_128,_16,Int<128 / sizeof(ElementA)>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L193)

<a id="type-16e358d8e66bf2-236c6d"></a> GEMM kernel 在此以问题形状 `Shape<int,int,int,int>`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L222)

<a id="type-16e358d8e66bf2-691ce2"></a> 问题形状类型 `ProblemShapeType` 随 `Gemm::GemmKernel` 的关联类型 `ProblemShape` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L230)

<a id="type-16e358d8e66bf2-62c777"></a> 坐标到存储偏移的映射 `LayoutTagA` 在此特化采用 `gemm::detail::StrideToLayoutTagA_t<StrideA>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L237)

<a id="type-16e358d8e66bf2-2fdb7d"></a> 坐标到存储偏移的映射 `LayoutTagB` 在此特化采用 `gemm::detail::StrideToLayoutTagB_t<StrideB>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L238)

<a id="type-16e358d8e66bf2-9cb3c7"></a> 坐标到存储偏移的映射 `LayoutTagC` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideC>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L239)

<a id="type-16e358d8e66bf2-90aebb"></a> 坐标到存储偏移的映射 `LayoutTagD` 在此特化采用 `gemm::detail::StrideToLayoutTagC_t<StrideD>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_regular.cu#L240)

<a id="type-bb725d320a85f2"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-bb725d320a85f2-ea2ddb"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L335)

<a id="type-bb725d320a85f2-a25aa2"></a> `StrideNewK` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L336)

<a id="type-bb725d320a85f2-76e3ef"></a> `StrideCacheK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L337)

<a id="type-bb725d320a85f2-1f2926"></a> 坐标步长 `StrideNewV` 在此特化采用 `StrideNewK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L338)

<a id="type-bb725d320a85f2-1403fa"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideCacheK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L339)

<a id="type-bb725d320a85f2-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L340)

<a id="type-55238ed3286c70"></a> **`ExampleRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-55238ed3286c70-ea2ddb"></a> `StrideQ` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L335)

<a id="type-55238ed3286c70-a25aa2"></a> `StrideNewK` 的步幅描述在该实例绑定为 `Stride<_0, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L336)

<a id="type-55238ed3286c70-76e3ef"></a> `StrideCacheK` 的步幅描述在该实例绑定为 `Stride<int, _1, Stride<Stride<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L337)

<a id="type-55238ed3286c70-1f2926"></a> 坐标步长 `StrideNewV` 在此特化采用 `StrideNewK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L338)

<a id="type-55238ed3286c70-1403fa"></a> 坐标步长 `StrideCacheV` 在此特化采用 `StrideCacheK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L339)

<a id="type-55238ed3286c70-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha_gen.cu#L340)

<a id="type-fff0fce1d02be7"></a> **`ExampleRunner::initialize`**。

<a id="type-fff0fce1d02be7-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L425)

<a id="type-5c1b1e2734c579"></a> **`ExampleRunner::initialize`**。

<a id="type-5c1b1e2734c579-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L427)

<a id="type-5bbaced889b5ca"></a> **`ExampleRunner::initialize`**。

<a id="type-5bbaced889b5ca-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L424)

<a id="type-9cd4055c442e55"></a> **`ExampleRunner::initialize`**。

<a id="type-9cd4055c442e55-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L426)

<a id="type-a2977d15c32e8f"></a> **`ExampleRunner::initialize`**。

<a id="type-a2977d15c32e8f-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L426)

<a id="type-7da154e9404c77"></a> **`ExampleRunner::initialize`**。

<a id="type-7da154e9404c77-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L424)

<a id="type-a160c77727f464"></a> **`ExampleRunner::initialize`**。

<a id="type-a160c77727f464-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_grouped.cu#L423)

<a id="type-689faabcafea02"></a> **`ExampleRunner::initialize`**。

<a id="type-689faabcafea02-4c0079"></a> 缩放表示 `Sm1xxBlockScaledOutputConfig` 随 `Gemm::GemmKernel::CollectiveMainloop` 的关联类型 `Sm1xxBlkScaledConfig` 改变；本处没有额外固定该类型的位宽或取值。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_fp4_regular.cu#L424)

<a id="type-78b13456f39f72"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-78b13456f39f72-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L337)

<a id="type-78b13456f39f72-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L338)

<a id="type-78b13456f39f72-16b570"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L342)

<a id="type-78b13456f39f72-d9fb23"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L343)

<a id="type-78b13456f39f72-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L344)

<a id="type-78b13456f39f72-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L346)

<a id="type-78b13456f39f72-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L347)

<a id="type-78b13456f39f72-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L348)

<a id="type-78b13456f39f72-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L349)

<a id="type-78b13456f39f72-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L350)

<a id="type-1e2e43d4f92c12"></a> **`FwdRunner`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1e2e43d4f92c12-1e5061"></a> 元素或操作数表示 `ElementAccumulatorQK` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L418)

<a id="type-1e2e43d4f92c12-18aee8"></a> 元素或操作数表示 `ElementAccumulatorPV` 在此特化采用 `float`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L419)

<a id="type-1e2e43d4f92c12-16b570"></a> 问题形状类型 `ProblemShapeRegular` 在此特化采用 `tuple<int, int, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L423)

<a id="type-1e2e43d4f92c12-d9fb23"></a> 问题形状类型 `ProblemShapeVarlen` 在此特化采用 `tuple<VariableLength, VariableLength, int, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L424)

<a id="type-1e2e43d4f92c12-365f43"></a> 问题形状类型 `ProblemShapeType` 在此特化采用 `std::conditional_t<kIsVarlen, ProblemShapeVarlen, ProblemShapeRegular>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L425)

<a id="type-1e2e43d4f92c12-2bee50"></a> 坐标步长 `StrideQ` 在此特化采用 `tuple<int, _1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L427)

<a id="type-1e2e43d4f92c12-a730d8"></a> 坐标步长 `StrideK` 在此特化采用 `tuple<int, _1, tuple<tuple<_0, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L428)

<a id="type-1e2e43d4f92c12-bf1d9e"></a> 坐标步长 `StrideV` 在此特化采用 `StrideK`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L429)

<a id="type-1e2e43d4f92c12-2ee62f"></a> 坐标步长 `StrideO` 在此特化采用 `StrideQ`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L430)

<a id="type-1e2e43d4f92c12-2223c6"></a> 坐标步长 `StrideLSE` 在此特化采用 `tuple<_1, tuple<tuple<int, int>, int>>`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/77_blackwell_fmha/77_blackwell_fmha.cu#L431)

<a id="type-83e4f4590d2161"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-83e4f4590d2161-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L162)

<a id="type-83e4f4590d2161-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L171)

<a id="type-83e4f4590d2161-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L175)

<a id="type-e6ecfd0ffd742a"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e6ecfd0ffd742a-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L164)

<a id="type-e6ecfd0ffd742a-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L173)

<a id="type-e6ecfd0ffd742a-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L177)

<a id="type-fded5e487df6ff"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-fded5e487df6ff-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L162)

<a id="type-fded5e487df6ff-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L171)

<a id="type-fded5e487df6ff-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L175)

<a id="type-4e4ba9600be903"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-4e4ba9600be903-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L164)

<a id="type-4e4ba9600be903-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L173)

<a id="type-4e4ba9600be903-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L177)

<a id="type-5f24d12e5bb1a6"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5f24d12e5bb1a6-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L162)

<a id="type-5f24d12e5bb1a6-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L171)

<a id="type-5f24d12e5bb1a6-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L175)

<a id="type-342bd48bfe961e"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-342bd48bfe961e-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L162)

<a id="type-342bd48bfe961e-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L171)

<a id="type-342bd48bfe961e-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L175)

<a id="type-533e837ae0e251"></a> **`GivenGemmSchedule`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-533e837ae0e251-0f67f2"></a> GEMM kernel 在此以问题形状 `ProblemShape`、主循环 `CollectiveMainloop` 和 epilogue `CollectiveEpilogue` 组成。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L162)

<a id="type-533e837ae0e251-e98489"></a> 最终 kernel 类型 `GemmKernel1SM` 在此特化采用 `GivenGemmSchedule<MMA1SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L171)

<a id="type-533e837ae0e251-0c8002"></a> 最终 kernel 类型 `GemmKernel2SM` 在此特化采用 `GivenGemmSchedule<MMA2SMConfig>::GemmKernel`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L175)

<a id="type-20b515347216df"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-20b515347216df-9eac9a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L150)

<a id="type-e3b8f3d5fe79e6"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-e3b8f3d5fe79e6-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L128)

<a id="type-0b0296bfaee136"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-0b0296bfaee136-9eac9a"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmNvf4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm_block_scaled.cu#L150)

<a id="type-5d1a8df1770185"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-5d1a8df1770185-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_rcgrouped.cu#L130)

<a id="type-21adf384ab1b62"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-21adf384ab1b62-bc4b39"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmSm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/75_blackwell_grouped_gemm/75_blackwell_grouped_gemm.cu#L128)

<a id="type-1918da44deac92"></a> **`MMA1SMConfig`**。条件 `编译分支 defined(CUTLASS_ARCH_MMA_SM100_SUPPORTED)`。

<a id="type-1918da44deac92-fe26de"></a> 任务分发或静态调度 `KernelSchedule` 在此特化采用 `gemm::KernelPtrArrayTmaWarpSpecialized1SmMxf8f6f4Sm100`。 [具体特化](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/examples/92_blackwell_moe_gemm/92_blackwell_moe_gemm_blockscaled_rcgrouped.cu#L143)

[返回BLACKWELL gemm 专题](layout-and-pipelines.md#atom) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](layout-and-pipelines-atom-guide.md#category-75e5a3051)
