# SM90 collective · 编译时的形状与类型条件（15）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::mma`

<a id="gate-97c6fae4ab90a14b"></a> `B 的消费分片的 mode 1 长度` 必须等于 `累加器视图的 mode 2 长度`。 [cutlass@df18f5e4 第 841 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L841)

<a id="gate-6edb159740162c34"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cute-gemm@37f3a01e 第 897 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L897)

<a id="gate-0d3a28afa13b0a79"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@e8ecfad7 第 834 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L834)

<a id="gate-203c8f02bacbe542"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@f3fde583 第 834 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L834)

<a id="gate-b541fbc879ac0980"></a> `A 的消费分片的 mode 2 长度` 必须等于 `tCrA_copy_view 的 mode 2 长度`。 [cutlass@df18f5e4 第 839 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L839)

<a id="gate-01b5b05c4f2f9c2d"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cute-gemm@37f3a01e 第 900 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L900)

<a id="gate-971fd5a370efd3b9"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@e8ecfad7 第 837 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L837)

<a id="gate-bbdb9398eb9580e8"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@f3fde583 第 837 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L837)

<a id="gate-763f2c2406a98b8e"></a> `A 的消费分片的 mode 2 长度` 必须等于 `B 的消费分片的 mode 2 长度`。 [cutlass@df18f5e4 第 842 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L842)

<a id="gate-9db21e8f8b3e20b4"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cute-gemm@37f3a01e 第 901 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L901)

<a id="gate-ad8fa437e628a036"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@e8ecfad7 第 838 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L838)

<a id="gate-11faaf5bb94a8734"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@f3fde583 第 838 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L838)

<a id="gate-bfb4686708eb8dfc"></a> `A 的消费分片的 mode 3 长度` 必须等于 `B 的消费分片的 mode 3 长度`。 [cutlass@df18f5e4 第 843 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L843)

<a id="gate-b8a76b6239d035ec"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@e8ecfad7 第 789 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L789)

<a id="gate-14e5074d18547e0d"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@f3fde583 第 789 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L789)

<a id="gate-add1aa40d907c710"></a> 同时满足：（`stride<0>(typename TiledMma::BLayout{})` 必须等于 `0`）；（`size<0>(typename TiledMma::BLayout{})` 必须等于 `NumThreadsPerWarpGroup`）。 [cutlass@df18f5e4 第 794 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L794)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::partition_extra_mma_info`

<a id="gate-3ca65f10f355cee8"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1163 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1163)

<a id="gate-b96b8d310a4751f6"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1167 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1167)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::partition_extra_tma_inputs`

<a id="gate-6a52325fb7fdd894"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1129 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1129)

<a id="gate-fa0761960b4d9d52"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1133 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1133)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::prefetch_tma_descriptors`

<a id="gate-67db6c5967bee006"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 614 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L614)

<a id="gate-9550468c4550ee8e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 546 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L546)

<a id="gate-b771a5ae5a1829bf"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 546 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L546)

<a id="gate-810828ba60b2e93e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 551 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L551)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::retile_extra_mma_info`

<a id="gate-4efd7a8ae52442fc"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1196 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1196)

<a id="gate-363ad33bbe4b3d5f"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1200 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1200)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::to_underlying_arguments`

<a id="gate-177a4bbab641e513"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 536 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L536)

<a id="gate-8193d192f1e9203b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 540 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L540)

<a id="gate-4ac0b8e319a6b17b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 448 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L448)

<a id="gate-4e3614045b19861c"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 452 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L452)

<a id="gate-1a04674144983bc1"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 448 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L448)

<a id="gate-395811cbfedaa769"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 452 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L452)

<a id="gate-c9c999370a016bcf"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 453 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L453)

<a id="gate-81a906ac021ac43b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 457 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L457)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::transform_A_kblock`

<a id="gate-0f842169ae488762"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cute-gemm@37f3a01e 第 1281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1281)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `::transform_internal_A`

<a id="gate-5a3aa4dd7a93fc06"></a> `typename EngineInputBuffer::value_type`、`typename EngineScale::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 1353 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1353)

<a id="gate-ecacc73fca2ae719"></a> `typename EngineInputBuffer::value_type`、`typename EngineScale::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 1384 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1384)

