# PORTABLE collective · 编译时的形状与类型条件（3）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## mixed_input_utils · `MixedInputUtils::dequantize_A_kblock`

<a id="gate-c6a789ca908d5861"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@f3fde583 第 840 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L840)

<a id="gate-5b8c5ed83c382571"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@147f5673 第 840 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L840)

<a id="gate-3700f796082bf6b5"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@71275920 第 840 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L840)

<a id="gate-a55f351cf11cb07d"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@df18f5e4 第 759 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L759)

<a id="gate-129aa7e3137ba04a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`size(src)` 必须等于 `size(scales_neg)`。 [cutlass@e8ecfad7 第 874 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L874)

<a id="gate-7fec7bb4c3047ab6"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`size(src)` 必须等于 `size(scales_neg)`。 [cutlass@f3fde583 第 873 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L873)

<a id="gate-edf199a026a19092"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`size(src)` 必须等于 `size(scales_neg)`。 [cutlass@147f5673 第 873 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L873)

<a id="gate-e6a06a2c39d7d2a0"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`size(src)` 必须等于 `size(scales_neg)`。 [cutlass@71275920 第 873 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L873)

<a id="gate-3c405696b9e8a860"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`size(src)` 必须等于 `size(scales_neg)`。 [cutlass@df18f5e4 第 792 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L792)

<a id="gate-052bbfd77e7b50ca"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 982 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L982)

<a id="gate-88c49c2d8b2f67ab"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 965 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L965)

<a id="gate-e2a13f38854532aa"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 965 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L965)

<a id="gate-cd727a8d890a6ac5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 965 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L965)

<a id="gate-a12ed4fc71856a3e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@df18f5e4 第 884 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L884)

<a id="gate-a94073f3316f56f7"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 838 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L838)

<a id="gate-35e78166c179a447"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 838 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L838)

<a id="gate-ca82a4e24c35e0da"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@147f5673 第 838 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L838)

<a id="gate-12112d14ddda0d2d"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@71275920 第 838 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L838)

<a id="gate-7d31cf0c7ee6221f"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 757 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L757)

<a id="gate-2e2c65f4d11175b5"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 839 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L839)

<a id="gate-791b853618240c84"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 839 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L839)

<a id="gate-e8a3458ba7ee7c50"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@147f5673 第 839 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L839)

<a id="gate-1398854a28d389f7"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@71275920 第 839 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L839)

<a id="gate-52430d8212dd31d3"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@df18f5e4 第 758 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L758)

<a id="gate-8f59b8ec83db168a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 950 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L950)

<a id="gate-60bb4115114b5470"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@f3fde583 第 933 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L933)

<a id="gate-91be81e0cf4d99f7"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@147f5673 第 933 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L933)

<a id="gate-b797b91d09b438b1"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@71275920 第 933 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L933)

<a id="gate-82a3c13d8c7f9cc4"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@df18f5e4 第 852 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L852)

<a id="gate-a52ac1b66d132dc7"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`RealSwappedElementA`、`cutlass::int4b_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 865 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L865)

<a id="gate-888daf4e136265a2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`RealSwappedElementA`、`cutlass::int4b_t` 必须满足“类型相同”。 [cutlass@147f5673 第 865 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L865)

<a id="gate-3aff2b7f7843f4e1"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`RealSwappedElementA`、`cutlass::int4b_t` 必须满足“类型相同”。 [cutlass@71275920 第 865 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L865)

<a id="gate-746cac6afdb02ba1"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`RealSwappedElementA`、`cutlass::int4b_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 784 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L784)

<a id="gate-5eb05ae9174f821b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，以下任选一项：（`RealSwappedElementA`、`cutlass::int4b_t` 必须满足“类型相同”）；（`RealSwappedElementA`、`cutlass::float_e2m1_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 865 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L865)

<a id="gate-e0e8aa1ad541b7ad"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，同时满足：（`num_elements` 可被 `4` 整除）；（`num_elements` 最小为 `4`）。 [cutlass@e8ecfad7 第 868 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L868)

<a id="gate-b9ca95b0f880ba11"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，同时满足：（`num_elements` 可被 `4` 整除）；（`num_elements` 最小为 `4`）。 [cutlass@f3fde583 第 867 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L867)

<a id="gate-ec2b0c1e204482f5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，同时满足：（`num_elements` 可被 `4` 整除）；（`num_elements` 最小为 `4`）。 [cutlass@147f5673 第 867 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L867)

