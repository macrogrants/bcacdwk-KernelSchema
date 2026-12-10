# PORTABLE collective · 编译时的形状与类型条件（4）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mixed_input_utils · `MixedInputUtils::elements_per_smem_scale`

<a id="gate-e4cb66ea5bb585e3"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 567 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L567)

<a id="gate-e5d4d31e3dc66b27"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 567 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L567)

<a id="gate-6c7b48c3545f9842"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 567 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L567)

<a id="gate-33e4996571466944"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 567 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L567)

<a id="gate-1b7c0aa219e87b76"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 559 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L559)

## mixed_input_utils · `MixedInputUtils::elements_per_smem_zero`

<a id="gate-e1c69813aa326224"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert &#124;&#124; KernelConversionMode == ConversionMode::ConvertAndScale )，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 581 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L581)

<a id="gate-182007ad369629aa"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert &#124;&#124; KernelConversionMode == ConversionMode::ConvertAndScale )，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 581 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L581)

<a id="gate-30b47b47fc238f0a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert &#124;&#124; KernelConversionMode == ConversionMode::ConvertAndScale )，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 581 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L581)

<a id="gate-25106efe1da2d7c8"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert &#124;&#124; KernelConversionMode == ConversionMode::ConvertAndScale )，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 581 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L581)

<a id="gate-f4f059a6b34f5046"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert &#124;&#124; KernelConversionMode == ConversionMode::ConvertAndScale )，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 573 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L573)

## mixed_input_utils · `MixedInputUtils::lookup_table_convert`

<a id="gate-6fa6fd5a9488e579"></a> 以下任选一项：（`N` 必须等于 `4`）；（`N` 必须等于 `8`）。 [cutlass@e8ecfad7 第 770 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L770)

<a id="gate-3e4f8e3a80e0fa03"></a> 以下任选一项：（`N` 必须等于 `4`）；（`N` 必须等于 `8`）。 [cutlass@f3fde583 第 770 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L770)

<a id="gate-2c2f5bf7b34c4168"></a> 以下任选一项：（`N` 必须等于 `4`）；（`N` 必须等于 `8`）。 [cutlass@147f5673 第 770 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L770)

<a id="gate-c11b3c81256507a7"></a> 以下任选一项：（`N` 必须等于 `4`）；（`N` 必须等于 `8`）。 [cutlass@71275920 第 770 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L770)

<a id="gate-4dfbff3dea12d227"></a> 以下任选一项：（`N` 必须等于 `4`）；（`N` 必须等于 `8`）。 [cutlass@df18f5e4 第 689 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L689)

<a id="gate-586f0cac7385cd7b"></a> `cosize(LayoutScale{})` 最大为 `N / 4`。 [cutlass@e8ecfad7 第 771 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L771)

<a id="gate-f04b3d83d946c7af"></a> `cosize(LayoutScale{})` 最大为 `N / 4`。 [cutlass@f3fde583 第 771 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L771)

<a id="gate-a2cf4b74e4978283"></a> `cosize(LayoutScale{})` 最大为 `N / 4`。 [cutlass@147f5673 第 771 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L771)

<a id="gate-d8af18dcd31ddf21"></a> `cosize(LayoutScale{})` 最大为 `N / 4`。 [cutlass@71275920 第 771 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L771)

<a id="gate-3be4aa1c414a4b19"></a> `cosize(LayoutScale{})` 最大为 `N / 4`。 [cutlass@df18f5e4 第 690 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L690)

## mixed_input_utils · `MixedInputUtils::partition_extra_mma_info`

<a id="gate-5c8f0e3be8837e04"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1181 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1181)

<a id="gate-694959d809126eb2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1185 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1185)

<a id="gate-2091878a89c9755e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1164 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1164)

<a id="gate-ef5e4a5a5a0dadda"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1168 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1168)

<a id="gate-e086d4e715e1b695"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1164 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1164)

<a id="gate-11e1f1fa4b39cf4d"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1168 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1168)

<a id="gate-e2c8ee04ef0d11b1"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1164 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1164)

<a id="gate-0204217ffc4dba4b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1168 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1168)

<a id="gate-dd6cdb52f8113d6c"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 975 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L975)

<a id="gate-d336a6596b163062"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 979 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L979)

## mixed_input_utils · `MixedInputUtils::partition_extra_tma_inputs`

<a id="gate-16271afb33613549"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1134 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1134)

<a id="gate-f2f288833359dd02"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1138 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1138)

<a id="gate-6bc4cd9b7152a4ba"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1117 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1117)

<a id="gate-50bf56c06e9410e5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1121 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1121)

<a id="gate-3f0764adf54f10e0"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1117 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1117)

<a id="gate-087353d93584f61f"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1121 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1121)

<a id="gate-a1078f8ce230547d"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1117 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1117)

<a id="gate-b356e89c41bc86fe"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1121 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1121)

<a id="gate-7beaacc7765bee82"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 928 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L928)

<a id="gate-f5c32932b2da3119"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 932 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L932)

## mixed_input_utils · `MixedInputUtils::partition_extra_transform_info`

<a id="gate-381a2d82b3d1be21"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1222)