<a id="gate-e34f2dfc8a47c460"></a> `typename EngineZeroBuffer::value_type`、`typename EngineScale::value_type` 必须满足“类型相同”。 [cute-gemm@37f3a01e 第 1387 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1387)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `CollectiveMma`

<a id="gate-ef1b51147e6c901a"></a> 以下任选一项：（`SwapAB` 必须为假）；（`TransposeB` 必须为假）。 [cute-gemm@37f3a01e 第 281 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L281)

<a id="gate-871cbc10092701fd"></a> 以下任选一项：（`TransposeB` 必须为假）；（`size<1>(SmemLayoutB{}) * sizeof_bits_v<InternalElementB> / 8` 必须等于 `128`）。 [cute-gemm@37f3a01e 第 284 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L284)

<a id="gate-f9f1c4c623a0d79c"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 221 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L221)

<a id="gate-b7a30fb4736304df"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 229 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L229)

<a id="gate-d5002e179f0a6fec"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L229)

<a id="gate-7b269e1c5b92cd90"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@f3fde583 第 229 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L229)

<a id="gate-ba0d1197b8a35a24"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 234 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L234)

<a id="gate-efa3a4a9de83c156"></a> `(size<0>(TileShape{}) % size<0>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 221 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L221)

<a id="gate-13e5a842f09249a2"></a> `(size<0>(TileShape{}) % size<0>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 221 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L221)

<a id="gate-f0a7fb60b367a90e"></a> `(size<0>(TileShape{}) % size<0>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 226 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L226)

<a id="gate-ada36b54ab69b8d8"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 225 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L225)

<a id="gate-d97dafe1525fcfb1"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 225 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L225)

<a id="gate-aaca3c61ad88b3b1"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 225 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L225)

<a id="gate-6acc7840c45dd298"></a> `(size<1>(TileShape{}) % size<0>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 230 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L230)

<a id="gate-6d436e278366c5b9"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 222 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="gate-9f01b707bca94df1"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 226 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L226)

<a id="gate-4d06774f4317c190"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cute-gemm@37f3a01e 第 230 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L230)

<a id="gate-ef7ad37678b456b9"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 230 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L230)

<a id="gate-7358b9eb7844f356"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@f3fde583 第 230 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L230)

<a id="gate-0ce8069abfcc79de"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 235 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L235)

<a id="gate-a01ce4bbcce83e7e"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="gate-647d002dfb44cec3"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 222 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L222)

<a id="gate-9098832afc03653e"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 227 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L227)

<a id="gate-149dcbfe35fc5c39"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L226)

<a id="gate-fe547f6eec45d7a3"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 226 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L226)

<a id="gate-b7db77c06a8e9b60"></a> `(size<2>(TileShape{}) % size<1>(SwappedSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 231 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L231)

<a id="gate-5ca019ba2bec8c50"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cute-gemm@37f3a01e 第 257 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L257)

<a id="gate-ebfb1c803f4b2fd5"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 243 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L243)

<a id="gate-6608d0b79167ce08"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@f3fde583 第 243 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L243)

<a id="gate-b23d7a06aa1a4e88"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@df18f5e4 第 248 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L248)

<a id="gate-43708d71821ad861"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cute-gemm@37f3a01e 第 372 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L372)

<a id="gate-2178dfc113bd973a"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L284)

<a id="gate-08b7dddd25482979"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@f3fde583 第 284 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L284)

<a id="gate-6f3c549470b849ed"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@df18f5e4 第 289 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L289)

<a id="gate-0d5a40a7da3714b0"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 261 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L261)

<a id="gate-37a7929c89d3796f"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 247 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L247)

<a id="gate-27e51a4186a5524d"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 247 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L247)

<a id="gate-5869ba164300a9e8"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 252 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L252)

<a id="gate-b8520e19e8530e00"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cute-gemm@37f3a01e 第 263 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L263)

<a id="gate-b5da0ef456de9d0e"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 249 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L249)

<a id="gate-7fd8ad276e18ca44"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 249 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L249)

<a id="gate-a288eeb77a9966b4"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 254 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L254)

<a id="gate-5248e1719f31ce75"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cute-gemm@37f3a01e 第 127 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L127)

<a id="gate-23fe716ef196e62d"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 126 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L126)

<a id="gate-4287df944d1e27b1"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@f3fde583 第 126 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L126)

<a id="gate-4f1382a505aea348"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@df18f5e4 第 131 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L131)

<a id="gate-4266f5eb640f75d1"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 220 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="gate-f542d8a1c4099113"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 224 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L224)

<a id="gate-9f4bed305c40e46c"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="gate-dc79dad8afcd0fb2"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 220 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L220)

<a id="gate-9ab26489f8ee75da"></a> `rank(SwappedSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 225 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L225)