<a id="gate-3af2a02f02bbfae2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，同时满足：（`num_elements` 可被 `4` 整除）；（`num_elements` 最小为 `4`）。 [cutlass@71275920 第 867 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L867)

<a id="gate-3e7ab1164d513b76"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，同时满足：（`num_elements` 可被 `4` 整除）；（`num_elements` 最小为 `4`）。 [cutlass@df18f5e4 第 786 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L786)

<a id="gate-cec32525816964a4"></a> `size(src(_, 0))` 必须等于 `cosize(src(_, 0).layout())`。 [cutlass@e8ecfad7 第 849 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L849)

<a id="gate-f9f9f1a73820e6c6"></a> `size(src(_, 0))` 必须等于 `cosize(src(_, 0).layout())`。 [cutlass@f3fde583 第 849 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L849)

<a id="gate-d50720f834194ea7"></a> `size(src(_, 0))` 必须等于 `cosize(src(_, 0).layout())`。 [cutlass@147f5673 第 849 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L849)

<a id="gate-fb775018bf55b7db"></a> `size(src(_, 0))` 必须等于 `cosize(src(_, 0).layout())`。 [cutlass@71275920 第 849 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L849)

<a id="gate-ab205066b89dfeab"></a> `size(src(_, 0))` 必须等于 `cosize(src(_, 0).layout())`。 [cutlass@df18f5e4 第 768 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L768)

<a id="gate-5895108f0378e17c"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@e8ecfad7 第 923 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L923)

<a id="gate-4d678743b51a4b62"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@e8ecfad7 第 953 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L953)

<a id="gate-ed4fbecadd3d82c5"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@f3fde583 第 906 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L906)

<a id="gate-583cea3f2268c3e8"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@f3fde583 第 936 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L936)

<a id="gate-365f89dc6b924d7e"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@147f5673 第 906 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L906)

<a id="gate-ac6581b96b8a2d53"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@147f5673 第 936 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L936)

<a id="gate-b97ed3bba31a88f2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@71275920 第 906 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L906)

<a id="gate-263a5df0bdd56943"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@71275920 第 936 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L936)

<a id="gate-c938519449f81854"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@df18f5e4 第 825 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L825)

<a id="gate-597219e101ba3903"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@df18f5e4 第 855 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L855)

<a id="gate-a02c35f50377a0f2"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@e8ecfad7 第 954 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L954)

<a id="gate-97d600ef5c777baa"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@f3fde583 第 937 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L937)

<a id="gate-3b64383e6eb0062a"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@147f5673 第 937 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L937)

<a id="gate-fba6ddeb5755a28f"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@71275920 第 937 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L937)

<a id="gate-b701c50538e7eed7"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@df18f5e4 第 856 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L856)

<a id="gate-bb31c0b172b830af"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@e8ecfad7 第 841 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L841)

<a id="gate-ea0c30664e5db326"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@f3fde583 第 841 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L841)

<a id="gate-00c91587bc47d77b"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@147f5673 第 841 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L841)

<a id="gate-e8db32a272ab26e3"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@71275920 第 841 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L841)

<a id="gate-277ce7721674fc21"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@df18f5e4 第 760 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L760)

<a id="gate-62b2cb1cc8c6c390"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@e8ecfad7 第 842 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L842)

<a id="gate-7bbb5d740005f34f"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@f3fde583 第 842 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L842)

<a id="gate-aeb967dbc0e7777c"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@147f5673 第 842 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L842)

<a id="gate-01af671296308f15"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@71275920 第 842 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L842)

<a id="gate-633e8da5d6013df6"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@df18f5e4 第 761 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L761)

<a id="gate-1f744e4f4faa8b39"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`sizeof_bits_v<ElementScale>` 必须等于 `64`。 [cutlass@e8ecfad7 第 867 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L867)

<a id="gate-d5c7bfbb25939051"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`sizeof_bits_v<ElementScale>` 必须等于 `64`。 [cutlass@f3fde583 第 866 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L866)

<a id="gate-17d5d73eb4119a70"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`sizeof_bits_v<ElementScale>` 必须等于 `64`。 [cutlass@147f5673 第 866 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L866)

<a id="gate-aa25023366d82ad6"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`sizeof_bits_v<ElementScale>` 必须等于 `64`。 [cutlass@71275920 第 866 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L866)

