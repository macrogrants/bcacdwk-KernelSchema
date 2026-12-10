# SM100 collective · 编译时的形状与类型条件（12）

以编译器选中的模板和分支为准。下列条件来自静态断言。修改 tile、layout、操作数类型或地址空间后，可先检验对应关系，再重新实例化以发现其他门禁。标题中的实现及作用域和对应修订行共同限定每条结论。

## sm100_mma_array_warpspecialized_blockwise_scaling · `CollectiveMma`

<a id="gate-b9b61d73a7fa1bad"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@e8ecfad7 第 168 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L168)

<a id="gate-2086324c7026c73f"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [hpc-ops@383b07ad 第 165 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L165)

<a id="gate-1a6f32971e665f80"></a> `size<1>(CtaShape_MNK{})` 最小为 `ScaleGranularityN`。 [cutlass@f3fde583 第 165 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L165)

<a id="gate-f995264a6bf3e637"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [cutlass@e8ecfad7 第 156 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L156)

<a id="gate-1a348bea594b9abb"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [hpc-ops@383b07ad 第 153 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L153)

<a id="gate-721c797be44b52b7"></a> 同时满足：（`size<1>(TileShape{})` 可被 `ScaleGranularityN` 整除）；（`ScaleGranularityN` 最大为 `size<1>(TileShape{})`）。 [cutlass@f3fde583 第 153 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L153)

<a id="gate-e364e36672d8fbe8"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@e8ecfad7 第 169 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L169)

<a id="gate-d1e65db66dbd964d"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [hpc-ops@383b07ad 第 166 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L166)

<a id="gate-9bddd959b63ecabb"></a> `size<2>(CtaShape_MNK{})` 最小为 `ScaleGranularityK`。 [cutlass@f3fde583 第 166 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L166)

<a id="gate-a64fbf2d3d03fc3b"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [cutlass@e8ecfad7 第 162 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L162)

<a id="gate-eefc734aeb823c1c"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [hpc-ops@383b07ad 第 159 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L159)

<a id="gate-d5912a46f0f37487"></a> 同时满足：（`size<2>(TileShape{})` 可被 `ScaleGranularityK` 整除）；（`ScaleGranularityK` 最大为 `size<2>(TileShape{})`）。 [cutlass@f3fde583 第 159 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_blockwise_scaling.hpp#L159)

## sm100_mma_array_warpspecialized_emulated · `::transform`

<a id="gate-585ef4542a48ff4e"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 598 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L598)

<a id="gate-25f2ba67516ad6ba"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 595 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L595)

<a id="gate-7fc9e1ef17b0d6e9"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@f3fde583 第 590 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L590)

<a id="gate-48be377ca87162d4"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@147f5673 第 590 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L590)

<a id="gate-b178115b77d0af04"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@df18f5e4 第 591 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L591)

<a id="gate-900842036474bce7"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 599 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L599)

<a id="gate-21fbbe96c0abb77f"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 596 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L596)

<a id="gate-6711bd02b67e60aa"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@f3fde583 第 591 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L591)

<a id="gate-3d48906c42b92982"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@147f5673 第 591 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L591)

<a id="gate-b72642be62b17f1d"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@df18f5e4 第 592 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L592)

## sm100_mma_array_warpspecialized_emulated · `CollectiveMma`

<a id="gate-250b7395a8016864"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 219 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L219)

<a id="gate-d7795e9d21245fb4"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 216 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L216)

<a id="gate-c016902dfb01f8ee"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 211 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L211)

<a id="gate-01fb65499af34c73"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 211 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L211)

<a id="gate-621e5e459707221c"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 212 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L212)

<a id="gate-e0d154cf05473784"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 223 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L223)

<a id="gate-d2da67b8c33d4a8f"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 220 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L220)

<a id="gate-3408bad2ae1414a0"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 215 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L215)

<a id="gate-f5476878a84dfab9"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 215 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L215)

<a id="gate-310f811a64ce0539"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 216 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L216)

<a id="gate-973bc20064e8a525"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 220 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L220)

<a id="gate-cd9cdc1ffd005eb3"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 217 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L217)

<a id="gate-350a8aae339d74c2"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 212 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L212)

<a id="gate-d28b0b0ebf742947"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 212 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L212)

<a id="gate-5f324e0cf310bf4f"></a> `((size<0,1>(CtaShapeA_MK{}) * size<2>(CtaShapeA_MK{})) % size<1>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 213 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L213)

<a id="gate-c7fba101f88054e4"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 224 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L224)

<a id="gate-be24acb7e50b209d"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 221 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L221)

<a id="gate-acebf7962450c2b4"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@f3fde583 第 216 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L216)

<a id="gate-1086a18dedb54602"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@147f5673 第 216 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L216)

<a id="gate-7d282fc6a1eaf2f6"></a> `((size<0,1>(CtaShapeB_NK{}) * size<2>(CtaShapeB_NK{})) % size<1>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@df18f5e4 第 217 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L217)