<a id="gate-eae00c5d155a0a63"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L224)

<a id="gate-ce30e046b346d9f0"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 224 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L224)

<a id="gate-a554a45e22f0c15e"></a> `rank(SwappedSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 229 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L229)

<a id="gate-b981c3168f0b22dc"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cute-gemm@37f3a01e 第 228 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="gate-bbdcf87470584aa9"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 228 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="gate-6b3c4f197f93c2d4"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@f3fde583 第 228 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L228)

<a id="gate-90f7795843925423"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@df18f5e4 第 233 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L233)

<a id="gate-a6d93e826f46e0ae"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cute-gemm@37f3a01e 第 279 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L279)

<a id="gate-e1b05aefc9f8409b"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@e8ecfad7 第 255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L255)

<a id="gate-eb6820659832ef8c"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@f3fde583 第 255 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L255)

<a id="gate-eccfc8a2d098966e"></a> `size<1>(SmemLayoutAtomScale{})` 必须等于 `1`。 [cutlass@df18f5e4 第 260 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L260)

## sm90_mma_tma_gmma_rs_warpspecialized_mixed_input · `TensorLayout`

<a id="gate-fe355a9eeb20a631"></a> `N` 可被 `ConversionVectorWidth` 整除。 [cute-gemm@37f3a01e 第 1306 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1306)

<a id="gate-713b6943544d42d7"></a> `cosize_v<TensorLayout>` 必须等于 `size(TensorLayout{})`。 [cute-gemm@37f3a01e 第 1305 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1305)

<a id="gate-9f1441d4adbb19ca"></a> `EngineIn` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 1302 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1302)

<a id="gate-3ebd412b1af0afd2"></a> `EngineOut` 必须满足寄存器存储条件。 [cute-gemm@37f3a01e 第 1303 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1303)

<a id="gate-cd42b415c07c0b09"></a> `TensorLayout` 必须满足编译期静态形状或布局条件。 [cute-gemm@37f3a01e 第 1304 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_rs_warpspecialized_mixed_input.hpp#L1304)

## sm90_mma_tma_gmma_ss · `::operator()`

<a id="gate-b341cd0b2431c591"></a> 同时满足：（`0` 必须小于 `K_PIPE_TMAS`）；（`K_PIPE_TMAS` 最大为 `K_PIPE_MAX`）。 [cute-gemm@37f3a01e 第 317 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L317)

<a id="gate-efbaac6a42b1881b"></a> 同时满足：（`0` 必须小于 `K_PIPE_TMAS`）；（`K_PIPE_TMAS` 最大为 `K_PIPE_MAX`）。 [cutlass@e8ecfad7 第 318 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L318)

<a id="gate-a55eff1e5f1af338"></a> 同时满足：（`0` 必须小于 `K_PIPE_TMAS`）；（`K_PIPE_TMAS` 最大为 `K_PIPE_MAX`）。 [cutlass@f3fde583 第 318 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L318)

<a id="gate-8957cfebd97510e8"></a> 同时满足：（`0` 必须小于 `K_PIPE_TMAS`）；（`K_PIPE_TMAS` 最大为 `K_PIPE_MAX`）。 [cutlass@df18f5e4 第 319 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L319)

<a id="gate-3b762beb4d191a6f"></a> 同时满足：（`0` 最大为 `K_PIPE_MMAS`）；（`K_PIPE_MMAS` 必须小于 `K_PIPE_MAX`）。 [cute-gemm@37f3a01e 第 316 行](https://github.com/reed-lau/cute-gemm/blob/37f3a01eeef7ac7f404343b2cc67e8f0c21018f2/3rd/cutlass/include/cutlass/gemm/collective/sm90_mma_tma_gmma_ss.hpp#L316)

[返回SM90 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-8315e9053)
