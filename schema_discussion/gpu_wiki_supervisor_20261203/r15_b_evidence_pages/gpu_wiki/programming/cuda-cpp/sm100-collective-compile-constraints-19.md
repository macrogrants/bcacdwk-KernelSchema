# SM100 collective · 编译时的形状与类型条件（19）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_warpspecialized_mixed_input · `::to_underlying_arguments`

<a id="gate-adf1d430d7f0fd6b"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 620 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L620)

<a id="gate-6ead545e73644b71"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@f3fde583 第 624 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L624)

<a id="gate-f4240d757fba9e89"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScale)，前项的 else 分支，条件分支 (KernelConversionMode == ConversionMode::ConvertAndScaleWithZero)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 620 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L620)

<a id="gate-ec3805b0d7935552"></a> 当 `条件分支 (KernelConversionMode == ConversionMode::DirectConvert)，前项的 else 分支，条件分支 (ModeHasScales)，前项的 else 分支` 生效时，进入此兜底特化即编译失败；需选择为该目标、类型或布局实现的重载。 [cutlass@71275920 第 624 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L624)

## sm100_mma_warpspecialized_mixed_input · `::transform`

<a id="gate-300c37174c75142e"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 994 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L994)

<a id="gate-289a68784e407af8"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 991 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L991)

<a id="gate-f30264c882e96196"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 993 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L993)

<a id="gate-27a20f0ba0cd0f14"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@71275920 第 991 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L991)

## sm100_mma_warpspecialized_mixed_input · `CollectiveMma`

<a id="gate-2a772d5662426b40"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 304 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L304)

<a id="gate-94f8d55094f44a53"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 301 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L301)

<a id="gate-ad267f8b6b5bbdbf"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 303 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L303)

<a id="gate-0cf634b6a8979064"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@71275920 第 301 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L301)

<a id="gate-f844da32919ccc91"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 308 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L308)

<a id="gate-25a8c4e72b8aaf9d"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 305 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L305)

<a id="gate-e92d2dfdaec324dd"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 307 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L307)

<a id="gate-4564837911934753"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@71275920 第 305 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L305)

<a id="gate-99362ae929956a1a"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 305 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L305)

<a id="gate-50954fdba5bbdfc1"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 302 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L302)

<a id="gate-dcd714250f4f5572"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 304 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L304)

<a id="gate-fd5df18de504b2b7"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@71275920 第 302 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L302)

<a id="gate-0e0ab4e8a4d98d77"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 309 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L309)

<a id="gate-d6130381900954c3"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 306 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L306)

<a id="gate-9235a71a7a3e4576"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 308 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L308)

<a id="gate-dcc95c7d1e34e159"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@71275920 第 306 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L306)

<a id="gate-ee3152181f55034e"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 335 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L335)

<a id="gate-e4c421e29c5d67e8"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 332 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L332)

<a id="gate-2282cef8192bec02"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 334 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L334)

<a id="gate-3e0ee05b1ae5d51c"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@71275920 第 332 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L332)

<a id="gate-ec5a8de93ced9514"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 339 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L339)

<a id="gate-7c1b3f9d5bbdbe43"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 336 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L336)

<a id="gate-94a65a5e61467756"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 338 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L338)

<a id="gate-78808281a20c4c23"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@71275920 第 336 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L336)

<a id="gate-18e2571378a4f4a2"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 284 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L284)

<a id="gate-7ae113122584847c"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 281 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L281)

<a id="gate-b8799d965c4f7e0d"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 283 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L283)

<a id="gate-16386dddc85d44bc"></a> `(size<0>(TileShape{}) % size<0>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 281 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L281)

<a id="gate-68057c408b4e6ddb"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 292 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L292)

<a id="gate-b6bd9ec732bb5a6c"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 289 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L289)

<a id="gate-1e3349aa2cd3c079"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@f3fde583 第 291 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L291)

<a id="gate-56738e95d257b59e"></a> `(size<0>(TileShape{}) % size<0>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@71275920 第 289 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L289)