<a id="gate-56636cd73ea14781"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@e8ecfad7 第 205 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L205)

<a id="gate-c04a155a2c251fae"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [hpc-ops@383b07ad 第 202 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L202)

<a id="gate-a35c168ec4a5ad4c"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@f3fde583 第 197 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L197)

<a id="gate-78e71cbd5b98f5cd"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@147f5673 第 197 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L197)

<a id="gate-93a9fbeb0e583f2f"></a> 以下任选一项：（`NumBandsToCompute` 必须等于 `5`）；（`NumBandsToCompute` 必须等于 `4`）；（`NumBandsToCompute` 必须等于 `3`）。 [cutlass@df18f5e4 第 198 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L198)

<a id="gate-60c1e2b8a4ec31c5"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@e8ecfad7 第 248 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L248)

<a id="gate-5939d35c731559d8"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [hpc-ops@383b07ad 第 245 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L245)

<a id="gate-e410807ec815a093"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@f3fde583 第 240 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L240)

<a id="gate-2cad34e3fa6d146f"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@147f5673 第 240 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L240)

<a id="gate-685ae23acca4ae5d"></a> 同时满足：（以下任选一项：（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”）；（`cute::UMMA::tmem_frg_base`、`typename TiledMma::FrgTypeA` 必须满足“为后者的基类”））；（`cute::UMMA::DescriptorIterator`、`typename TiledMma::FrgTypeB` 必须满足“为后者的基类”）。 [cutlass@df18f5e4 第 241 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L241)

<a id="gate-1cecd3e95f762147"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 252 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L252)

<a id="gate-74bcde7032fe1570"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 249 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L249)

<a id="gate-3f6f41ec3da81f93"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 244 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L244)

<a id="gate-74abfe29521b8669"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@147f5673 第 244 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L244)

<a id="gate-447a560f60aaba01"></a> 以下任选一项：（`GmemTiledCopyA`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyA`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 245 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L245)

<a id="gate-eae726544cb0bf65"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@e8ecfad7 第 254 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L254)

<a id="gate-43e6b58f510d1e3f"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [hpc-ops@383b07ad 第 251 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L251)

<a id="gate-dbaa4bdadbf0cd30"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@f3fde583 第 246 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L246)

<a id="gate-e6e671277967badf"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@147f5673 第 246 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L246)

<a id="gate-f831130f4222df2d"></a> 以下任选一项：（`GmemTiledCopyB`、`SM90_TMA_LOAD` 必须满足“类型相同”）；（`GmemTiledCopyB`、`SM90_TMA_LOAD_MULTICAST` 必须满足“类型相同”）。 [cutlass@df18f5e4 第 247 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L247)

<a id="gate-a332e144e7c14bcd"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@e8ecfad7 第 246 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L246)

<a id="gate-6c8a80b90d0ba75b"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [hpc-ops@383b07ad 第 243 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L243)

<a id="gate-1f080ae346ff6ec0"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@f3fde583 第 238 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L238)

<a id="gate-dfc56f042a9ccaf3"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@147f5673 第 238 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L238)

<a id="gate-a9a2b9fa59d558a0"></a> 同时满足：（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）；（`DispatchPolicy::Load2TransformPipelineStageCount` 最小为 `2`）。 [cutlass@df18f5e4 第 239 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L239)

<a id="gate-c5709de1da6bee02"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@e8ecfad7 第 200 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L200)

<a id="gate-f37ac6d9837cbd2f"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [hpc-ops@383b07ad 第 197 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L197)

<a id="gate-b4aa017ea257dd75"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@f3fde583 第 192 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L192)

<a id="gate-79bd65c42a02efcd"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@147f5673 第 192 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L192)

<a id="gate-10f2e47fee380290"></a> 同时满足：（`NumBandsToCompute` 最大为 `NumBandsMax`）；（`NumBandsToCompute` 最小为 `3`）。 [cutlass@df18f5e4 第 193 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L193)

<a id="gate-665f36f98e02aeab"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 163 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L163)

<a id="gate-1eb245d9413bae59"></a> `ElementA`、`float` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 160 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L160)

<a id="gate-3a97bf26c155d37f"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 160 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L160)

<a id="gate-ddb6eaa831ea8b93"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@147f5673 第 160 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L160)

<a id="gate-5a040c86633bc4b0"></a> `ElementA`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 161 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L161)

<a id="gate-b6df5cf1eb8dbbbe"></a> `ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 165 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L165)

<a id="gate-53f525956cce71cd"></a> `ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 162 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L162)

<a id="gate-87484dbeddb289f9"></a> `ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 162 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L162)

<a id="gate-4e732b7cd30f5421"></a> `ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@147f5673 第 162 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L162)

<a id="gate-5cc406dc8498d9a1"></a> `ElementAMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 163 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L163)