<a id="gate-4b55463982575239"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (UseScaleLookupTable)` 生效时，`sizeof_bits_v<ElementScale>` 必须等于 `64`。 [cutlass@df18f5e4 第 785 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/detail/collective/mixed_input_utils.hpp#L785)

## mixed_input_utils · `MixedInputUtils::dequantize_A_kblock_for_transform`

<a id="gate-ae52f39615f824d9"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@e8ecfad7 第 1002 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1002)

<a id="gate-644f2afa39835699"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@f3fde583 第 985 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L985)

<a id="gate-4727c6cbc57a8487"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@147f5673 第 985 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L985)

<a id="gate-3d8a92039f3d8710"></a> `cosize_v<LayoutIn>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@71275920 第 985 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L985)

<a id="gate-cd9c359a5c6d3c6d"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@e8ecfad7 第 1088 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1088)

<a id="gate-34fbd81714e607eb"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 1071 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1071)

<a id="gate-9ff14cf99cff8428"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@147f5673 第 1071 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1071)

<a id="gate-42f5fb8535a10497"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 1071 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1071)

<a id="gate-a762cb26075af858"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1000 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1000)

<a id="gate-b86ad038c9030a65"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 983 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L983)

<a id="gate-3097a84d92a86ac4"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@147f5673 第 983 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L983)

<a id="gate-e2e019ebde5bb02a"></a> `EngineIn` 必须满足寄存器存储条件。 [cutlass@71275920 第 983 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L983)

<a id="gate-a808243acdcfba19"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@e8ecfad7 第 1001 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1001)

<a id="gate-b4d2e4d88e036b96"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@f3fde583 第 984 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L984)

<a id="gate-54a71a60b158f888"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@147f5673 第 984 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L984)

<a id="gate-e28b2f1f26f6e7c5"></a> `EngineOut` 必须满足寄存器存储条件。 [cutlass@71275920 第 984 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L984)

<a id="gate-4bfc1e99f88f1753"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 1059 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1059)

<a id="gate-4198372456935ab9"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@f3fde583 第 1042 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1042)

<a id="gate-e07be2b65e965db7"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@147f5673 第 1042 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1042)

<a id="gate-63836693d27e11db"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`ElementScale`、`ElementZero` 必须满足“类型相同”。 [cutlass@71275920 第 1042 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1042)

<a id="gate-dd40f1b3bf966129"></a> 当 `条件分支 (ModeHasScales)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@e8ecfad7 第 1030 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1030)

<a id="gate-bbd5f5f40d733053"></a> 当 `条件分支 (ModeHasScales)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@f3fde583 第 1013 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1013)

<a id="gate-b008da3dbc7fc930"></a> 当 `条件分支 (ModeHasScales)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@147f5673 第 1013 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1013)

<a id="gate-f42d7d80945f9e09"></a> 当 `条件分支 (ModeHasScales)` 生效时，`size(src)` 必须等于 `size(scales)`。 [cutlass@71275920 第 1013 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1013)

<a id="gate-1179081a7cf00a2b"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@e8ecfad7 第 1062 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1062)

<a id="gate-e42a33019316178f"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@f3fde583 第 1045 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L1045)

<a id="gate-477396c7ef8f8852"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@147f5673 第 1045 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L1045)

<a id="gate-d1152814df0f62c6"></a> 当 `条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)` 生效时，`size(src)` 必须等于 `size(zeros)`。 [cutlass@71275920 第 1045 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L1045)

<a id="gate-d40bdeda3711f40e"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@e8ecfad7 第 1003 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1003)

<a id="gate-d99dd795f9ad4311"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@f3fde583 第 986 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L986)

<a id="gate-e6ebac478c2e8c1f"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@147f5673 第 986 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L986)

<a id="gate-6f79930c93107e7d"></a> `size_v<LayoutIn>` 必须等于 `cosize_v<LayoutIn>`。 [cutlass@71275920 第 986 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L986)

<a id="gate-02fcd6f2d1765356"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@e8ecfad7 第 1004 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/detail/collective/mixed_input_utils.hpp#L1004)

<a id="gate-3e699addefdd814a"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@f3fde583 第 987 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/detail/collective/mixed_input_utils.hpp#L987)

<a id="gate-f62fc192f1cefaad"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@147f5673 第 987 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/detail/collective/mixed_input_utils.hpp#L987)

<a id="gate-acf91c2466901d51"></a> `size_v<LayoutOut>` 必须等于 `cosize_v<LayoutOut>`。 [cutlass@71275920 第 987 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/detail/collective/mixed_input_utils.hpp#L987)

[返回PORTABLE collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-c717e5447)