<a id="gate-91dc7f1f8b18645c"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1226 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1226)

<a id="gate-9d666344962e3326"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1207 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1207)

<a id="gate-b7474e1b705855e6"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1211)

<a id="gate-1230c99c56b17723"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1205 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1205)

<a id="gate-c807a68432737f5e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1209 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1209)

<a id="gate-6bc9f818b1f68fac"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1205 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1205)

<a id="gate-c5591f891b3008f0"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1209 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1209)

## mixed_input_utils · `MixedInputUtils::retile_extra_mma_info`

<a id="gate-79c9f152447eb618"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1255 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1255)

<a id="gate-849d0044901b702d"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1259 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1259)

<a id="gate-e2b385d87c629740"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1240)

<a id="gate-2c2381e404f50138"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1244)

<a id="gate-c4d836f5d0451cf5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1238)

<a id="gate-978b5948f882262f"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1242 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1242)

<a id="gate-2510456b5e9255ca"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1238 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1238)

<a id="gate-33ddaa5a6676d104"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1242 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1242)

<a id="gate-32dbf98491fe4e6a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 1008 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L1008)

<a id="gate-886d1c575b15d99e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 1012 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L1012)

## mixed_input_utils · `MixedInputUtils::static_check_scale`

<a id="gate-e23df87c941f90c6"></a> 同时满足：（`shape<0>(Layout{})` 最小为 `4`）；（`stride<0>(Layout{})` 必须等于 `0`）。 [cutlass@e8ecfad7 第 818 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L818)

<a id="gate-388aba99e5e21cd3"></a> 同时满足：（`shape<0>(Layout{})` 最小为 `4`）；（`stride<0>(Layout{})` 必须等于 `0`）。 [cutlass@f3fde583 第 818 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L818)

<a id="gate-e371ef9b495c7ebc"></a> 同时满足：（`shape<0>(Layout{})` 最小为 `4`）；（`stride<0>(Layout{})` 必须等于 `0`）。 [cutlass@147f5673 第 818 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L818)

<a id="gate-115ea4164f8dc048"></a> 同时满足：（`shape<0>(Layout{})` 最小为 `4`）；（`stride<0>(Layout{})` 必须等于 `0`）。 [cutlass@71275920 第 818 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L818)

<a id="gate-332bd3a88fa7f684"></a> 同时满足：（`shape<0>(Layout{})` 最小为 `4`）；（`stride<0>(Layout{})` 必须等于 `0`）。 [cutlass@df18f5e4 第 737 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L737)

## mixed_input_utils · `MixedInputUtilsSM100::dequantize_A_kblock_for_transform`

<a id="gate-2fdce61e60fc097d"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [flashinfer@0cb2bc9b 第 737 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L737)

<a id="gate-a333c1cf652fd5f2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [flashinfer@0cb2bc9b 第 891 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L891)

<a id="gate-a2cee87f272c0d89"></a> `EngineIn` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 733 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L733)

<a id="gate-bb2868475733012b"></a> `EngineOut` 必须满足寄存器存储条件。 [flashinfer@0cb2bc9b 第 735 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L735)

<a id="gate-9583498c9766b1c9"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [flashinfer@0cb2bc9b 第 822 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L822)

<a id="gate-78b794927864a5a8"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [flashinfer@0cb2bc9b 第 767 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L767)

<a id="gate-b62b96468b5dcf73"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [flashinfer@0cb2bc9b 第 827 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L827)

<a id="gate-2ef35a135985f247"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [flashinfer@0cb2bc9b 第 828 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L828)

<a id="gate-7c32a171510d7997"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [flashinfer@0cb2bc9b 第 738 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L738)