<a id="gate-4513d4a9dce9865c"></a> `ElementB`、`float` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 164 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L164)

<a id="gate-f80b53b8e18caf61"></a> `ElementB`、`float` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 161 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L161)

<a id="gate-cd2362e7e835b68e"></a> `ElementB`、`float` 必须满足“类型相同”。 [cutlass@f3fde583 第 161 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L161)

<a id="gate-a35d8f40a56ff79d"></a> `ElementB`、`float` 必须满足“类型相同”。 [cutlass@147f5673 第 161 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L161)

<a id="gate-9828bc0739f7a632"></a> `ElementB`、`float` 必须满足“类型相同”。 [cutlass@df18f5e4 第 162 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L162)

<a id="gate-d03b9c38eaba7f12"></a> `ElementBMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 166 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L166)

<a id="gate-318f1d31538b78cf"></a> `ElementBMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 163 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L163)

<a id="gate-c021e992574bdd11"></a> `ElementBMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@f3fde583 第 163 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L163)

<a id="gate-2f7d4f545583e201"></a> `ElementBMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@147f5673 第 163 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L163)

<a id="gate-4efd3bc12116dcee"></a> `ElementBMma`、`cutlass::bfloat16_t` 必须满足“类型相同”。 [cutlass@df18f5e4 第 164 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L164)

<a id="gate-9e05fcf9f7e169a9"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 218 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L218)

<a id="gate-7a0f1705b9d7190c"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 215 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L215)

<a id="gate-76258765b9312553"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@f3fde583 第 210 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L210)

<a id="gate-c3afec2d07097dd1"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@147f5673 第 210 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L210)

<a id="gate-5260f4d323de1d48"></a> `rank(SmemLayoutAtomA{})` 必须等于 `2`。 [cutlass@df18f5e4 第 211 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L211)

<a id="gate-56defd61b9e1ece1"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@e8ecfad7 第 222 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L222)

<a id="gate-f65dae5a3835ee26"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [hpc-ops@383b07ad 第 219 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L219)

<a id="gate-03a4266305dd8524"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@f3fde583 第 214 行](https://github.com/NVIDIA/cutlass/blob/f3fde58372d33e9a5650ba7b80fc48b3b49d40c8/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L214)

<a id="gate-12f96fca84f7adf6"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@147f5673 第 214 行](https://github.com/NVIDIA/cutlass/blob/147f5673d0c1c3dcf66f78d677fd647e4a020219/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L214)

<a id="gate-45c0d9528f1364d1"></a> `rank(SmemLayoutAtomB{})` 必须等于 `2`。 [cutlass@df18f5e4 第 215 行](https://github.com/NVIDIA/cutlass/blob/df18f5e4f5de76bed8be1de8e4c245f2f5ec3020/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_emulated.hpp#L215)

## sm100_mma_array_warpspecialized_interleaved_complex_emulated · `::transform`

<a id="gate-ef764b2e8b9176b2"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 608 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L608)

<a id="gate-0d15aa2403eb91a1"></a> `ElementA`、`ElementB` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 605 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L605)

<a id="gate-e3dea82b22e646e8"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [cutlass@e8ecfad7 第 609 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L609)

<a id="gate-ad78550bdca02a03"></a> `ElementAMma`、`ElementBMma` 必须满足“类型相同”。 [hpc-ops@383b07ad 第 606 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L606)

## sm100_mma_array_warpspecialized_interleaved_complex_emulated · `CollectiveMma`

<a id="gate-aae7fe18842060cf"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 229 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L229)

<a id="gate-cea91058a7a8bf7b"></a> `((size<0,0>(CtaShapeA_MK{}) * size<1>(CtaShapeA_MK{})) % size<0>(SmemLayoutAtomACompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 226 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L226)

<a id="gate-ebe8ba36df428da7"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [cutlass@e8ecfad7 第 233 行](https://github.com/NVIDIA/cutlass/blob/e8ecfad75b44d1ad56264f5001d877e9e47fe080/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L233)

<a id="gate-4b876abf04ebc572"></a> `((size<0,0>(CtaShapeB_NK{}) * size<1>(CtaShapeB_NK{})) % size<0>(SmemLayoutAtomBCompute{}))` 必须等于 `0`。 [hpc-ops@383b07ad 第 230 行](https://github.com/Tencent/hpc-ops/blob/383b07ad43201a2f691e07b0fbc723a4ef63ff34/3rd/cutlass/include/cutlass/gemm/collective/sm100_mma_array_warpspecialized_interleaved_complex_emulated.hpp#L230)

[返回SM100 collective 专题](target-selection.md#libraries) · [GPU Wiki 目录](../../README.md)

[在同架构和问题中切换分册](target-selection-libraries-guide.md#category-6d2fbf8d6)