<a id="gate-34d3fa334da19c2f"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 288 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L288)

<a id="gate-979c51b1f94a081e"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 285 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L285)

<a id="gate-1973a82ac2aae016"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 287 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L287)

<a id="gate-c01c462370702af8"></a> `(size<1>(TileShape{}) % size<0>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 285 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L285)

<a id="gate-8868f5f93638f282"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 285 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L285)

<a id="gate-124ca59b15844013"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 282 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L282)

<a id="gate-88f210158dfb4798"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@f3fde583 第 284 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L284)

<a id="gate-3d59f1fabd935172"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@71275920 第 282 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L282)

<a id="gate-3f64ff6bbf0f15c6"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 289 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L289)

<a id="gate-c08bae4814b27f8d"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 286 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L286)

<a id="gate-ac7eb1a7e2723579"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@f3fde583 第 288 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L288)

<a id="gate-5e2a770f0b35f172"></a> `(size<2>(TileShape{}) % size<1>(InternalSmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@71275920 第 286 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L286)

<a id="gate-41ee055c5dfe5670"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 293 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L293)

<a id="gate-32234a271c57b498"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 290 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L290)

<a id="gate-cc0deac7fb6cd5e7"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@f3fde583 第 292 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L292)

<a id="gate-0cbd9017b288586b"></a> `(size<2>(TileShape{}) % size<1>(SmemLayoutAtomScale{}))` 必须等于 `0`。 [cutlass@71275920 第 290 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L290)

<a id="gate-30c2bca3d35c86c5"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@e8ecfad7 第 333 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L333)

<a id="gate-4029315c1f1a2f9a"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [hpc-ops@383b07ad 第 330 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L330)

<a id="gate-0f1976f31633abee"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@f3fde583 第 332 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L332)

<a id="gate-d5fe0bf697f2d88c"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@71275920 第 330 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L330)

<a id="gate-db368219eed94e8d"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@e8ecfad7 第 369 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L369)

<a id="gate-8f87c58517d0067e"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [hpc-ops@383b07ad 第 366 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L366)

<a id="gate-ad8c489d47c56930"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@f3fde583 第 368 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L368)

<a id="gate-4cfe879118567059"></a> 同时满足：（`SmemAlignmentA` 最小为 `128`）；（`SmemAlignmentB` 最小为 `128`）。 [cutlass@71275920 第 366 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L366)

<a id="gate-9e81369834c071b7"></a> 以下任选一项：（`ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::float_e4m3_t` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 244 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L244)

<a id="gate-ce18cae31db59bfd"></a> 以下任选一项：（`ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::float_e4m3_t` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 241 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L241)

<a id="gate-d7bb6cce434acd70"></a> 以下任选一项：（`ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::float_e4m3_t` 必须满足“类型相同”）。 [cutlass@f3fde583 第 241 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L241)

<a id="gate-21b0150bf9db108a"></a> 以下任选一项：（`ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::half_t` 必须满足“类型相同”）；（`ElementAMma`、`cutlass::float_e4m3_t` 必须满足“类型相同”）。 [cutlass@71275920 第 241 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L241)

<a id="gate-74904484239ee0fa"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@e8ecfad7 第 149 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L149)

<a id="gate-9cb08c99fed4d166"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [hpc-ops@383b07ad 第 146 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L146)

<a id="gate-47489e372e75d1c2"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@f3fde583 第 146 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L146)

<a id="gate-eefdb4b93b5e9549"></a> `ElementAOptionalTuple>::value ^ cute::is_tuple<ElementBOptionalTuple` 必须满足元组类型条件。 [cutlass@71275920 第 146 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L146)

<a id="gate-f7dd45eb36db9818"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 283 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L283)

<a id="gate-72d0a9ec78887158"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 280 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L280)

<a id="gate-f610c25664c5492f"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 282 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L282)