<a id="gate-b3d186c129d031f2"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [flashinfer@0cb2bc9b 第 739 行](https://github.com/flashinfer-ai/flashinfer/blob/0cb2bc9baee7ee3f8a09bafcb940fed1cf2d2bcf/csrc/nv_internal/tensorrt_llm/cutlass_extensions/include/cutlass_extensions/detail/collective/mixed_input_utils.hpp#L739)

## moe_stride_utils · `::cute::Stride<IntT, cute::Int<1>, int64_t> make_internal_packed_stride`

<a id="gate-02ec8e9afa593d1b"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 43 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/moe_stride_utils.hpp#L43)

<a id="gate-b938c33384f44e17"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 43 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/moe_stride_utils.hpp#L43)

## moe_stride_utils · `::cute::Stride<StrideIntT, cute::Int<1>, cute::Int<0>> make_internal_packed_stride`

<a id="gate-264f85edd56859e0"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 79 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/moe_stride_utils.hpp#L79)

<a id="gate-2f88974f5539a51c"></a> `StrideIntT` 必须满足整型条件。 [cutlass@71275920 第 79 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/moe_stride_utils.hpp#L79)

## moe_stride_utils · `::cute::Stride<cute::Int<1>, IntT, int64_t> make_internal_packed_stride`

<a id="gate-8a6a9206514e2074"></a> `IntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 61 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/moe_stride_utils.hpp#L61)

<a id="gate-1d2dd986ad7fa6e0"></a> `IntT` 必须满足整型条件。 [cutlass@71275920 第 61 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/moe_stride_utils.hpp#L61)

## moe_stride_utils · `::cute::Stride<cute::Int<1>, StrideIntT, cute::Int<0>> make_internal_packed_stride`

<a id="gate-2dbaf4782ac561d3"></a> `StrideIntT` 必须满足整型条件。 [cutlass@e8ecfad7 第 90 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/moe_stride_utils.hpp#L90)

<a id="gate-bb7f55898c12aef1"></a> `StrideIntT` 必须满足整型条件。 [cutlass@71275920 第 90 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/moe_stride_utils.hpp#L90)

## sm1xx_common · `::check_input_datatypes`

<a id="gate-74c7acc24d2633f0"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 613 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L613)

<a id="gate-91528926a46f4629"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 612 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L612)

<a id="gate-2802641e09d43518"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@f3fde583 第 612 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L612)

<a id="gate-2b0c854a64ff74a1"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@147f5673 第 612 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L612)

<a id="gate-cb5544d99632a4b4"></a> `SfVectorSizeA` 必须等于 `SfVectorSizeB`。 [cutlass@e8ecfad7 第 528 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L528)

<a id="gate-30c8df450a775109"></a> `SfVectorSizeA` 必须等于 `SfVectorSizeB`。 [hpc-ops@383b07ad 第 527 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L527)

<a id="gate-484d0702696fa7bf"></a> `SfVectorSizeA` 必须等于 `SfVectorSizeB`。 [cutlass@f3fde583 第 527 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L527)

<a id="gate-776b051d0148af1f"></a> `SfVectorSizeA` 必须等于 `SfVectorSizeB`。 [cutlass@147f5673 第 527 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L527)

<a id="gate-7ecc46d0169c098f"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 661 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L661)

<a id="gate-5a101d12c96bb8c7"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支，条件分支 (SfVectorSizeA == 16 &#124;&#124; SfVectorSizeB == 16 &#124;&#124; cute::is_same_v<ElementSFA, cutlass::float_ue4m3_t> )` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@e8ecfad7 第 673 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L673)

<a id="gate-5fb44d78de47dc50"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 660 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L660)

<a id="gate-9e69045bea675bce"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支，条件分支 (SfVectorSizeA == 16 &#124;&#124; SfVectorSizeB == 16 &#124;&#124; cute::is_same_v<ElementSFA, cutlass::float_ue4m3_t> )` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [hpc-ops@383b07ad 第 672 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L672)

<a id="gate-8637ce04fb542168"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 660 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L660)

<a id="gate-1cacdae9434054de"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支，条件分支 (SfVectorSizeA == 16 &#124;&#124; SfVectorSizeB == 16 &#124;&#124; cute::is_same_v<ElementSFA, cutlass::float_ue4m3_t> )` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@f3fde583 第 672 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L672)

<a id="gate-65327a813c11d66e"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@147f5673 第 660 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L660)

<a id="gate-715f02cb3692d6d4"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))，前项的 else 分支，前项的 else 分支，条件分支 (SfVectorSizeA == 16 &#124;&#124; SfVectorSizeB == 16 &#124;&#124; cute::is_same_v<ElementSFA, cutlass::float_ue4m3_t> )` 生效时，同时满足：（`UmmaMajorA` 必须等于 `UMMA::Major::K`）；（`UmmaMajorB` 必须等于 `UMMA::Major::K`）。 [cutlass@147f5673 第 672 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L672)

<a id="gate-96d4ade4bf3d8981"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@e8ecfad7 第 648 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L648)

<a id="gate-c466fba123b88da2"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [hpc-ops@383b07ad 第 647 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L647)

<a id="gate-f3089b6a616d1a6a"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@f3fde583 第 647 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L647)

<a id="gate-f6540d9d9445631b"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，以下任选一项：（同时满足：（`ElementA`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::type_erased_dynamic_float4_t` 必须满足“类型相同”））；（同时满足：（`ElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）；（`ElementB`、`cutlass::float_e2m1_t` 必须满足“类型相同”））。 [cutlass@147f5673 第 647 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L647)

<a id="gate-a0452eafb835a310"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 527 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L527)

<a id="gate-af19b07204f12295"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 526 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L526)

<a id="gate-71bd21d762c17c08"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@f3fde583 第 526 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L526)

<a id="gate-c0950ee2a42568b5"></a> `ElementSFA`、`ElementSFB` 必须满足“类型相同”。 [cutlass@147f5673 第 526 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L526)

<a id="gate-bd0be77417f40990"></a> `ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 544 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L544)

<a id="gate-6fbc8bd56c89efda"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 647 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L647)

<a id="gate-531611c84aa9d604"></a> `ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 543 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L543)

<a id="gate-c5273aac12148a26"></a> 当 `前项的 else 分支，条件分支 ((sizeof_bits_v<ElementA> == 4 && sizeof_bits_v<ElementB> == 4))` 生效时，`ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 646 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L646)

<a id="gate-8936ddefa275a341"></a> `ElementSFA`、`cutlass::float_ue8m0_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 543 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/builders/sm1xx_common.inl#L543)

[返回PORTABLE collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