<a id="gate-e6866254615d2022"></a> `rank(InternalSmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 280 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L280)

<a id="gate-34d541bb76b708da"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 287 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L287)

<a id="gate-a1b294f057767d5d"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 284 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L284)

<a id="gate-c2c5e4b30a0cec8e"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 286 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L286)

<a id="gate-26707eab229e6b64"></a> `rank(InternalSmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 284 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L284)

<a id="gate-eada99cbcd0f29c6"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 291 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L291)

<a id="gate-7cbd12557b719e7c"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 288 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L288)

<a id="gate-0d0d226aed693d34"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@f3fde583 第 290 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L290)

<a id="gate-ab88bea247a5984b"></a> `rank(SmemLayoutAtomScale{})` 必须等于 `2`。 [cutlass@71275920 第 288 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L288)

<a id="gate-bdf2ea459c341662"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 303 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L303)

<a id="gate-e7940e4c91ff7b49"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 300 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L300)

<a id="gate-088bab5699f279fd"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 302 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L302)

<a id="gate-5b300eccba04b874"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@71275920 第 300 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L300)

<a id="gate-374453a2ffe397e4"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 307 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L307)

<a id="gate-14383de865ca998b"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 304 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L304)

<a id="gate-3cd415ffdaf4b15a"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 306 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L306)

<a id="gate-919a95efcd2ae3c5"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@71275920 第 304 行](https://github.com/NVIDIA/cutlass/blob/7127592069c2fe01b041e174ba4345ef9b279671/include/cutlass/gemm/collective/sm100_mma_warpspecialized_mixed_input.hpp#L304)

## sm100_mma_warpspecialized_planar_complex · `CollectiveMma`

<a id="gate-452edd22425e5be9"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L164)

<a id="gate-a4f8233ec2e0c6d0"></a> `((size<0,0>(MmaShapeA_MK{}) * size<1>(MmaShapeA_MK{})) % size<0>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L161)

<a id="gate-67908d42f0c1a6ae"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 172 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L172)

<a id="gate-601671b4c92b9534"></a> `((size<0,0>(MmaShapeB_NK{}) * size<1>(MmaShapeB_NK{})) % size<0>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 169 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L169)

<a id="gate-8964eccb23c2c5ff"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L166)

<a id="gate-a0fa669364e9e9d0"></a> `((size<0,1>(MmaShapeA_MK{}) * size<2>(MmaShapeA_MK{})) % size<1>(SmemLayoutAtomA{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L163)

<a id="gate-07525fa1105fd201"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 174 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L174)

<a id="gate-8eb36e8b2560ff99"></a> `((size<0,1>(MmaShapeB_NK{}) * size<2>(MmaShapeB_NK{})) % size<1>(SmemLayoutAtomB{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 171 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L171)

<a id="gate-322065eb0f6864fa"></a> `DispatchPolicy::Stages` 最小为 `2`。 [cutlass@e8ecfad7 第 190 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L190)

<a id="gate-b5028e654026b21d"></a> `DispatchPolicy::Stages` 最小为 `2`。 [hpc-ops@383b07ad 第 187 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L187)

<a id="gate-7ba7d446b937d5ee"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 191 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L191)

<a id="gate-57dabeee6cd4e2d5"></a> 同时满足：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 188 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L188)

<a id="gate-f632dd7ae1d6e762"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L168)

<a id="gate-1d6b3fd8c6e4d05b"></a> `SmemCopyAtomA` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L165)

<a id="gate-6ac133b83565c3a4"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [cutlass@e8ecfad7 第 176 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L176)

<a id="gate-8f2ab128b5ae2016"></a> `SmemCopyAtomB` 必须满足void 类型条件。 [hpc-ops@383b07ad 第 173 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L173)

<a id="gate-fec48021ef0fa494"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [cutlass@e8ecfad7 第 131 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L131)

<a id="gate-addbc69932910e62"></a> 前一形状须能按后一 tiler 整分，传入 `TileShape{}, tile_shape(TiledMma{})`。 [hpc-ops@383b07ad 第 128 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_warpspecialized_planar_complex.hpp#L128)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
